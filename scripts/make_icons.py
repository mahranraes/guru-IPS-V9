#!/usr/bin/env python3
"""Buat ikon bumi biru: assets/icon-*.png (untuk Android) dan www/icons/*.png (PWA)."""
import pathlib
from PIL import Image, ImageDraw, ImageFilter
root = pathlib.Path(__file__).resolve().parent.parent
S = 2048
def grad(size, c1, c2):
    im = Image.new("RGB", (size, size)); px = im.load()
    for y in range(size):
        for x in range(size):
            t = min(1, (x * .35 + y * .65) / size)
            px[x, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    return im
def globe():
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); cx = cy = S // 2; R = int(S * .30)
    g = grad(2 * R, (88, 165, 255), (20, 88, 200)).convert("RGBA")
    mask = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(mask).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
    d = ImageDraw.Draw(g, "RGBA"); P = lambda pts: [(x * 2 * R, y * 2 * R) for x, y in pts]
    land = (236, 245, 255, 245)
    d.polygon(P([(.10,.22),(.30,.12),(.42,.20),(.38,.34),(.46,.44),(.36,.58),(.30,.52),(.24,.40),(.12,.36)]), fill=land)
    d.polygon(P([(.30,.60),(.42,.58),(.48,.72),(.40,.90),(.32,.80)]), fill=land)
    d.polygon(P([(.56,.18),(.72,.14),(.90,.24),(.92,.40),(.80,.46),(.70,.40),(.62,.52),(.54,.42),(.58,.30)]), fill=land)
    d.polygon(P([(.62,.58),(.76,.56),(.80,.70),(.70,.84),(.62,.74)]), fill=land)
    for k in (.25, .5, .75):
        d.line([(0, k * 2 * R), (2 * R, k * 2 * R)], fill=(255, 255, 255, 70), width=int(S * .004))
    for w in (.35, .7):
        d.ellipse((R * (1 - w), 0, R * (1 + w), 2 * R), outline=(255, 255, 255, 80), width=int(S * .004))
    hl = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); ImageDraw.Draw(hl).ellipse((R * .15, R * .1, R * 1.1, R * 1.0), fill=(255, 255, 255, 55))
    g = Image.alpha_composite(g, hl.filter(ImageFilter.GaussianBlur(R * .12)))
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((cx - R, cy - R + S * .02, cx + R, cy + R + S * .02), fill=(5, 20, 60, 110))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(S * .015)))
    ring = Image.new("RGBA", (S, S), (0, 0, 0, 0)); e = S * .012
    ImageDraw.Draw(ring).ellipse((cx - R - e, cy - R - e, cx + R + e, cy + R + e), fill=(255, 255, 255, 235))
    im = Image.alpha_composite(im, ring); im.paste(g, (cx - R, cy - R), mask)
    return im.resize((1024, 1024), Image.LANCZOS)
fg = globe(); bg = grad(1024, (10, 38, 98), (38, 108, 226)).convert("RGBA")
full = Image.alpha_composite(bg, fg)
fg.save(root / "assets/icon-foreground.png"); bg.save(root / "assets/icon-background.png"); full.save(root / "assets/icon-only.png")
for n in (192, 512): full.convert("RGB").resize((n, n), Image.LANCZOS).save(root / f"www/icons/icon-{n}.png")
print("ikon OK")
