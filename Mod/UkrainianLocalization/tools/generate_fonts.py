#!/usr/bin/env python3
"""Генератор шрифтів для Starsector (BMFont .fnt + .png) з кирилицею.

Читає ОРИГІНАЛЬНІ .fnt із гри (лише метрики: lineHeight, base, розмір, набір
символів) і створює нові пари .fnt/.png з тими самими іменами, але з гліфами
Exo 2 / Play, що містять українську кирилицю.

Використання:
    python generate_fonts.py <папка з оригінальними .fnt> [<вихідна папка>]
Оригінальні файли: <Starsector>/starsector-core/graphics/fonts/
Потрібно: pip install pillow
"""
import re, sys, glob, os
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "fonts_src")
OUT_DEFAULT = os.path.join(HERE, "..", "graphics", "fonts")

# Сімейства: orbitron* -> Exo 2 (заголовки/інтерфейс), решта -> Play
EXO = ("Exo2-Regular.ttf", "Exo2-Bold.ttf")
PLAY = ("Play-Regular.ttf", "Play-Bold.ttf")

CYR = (list(range(0x410, 0x450)) + [0x401, 0x451, 0x404, 0x454, 0x406, 0x456,
       0x407, 0x457, 0x490, 0x491, 0x2019, 0x2116, 0x2018, 0x201C, 0x201D,
       0x201E, 0x2014, 0x2013, 0x2026])

def parse(path):
    txt = open(path, encoding="latin1").read().replace("\r", "")
    info = dict(re.findall(r'(\w+)=("[^"]*"|\S+)', re.search(r"^info .*$", txt, re.M).group(0)))
    common = dict(re.findall(r"(\w+)=(-?\d+)", re.search(r"^common .*$", txt, re.M).group(0)))
    ids = [int(i) for i in re.findall(r"^char id=(-?\d+) ", txt, re.M)]
    return info, {k: int(v) for k, v in common.items()}, ids

def pick_fonts(name, info):
    fam = EXO if name.startswith("orbitron") else PLAY
    bold = info.get("bold") == "1" or "bold" in name
    return os.path.join(SRC, fam[1 if bold else 0])

def build(fnt_path, out_dir):
    name = os.path.splitext(os.path.basename(fnt_path))[0]
    info, common, ids = parse(fnt_path)
    ttf = pick_fonts(name, info)
    tt = TTFont(ttf); cmap = tt.getBestCmap(); upem = tt["head"].unitsPerEm
    hh = tt["hhea"]; nat = (hh.ascent - hh.descent) / upem
    size = int(info["size"])
    lh, base = common["lineHeight"], common["base"]
    # розмір em у пікселях: від'ємний size = em, додатний = висота рядка
    px = abs(size) if size < 0 else lh / nat
    pixel = info.get("smooth") == "0" and px >= 10
    font = ImageFont.truetype(ttf, max(5, round(px)), layout_engine=ImageFont.Layout.BASIC)
    asc_px = hh.ascent * px / upem
    # якщо гліфи вищі за оригінальний рядок, трохи зменшуємо
    while (font.getbbox("ÁЙЇ", anchor="ls")[1] * -1) > base + 1 and px > 6:
        px -= 0.5; font = ImageFont.truetype(ttf, max(5, round(px)), layout_engine=ImageFont.Layout.BASIC)
    chars = sorted({i for i in ids if i >= 33 and i in cmap or i in (32, 160)} | {c for c in CYR if c in cmap})
    glyphs = []
    for cp in chars:
        ch = chr(cp)
        adv = max(1, round(font.getlength(ch)))
        if cp == 32 or cp == 0xA0:
            glyphs.append((cp, None, 0, 0, adv)); continue
        l, t, r, b = font.getbbox(ch, anchor="ls")
        w, h = max(1, r - l), max(1, b - t)
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).text((-l, -t), ch, font=font, fill=255, anchor="la" if False else "ls") if False else \
            ImageDraw.Draw(m).text((-l, -t), ch, font=font, fill=255, anchor="ls")
        if pixel: m = m.point(lambda v: 255 if v > 110 else 0)
        glyphs.append((cp, m, l, base + t, adv))
    # пакування «полицями»
    for W in (128, 256, 512, 1024, 2048):
        x = y = rowh = 0; pos = {}; ok = True
        for cp, m, *_ in glyphs:
            w, h = (1, 1) if m is None else m.size
            if x + w + 1 > W: x, y, rowh = 0, y + rowh + 1, 0
            pos[cp] = (x, y); x += w + 1; rowh = max(rowh, h)
            if y + rowh > W: ok = False; break
        if ok: break
    atlas = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    lines = []
    for cp, m, xo, yo, adv in glyphs:
        gx, gy = pos[cp]
        if m is None:
            w = h = 1
        else:
            w, h = m.size
            atlas.paste(Image.merge("RGBA", (m, m, m, m)), (gx, gy))
        lines.append(f"char id={cp:<5} x={gx:<5} y={gy:<5} width={w:<5} height={h:<5} "
                     f"xoffset={xo:<5} yoffset={yo:<5} xadvance={adv:<5} page=0  chnl=15")
    png = f"{name}_0.png"
    atlas.save(os.path.join(out_dir, png), optimize=True)
    hdr = [f'info face="{os.path.basename(ttf)[:-4]}" size={size} bold={info.get("bold","0")} italic=0 charset="" unicode=1 stretchH=100 smooth={info.get("smooth","1")} aa=1 padding=0,0,0,0 spacing=1,1 outline=0',
           f'common lineHeight={lh} base={base} scaleW={W} scaleH={W} pages=1 packed=0 alphaChnl=1 redChnl=0 greenChnl=0 blueChnl=0',
           f'page id=0 file="{png}"', f"chars count={len(lines)}"]
    with open(os.path.join(out_dir, name + ".fnt"), "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(hdr + lines) + "\r\n")
    return name, len(lines), W

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else OUT_DEFAULT
    os.makedirs(out, exist_ok=True)
    for p in sorted(glob.glob(os.path.join(src, "*.fnt"))):
        print(*build(p, out))
