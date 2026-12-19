#!/usr/bin/env python3
"""Збирає українські JSON-файли інтерфейсу з оригіналів гри + translations/<файл>.json.

python build_json.py <оригінальна папка data гри> [файл ...]
Переклад: translations/<ім'я>.json = {"шлях.до.рядка": "переклад"}; шлях береться з
оригіналу (ключі через крапку, елементи списків - індексом).
Перевіряє: однакові токени ($var, %s, %d), однакова кількість \\n, і що всі
символи є в УСІХ шрифтах мода (щоб не було "квадратиків").
"""
import json, re, sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")

def _quote_bare_keys(t):
    """Додає лапки до ключів без лапок (key:), не чіпаючи вміст рядків."""
    out = []; i = 0; n = len(t); instr = False
    while i < n:
        c = t[i]
        if instr:
            out.append(c)
            if c == "\\": out.append(t[i+1]); i += 1
            elif c == '"': instr = False
            i += 1; continue
        if c == '"': instr = True; out.append(c); i += 1; continue
        m = re.match(r"[A-Za-z_]\w*(?=\s*:)", t[i:])
        if m and (not out or re.search(r"[{,\[\s]$", "".join(out[-3:]))):
            out.append('"' + m.group(0) + '"'); i += len(m.group(0)); continue
        out.append(c); i += 1
    return "".join(out)

def load_lenient(path):
    raw = open(path, "rb").read()
    try: t = raw.decode("utf-8")
    except UnicodeDecodeError: t = raw.decode("cp1252")
    t = t.replace("\r", "")
    t = "\n".join(l for l in t.split("\n") if not l.strip().startswith("#"))
    t = re.sub(r",?\s*#[^\n\"]*$", "", t, flags=re.M) if False else t
    t = _quote_bare_keys(t)
    t = re.sub(r",(\s*[}\]])", r"\1", t)
    return json.loads(t, strict=False)

def flatten(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flatten(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from flatten(v, f"{p}.{i}" if p else str(i))
    elif isinstance(o, str): yield p, o

def put(o, path, val):
    ks = path.split("."); 
    for k in ks[:-1]: o = o[int(k)] if isinstance(o, list) else o[k]
    k = ks[-1]
    if isinstance(o, list): o[int(k)] = val
    else: o[k] = val

TOK = re.compile(r"\$\{?[A-Za-z_]\w*(?:\.\w+)*\}?|%\d?\$?[-#+ 0,(]*\d*(?:\.\d+)?[sdfn]")
# змінні, які дозволено ПРОПУСКАТИ в перекладі (у них англійське слово, напр. "Your forces were")
OPTIONAL = {"$yourforceswereoryoursidewas", "$fleetorship", "$playerfleetorship"}
def toks(s):
    # $Market і $market - та сама змінна (відрізняється лише регістр першої літери), тому порівнюємо без регістру
    return sorted(t.lower() if t.startswith("$") else t for t in TOK.findall(s))
def toks_ok(o, t):
    a = [x for x in toks(o) if x not in OPTIONAL]; b = [x for x in toks(t) if x not in OPTIONAL]
    return a == b and all(x in toks(o) for x in toks(t))

def font_charset():
    sets = []
    for f in glob.glob(os.path.join(ROOT, "graphics", "fonts", "*.fnt")):
        sets.append({int(i) for i in re.findall(r"^char id=(\d+)", open(f, encoding="utf-8").read(), re.M)})
    return set.intersection(*sets) if sets else set()

FILES = {"tooltips": "strings/tooltips.json", "tips": "strings/tips.json", "strings": "strings/strings.json",
         "default_ranks": "world/factions/default_ranks.json", "default_fleet_type_names": "world/factions/default_fleet_type_names.json"}

def build(src_dir, name, charset):
    rel = FILES[name]
    orig = load_lenient(os.path.join(src_dir, rel))
    tr = json.load(open(os.path.join(ROOT, "translations", name + ".json"), encoding="utf-8"))
    flat = dict(flatten(orig)); errs = []; done = 0
    for p, t in tr.items():
        if p not in flat: errs.append(f"{p}: немає в оригіналі"); continue
        o = flat[p]
        if not toks_ok(o, t): errs.append(f"{p}: токени {toks(o)} != {toks(t)}")
        if o.count("\n") != t.count("\n"): errs.append(f"{p}: різна кількість переносів рядка")
        bad = {c for c in t if ord(c) not in charset and c not in "\n\t"}
        if bad: errs.append(f"{p}: нема гліфів {''.join(sorted(bad))!r}")
        put(orig, p, t); done += 1
    out = os.path.join(ROOT, "data", rel); os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f: json.dump(orig, f, ensure_ascii=False, indent="\t")
    print(f"{name}: перекладено {done}/{len(flat)}; помилок {len(errs)}")
    for e in errs: print("  !", e)
    return not errs

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    cs = font_charset()
    names = sys.argv[2:] or [n for n in FILES if os.path.exists(os.path.join(ROOT, "translations", n + ".json"))]
    sys.exit(0 if all(build(sys.argv[1], n, cs) for n in names) else 1)
