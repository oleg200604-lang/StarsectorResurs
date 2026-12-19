#!/usr/bin/env python3
"""Збирає українські місії: назва (descriptor.json), брифінг (mission_text.txt), фрази в MissionDefinition.java.

python build_missions.py <оригінальна папка data гри>
Таблиця: translations/missions.json = {"M": {id: {"title": ..., "p": [абзаци брифінгу]}}, "J": {англ. фраза: переклад}}

Java: змінюються ТІЛЬКИ рядки в api.setFleetTagline(...) і api.addBriefingItem(...). Кирилиця записується як \\uXXXX
(файл лишається чистим ASCII, не залежить від кодування). Скрипт ДОВОДИТЬ, що решта коду не змінилась:
після заміщення всіх літералів на "" обидва файли мають бути ідентичні.
Назви кораблів (напр. "TTS Invincible") - ідентифікатори в коді, їх не чіпаємо.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_json import font_charset, ROOT

LIT = re.compile(r'"(?:[^"\\]|\\.)*"')
PARA = re.compile(r"((?:\r?\n[ \t]*){2,})")

def esc(s):
    return "".join(c if (c.isascii() and c not in '"\\') else ("\\\"" if c == '"' else "\\\\" if c == "\\" else "\\u%04x" % ord(c)) for c in s)

def unesc_literal(lit):  # "...": англійський літерал -> звичайний рядок
    return lit[1:-1].replace('\\"', '"').replace("\\'", "'").replace("\\\\", "\\")

def build(src, mid, spec, J, cs, errs):
    d_src = os.path.join(src, "missions", mid); d_out = os.path.join(ROOT, "data", "missions", mid)
    os.makedirs(d_out, exist_ok=True)
    def chk(txt, where):
        bad = {c for c in txt if ord(c) not in cs and c not in "\r\n\t"}
        if bad: errs.append(f"{where}: нема гліфів {''.join(sorted(bad))!r}")
    # 1) descriptor.json: лише title
    raw = open(os.path.join(d_src, "descriptor.json"), "rb").read().decode("utf-8")
    new, n = re.subn(r'("title"\s*:\s*")[^"]*(")', lambda m: m.group(1) + spec["title"] + m.group(2), raw, count=1)
    if n != 1: errs.append(f"{mid}: немає title")
    chk(spec["title"], f"{mid}.title")
    open(os.path.join(d_out, "descriptor.json"), "w", encoding="utf-8", newline="").write(new)
    # 2) mission_text.txt: абзаци
    raw = open(os.path.join(d_src, "mission_text.txt"), "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    parts = PARA.split(raw.strip("\r\n"))
    paras = parts[0::2]; seps = parts[1::2]
    if len(paras) != len(spec["p"]): errs.append(f"{mid}: абзаців в оригіналі {len(paras)}, у перекладі {len(spec['p'])}")
    else:
        out = ""
        for i, t in enumerate(spec["p"]):
            chk(t, f"{mid}.p{i}"); out += t.replace("\n", nl) + (seps[i] if i < len(seps) else "")
        open(os.path.join(d_out, "mission_text.txt"), "w", encoding="utf-8", newline="").write(out)
    # 3) MissionDefinition.java
    raw = open(os.path.join(d_src, "MissionDefinition.java"), "rb").read().decode("utf-8")
    lines = raw.split("\n"); used = 0
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("//"): continue
        if "setFleetTagline(" in ln or "addBriefingItem(" in ln:
            def rep(m):
                nonlocal used
                en = unesc_literal(m.group(0))
                if en not in J: errs.append(f"{mid}: нема перекладу фрази {en!r}"); return m.group(0)
                chk(J[en], f"{mid}.java"); used += 1
                return '"' + esc(J[en]) + '"'
            lines[i] = LIT.sub(rep, ln)
    new = "\n".join(lines)
    if LIT.sub('""', new) != LIT.sub('""', raw): errs.append(f"{mid}: КОД Java змінився поза літералами!")
    if not new.isascii(): errs.append(f"{mid}: у Java лишились не-ASCII символи")
    open(os.path.join(d_out, "MissionDefinition.java"), "w", encoding="utf-8", newline="").write(new)
    return used

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    T = json.load(open(os.path.join(ROOT, "translations", "missions.json"), encoding="utf-8"))
    cs = font_charset(); errs = []; tot = 0
    for mid, spec in T["M"].items(): tot += build(sys.argv[1], mid, spec, T["J"], cs, errs)
    print(f"місій: {len(T['M'])}; фраз у Java замінено: {tot}; помилок: {len(errs)}")
    for e in errs: print("  !", e)
    sys.exit(1 if errs else 0)
