#!/usr/bin/env python3
"""Збирає українські CSV з оригіналів гри + translations/<ім'я>.tsv.

python build_csv.py <оригінальна папка data гри> [ім'я ...]
TSV: рядки "id<TAB>колонка<TAB>переклад"; перенос рядка записується як \\n; # - коментар.
Перевіряє токени ($var, %s), переноси рядків, гліфи у всіх шрифтах. Усі інші колонки лишаються як в оригіналі.
"""
import csv, io, os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_json import toks, font_charset, ROOT
csv.field_size_limit(10**9)
# ім'я tsv -> (шлях відносно data, колонка-ключ)
FILES = {
 "skill_data": ("characters/skills/skill_data.csv", "id"),
 "personalities": ("characters/personalities.csv", "id"),
 "abilities": ("campaign/abilities.csv", "id"),
 "submarkets": ("campaign/submarkets.csv", "id"),
 "commodities": ("campaign/commodities.csv", "id"),
 "industries": ("campaign/industries.csv", "id"),
 "market_conditions": ("campaign/market_conditions.csv", "id"),
 "special_items": ("campaign/special_items.csv", "id"),
 "hull_mods": ("hullmods/hull_mods.csv", "id"),
 "ship_data": ("hulls/ship_data.csv", "id"),
 "weapon_data": ("weapons/weapon_data.csv", "id"),
 "wing_data": ("hulls/wing_data.csv", "id"),
 "ship_systems": ("shipsystems/ship_systems.csv", "id"),
 "descriptions": ("strings/descriptions.csv", "type+id"),  # ключ у TSV: ТИП:id (id повторюються між типами)
}

def read_tsv(p):
    out = []
    for n, line in enumerate(open(p, encoding="utf-8").read().split("\n"), 1):
        if not line.strip() or line.startswith("#"): continue
        parts = line.split("\t")
        if len(parts) != 3: print(f"  ! {os.path.basename(p)}:{n}: очікується 3 колонки через TAB"); out.append(None); continue
        out.append((parts[0], parts[1], parts[2].replace("\\n", "\n")))
    return out

def build(src, name, cs):
    rel, key = FILES[name]
    rows = list(csv.reader(io.StringIO(open(os.path.join(src, rel), "rb").read().decode("utf-8"), newline="")))
    hdr = rows[0]; kis = [hdr.index(k) for k in key.split("+")]; idx = {}
    for i, r in enumerate(rows[1:], 1):
        if len(r) > max(kis) and r[kis[-1]] and not r[kis[-1]].startswith("#"):
            idx.setdefault(":".join(r[k] for k in kis), i)
    errs = []; done = 0
    for e in read_tsv(os.path.join(ROOT, "translations", name + ".tsv")):
        if e is None: errs.append("формат"); continue
        rid, col, tx = e
        if rid not in idx: errs.append(f"{rid}: немає такого id"); continue
        if col not in hdr: errs.append(f"{rid}: немає колонки {col}"); continue
        r = rows[idx[rid]]; ci = hdr.index(col)
        while len(r) <= ci: r.append("")
        o = r[ci]; on = o.replace("\r\n", "\n")
        if toks(o) != toks(tx): errs.append(f"{rid}.{col}: токени {toks(o)} != {toks(tx)}")
        if on.count("\n") != tx.count("\n"): errs.append(f"{rid}.{col}: різна кількість переносів ({on.count(chr(10))} vs {tx.count(chr(10))})")
        bad = {c for c in tx if ord(c) not in cs and c != "\n"}
        if bad: errs.append(f"{rid}.{col}: нема гліфів {''.join(sorted(bad))!r}")
        r[ci] = tx.replace("\n", "\r\n") if "\r\n" in o else tx; done += 1
    out = os.path.join(ROOT, "data", rel); os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\r\n").writerows(rows)
    print(f"{name}: клітинок {done}; помилок {len(errs)}")
    for e in errs: print("  !", e)
    return not errs

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    cs = font_charset()
    names = sys.argv[2:] or [n for n in FILES if os.path.exists(os.path.join(ROOT, "translations", n + ".tsv"))]
    sys.exit(0 if all([build(sys.argv[1], n, cs) for n in names]) else 1)
