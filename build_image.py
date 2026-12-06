#!/usr/bin/env python3
"""News-image-05 v3 — Saturday 5 December 2026 front page.

Renders entry.png (1024x1024 RGB, < 1 MiB) plus the 16 art panels under
panels/. PIL only, deterministic: fixed palette, no timestamps, no network.
Stories come from NEWS-v2.md (35 items, reused as-is). Layout is my own
design: deep navy + red + cream newspaper system.
"""

import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
PANELS = os.path.join(HERE, "panels")

W, H = 1024, 1024

# ---- palette: deep navy + red + cream -------------------------------------
NAVY = (18, 35, 63)
NAVY2 = (27, 58, 92)
NAVY3 = (43, 84, 128)
RED = (176, 30, 36)
RED_DK = (143, 22, 27)
CREAM = (247, 241, 222)
PAPER = (253, 248, 234)
INK = (26, 26, 26)
GREY = (90, 90, 90)
GOLD = (201, 162, 39)
GREEN = (46, 107, 52)
AMBER = (176, 106, 18)
SEA = (207, 224, 232)
LAND = (184, 196, 160)
LAND2 = (168, 182, 140)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def vgrad(img, box, top, bottom):
    """Vertical gradient inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    base = Image.new("RGB", (1, h))
    px = base.load()
    for i in range(h):
        t = i / h
        px[0, i] = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
    img.paste(base.resize((x1 - x0, h)), (x0, y0))


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, fnt, max_w, max_lines):
    """Wrap text to at most max_lines; shorten with ellipsis if it overflows."""
    lines = wrap(d, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    while out and d.textlength(out[-1] + "…", font=fnt) > max_w:
        out[-1] = out[-1].rsplit(" ", 1)[0] if " " in out[-1] else out[-1][:-1]
    out[-1] = out[-1] + "…"
    return out


def cloud(d, x, y, s, col=(255, 255, 255)):
    d.ellipse([x, y, x + 2.2 * s, y + 0.9 * s], fill=col)
    d.ellipse([x + 0.5 * s, y - 0.45 * s, x + 1.9 * s, y + 0.5 * s], fill=col)
    d.ellipse([x + 1.2 * s, y - 0.2 * s, x + 2.6 * s, y + 0.7 * s], fill=col)


def figure(d, x, y, s, col):
    """Abstract person silhouette: head + shoulders, no face."""
    d.ellipse([x - 0.22 * s, y - 0.55 * s, x + 0.22 * s, y - 0.11 * s], fill=col)
    d.pieslice([x - 0.42 * s, y - 0.12 * s, x + 0.42 * s, y + 0.75 * s],
               180, 360, fill=col)


def sun_disc(d, x, y, r, col=(255, 214, 90)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    d.ellipse([x - r * 0.72, y - r * 0.72, x + r * 0.72, y + r * 0.72],
              fill=(255, 232, 150))


# ---- scene painters: each draws a layered scene on img --------------------
def scene_f16(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (58, 110, 160), (150, 190, 220))
    sun_disc(d, w - 42, 26, 15)
    cloud(d, 18, 18, 11)
    cloud(d, w - 120, 52, 9, (235, 242, 248))
    cloud(d, 90, 46, 8, (228, 238, 245))
    # distant mountains
    d.polygon([(0, 84), (60, 58), (120, 84), (180, 62), (250, 84), (w, 84),
               (w, h), (0, h)], fill=(96, 120, 140))
    # sea
    d.rectangle([0, 84, w, h], fill=(28, 72, 110))
    for yy in range(90, h, 9):
        for xx in range(0, w, 26):
            d.arc([xx, yy, xx + 22, yy + 6], 200, 340, fill=(120, 175, 205))
    # jet: fuselage, swept wings, tail, cockpit
    cx, cy = w // 2 - 10, 52
    d.polygon([(cx - 88, cy + 6), (cx - 30, cy - 2), (cx + 52, cy - 4),
               (cx + 78, cy + 2), (cx + 52, cy + 6), (cx - 20, cy + 10)],
              fill=(228, 232, 236))
    d.polygon([(cx - 38, cy - 2), (cx - 66, cy - 26), (cx - 48, cy - 4)],
              fill=(200, 208, 214))
    d.polygon([(cx - 8, cy + 6), (cx - 34, cy + 26), (cx - 2, cy + 8)],
              fill=(200, 208, 214))
    d.polygon([(cx + 44, cy - 4), (cx + 34, cy - 18), (cx + 52, cy - 4)],
              fill=(190, 198, 205))
    d.polygon([(cx + 30, cy - 4), (cx + 52, cy - 5), (cx + 58, cy - 1),
               (cx + 34, cy + 1)], fill=(120, 170, 210))
    d.ellipse([cx + 58, cy - 1, cx + 80, cy + 4], fill=(255, 170, 60))
    # rescue boat with wake and red flag
    bx, by = w - 96, h - 22
    d.polygon([(bx - 34, by), (bx + 34, by), (bx + 26, by - 12),
               (bx - 26, by - 12)], fill=(255, 255, 255))
    d.rectangle([bx - 14, by - 22, bx + 8, by - 12], fill=(200, 30, 30))
    d.line([bx + 8, by - 34, bx + 8, by - 12], fill=(60, 60, 60), width=2)
    d.polygon([(bx + 8, by - 34), (bx + 26, by - 29), (bx + 8, by - 24)],
              fill=(200, 30, 30))
    for k in range(3):
        d.arc([bx - 52 - k * 8, by - 4 + k * 3, bx - 20 - k * 8, by + 6 + k * 3],
              180, 330, fill=(255, 255, 255))


def scene_tunnel(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (38, 32, 28), (74, 60, 48))
    # rock face
    d.polygon([(0, 0), (w, 0), (w, 30), (0, 46)], fill=(52, 46, 40))
    # tunnel arch
    d.pieslice([w // 2 - 118, 6, w // 2 + 118, 210], 180, 360, fill=(16, 13, 11))
    d.pieslice([w // 2 - 104, 18, w // 2 + 104, 196], 180, 360,
               fill=(255, 140, 40))
    d.pieslice([w // 2 - 92, 30, w // 2 + 92, 184], 180, 360,
               fill=(255, 190, 70))
    # road
    d.rectangle([0, h - 26, w, h], fill=(30, 30, 32))
    d.rectangle([0, h - 26, w, h - 23], fill=(210, 210, 210))
    # truck silhouette in the glow
    tx, ty = w // 2 - 52, h - 26
    d.rectangle([tx, ty - 26, tx + 78, ty], fill=(24, 24, 26))
    d.rectangle([tx + 78, ty - 18, tx + 104, ty], fill=(34, 34, 38))
    d.rectangle([tx + 82, ty - 15, tx + 96, ty - 8], fill=(255, 200, 90))
    d.ellipse([tx + 12, ty - 4, tx + 24, ty + 4], fill=(10, 10, 10))
    d.ellipse([tx + 48, ty - 4, tx + 60, ty + 4], fill=(10, 10, 10))
    d.ellipse([tx + 84, ty - 4, tx + 96, ty + 4], fill=(10, 10, 10))
    # flames
    for fx, fs in [(w // 2 - 70, 16), (w // 2 - 20, 20), (w // 2 + 34, 14)]:
        d.polygon([(fx, ty - 24), (fx + fs // 2, ty - 24 - fs),
                   (fx + fs, ty - 24)], fill=(255, 220, 80))
    # smoke plumes
    for sx, sy, sr in [(w // 2 - 90, 26, 22), (w // 2 - 60, 10, 26),
                       (w // 2 + 78, 22, 20), (w // 2 + 96, 8, 24)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                  fill=(120, 116, 112))
    # emergency lights
    for lx, col in [(30, (255, 40, 40)), (52, (40, 90, 255)),
                    (w - 52, (255, 40, 40)), (w - 30, (40, 90, 255))]:
        d.ellipse([lx - 5, h - 40, lx + 5, h - 30], fill=col)
        d.ellipse([lx - 8, h - 43, lx + 8, h - 27], outline=col, width=2)


def scene_nvidia(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (8, 46, 32), (14, 74, 48))
    # circuit traces
    for ty in (int(h * 0.14), int(h * 0.34), int(h * 0.74), int(h * 0.9)):
        d.line([(0, ty), (w, ty)], fill=(30, 120, 70), width=2)
    for tx in (30, 90, 240, 300):
        d.line([(tx, 0), (tx, h)], fill=(30, 120, 70), width=2)
    for px, py in [(30, int(h * 0.14)), (90, int(h * 0.34)),
                   (240, int(h * 0.74)), (300, int(h * 0.9)),
                   (150, int(h * 0.14)), (210, int(h * 0.34))]:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(90, 200, 130))
    # chip, sized to the panel
    cx0, cy0 = w // 2 - 62, h // 2 - 22
    cx1, cy1 = w // 2 + 62, h // 2 + 22
    d.rectangle([cx0, cy0, cx1, cy1], fill=(12, 60, 40),
                outline=(120, 220, 160), width=3)
    d.rectangle([cx0 + 12, cy0 + 12, cx1 - 12, cy1 - 12], fill=(20, 90, 58),
                outline=(150, 230, 180), width=2)
    d.rectangle([cx0 + 26, cy0 + 24, cx1 - 26, cy1 - 12], fill=(118, 185, 0))
    d.text((w // 2, (cy0 + cy1) // 2), "NV", font=font(F_SANS_B, 18),
           fill=(10, 40, 20), anchor="mm")
    for k in range(7):
        px = cx0 + 12 + k * 17
        d.line([(px, cy0 - 8), (px, cy0)], fill=(190, 210, 200), width=3)
        d.line([(px, cy1), (px, cy1 + 8)], fill=(190, 210, 200), width=3)
    for k in range(3):
        py = cy0 + 12 + k * 14
        d.line([(cx0 - 8, py), (cx0, py)], fill=(190, 210, 200), width=3)
        d.line([(cx1, py), (cx1 + 8, py)], fill=(190, 210, 200), width=3)
    # bar chart, falling, scaled to panel height
    bars = [int(h * 0.55), int(h * 0.45), int(h * 0.35), int(h * 0.25)]
    bx = 18
    for i, bh in enumerate(bars):
        d.rectangle([bx + i * 20, h - 14 - bh, bx + i * 20 + 13, h - 14],
                    fill=(90, 200, 130))
    # big red down arrow, scaled to panel height
    ax = w - 62
    ay0, ay1 = h // 2 - 14, h - 8
    amid = (ay0 + ay1) // 2
    d.polygon([(ax - 26, ay0), (ax + 26, ay0), (ax + 26, amid),
               (ax + 40, amid), (ax, ay1), (ax - 40, amid), (ax - 26, amid)],
              fill=(225, 40, 40))
    d.text((w - 58, max(8, h // 2 - 30)), "-7%", font=font(F_SANS_B, 20),
           fill=(255, 90, 80), anchor="mm")


def scene_court(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (140, 165, 200), (220, 228, 235))
    cloud(d, 12, 10, 8)
    cloud(d, w - 90, 16, 7, (240, 244, 248))
    # pediment + columns, all relative to panel height
    d.polygon([(20, 20), (w - 20, 20), (w // 2, 4)], fill=(240, 238, 228))
    d.rectangle([20, 20, w - 20, 24], fill=(225, 222, 210))
    for k in range(5):
        cx = 34 + k * (w - 68) // 4
        d.rectangle([cx - 6, 24, cx + 6, h - 12], fill=(245, 243, 234))
        d.rectangle([cx - 9, 24, cx + 9, 28], fill=(225, 222, 210))
        d.rectangle([cx - 9, h - 16, cx + 9, h - 12], fill=(225, 222, 210))
    d.rectangle([0, h - 12, w, h], fill=(120, 118, 108))
    d.rectangle([0, h - 8, w, h - 5], fill=(200, 198, 188))
    # gavel on the steps
    gx, gy = w // 2, h - 18
    d.rectangle([gx - 26, gy - 6, gx + 26, gy + 2], fill=(90, 60, 30))
    d.line([(gx, gy - 2), (gx + 34, gy + 12)], fill=(120, 82, 40), width=4)


def scene_clock(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    # US flag stripes background
    for i in range(7):
        d.rectangle([0, i * (h // 7), w, (i + 1) * (h // 7)],
                    fill=(178, 34, 52) if i % 2 == 0 else (245, 245, 245))
    d.rectangle([0, 0, w // 2 - 20, h // 2], fill=(30, 50, 90))
    for r in range(3):
        for c in range(4):
            d.ellipse([10 + c * 22, 8 + r * 14, 16 + c * 22, 14 + r * 14],
                      fill=(255, 255, 255))
    # clock face: 1 o'clock, radius fitted to the panel
    cx, cy, r = w // 2 + 52, h // 2 + 4, min(30, h // 2 - 6)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(253, 248, 234),
              outline=(40, 40, 40), width=3)
    for k in range(12):
        import math
        a = math.pi * 2 * k / 12
        x1 = cx + int(0.82 * r * math.sin(a))
        y1 = cy - int(0.82 * r * math.cos(a))
        x2 = cx + int(0.94 * r * math.sin(a))
        y2 = cy - int(0.94 * r * math.cos(a))
        d.line([(x1, y1), (x2, y2)], fill=(40, 40, 40), width=2)
    import math
    a1 = math.pi * 2 * (1 / 12)
    d.line([(cx, cy), (cx + int(0.55 * r * math.sin(a1)),
             cy - int(0.55 * r * math.cos(a1)))], fill=(26, 26, 26), width=4)
    d.line([(cx, cy), (cx, cy - int(0.8 * r))], fill=(176, 30, 36), width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(26, 26, 26))


def scene_hearing(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (96, 74, 58), (150, 122, 92))
    # wood panel wall
    for k in range(6):
        d.rectangle([k * (w // 6), 0, (k + 1) * (w // 6), h],
                    outline=(70, 52, 38), width=2)
    # desk
    d.rectangle([0, h - 22, w, h], fill=(72, 48, 28))
    d.rectangle([0, h - 22, w, h - 18], fill=(110, 76, 44))
    # document with lines + red seal
    dx, dy = w // 2 - 46, 6
    d.rectangle([dx, dy, dx + 92, dy + 34], fill=(253, 248, 234),
                outline=(180, 175, 160), width=1)
    for k in range(4):
        d.line([(dx + 8, dy + 8 + k * 6), (dx + 84, dy + 8 + k * 6)],
               fill=(120, 120, 120), width=1)
    d.ellipse([dx + 70, dy + 22, dx + 88, dy + 36], fill=(176, 30, 36))
    # microphone
    mx, my = w // 2 + 78, h - 22
    d.line([(mx, my), (mx, my - 22)], fill=(40, 40, 40), width=3)
    d.ellipse([mx - 7, my - 32, mx + 7, my - 18], fill=(30, 30, 30))
    # gavel
    gx, gy = w // 2 - 82, h - 26
    d.rectangle([gx - 20, gy - 5, gx + 20, gy + 3], fill=(90, 60, 30))
    d.line([(gx, gy - 1), (gx + 26, gy + 10)], fill=(120, 82, 40), width=4)


def scene_desert(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (255, 196, 110), (240, 170, 90))
    sun_disc(d, w - 40, 22, 14)
    # mountains
    d.polygon([(0, 40), (50, 18), (110, 40), (170, 24), (w, 40), (w, h),
               (0, h)], fill=(160, 110, 70))
    # dunes
    d.polygon([(0, 52), (80, 42), (170, 54), (w, 46), (w, h), (0, h)],
              fill=(214, 164, 92))
    d.polygon([(0, 64), (90, 56), (180, 66), (w, 58), (w, h), (0, h)],
              fill=(228, 184, 110))
    # mining camp: containers + rig
    d.rectangle([30, h - 34, 78, h - 18], fill=(70, 110, 130))
    d.rectangle([86, h - 30, 128, h - 18], fill=(180, 90, 40))
    d.line([(150, h - 18), (150, h - 44)], fill=(60, 60, 60), width=4)
    d.line([(150, h - 44), (176, h - 18)], fill=(60, 60, 60), width=3)
    d.line([(150, h - 44), (124, h - 18)], fill=(60, 60, 60), width=3)
    d.rectangle([186, h - 28, 216, h - 18], fill=(90, 90, 90))
    # dust
    for sx, sy, sr in [(60, 34, 12), (120, 28, 15), (190, 36, 11)]:
        d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                  fill=(240, 200, 140))


def scene_hongkong(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (60, 90, 140), (180, 200, 220))
    cloud(d, 16, 8, 8)
    cloud(d, w - 100, 12, 7, (235, 242, 248))
    # skyline (tower tops clamped to the panel height)
    towers = [(8, 46, 26), (40, 30, 30), (76, 38, 24), (106, 22, 30),
              (142, 34, 26), (174, 26, 28), (208, 40, 24)]
    for tx, top, tw in towers:
        top = min(top, h - 24)
        d.rectangle([tx, top, tx + tw, h - 14], fill=(52, 66, 88))
        d.rectangle([tx, top, tx + tw, top + 4], fill=(90, 104, 124))
        for wy in range(top + 8, h - 18, 7):
            for wx in range(tx + 4, tx + tw - 4, 7):
                d.rectangle([wx, wy, wx + 3, wy + 3],
                            fill=(255, 214, 120))
    # harbour
    d.rectangle([0, h - 14, w, h], fill=(36, 90, 130))
    for xx in range(0, w, 24):
        d.arc([xx, h - 12, xx + 20, h - 4], 200, 340, fill=(140, 190, 220))
    # junk boat
    bx, by = w // 2 - 30, h - 16
    d.polygon([(bx, by), (bx + 60, by), (bx + 52, by + 8), (bx + 8, by + 8)],
              fill=(120, 60, 30))
    d.polygon([(bx + 28, by - 16), (bx + 28, by), (bx + 48, by)],
              fill=(200, 60, 50))


def scene_plane(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (90, 150, 200), (190, 215, 235))
    sun_disc(d, 34, 20, 12)
    cloud(d, w - 120, 14, 9)
    cloud(d, 90, 30, 7, (235, 242, 248))
    # small plane
    px, py = w // 2 - 20, 26
    d.polygon([(px - 52, py + 4), (px + 30, py - 2), (px + 52, py + 2),
               (px + 30, py + 6), (px - 20, py + 8)], fill=(240, 240, 240))
    d.polygon([(px - 16, py - 2), (px - 34, py - 16), (px - 22, py - 2)],
              fill=(210, 210, 210))
    d.polygon([(px + 8, py + 6), (px - 6, py + 18), (px + 14, py + 6)],
              fill=(210, 210, 210))
    # falling leaflets
    for lx, ly in [(px - 30, 44), (px - 8, 50), (px + 14, 42), (px - 18, 58),
                   (px + 30, 54), (px + 2, 64)]:
        d.rectangle([lx, ly, lx + 7, ly + 9], fill=(255, 255, 255),
                    outline=(180, 180, 180))
        d.line([(lx + 1, ly + 3), (lx + 6, ly + 3)], fill=(150, 150, 150))
        d.line([(lx + 1, ly + 6), (lx + 6, ly + 6)], fill=(150, 150, 150))
    # palms + sea
    d.rectangle([0, h - 20, w, h], fill=(40, 110, 130))
    for tx in (26, w - 34):
        d.line([(tx, h - 20), (tx, h - 44)], fill=(90, 60, 30), width=4)
        for dx, dy in [(-16, -8), (-8, -14), (8, -14), (16, -8), (0, -16)]:
            d.line([(tx, h - 44), (tx + dx, h - 44 + dy)],
                   fill=(30, 120, 70), width=3)


def scene_flags(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (210, 220, 232), (240, 242, 246))
    # Union Jack (stylised)
    ux, uy, uw, uh = 14, 10, 100, 46
    d.rectangle([ux, uy, ux + uw, uy + uh], fill=(30, 50, 110))
    d.polygon([(ux, uy), (ux + 18, uy), (ux + uw - 18, uy + uh),
               (ux + uw, uy + uh), (ux + uw, uy + uh - 12),
               (ux + 18, uy + 12), (ux, uy + 12)], fill=(255, 255, 255))
    d.polygon([(ux + uw, uy), (ux + uw - 18, uy), (ux + 18, uy + uh),
               (ux, uy + uh), (ux, uy + uh - 12), (ux + uw - 18, uy + 12),
               (ux + uw, uy + 12)], fill=(255, 255, 255))
    d.polygon([(ux, uy), (ux + 10, uy), (ux + uw - 10, uy + uh),
               (ux + uw, uy + uh), (ux + uw, uy + uh - 7),
               (ux + 10, uy + 7), (ux, uy + 7)], fill=(200, 30, 40))
    d.polygon([(ux + uw, uy), (ux + uw - 10, uy), (ux + 10, uy + uh),
               (ux, uy + uh), (ux, uy + uh - 7), (ux + uw - 10, uy + 7),
               (ux + uw, uy + 7)], fill=(200, 30, 40))
    d.rectangle([ux + uw // 2 - 7, uy, ux + uw // 2 + 7, uy + uh],
                fill=(255, 255, 255))
    d.rectangle([ux, uy + uh // 2 - 7, ux + uw, uy + uh // 2 + 7],
                fill=(255, 255, 255))
    d.rectangle([ux + uw // 2 - 4, uy, ux + uw // 2 + 4, uy + uh],
                fill=(200, 30, 40))
    d.rectangle([ux, uy + uh // 2 - 4, ux + uw, uy + uh // 2 + 4],
                fill=(200, 30, 40))
    # French tricolore
    fx, fy, fw, fh = w - 114, 10, 100, 46
    d.rectangle([fx, fy, fx + fw // 3, fy + fh], fill=(30, 50, 140))
    d.rectangle([fx + fw // 3, fy, fx + 2 * fw // 3, fy + fh],
                fill=(255, 255, 255))
    d.rectangle([fx + 2 * fw // 3, fy, fx + fw, fy + fh], fill=(200, 30, 40))
    # phone with crossed-out call
    px, py = w // 2 - 14, h - 30
    d.rounded_rectangle([px, py, px + 28, py + 22], 4, fill=(40, 40, 44))
    d.rectangle([px + 3, py + 4, px + 25, py + 16], fill=(160, 200, 230))
    d.line([(px - 4, py - 4), (px + 32, py + 26)], fill=(200, 30, 40), width=4)
    d.line([(px + 32, py - 4), (px - 4, py + 26)], fill=(200, 30, 40), width=4)


def scene_crown(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (44, 34, 74), (86, 64, 120))
    # circuit nodes
    for nx, ny in [(20, 12), (w - 20, 12), (14, h - 12), (w - 14, h - 12)]:
        d.ellipse([nx - 3, ny - 3, nx + 3, ny + 3], fill=(120, 200, 255))
    d.line([(20, 12), (w // 2 - 40, 20)], fill=(120, 200, 255), width=1)
    d.line([(w - 20, 12), (w // 2 + 40, 20)], fill=(120, 200, 255), width=1)
    # cushion
    cx, cy = w // 2, h - 12
    d.polygon([(cx - 78, cy), (cx + 78, cy), (cx + 62, cy - 10),
               (cx - 62, cy - 10)], fill=(150, 20, 30))
    d.polygon([(cx - 78, cy), (cx + 78, cy), (cx + 62, cy - 10),
               (cx - 62, cy - 10)], outline=(220, 180, 60), width=2)
    # crown, height fitted to the panel
    bx, by = cx, cy - 10
    d.polygon([(bx - 52, by), (bx + 52, by), (bx + 44, by - 22),
               (bx + 22, by - 8), (bx, by - 28), (bx - 22, by - 8),
               (bx - 44, by - 22)], fill=(232, 178, 44),
              outline=(160, 110, 20), width=2)
    d.rectangle([bx - 52, by - 5, bx + 52, by], fill=(200, 150, 30))
    for jx, jy in [(-38, -16), (0, -22), (38, -16), (-20, -8), (20, -8)]:
        d.ellipse([bx + jx - 3, by + jy - 3, bx + jx + 3, by + jy + 3],
                  fill=(220, 60, 70))
    d.ellipse([bx - 4, by - 34, bx + 4, by - 26], fill=(120, 200, 255))


def scene_vote(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (120, 170, 220), (200, 220, 240))
    sun_disc(d, w - 36, 18, 11)
    # ground + flag stripe (South Africa colours)
    d.rectangle([0, h - 18, w, h], fill=(220, 200, 150))
    for i, col in enumerate([(0, 122, 61), (255, 255, 255), (222, 56, 49),
                             (0, 35, 102), (255, 184, 28)]):
        d.rectangle([0, h - 18 + i * 3, w, h - 15 + i * 3], fill=col)
    # queue of abstract voters
    for i, col in enumerate([(40, 60, 90), (150, 40, 40), (30, 110, 60),
                             (120, 80, 30)]):
        figure(d, 30 + i * 26, h - 34, 16, col)
    # ballot box
    bx, by = w - 66, h - 16
    d.rectangle([bx, by - 28, bx + 44, by], fill=(60, 90, 140))
    d.rectangle([bx - 4, by - 33, bx + 48, by - 28], fill=(40, 65, 105))
    d.rectangle([bx + 16, by - 31, bx + 28, by - 28], fill=(20, 20, 20))
    d.rectangle([bx + 8, by - 23, bx + 36, by - 7], fill=(253, 248, 234))
    d.line([(bx + 8, by - 15), (bx + 36, by - 15)], fill=(120, 120, 120))
    # ballot paper dropping in (top kept inside the panel)
    ptop = max(2, by - 40)
    d.polygon([(bx + 18, ptop), (bx + 30, ptop), (bx + 26, by - 32),
               (bx + 16, by - 32)], fill=(255, 255, 255),
              outline=(160, 160, 160))


def scene_smog(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (150, 140, 120), (200, 190, 165))
    # dim sun
    d.ellipse([w - 44, 8, w - 16, 36], fill=(230, 200, 130))
    # hazy skyline
    for tx, top, tw in [(6, 34, 24), (36, 26, 20), (62, 38, 26),
                        (94, 22, 22), (122, 32, 24), (152, 28, 20),
                        (178, 36, 26), (210, 30, 22)]:
        d.rectangle([tx, top, tx + tw, h - 16], fill=(120, 112, 96))
        for wy in range(top + 6, h - 20, 8):
            for wx in range(tx + 4, tx + tw - 4, 8):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(210, 195, 150))
    # haze bands
    d.rectangle([0, h - 30, w, h - 22], fill=(215, 205, 180))
    d.rectangle([0, h - 44, w, h - 38], fill=(205, 195, 170))
    # family silhouette with child
    figure(d, 46, h - 16, 18, (60, 55, 48))
    figure(d, 66, h - 12, 11, (90, 60, 50))
    # window frame (indoors looking out)
    d.rectangle([0, 0, w - 1, h - 1], outline=(70, 64, 54), width=3)


def scene_gambia(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (140, 185, 230), (215, 232, 244))
    sun_disc(d, 30, 18, 11)
    # Gambian flag stripe across the sky
    for i, col in enumerate([(206, 17, 38), (255, 255, 255), (12, 35, 122),
                             (255, 255, 255), (0, 122, 61)]):
        d.rectangle([0, 34 + i * 3, w, 37 + i * 3], fill=col)
    # ground
    d.rectangle([0, h - 16, w, h], fill=(205, 185, 140))
    # queue of voters
    for i, col in enumerate([(40, 60, 90), (150, 40, 40), (30, 110, 60),
                             (110, 70, 140)]):
        figure(d, 22 + i * 24, h - 30, 15, col)
    # ballot drum (green) with marble dropping in
    dx, dy = w - 62, h - 12
    d.rectangle([dx, dy - 28, dx + 40, dy], fill=(0, 122, 61))
    d.ellipse([dx - 3, dy - 33, dx + 43, dy - 23], fill=(0, 150, 75))
    d.ellipse([dx + 8, dy - 31, dx + 32, dy - 25], fill=(0, 60, 30))
    mtop = max(0, dy - 44)
    d.ellipse([dx + 16, mtop, dx + 26, mtop + 10], fill=(255, 255, 255),
              outline=(120, 120, 120))
    d.line([(dx + 21, mtop + 10), (dx + 21, dy - 30)], fill=(200, 200, 200),
           width=2)
    # second drum
    d.rectangle([dx - 52, dy - 28, dx - 18, dy], fill=(12, 35, 122))
    d.ellipse([dx - 55, dy - 33, dx - 15, dy - 23], fill=(30, 60, 160))


def scene_missile(img):
    d = ImageDraw.Draw(img)
    w, h = img.size
    vgrad(img, (0, 0, w, h), (10, 16, 44), (40, 52, 96))
    # stars
    for sx, sy in [(20, 10), (60, 22), (110, 8), (160, 18), (210, 10),
                   (30, 34), (90, 30), (150, 34), (200, 28), (130, 14)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # moon
    d.ellipse([w - 40, 8, w - 16, 32], fill=(235, 235, 220))
    d.ellipse([w - 34, 12, w - 26, 20], fill=(210, 210, 195))
    # missile trail arc
    d.arc([w // 2 - 120, -40, w // 2 + 120, 90], 200, 340,
          fill=(255, 180, 60), width=3)
    d.arc([w // 2 - 100, -28, w // 2 + 100, 78], 200, 340,
          fill=(255, 120, 40), width=2)
    # interceptor burst
    bx, by = w // 2 + 34, 26
    for k in range(8):
        import math
        a = math.pi * 2 * k / 8
        d.line([(bx, by), (bx + int(18 * math.cos(a)),
                 by + int(18 * math.sin(a)))], fill=(255, 220, 100), width=2)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 240, 180))
    # city skyline with lit windows
    for tx, top, tw in [(0, 40, 26), (30, 32, 22), (56, 42, 26),
                        (86, 28, 20), (110, 38, 26), (140, 30, 22),
                        (166, 40, 26), (196, 34, 24), (224, 44, 20)]:
        d.rectangle([tx, top, tx + tw, h], fill=(18, 24, 48))
        for wy in range(top + 5, h - 4, 7):
            for wx in range(tx + 4, tx + tw - 4, 7):
                d.rectangle([wx, wy, wx + 3, wy + 3],
                            fill=(255, 214, 120))
    # minaret
    d.rectangle([w - 18, 26, w - 10, h], fill=(18, 24, 48))
    d.polygon([(w - 20, 26), (w - 8, 26), (w - 14, 14)], fill=(18, 24, 48))


SCENES = {
    "f16": scene_f16, "tunnel": scene_tunnel, "nvidia": scene_nvidia,
    "court": scene_court, "clock": scene_clock, "hearing": scene_hearing,
    "desert": scene_desert, "hongkong": scene_hongkong,
    "plane": scene_plane, "flags": scene_flags, "crown": scene_crown,
    "vote": scene_vote, "smog": scene_smog, "gambia": scene_gambia,
    "missile": scene_missile,
}

# ---- story data (from NEWS-v2.md) -----------------------------------------
LEADS = [
    dict(num=1, region="MIDDLE EAST / STRAIT OF HORMUZ",
         headline="F-16 down; pilot rescued",
         body="Trump: drone boat rescued pilot, \u201cin good shape\u201d. "
              "Cause not stated.",
         src="AP / BBC", badge="DEVELOPING", scene="f16"),
    dict(num=2, region="CHINA / FUJIAN",
         headline="Tunnel fire kills 26",
         body="Deaths reported 5 Dec: 22 at scene, 4 in hospital. "
              "Fire began late 4 Dec.",
         src="REUTERS / CCTV", badge="CONFIRMED", scene="tunnel"),
    dict(num=3, region="US / CALIFORNIA",
         headline="Nvidia misses filing deadline",
         body="10-Q cites \u201cmaterial weaknesses\u201d. Bosses faulted; "
              "shares -7% Friday.",
         src="TECHCRUNCH / WSJ", badge="REPORTED", scene="nvidia"),
]

FEATURES = [
    dict(num=4, region="US / MARYLAND", headline="Bolton jailed 6 months",
         body="Classified-material case; sentenced Friday.",
         src="BBC", badge="CONFIRMED", scene="court"),
    dict(num=5, region="US / TEXAS", headline="Hasan: no court halt",
         body="Firing squad set for Sat 1pm CST; Army's first execution "
              "in 65 years.",
         src="BBC / AP", badge="CONFIRMED", scene="clock"),
    dict(num=6, region="US / WASHINGTON DC",
         headline="Huang's 200+ non-answers",
         body="\u201cI do not recall\u201d / \u201cI don't know\u201d; House "
              "transcript released Saturday.",
         src="AP / BBC", badge="CONFIRMED", scene="hearing"),
    dict(num=7, region="PAKISTAN / BALOCHISTAN",
         headline="Reko Diq: five killed",
         body="Several hostages; rescue ongoing. BLF claims camp attack.",
         src="BBC / REUTERS", badge="DEVELOPING", scene="desert"),
    dict(num=8, region="HONG KONG", headline="Choi murder: 3 convicted",
         body="Three convicted of murdering influencer Abby Choi.",
         src="BBC", badge="CONFIRMED", scene="hongkong"),
    dict(num=9, region="CUBA / HAVANA",
         headline="Cuba condemns leaflet flight",
         body="Cuba calls plane's leaflet drop a \u201cviolation\u201d of its "
              "airspace.",
         src="BBC", badge="REPORTED", scene="plane"),
    dict(num=10, region="EUROPE / LONDON",
         headline="UK / France: \u201ca new low\u201d",
         body="Joint denial of Russia's claims about a Burnham\u2013Macron "
              "call.",
         src="BBC", badge="REPORTED", scene="flags"),
    dict(num=11, region="UNITED KINGDOM", headline="AI's \u201cMachina Carta\u201d",
         body="King Charles and tech leaders set safety, accountability "
              "principles.",
         src="BBC PAPERS", badge="REPORTED", scene="crown"),
    dict(num=12, region="SOUTH AFRICA", headline="Local vote: ANC back in mix",
         body="Some voters unhappy, BBC reports. No result figures reported.",
         src="BBC", badge="REPORTED", scene="vote"),
    dict(num=13, region="INDIA / DELHI",
         headline="Delhi family limits outdoor time",
         body="Toxic air; family limits time outside for their "
              "three-year-old.",
         src="BBC", badge="REPORTED", scene="smog"),
    dict(num=14, region="THE GAMBIA / BANJUL",
         headline="Gambia votes with marbles",
         body="Barrow seeks third term; votes go into drums. No winner yet.",
         src="REUTERS / AP", badge="CONFIRMED", scene="gambia"),
    dict(num=15, region="SAUDI ARABIA / RIYADH",
         headline="Houthi missile intercepted",
         body="Saudi-led coalition says it downed a missile aimed at Riyadh.",
         src="REUTERS / SPA", badge="REPORTED", scene="missile"),
]

BRIEFS = [
    (16, "Botswana Star diamond tours before cut and auction"),
    (17, "Billionaire numbers reach a record high"),
    (18, "Wall Street to launch all-night share trading"),
    (19, "Bugis house-moving: Mappalette Bola, South Sulawesi"),
    (20, "Gonz\u00e1lez, Machado due at Coromoto pilgrimage Sat"),
    (21, "World Soil Day \u2014 annual observance, 5 December"),
    (22, "N. Ireland school repair backlog about \u00a3800m"),
    (23, "Newport hospital intruders share patient records"),
    (24, "Newborn's body found in IMSS hospital waste container"),
    (25, "Trump defends Huang after Congress grilling"),
    (26, "CERN: possible first evidence of instantons"),
    (27, "NASA shares northern lights video from space"),
    (28, "Man jailed for life for Dexter-copy murder"),
    (29, "Jaan Tallinn: AI must stay under human control"),
    (30, "Judd Trump beats O'Sullivan 6-4; UK semi-finals"),
    (31, "Batman's Dark Knight bike sells for \u00a3567,000"),
    (32, "Trump names Waltz press secretary"),
    (33, "Second judge blocks Trump's giant arch"),
    (34, "Scheduled: US\u2013Mexico third place; Jamaica\u2013Canada final"),
    (35, "87 fossil skulls test six human-evolution models"),
]

MAP_KEY = [
    (1, "Hormuz / F-16"), (2, "Fujian / tunnel"),
    (3, "California"), (4, "Maryland / Bolton"),
    (5, "Texas / Hasan"), (6, "DC / Huang"),
    (7, "Reko Diq / camp"), (8, "Hong Kong / Choi"),
    (9, "Havana / leaflets"), (10, "London / call"),
    (11, "London / AI"), (12, "S. Africa / vote"),
    (13, "Delhi / toxic air"), (14, "Banjul / marble"),
    (15, "Riyadh / missile"),
]

PINS = {  # num -> (lat, lon)
    1: (26.5, 56.3), 2: (26.0, 117.5), 3: (37.4, -122.0),
    4: (39.0, -76.9), 5: (31.1, -97.8), 6: (38.9, -77.0),
    7: (28.9, 62.2), 8: (22.3, 114.2), 9: (23.1, -82.4),
    10: (51.5, -0.1), 11: (51.45, -0.15), 12: (-26.2, 28.0),
    13: (28.6, 77.2), 14: (13.5, -16.6), 15: (24.7, 46.7),
}

DATE_CHECK = ("DATE CHECK \u2014 This page is Saturday 5 December 2026 only. "
              "Left out because they happened earlier: Papua unrest \u00b7 RBI "
              "rate rise \u00b7 Sarov blast \u00b7 Tesla FSD China \u00b7 TSMC "
              "pledge \u00b7 RAND Level-3 report \u00b7 Fiji quake \u00b7 Luke "
              "Campbell quits \u00b7 Madagascar warrant \u00b7 Cheetah cubs "
              "\u00b7 Trump on Putin/G20 \u00b7 Paris shadow-fleet meeting "
              "\u00b7 Ladakh turnout \u00b7 CAT answer key \u00b7 Russell Brand "
              "appeal \u00b7 Thailand mall shooting \u00b7 Gonz\u00e1lez return "
              "\u00b7 BepiColombo separation (9\u201310 Dec).")

# ---- continents (lon, lat) polygons, coarse but recognisable ---------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-75, 58), (-65, 60), (-55, 52), (-60, 47), (-70, 44),
     (-75, 39), (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-95, 19),
     (-97, 16), (-92, 15), (-86, 13), (-83, 9), (-79, 9), (-83, 15),
     (-90, 14), (-97, 16), (-105, 20), (-112, 24), (-117, 32), (-125, 40),
     (-124, 48), (-130, 55), (-145, 60), (-158, 58), (-165, 60)],
    [(-79, 9), (-72, 12), (-62, 11), (-55, 6), (-52, 4), (-50, 0),
     (-44, -3), (-35, -8), (-39, -15), (-41, -23), (-48, -28), (-58, -35),
     (-65, -41), (-68, -50), (-70, -54), (-73, -44), (-72, -30),
     (-70, -18), (-77, -12), (-81, -6), (-81, 0)],
    [(-17, 15), (-16, 20), (-10, 31), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22),
     (40, 15), (43, 12), (48, 11), (51, 12), (46, 5), (41, 0),
     (40, -5), (36, -15), (35, -20), (32, -28), (28, -33), (20, -35),
     (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4),
     (-8, 5), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-1, 50),
     (2, 51), (5, 53), (8, 57), (10, 59), (5, 60), (5, 62), (12, 65),
     (18, 69), (25, 71), (30, 70), (32, 68), (40, 66), (45, 64),
     (50, 60), (45, 55), (40, 52), (35, 50), (30, 46), (28, 44),
     (23, 40), (22, 37), (19, 42), (15, 44), (12, 44), (8, 44),
     (3, 42), (0, 39), (-2, 37), (-6, 36), (-9, 37)],
    [(30, 70), (40, 68), (55, 69), (70, 72), (80, 73), (95, 76),
     (110, 74), (130, 72), (150, 70), (170, 67), (178, 65), (170, 60),
     (162, 56), (158, 52), (150, 59), (142, 55), (140, 50), (135, 44),
     (130, 42), (127, 40), (122, 38), (120, 32), (121, 28), (115, 23),
     (109, 20), (105, 10), (103, 7), (100, 8), (98, 12), (95, 16),
     (92, 21), (89, 22), (86, 20), (80, 15), (77, 8), (75, 12),
     (72, 20), (68, 23), (62, 25), (57, 26), (54, 27), (52, 28),
     (50, 29), (48, 30), (44, 29), (40, 31), (36, 36), (35, 36),
     (30, 36), (28, 40), (28, 44), (30, 46), (35, 50), (40, 52),
     (45, 55), (50, 60)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32),
     (132, -32), (136, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
     (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
     (126, -14), (122, -17), (118, -20)],
]
ISLANDS = [  # small land dots (lon, lat, r)
    (-3, 54, 2), (139, 36, 3), (141, 40, 2), (127, -3, 2), (120, -2, 2),
    (114, -2, 2), (107, -7, 2), (174, -41, 2), (167, -45, 2),
    (99, 2, 2), (103, 1, 2), (95, 5, 2), (18, -34, 1),
]

BADGE_COL = {"DEVELOPING": AMBER, "REPORTED": NAVY2, "CONFIRMED": GREEN}


def badge(d, x, y, text):
    fnt = font(F_SANS_B, 11)
    tw = d.textlength(text, font=fnt)
    d.rounded_rectangle([x, y, x + tw + 10, y + 15], 3,
                        fill=BADGE_COL[text])
    d.text((x + 5, y + 2), text, font=fnt, fill=(255, 255, 255))


def source_chip(d, x, y, text):
    fnt = font(F_SANS_B, 11)
    tw = d.textlength(text, font=fnt)
    d.rounded_rectangle([x, y, x + tw + 10, y + 15], 3, fill=NAVY)
    d.text((x + 5, y + 2), text, font=fnt, fill=(255, 255, 255))
    return tw + 10


def num_disc(d, cx, cy, num, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
              outline=(255, 255, 255), width=2)
    d.text((cx, cy), str(num), font=font(F_SANS_B, 12), fill=(255, 255, 255),
           anchor="mm")


def make_panel(scene, w, h, name):
    img = Image.new("RGB", (w, h))
    SCENES[scene](img)
    img.save(os.path.join(PANELS, name))
    return img


def draw_map(w, h):
    img = Image.new("RGB", (w, h), SEA)
    d = ImageDraw.Draw(img)
    # graticule
    for lon in range(-150, 181, 30):
        x = int((lon + 180) / 360 * w)
        d.line([(x, 0), (x, h)], fill=(190, 210, 220), width=1)
    for lat in (-60, -30, 0, 30, 60):
        y = int((90 - lat) / 180 * h)
        d.line([(0, y), (w, y)], fill=(190, 210, 220), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [(int((lon + 180) / 360 * w), int((90 - lat) / 180 * h))
               for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND2)
    for lon, lat, r in ISLANDS:
        x = int((lon + 180) / 360 * w)
        y = int((90 - lat) / 180 * h)
        d.ellipse([x - r, y - r, x + r, y + r], fill=LAND)
    # pins 1-15; a few are nudged apart with leader lines so neighbours
    # that share almost one spot (10/11 London, 1/7 Gulf, 2/8 S. China)
    # stay individually readable. True lat/lon is where the leader starts.
    PIN_NUDGE = {11: (16, 8), 7: (10, 12), 8: (20, -10), 15: (-13, 8)}
    for num, (lat, lon) in PINS.items():
        x = int((lon + 180) / 360 * w)
        y = int((90 - lat) / 180 * h)
        nx, ny = x, y
        if num in PIN_NUDGE:
            dx, dy = PIN_NUDGE[num]
            nx, ny = x + dx, y + dy
            d.line([(x, y), (nx, ny)], fill=RED, width=1)
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=RED)
        d.ellipse([nx - 8, ny - 8, nx + 8, ny + 8], fill=RED,
                  outline=(255, 255, 255), width=2)
        d.text((nx, ny), str(num), font=font(F_SANS_B, 9),
               fill=(255, 255, 255), anchor="mm")
    return img


def section_bar(d, y, left, right=None):
    d.rectangle([10, y, W - 10, y + 16], fill=NAVY)
    d.text((16, y + 2), left, font=font(F_SANS_B, 11), fill=(255, 255, 255))
    if right:
        fnt = font(F_SANS_B, 11)
        d.text((W - 16 - d.textlength(right, font=fnt), y + 2), right,
               font=fnt, fill=(255, 214, 90))


def build():
    os.makedirs(PANELS, exist_ok=True)
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # outer frame (single navy frame; no inner rule that could cross text)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=3)

    # ---- masthead ------------------------------------------------------
    d.text((W // 2, 6), "THE WORLD IN ONE DAY", font=font(F_SERIF, 44),
           fill=NAVY, anchor="ma")
    d.text((W // 2, 52), "SATURDAY, 5 DECEMBER 2026",
           font=font(F_SANS_B, 17), fill=RED, anchor="ma")
    d.text((W // 2, 71),
           "Thirty-five stories from one Saturday \u2014 verified from the "
           "day's reporting.",
           font=font(F_SERIF_R, 12), fill=GREY, anchor="ma")
    d.line([(10, 86), (W - 10, 86)], fill=NAVY, width=2)

    # ---- stat strip ----------------------------------------------------
    d.rectangle([10, 90, W - 10, 106], fill=RED)
    d.text((W // 2, 93),
           "26 DEAD IN FUJIAN TUNNEL FIRE  \u00b7  F-16 PILOT RESCUED  "
           "\u00b7  GAMBIA VOTES  \u00b7  BOLTON JAILED 6 MONTHS  "
           "\u00b7  HOUTHI MISSILE DOWNED",
           font=font(F_SANS_B, 12), fill=(255, 255, 255), anchor="ma")

    # ---- leads ---------------------------------------------------------
    lead_w, lead_art_h = 328, 116
    lead_x0, lead_y = 10, 110
    for i, item in enumerate(LEADS):
        x = lead_x0 + i * (lead_w + 10)
        art = make_panel(item["scene"], lead_w, lead_art_h,
                         "lead-%d.png" % item["num"])
        page.paste(art, (x, lead_y))
        d.rectangle([x, lead_y, x + lead_w - 1, lead_y + lead_art_h - 1],
                    outline=NAVY, width=1)
        num_disc(d, x + 14, lead_y + 14, item["num"])
        ty = lead_y + lead_art_h + 5
        d.text((x, ty), item["region"], font=font(F_SANS_B, 10), fill=RED)
        ty += 13
        for line in fit_lines(d, item["headline"], font(F_SERIF, 18),
                              lead_w, 2):
            d.text((x, ty), line, font=font(F_SERIF, 18), fill=INK)
            ty += 21
        ty += 1
        for line in fit_lines(d, item["body"], font(F_SANS, 11), lead_w, 2):
            d.text((x, ty), line, font=font(F_SANS, 11), fill=(60, 60, 60))
            ty += 13
        sy = lead_y + 203
        source_chip(d, x, sy, item["src"])
        bw = d.textlength(item["badge"], font=font(F_SANS_B, 11)) + 10
        badge(d, x + lead_w - bw, sy, item["badge"])

    # ---- features header ----------------------------------------------
    section_bar(d, 332, "THE DAY ACROSS THE WORLD",
                "12 MORE ILLUSTRATED REPORTS")

    # ---- features grid -------------------------------------------------
    feat_w, feat_art_h, feat_row_h = 245, 56, 124
    feat_x0, feat_y0 = 10, 352
    for i, item in enumerate(FEATURES):
        row, col = divmod(i, 4)
        x = feat_x0 + col * (feat_w + 8)
        y = feat_y0 + row * feat_row_h
        art = make_panel(item["scene"], feat_w, feat_art_h,
                         "feature-%02d.png" % item["num"])
        page.paste(art, (x, y))
        d.rectangle([x, y, x + feat_w - 1, y + feat_art_h - 1],
                    outline=NAVY, width=1)
        num_disc(d, x + 12, y + 12, item["num"], r=10)
        ty = y + feat_art_h + 3
        d.text((x, ty), item["region"], font=font(F_SANS_B, 10), fill=RED)
        ty += 12
        head = fit_lines(d, item["headline"], font(F_SANS_B, 12), feat_w, 1)
        d.text((x, ty), head[0], font=font(F_SANS_B, 12), fill=INK)
        ty += 15
        for line in fit_lines(d, item["body"], font(F_SANS, 11), feat_w, 2):
            d.text((x, ty), line, font=font(F_SANS, 11), fill=(60, 60, 60))
            ty += 11
        sy = y + feat_row_h - 15
        source_chip(d, x, sy, item["src"])
        bw = d.textlength(item["badge"], font=font(F_SANS_B, 11)) + 10
        badge(d, x + feat_w - bw, sy, item["badge"])

    # ---- map -----------------------------------------------------------
    map_y0 = 728
    section_bar(d, map_y0, "WHERE THE NEWS HAPPENED",
                "PINS 1\u201315 \u00b7 STORIES ABOVE")
    map_w, map_h = 620, 70
    map_img = draw_map(map_w, map_h)
    map_img.save(os.path.join(PANELS, "map.png"))
    page.paste(map_img, (10, map_y0 + 20))
    d.rectangle([10, map_y0 + 20, 10 + map_w - 1, map_y0 + 20 + map_h - 1],
                outline=NAVY, width=1)
    # key: 3 columns x 5 rows, 11px
    kx = 644
    kf = font(F_SANS, 11)
    kfb = font(F_SANS_B, 11)
    for i, (num, label) in enumerate(MAP_KEY):
        col, row = divmod(i, 5)
        x = kx + col * 124
        y = map_y0 + 22 + row * 12
        d.text((x, y), "%02d" % num, font=kfb, fill=RED)
        d.text((x + 22, y), label, font=kf, fill=INK)

    # ---- briefs --------------------------------------------------------
    brief_y0 = 822
    section_bar(d, brief_y0, "ALSO ON SATURDAY",
                "20 BRIEFS \u00b7 NOS. 16\u201335")
    bf = font(F_SANS, 12)
    bfb = font(F_SANS_B, 12)
    for i, (num, text) in enumerate(BRIEFS):
        col, row = divmod(i, 10)
        x = 14 + col * 505
        y = brief_y0 + 20 + row * 12.5
        d.text((x, y), str(num), font=bfb, fill=RED)
        d.text((x + 26, y), text, font=bf, fill=INK)
        if num == 29:
            # badge sits right after the text, never past the column edge
            bx = x + 26 + d.textlength(text, font=bf) + 8
            badge(d, bx, y - 1, "REPORTED")

    # ---- date check + disclosure ---------------------------------------
    dc_y = 971
    d.rectangle([10, dc_y, W - 10, dc_y + 36], fill=RED)
    dc_lines = fit_lines(d, DATE_CHECK, font(F_SANS, 11), W - 30, 3)
    for k, line in enumerate(dc_lines):
        d.text((16, dc_y + 2 + k * 11.5), line, font=font(F_SANS, 11),
               fill=(255, 255, 255))
    d.text((W // 2, 1009), "Scenes are editorial illustrations, not "
           "photographs.", font=font(F_SERIF_R, 11), fill=GREY, anchor="ma")

    page.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    md5 = hashlib.md5(open(OUT, "rb").read()).hexdigest()
    print("entry.png: %d bytes, md5 %s" % (size, md5))
    print("panels: %d files" % len(os.listdir(PANELS)))
    assert size < 1048576, "entry.png over 1 MiB"
    assert page.size == (1024, 1024)
    return size, md5


if __name__ == "__main__":
    build()
