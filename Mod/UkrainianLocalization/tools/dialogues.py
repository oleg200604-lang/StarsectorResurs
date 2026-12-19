#!/usr/bin/env python3
"""Видобуває та збирає переклади текстових полів campaign/rules CSV.

Використання:
  python dialogues.py extract <data-game> [--all]
  python dialogues.py build <data-game>
  python dialogues.py coverage

Таблиця: translations/dialogues.json
Ключ: path -> id -> field -> перекладений текст
"""
import csv
import json
import os
import re
import sys

from build_json import font_charset


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
TABLE = os.path.join(ROOT, "translations", "dialogues.json")
PENDING = os.path.join(ROOT, "translations", "dialogues_pending.json")

DIALOGUE_FILES = (
    "campaign/rules.csv",
    "campaign/rules/askoniaCrisis2.csv",
)

TOKEN_RE = re.compile(
    r"\$[A-Za-z_][A-Za-z0-9_]*(?:\.[a-z][A-Za-z0-9_]*)*|%\d?\$?[-#+ 0,(]*\d*(?:\.\d+)?[sdfn]"
)
CONTROL_MARKERS = ("OR", "INTERRUPT", "[MY_SERIAL]")


def read_csv(path):
    raw = open(path, "rb").read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("cp1252")
    return list(csv.reader(text.splitlines()))


def write_csv(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def tokens(text):
    return sorted(token.lower() if token.startswith("$") else token for token in TOKEN_RE.findall(text))


def option_shape(text):
    """Повертає кількість option-записів за двокрапками."""
    prioritized = re.findall(r"\d+:[A-Za-z][A-Za-z0-9_]*:", text)
    if prioritized:
        return len(prioritized)
    return len(re.findall(r"[A-Za-z][A-Za-z0-9_]*:", text))


def load_table():
    if not os.path.exists(TABLE):
        return {}
    with open(TABLE, encoding="utf-8") as f:
        return json.load(f)


def save_table(table):
    os.makedirs(os.path.dirname(TABLE), exist_ok=True)
    with open(TABLE, "w", encoding="utf-8") as f:
        json.dump(table, f, ensure_ascii=False, indent="\t", sort_keys=True)
        f.write("\n")


def extract(src, include_all=False):
    table = load_table()
    pending = {}
    total = {}
    for rel in DIALOGUE_FILES:
        src_path = os.path.join(src, rel)
        if not os.path.isfile(src_path):
            continue
        rows = read_csv(src_path)
        hdr = rows[0]
        idx = {name: hdr.index(name) for name in ("text", "options")}
        file_key = rel.replace("campaign/", "")
        pending[file_key] = {}
        total[file_key] = {"text": 0, "options": 0}
        translated = table.get(file_key, {})
        for row in rows[1:]:
            if len(row) <= max(idx.values()):
                continue
            row_id = row[hdr.index("id")]
            if not row_id or row_id.startswith("#"):
                continue
            for field in ("text", "options"):
                source = row[idx[field]]
                if not source:
                    continue
                total[file_key][field] += 1
                if include_all or row_id not in translated or field not in translated[row_id]:
                    pending[file_key].setdefault(row_id, {})[field] = source
    with open(PENDING, "w", encoding="utf-8") as f:
        json.dump(pending, f, ensure_ascii=False, indent="\t", sort_keys=True)
        f.write("\n")
    return pending, total


def build(src):
    table = load_table()
    errors = []
    charset = font_charset()
    outputs = {}
    for rel in DIALOGUE_FILES:
        src_path = os.path.join(src, rel)
        if not os.path.isfile(src_path):
            continue
        file_key = rel.replace("campaign/", "")
        rows = read_csv(src_path)
        hdr = rows[0]
        id_idx = hdr.index("id")
        script_idx = hdr.index("script")
        fixed_commands = 0
        for row in rows[1:]:
            if len(row) > script_idx and row[script_idx]:
                fixed = row[script_idx].replace(
                    "ShowDefaultVisualPrintDescription",
                    "ShowDefaultVisual PrintDescription",
                )
                if fixed != row[script_idx]:
                    row[script_idx] = fixed
                    fixed_commands += 1
        if fixed_commands:
            print("{}: виправлено склеєних команд {}".format(file_key, fixed_commands))
        translations = table.get(file_key, {})
        source_ids = {row[id_idx] for row in rows[1:] if len(row) > id_idx and row[id_idx]}
        for unknown_id in translations.keys() - source_ids:
            errors.append("{}:{}: невідомий ID".format(file_key, unknown_id))
        done = 0
        for row in rows[1:]:
            if len(row) <= max(hdr.index("text"), hdr.index("options")):
                continue
            row_id = row[id_idx]
            entry = translations.get(row_id)
            if not entry:
                continue
            for unknown_field in entry.keys() - {"text", "options"}:
                errors.append("{}:{}: невідоме поле {}".format(file_key, row_id, unknown_field))
            for field in ("text", "options"):
                ci = hdr.index(field)
                if field not in entry:
                    continue
                source = row[ci]
                translated = entry[field]
                if tokens(source) != tokens(translated):
                    errors.append(
                        "{}:{}:{}: різні змінні/tokens: {!r} != {!r}".format(
                            file_key, row_id, field, tokens(source), tokens(translated)
                        )
                    )
                for marker in CONTROL_MARKERS:
                    if source.count(marker) != translated.count(marker):
                        errors.append(
                            "{}:{}:{}: маркер {} змінено ({} != {})".format(
                                file_key, row_id, field, marker,
                                source.count(marker), translated.count(marker)
                            )
                        )
                missing = sorted({char for char in translated if char not in "\r\n\t" and ord(char) not in charset})
                if missing:
                    errors.append(
                        "{}:{}:{}: немає гліфів {!r}".format(file_key, row_id, field, "".join(missing))
                    )
                if field == "options" and option_shape(source) != option_shape(translated):
                    errors.append(
                        "{}:{}:options: змінено пріоритет/ID опцій: {!r} != {!r}".format(
                            file_key, row_id, option_shape(source), option_shape(translated)
                        )
                    )
                row[ci] = translated
                done += 1
        if done:
            outputs[rel] = rows
        print("{}: перекладено клітинок {}".format(file_key, done))
    if errors:
        print("Помилки:")
        for error in errors:
            print("  !", error)
        return 1
    for rel, rows in outputs.items():
        write_csv(os.path.join(ROOT, "data", rel), rows)
    return 0


def coverage():
    table = load_table()
    ok = 0
    for rel in DIALOGUE_FILES:
        src = os.path.join(ROOT, "..", "..", "data", rel)
        if not os.path.isfile(src):
            continue
        file_key = rel.replace("campaign/", "")
        rows = read_csv(src)
        hdr = rows[0]
        id_idx = hdr.index("id")
        for field in ("text", "options"):
            ci = hdr.index(field)
            for row in rows[1:]:
                if len(row) <= ci:
                    continue
                row_id = row[id_idx]
                if row[ci] and row_id and not row_id.startswith("#"):
                    entry = table.get(file_key, {}).get(row_id, {})
                    if field in entry:
                        ok += 1
    print("Перекладено діалогових клітинок:", ok)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    command = sys.argv[1]
    if command == "coverage":
        coverage()
        return 0
    if command == "extract":
        if len(sys.argv) < 3:
            sys.exit(__doc__)
        pending, total = extract(sys.argv[2], include_all="--all" in sys.argv)
        for file_key in pending:
            count = sum(len(fields) for fields in pending[file_key].values())
            print("{}: pending {}, text {}, options {}".format(
                file_key,
                count,
                total[file_key]["text"],
                total[file_key]["options"],
            ))
        return 0
    if command == "build":
        if len(sys.argv) != 3:
            sys.exit(__doc__)
        return build(sys.argv[2])
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
