#!/usr/bin/env python3
"""Назви типів планет/зір (config/planets.json) і відображувані назви фракцій (world/factions/*.faction).

python build_names.py <оригінальна папка data гри>
Таблиця translations/names.json: {"planets": {англ. назва: переклад}, "factions": {id_фракції: {поле: переклад}}}.
Файли правляться ТОЧКОВО (лише значення потрібних полів), решта лишається побайтово як в оригіналі -
скрипт це перевіряє. Змінюються тільки displayName*, а не *Prefix / *IsOrAre / *AOrAn (англійські граматичні допоміжні поля).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_json import font_charset, ROOT

def write(rel, data):
    out = os.path.join(ROOT, "data", rel); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "wb").write(data.encode("utf-8"))

def main(src):
    T = json.load(open(os.path.join(ROOT, "translations", "names.json"), encoding="utf-8"))
    cs = font_charset(); errs = []; n = 0
    def chk(t, w):
        bad = {c for c in t if ord(c) not in cs}
        if bad: errs.append(f"{w}: нема гліфів {''.join(sorted(bad))!r}")
    # планети
    raw = open(os.path.join(src, "config/planets.json"), "rb").read().decode("utf-8")
    seen = set()
    def rp(m):
        nonlocal n
        en = m.group(2)
        if en not in T["planets"]: errs.append(f"planets.json: нема перекладу {en!r}"); return m.group(0)
        chk(T["planets"][en], en); seen.add(en); n += 1
        return m.group(1) + T["planets"][en] + m.group(3)
    new = re.sub(r'("name"\s*:\s*")([^"]*)(")', rp, raw)
    if re.sub(r'"name"\s*:\s*"[^"]*"', '"name":""', new) != re.sub(r'"name"\s*:\s*"[^"]*"', '"name":""', raw): errs.append("planets.json: змінилось щось крім name")
    write("config/planets.json", new)
    # фракції
    for fid, fields in T["factions"].items():
        raw = open(os.path.join(src, f"world/factions/{fid}.faction"), "rb").read().decode("utf-8"); new = raw
        for fld, ua in fields.items():
            chk(ua, f"{fid}.{fld}")
            pat = re.compile(r'("%s"\s*:\s*")([^"]*)(")' % fld)
            if not pat.search(new): errs.append(f"{fid}: немає поля {fld}"); continue
            new = pat.sub(lambda m: m.group(1) + ua + m.group(3), new, count=1); n += 1
        mask = lambda s: re.sub(r'("(?:%s)"\s*:\s*")[^"]*(")' % "|".join(fields), r"\1\2", s)
        if mask(new) != mask(raw): errs.append(f"{fid}: змінилось щось крім назв")
        write(f"world/factions/{fid}.faction", new)
    print(f"замінено значень: {n}; помилок: {len(errs)}")
    for e in errs: print("  !", e)
    return not errs

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(0 if main(sys.argv[1]) else 1)
