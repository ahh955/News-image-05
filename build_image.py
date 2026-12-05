#!/usr/bin/env python3
"""Build the make.fun news-image entry for Saturday 5 December 2026.

Renders entry.png (1024x1024, <= 1 MiB) plus 16 illustrated panels in
panels/. Every panel is a real programmatic PIL illustration (shapes,
gradients, icons, a simple world map). No photos, no likenesses of real
people, no network, deterministic (fixed seed, no timestamps).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

SEED = 20261205
random.seed(SEED)

BASE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(BASE, "panels")
os.makedirs(PANELS, exist_ok=True)

W = H = 1024
CREAM = (247, 241, 227)
PAPER = (253, 249, 239)
INK = (26, 26, 26)
RED = (139, 26, 26)
RED2 = (163, 22, 33)
NAVY = (31, 42, 68)
GOLD = (176, 141, 58)
GREY = (96, 94, 88)
LINE = (70, 58, 44)
SKY = (135, 190, 220)
SEA = (52, 110, 150)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def F(name, size):
    return ImageFont.truetype(FDIR + name, size)


def serif(s):
    return F("DejaVuSerif.ttf", s)


def serifb(s):
    return F("DejaVuSerif-Bold.ttf", s)


def sans(s):
    return F("DejaVuSans.ttf", s)


def sansb(s):
    return F("DejaVuSans-Bold.ttf", s)


def wrap_text(text, fnt, maxw):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(d, box, top, bottom):
    """Vertical gradient inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def badge(d, x, y, text):
    colors = {"CONFIRMED": (34, 120, 60), "REPORTED": NAVY,
              "DEVELOPING": (176, 118, 8)}
    col = colors.get(text, NAVY)
    f = sansb(8)
    tw = f.getlength(text)
    bw, bh = int(tw) + 12, 13
    d.rounded_rectangle([x, y, x + bw, y + bh], radius=6, fill=col)
    d.text((x + 6, y + 2), text, font=f, fill=(255, 255, 255))
    return bw


def num_disc(d, x, y, n, r=11):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED2,
              outline=(255, 255, 255), width=2)
    f = sansb(12)
    t = str(n)
    d.text((x - f.getlength(t) / 2, y - 8), t, font=f, fill=(255, 255, 255))


def cloud(d, x, y, s, col=(255, 255, 255)):
    for dx, dy, r in [(-18, 4, 12), (0, -4, 15), (18, 4, 12), (0, 6, 13)]:
        d.ellipse([x + dx * s - r * s, y + dy * s - r * s,
                   x + dx * s + r * s, y + dy * s + r * s], fill=col)


def save_panel(name, img):
    path = os.path.join(PANELS, name)
    img.save(path, optimize=True)
    return path


# ---------------------------------------------------------------- panels
def panel_lead1():  # F-16 down over the sea, rescue boat
    w, h = 328, 86
    img = Image.new("RGB", (w, h), SKY)
    d = ImageDraw.Draw(img)
    vgrad(d, (0, 0, w, 52), (150, 200, 228), (205, 228, 240))
    d.rectangle([0, 52, w, h], fill=SEA)
    for i in range(3):
        yy = 57 + i * 9
        d.line([(0, yy), (w, yy)], fill=(80, 140, 175), width=1)
    # sun
    d.ellipse([268, 6, 294, 32], fill=(255, 214, 110))
    cloud(d, 70, 14, 0.7)
    cloud(d, 210, 8, 0.55)
    # jet silhouette (side view, nose right): fuselage, swept main
    # wing, tail fin and tail wing, cockpit window
    d.polygon([(64, 40), (170, 36), (206, 44), (170, 50), (64, 48)],
              fill=(52, 58, 66))
    d.polygon([(118, 42), (148, 64), (162, 44)], fill=(52, 58, 66))
    d.polygon([(84, 42), (96, 22), (108, 42)], fill=(52, 58, 66))
    d.polygon([(76, 46), (90, 60), (102, 46)], fill=(52, 58, 66))
    d.polygon([(172, 40), (192, 42), (172, 46)], fill=(150, 200, 230))
    d.polygon([(206, 44), (216, 40), (216, 48)], fill=(70, 76, 84))
    # smoke trail behind jet
    for i, r in enumerate([4, 6, 8, 10]):
        d.ellipse([52 - i * 12, 38 - r, 52 - i * 12 + 2 * r, 38 + r],
                  fill=(200, 200, 200))
    # rescue drone boat
    d.polygon([(228, 66), (288, 66), (278, 76), (238, 76)], fill=(240, 240, 235))
    d.rectangle([246, 57, 262, 66], fill=(200, 60, 40))
    d.line([(228, 78), (200, 80)], fill=(255, 255, 255), width=2)
    d.line([(288, 78), (312, 80)], fill=(255, 255, 255), width=2)
    d.text((232, 78), "RESCUE", font=sansb(7), fill=(255, 255, 255))
    save_panel("lead1_f16.png", img)
    return img


def panel_lead2():  # Jikeng Tunnel fire
    w, h = 328, 86
    img = Image.new("RGB", (w, h), (58, 52, 48))
    d = ImageDraw.Draw(img)
    vgrad(d, (0, 0, w, h), (74, 66, 58), (40, 36, 32))
    # mountain
    d.polygon([(0, 96), (0, 40), (90, 8), (180, 30), (260, 12),
               (328, 44), (328, 96)], fill=(52, 60, 52))
    # tunnel mouth (arch) with fire glow
    d.pieslice([104, 20, 224, 118], 180, 360, fill=(20, 16, 14))
    d.pieslice([116, 32, 212, 106], 180, 360, fill=(255, 122, 26))
    d.pieslice([130, 46, 198, 96], 180, 360, fill=(255, 190, 60))
    d.arc([104, 20, 224, 118], 180, 360, fill=(210, 205, 195), width=4)
    # truck silhouette leaving tunnel
    d.rectangle([140, 66, 188, 82], fill=(30, 28, 26))
    d.rectangle([188, 71, 202, 82], fill=(30, 28, 26))
    d.ellipse([148, 80, 158, 88], fill=(15, 15, 15))
    d.ellipse([176, 80, 186, 88], fill=(15, 15, 15))
    d.ellipse([192, 80, 200, 88], fill=(15, 15, 15))
    # smoke
    for (sx, sy, r) in [(150, 18, 12), (170, 8, 15), (192, 16, 11),
                        (164, 26, 9)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 118, 112))
    d.text((12, 6), "JIKENG TUNNEL", font=sansb(8), fill=(235, 230, 220))
    save_panel("lead2_tunnel.png", img)
    return img


def panel_lead3():  # Nvidia chip, red down arrow, -7%
    w, h = 328, 86
    img = Image.new("RGB", (w, h), (18, 30, 24))
    d = ImageDraw.Draw(img)
    vgrad(d, (0, 0, w, h), (22, 38, 30), (12, 20, 16))
    # skyline
    for i, bh in enumerate([34, 52, 40, 62, 46, 56]):
        x = 8 + i * 22
        d.rectangle([x, 96 - bh, x + 16, 96], fill=(34, 52, 44))
        for wy in range(96 - bh + 6, 90, 10):
            d.rectangle([x + 4, wy, x + 8, wy + 4], fill=(120, 150, 110))
    # chip
    cx, cy = 210, 48
    for k in range(-2, 3):
        d.line([(cx + k * 14, cy - 34), (cx + k * 14, cy - 24)],
               fill=(120, 200, 140), width=3)
        d.line([(cx + k * 14, cy + 24), (cx + k * 14, cy + 34)],
               fill=(120, 200, 140), width=3)
        d.line([(cx - 34, cy + k * 14), (cx - 24, cy + k * 14)],
               fill=(120, 200, 140), width=3)
        d.line([(cx + 24, cy + k * 14), (cx + 34, cy + k * 14)],
               fill=(120, 200, 140), width=3)
    d.rectangle([cx - 24, cy - 24, cx + 24, cy + 24], fill=(28, 90, 60),
                outline=(120, 200, 140), width=2)
    d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(16, 60, 40),
                outline=(120, 200, 140), width=1)
    # red down arrow + -7%
    d.polygon([(282, 12), (304, 12), (304, 42), (316, 42), (293, 64),
               (270, 42), (282, 42)], fill=(214, 48, 48))
    d.text((254, 68), "-7%", font=sansb(15), fill=(255, 90, 80))
    save_panel("lead3_nvidia.png", img)
    return img


def feat(w, h, bg, fn):
    img = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(img)
    fn(d, w, h)
    return img


def panel_feat4():  # courthouse + prison bars (Bolton)
    def draw(d, w, h):
        vgrad(d, (0, 0, w, 30), (190, 200, 215), (150, 160, 180))
        d.rectangle([0, 30, w, h], fill=(120, 118, 112))
        d.polygon([(20, 30), (122, 30), (170, 8), (200, 8), (224, 30),
                   (244, 30)], fill=(0, 0, 0)) if False else None
        # courthouse pediment + columns
        d.polygon([(30, 12), (122, 2), (214, 12)], fill=(235, 232, 225))
        for cx in (48, 88, 128, 168, 200):
            d.rectangle([cx - 5, 12, cx + 5, 40], fill=(245, 243, 236))
        d.rectangle([24, 40, 220, 46], fill=(225, 222, 214))
        # prison bars over lower half
        for bx in range(28, 224, 22):
            d.rectangle([bx, 46, bx + 6, h], fill=(40, 40, 44))
    img = feat(244, 48, (150, 160, 180), draw)
    save_panel("feat4_bolton.png", img)
    return img


def panel_feat5():  # clock at 1pm + flag stripes (execution)
    def draw(d, w, h):
        d.rectangle([0, 0, w, h], fill=(40, 52, 78))
        for i in range(7):
            d.rectangle([0, i * 8, w, i * 8 + 4], fill=(176, 40, 40)
                        if i % 2 == 0 else (240, 240, 235))
        d.rectangle([0, 0, 92, 30], fill=(40, 52, 78))
        for i in range(4):
            d.rectangle([4, 4 + i * 6, 88, 7 + i * 6],
                        fill=(255, 255, 255))
        # clock
        d.ellipse([152, 4, 198, 44], fill=(250, 248, 240),
                  outline=(30, 30, 30), width=2)
        d.line([(175, 24), (175, 11)], fill=(30, 30, 30), width=2)
        d.line([(175, 24), (186, 31)], fill=(30, 30, 30), width=2)
    img = feat(244, 48, NAVY, draw)
    save_panel("feat5_execution.png", img)
    return img


def panel_feat6():  # hearing room: desk, microphones, speech bubble
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (96, 84, 70), (60, 52, 44))
        d.rectangle([0, 38, w, h], fill=(88, 62, 40))
        d.rectangle([0, 38, w, 42], fill=(120, 88, 56))
        # microphones
        for mx in (70, 122, 174):
            d.line([(mx, 38), (mx, 22)], fill=(30, 30, 30), width=2)
            d.ellipse([mx - 5, 14, mx + 5, 24], fill=(30, 30, 30))
        # speech bubble
        d.rounded_rectangle([150, 2, 238, 26], radius=7, fill=(255, 255, 255))
        d.polygon([(168, 26), (176, 34), (180, 26)], fill=(255, 255, 255))
        d.text((157, 7), "I do not recall", font=sansb(8), fill=INK)
        d.text((14, 8), "200+", font=sansb(20), fill=(255, 214, 110))
    img = feat(244, 48, (96, 84, 70), draw)
    save_panel("feat6_huang.png", img)
    return img


def panel_feat7():  # desert mine camp, warning triangle
    def draw(d, w, h):
        vgrad(d, (0, 0, w, 34), (240, 200, 130), (250, 220, 160))
        d.rectangle([0, 34, w, h], fill=(214, 178, 120))
        d.polygon([(0, 34), (60, 12), (120, 34)], fill=(150, 118, 84))
        d.polygon([(90, 34), (170, 6), (244, 34)], fill=(168, 132, 92))
        # tents / camp
        for tx in (30, 84, 138):
            d.polygon([(tx, 48), (tx + 14, 34), (tx + 28, 48)],
                      fill=(120, 100, 70))
        # warning triangle
        d.polygon([(196, 46), (214, 16), (232, 46)], fill=(240, 190, 40),
                  outline=(30, 30, 30))
        d.text((211, 28), "!", font=sansb(14), fill=(30, 30, 30))
    img = feat(244, 48, (240, 200, 130), draw)
    save_panel("feat7_rekodiq.png", img)
    return img


def panel_feat8():  # White House-style building + podium mic
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (170, 200, 225), (120, 160, 195))
        # building
        d.rectangle([52, 16, 192, 44], fill=(245, 243, 236))
        d.polygon([(52, 16), (122, 2), (192, 16)], fill=(235, 232, 225))
        for cx in (70, 100, 130, 160):
            d.rectangle([cx - 4, 18, cx + 4, 44], fill=(220, 217, 208))
        d.rectangle([112, 32, 132, 44], fill=(60, 60, 60))
        # podium + mic
        d.polygon([(150, 44), (196, 44), (192, 48), (154, 48)],
                  fill=(120, 60, 40))
        d.line([(186, 44), (186, 30)], fill=(30, 30, 30), width=2)
        d.ellipse([182, 24, 190, 32], fill=(30, 30, 30))
        # flags
        d.line([(60, 16), (60, 2)], fill=(30, 30, 30), width=1)
        d.rectangle([60, 2, 76, 10], fill=(176, 40, 40))
        d.line([(184, 16), (184, 2)], fill=(30, 30, 30), width=1)
        d.rectangle([184, 2, 200, 10], fill=(40, 52, 120))
    img = feat(244, 48, (170, 200, 225), draw)
    save_panel("feat8_waltz.png", img)
    return img


def panel_feat9():  # giant arch with red X + capitol dome
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (200, 214, 230), (150, 170, 195))
        # capitol dome
        d.ellipse([18, 26, 62, 46], fill=(240, 238, 230))
        d.rectangle([14, 42, 66, 48], fill=(235, 232, 224))
        # arch
        d.arc([100, 2, 192, 52], 180, 360, fill=(120, 120, 125), width=7)
        # red X over arch
        d.line([(142, 6), (168, 36)], fill=(200, 30, 30), width=5)
        d.line([(168, 6), (142, 36)], fill=(200, 30, 30), width=5)
        # judge gavel
        d.rectangle([206, 36, 234, 42], fill=(120, 80, 40))
        d.line([(220, 42), (228, 48)], fill=(120, 80, 40), width=3)
    img = feat(244, 48, (200, 214, 230), draw)
    save_panel("feat9_arch.png", img)
    return img


def panel_feat10():  # Hong Kong skyline + scales of justice
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (250, 180, 120), (220, 120, 90))
        for i, (bx, bh) in enumerate([(0, 24), (30, 36), (62, 30),
                                      (96, 42), (132, 32), (168, 38),
                                      (204, 26)]):
            d.rectangle([bx, 48 - bh, bx + 26, 48], fill=(70, 60, 70))
            for wy in range(48 - bh + 5, 44, 8):
                d.rectangle([bx + 5, wy, bx + 9, wy + 4],
                            fill=(255, 220, 130))
        # scales
        d.line([(122, 6), (122, 26)], fill=(40, 40, 40), width=2)
        d.line([(104, 12), (140, 12)], fill=(40, 40, 40), width=2)
        d.polygon([(100, 26), (108, 26), (104, 16)], fill=(60, 60, 60))
        d.polygon([(136, 26), (144, 26), (140, 16)], fill=(60, 60, 60))
    img = feat(244, 48, (250, 180, 120), draw)
    save_panel("feat10_choi.png", img)
    return img


def panel_feat11():  # plane dropping leaflets over island
    def draw(d, w, h):
        vgrad(d, (0, 0, w, 36), (140, 195, 225), (190, 220, 240))
        d.rectangle([0, 36, w, h], fill=(70, 140, 170))
        cloud(d, 40, 12, 0.6)
        cloud(d, 200, 8, 0.5)
        # island
        d.ellipse([70, 36, 180, 48], fill=(110, 170, 90))
        # plane
        d.polygon([(150, 14), (196, 18), (150, 22), (164, 18)],
                  fill=(240, 240, 240))
        d.polygon([(168, 18), (176, 10), (180, 18)], fill=(220, 220, 220))
        # leaflets falling
        for (lx, ly) in [(150, 26), (158, 32), (166, 28), (174, 36),
                         (182, 30)]:
            d.rectangle([lx, ly, lx + 6, ly + 4], fill=(255, 255, 255))
    img = feat(244, 48, (140, 195, 225), draw)
    save_panel("feat11_cuba.png", img)
    return img


def panel_feat12():  # UK + France flags, phone with red X
    def draw(d, w, h):
        d.rectangle([0, 0, w, h], fill=(235, 230, 220))
        # Union Jack (simplified)
        d.rectangle([16, 10, 96, 46], fill=(40, 60, 140))
        d.line([(16, 10), (96, 46)], fill=(255, 255, 255), width=6)
        d.line([(96, 10), (16, 46)], fill=(255, 255, 255), width=6)
        d.line([(56, 10), (56, 46)], fill=(255, 255, 255), width=10)
        d.line([(16, 28), (96, 28)], fill=(255, 255, 255), width=10)
        d.line([(56, 10), (56, 46)], fill=(200, 30, 30), width=4)
        d.line([(16, 28), (96, 28)], fill=(200, 30, 30), width=4)
        # French tricolore
        d.rectangle([112, 10, 138, 46], fill=(40, 60, 160))
        d.rectangle([138, 10, 164, 46], fill=(255, 255, 255))
        d.rectangle([164, 10, 190, 46], fill=(200, 30, 30))
        # phone with red X
        d.rounded_rectangle([200, 8, 232, 48], radius=5, fill=(40, 40, 44))
        d.rectangle([206, 14, 226, 38], fill=(150, 200, 230))
        d.line([(204, 12), (228, 44)], fill=(220, 40, 40), width=4)
        d.line([(228, 12), (204, 44)], fill=(220, 40, 40), width=4)
    img = feat(244, 48, (235, 230, 220), draw)
    save_panel("feat12_ukfrance.png", img)
    return img


def panel_feat13():  # crown + AI chip + document (Machina Carta)
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (60, 50, 90), (40, 34, 64))
        # document
        d.rectangle([14, 10, 96, 46], fill=(250, 246, 235))
        for ly in (16, 23, 30, 37):
            d.line([(22, ly), (88, ly)], fill=(120, 110, 90), width=2)
        d.text((22, 42), "", font=sans(6))
        # crown
        d.polygon([(130, 40), (130, 18), (146, 28), (158, 12), (170, 28),
                   (186, 18), (186, 40)], fill=(230, 190, 60))
        d.rectangle([130, 40, 186, 46], fill=(210, 170, 50))
        for cx in (140, 158, 176):
            d.ellipse([cx - 3, 20, cx + 3, 26], fill=(200, 40, 60))
        # chip
        d.rectangle([200, 16, 232, 48], fill=(30, 90, 60),
                    outline=(120, 200, 140), width=2)
        d.rectangle([208, 24, 224, 40], fill=(16, 60, 40))
        for k in range(3):
            d.line([(204 + k * 12, 12), (204 + k * 12, 16)],
                   fill=(120, 200, 140), width=2)
            d.line([(204 + k * 12, 44), (204 + k * 12, 48)],
                   fill=(120, 200, 140), width=2)
    img = feat(244, 48, (60, 50, 90), draw)
    save_panel("feat13_machina.png", img)
    return img


def panel_feat14():  # ballot box + SA flag colours
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (250, 220, 150), (240, 190, 110))
        # SA flag band (simplified Y)
        d.rectangle([0, 0, w, 10], fill=(200, 40, 40))
        d.rectangle([0, 42, w, 48], fill=(40, 70, 160))
        d.polygon([(0, 10), (70, 26), (0, 42)], fill=(0, 120, 60))
        d.polygon([(0, 14), (58, 26), (0, 38)], fill=(255, 215, 0))
        # ballot box
        d.rectangle([96, 20, 160, 46], fill=(245, 243, 236),
                    outline=(40, 40, 40), width=2)
        d.rectangle([112, 12, 144, 20], fill=(255, 255, 255),
                    outline=(40, 40, 40), width=1)
        d.line([(112, 12), (144, 12)], fill=(40, 40, 40), width=1)
        # ballot paper going in
        d.rectangle([120, 6, 136, 14], fill=(255, 255, 255),
                    outline=(40, 40, 40))
        # sun
        d.ellipse([196, 14, 224, 42], fill=(255, 200, 60))
    img = feat(244, 48, (250, 220, 150), draw)
    save_panel("feat14_southafrica.png", img)
    return img


def panel_feat15():  # Delhi smog skyline, mask icon, dim sun
    def draw(d, w, h):
        vgrad(d, (0, 0, w, h), (200, 190, 170), (160, 150, 135))
        # dim sun in haze
        d.ellipse([196, 6, 226, 36], fill=(220, 190, 120))
        # skyline in haze
        for i, (bx, bh) in enumerate([(0, 22), (34, 32), (70, 26),
                                      (108, 38), (148, 30), (186, 24)]):
            d.rectangle([bx, 48 - bh, bx + 30, 48], fill=(110, 102, 92))
        # house with window + mask icon
        d.rectangle([96, 30, 130, 46], fill=(190, 170, 130))
        d.polygon([(94, 30), (113, 20), (132, 30)], fill=(170, 140, 100))
        d.rectangle([106, 36, 120, 46], fill=(90, 80, 70))
        # face mask (simple rounded shape with straps)
        d.rounded_rectangle([150, 32, 182, 44], radius=6, fill=(240, 240, 240),
                            outline=(120, 120, 120))
        d.line([(150, 36), (146, 34)], fill=(120, 120, 120), width=1)
        d.line([(150, 42), (146, 44)], fill=(120, 120, 120), width=1)
        d.line([(182, 36), (186, 34)], fill=(120, 120, 120), width=1)
        d.line([(182, 42), (186, 44)], fill=(120, 120, 120), width=1)
    img = feat(244, 48, (200, 190, 170), draw)
    save_panel("feat15_delhi.png", img)
    return img


# ---------------------------------------------------------------- map panel
PINS = [  # (number, lat, lon) from NEWS.md
    (1, 26.5, 56.3), (2, 26.0, 117.5), (3, 37.4, -122.0),
    (4, 39.0, -76.9), (5, 31.1, -97.8), (6, 38.9, -77.0),
    (7, 28.9, 62.2), (8, 38.85, -77.05), (9, 38.95, -76.95),
    (10, 22.3, 114.2), (11, 23.1, -82.4), (12, 51.5, -0.1),
    (13, 51.45, -0.15), (14, -26.2, 28.0), (15, 28.6, 77.2),
]
# pixel offsets so close pins stay readable (DC cluster 6/8/9,
# Fujian/Hong Kong 2/10, Cuba 11 near the DC cluster)
PIN_OFF = {6: (-17, -11), 8: (2, 13), 9: (17, -9),
           2: (12, -9), 10: (-12, 9), 11: (-15, 8)}


def panel_map():
    w, h = 1000, 88
    img = Image.new("RGB", (w, h), (178, 214, 232))
    d = ImageDraw.Draw(img)
    LAND = (232, 214, 168)
    continents = [
        [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 73),
         (-60, 60), (-75, 45), (-80, 32), (-90, 20), (-105, 20),
         (-115, 30), (-125, 40), (-150, 60)],
        [(-80, 10), (-60, 5), (-35, -5), (-40, -25), (-55, -35),
         (-70, -50), (-75, -20), (-80, 0)],
        [(-17, 15), (-10, 35), (10, 37), (30, 31), (43, 12), (51, 10),
         (40, -10), (35, -25), (20, -35), (12, -18), (8, 4), (-8, 4)],
        [(-10, 36), (0, 44), (-5, 48), (10, 55), (20, 58), (30, 60),
         (40, 68), (60, 70), (90, 75), (120, 73), (150, 70), (180, 66),
         (170, 60), (160, 55), (140, 45), (130, 35), (120, 25),
         (105, 10), (95, 8), (80, 8), (75, 20), (60, 25), (50, 30),
         (40, 36), (25, 36), (10, 37)],
        [(113, -22), (125, -14), (142, -11), (150, -22), (153, -32),
         (140, -38), (130, -32), (115, -35)],
        [(-5, -5), (5, -5), (5, 5), (-5, 5)],  # placeholder removed below
    ]
    continents = continents[:5]

    def xy(lat, lon):
        return ((lon + 180.0) / 360.0 * w, (75.0 - lat) / 135.0 * h)

    for poly in continents:
        pts = [xy(lat, lon) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(180, 160, 110))
    for n, lat, lon in PINS:
        px, py = xy(lat, lon)
        ox, oy = PIN_OFF.get(n, (0, 0))
        qx, qy = px + ox, py + oy
        if (ox, oy) != (0, 0):
            d.line([(px, py), (qx, qy)], fill=(60, 60, 60), width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(60, 60, 60))
        r = 8
        d.ellipse([qx - r, qy - r, qx + r, qy + r], fill=RED2,
                  outline=(255, 255, 255), width=1)
        f = sansb(9)
        t = str(n)
        d.text((qx - f.getlength(t) / 2, qy - 6), t, font=f,
               fill=(255, 255, 255))
    save_panel("map_world.png", img)
    return img


# ---------------------------------------------------------------- page
LEADS = [
    dict(n=1, kicker="MIDDLE EAST \u2014 STRAIT OF HORMUZ",
         head="F-16 DOWN, PILOT RESCUED BY DRONE BOAT",
         summ="US jet down near the Strait of Hormuz; pilot \u201cin good "
              "shape\u201d, per Trump. Cause of the crash not stated.",
         src="AP \u00b7 BBC", badge="DEVELOPING"),
    dict(n=2, kicker="CHINA \u2014 FUJIAN",
         head="TUNNEL FIRE KILLS 26",
         summ="Truck fire in the Jikeng Tunnel: 22 died at the scene, 4 "
              "later in hospital. Deaths reported Sat 5 Dec; the fire "
              "began late on Friday.",
         src="REUTERS \u00b7 CCTV", badge="CONFIRMED"),
    dict(n=3, kicker="UNITED STATES \u2014 CALIFORNIA",
         head="NVIDIA MISSES FILING DEADLINE, BLAMES ITS BOSSES",
         summ="Quarterly 10-Q late; the filing cites \u201cmaterial "
              "weaknesses\u201d in controls. Shares fell 7% on Friday.",
         src="TECHCRUNCH \u00b7 WSJ", badge="REPORTED"),
]

FEATURES = [
    dict(n=4, kicker="UNITED STATES \u2014 MARYLAND",
         head="BOLTON JAILED FOR SIX MONTHS",
         summ="Ex-Trump adviser sentenced in Maryland for mishandling "
              "classified material.",
         src="BBC", badge="CONFIRMED"),
    dict(n=5, kicker="UNITED STATES \u2014 TEXAS",
         head="NO HALT FOR FIRING-SQUAD EXECUTION",
         summ="Supreme Court won't stop Hasan's execution, Sat 1pm CST "
              "at Fort Hood \u2014 Army's first in 65 years.",
         src="BBC \u00b7 AP", badge="CONFIRMED"),
    dict(n=6, kicker="UNITED STATES \u2014 WASHINGTON DC",
         head="HUANG: \u201cI DO NOT RECALL\u201d 200+ TIMES",
         summ="Nvidia chief said it 200+ times in closed-door House "
              "testimony; transcript released 5 Dec.",
         src="AP \u00b7 BBC", badge="CONFIRMED"),
    dict(n=7, kicker="PAKISTAN \u2014 BALOCHISTAN",
         head="HOSTAGES SEIZED AT REKO DIQ CAMP",
         summ="Militants stormed the Barrick camp at Reko Diq; BLF "
              "claimed it. Military official: 3\u20134 held; rescue "
              "ongoing.",
         src="REUTERS \u00b7 CNN", badge="DEVELOPING"),
    dict(n=8, kicker="UNITED STATES \u2014 WASHINGTON DC",
         head="WALTZ NAMED PRESS SECRETARY",
         summ="Trump named UN Ambassador Mike Waltz as his press "
              "secretary.",
         src="WAMC", badge="CONFIRMED"),
    dict(n=9, kicker="UNITED STATES \u2014 WASHINGTON DC",
         head="SECOND JUDGE BLOCKS GIANT ARCH",
         summ="A second US judge blocked Trump\u2019s plan for a giant "
              "arch in Washington.",
         src="BBC", badge="CONFIRMED"),
    dict(n=10, kicker="HONG KONG",
         head="THREE CONVICTED OF ABBY CHOI MURDER",
         summ="Three convicted of murdering Hong Kong influencer Abby "
              "Choi, in one of the city\u2019s most notorious cases.",
         src="BBC", badge="CONFIRMED"),
    dict(n=11, kicker="CUBA \u2014 HAVANA",
         head="CUBA CONDEMNS LEAFLET-DROP PLANE",
         summ="Havana condemned the plane as a \u201cviolation\u201d of its "
              "airspace \u2014 Cuba\u2019s word.",
         src="BBC", badge="REPORTED"),
    dict(n=12, kicker="EUROPE \u2014 LONDON",
         head="UK, FRANCE: RUSSIA CALL CLAIMS \u201cA NEW LOW\u201d",
         summ="Britain and France denounced Russia\u2019s claims about a "
              "Burnham\u2013Macron call transcript as \u201ca new low\u201d.",
         src="BBC", badge="REPORTED"),
    dict(n=13, kicker="UNITED KINGDOM \u2014 LONDON",
         head="KING CHARLES AND TECH LEADERS SET OUT AI PRINCIPLES",
         summ="\u201cMachina Carta\u201d principles for responsible AI, "
              "focused on safety and accountability.",
         src="BBC", badge="REPORTED"),
    dict(n=14, kicker="SOUTH AFRICA",
         head="SOUTH AFRICA VOTES \u2014 ANC BACK, SOME UNHAPPY",
         summ="Local elections under way; the ANC is back in the mix, "
              "and some voters are not happy. No results yet.",
         src="BBC", badge="REPORTED"),
    dict(n=15, kicker="INDIA \u2014 DELHI",
         head="DELHI AIR \u201cSO TOXIC WE LIMIT OUR THREE-YEAR-OLD\u2019S "
              "TIME OUTSIDE\u201d",
         summ="One family limits their child\u2019s time outside, in a "
              "BBC report on the capital\u2019s pollution \u2014 a "
              "resident\u2019s words.",
         src="BBC", badge="REPORTED"),
]

BRIEFS = [
    (16, "Botswana Star diamond goes on world tour before cut and auction"),
    (17, "Number of billionaires hits a record high"),
    (18, "Wall Street to launch all-night share trading"),
    (19, "Mappalette Bola: the Bugis house-moving tradition of South Sulawesi"),
    (20, "Gonz\u00e1lez and Machado due at the Coromoto pilgrimage in Guanare on Saturday"),
    (21, "World Soil Day"),
    (22, "Northern Ireland school maintenance backlog is about \u00a3800m"),
    (23, "Urban Explorers enter Newport hospitals and share patient records"),
    (24, "Newborn\u2019s body found in a medical-waste container at an IMSS hospital in Mexico"),
    (25, "Trump defends Jensen Huang a day after the Nvidia chief\u2019s grilling in Congress"),
    (26, "CERN physicists report possible first evidence of instantons"),
    (27, "Cloudflare brings forward its post-quantum deadline to 2027"),
    (28, "NASA shares video of the northern lights from space"),
    (29, "Man jailed for life for a murder copying the Dexter TV show"),
    (30, "Up launches Australia\u2019s first MCP banking connector for ChatGPT and Claude"),
    (31, "Google Cloud launches a 50%-cheaper deferred Gemini tier"),
    (32, "White House AI Task Force sets first safety deadlines for six frontier AI firms"),
    (33, "US women play Mexico in the CONCACAF W third-place match on Saturday; Jamaica face Canada in the final"),
    (34, "Study of 87 fossil skulls tests six models of human evolution"),
    (35, "Woodside Energy discloses US$50m lifecycle savings from AI maintenance tools"),
]

STAT_STRIP = ("26 DEAD IN FUJIAN TUNNEL FIRE  \u00b7  F-16 PILOT RESCUED  "
              "\u00b7  BOLTON JAILED 6 MONTHS  \u00b7  HUANG: 200+ "
              "\u201cDON\u2019T RECALL\u201d  \u00b7  3 CONVICTED IN CHOI MURDER")

DATE_CHECK = ("DATE CHECK \u2014 This page is Saturday 5 December 2026 only. "
              "Left out because they happened earlier: Papua toll (4 Dec), "
              "RBI rate rise (4 Dec), Sarov blast (4 Dec), Tesla FSD China "
              "(4 Dec), TSMC $100bn (4 Dec), Fiji quake (4 Dec), Ladakh "
              "turnout (4 Dec), CAT answer key (3 Dec).")


def section_head(d, y, text):
    d.text((12, y), text, font=sansb(11), fill=RED)
    d.line([(12 + sansb(11).getlength(text) + 8, y + 6), (1012, y + 6)],
           fill=RED, width=1)
    return y + 12


def draw_lead(d, page, x, y, w, item, img):
    page.paste(img, (x, y))
    num_disc(d, x + 13, y + 13, item["n"])
    ty = y + img.height + 5
    d.text((x, ty), item["kicker"], font=sansb(9), fill=RED)
    ty += 13
    for ln in wrap_text(item["head"], serifb(13), w):
        d.text((x, ty), ln, font=serifb(13), fill=INK)
        ty += 16
    ty += 2
    for ln in wrap_text(item["summ"], sans(10), w):
        d.text((x, ty), ln, font=sans(10), fill=(50, 48, 44))
        ty += 13
    ty += 3
    d.text((x, ty), item["src"], font=sans(8), fill=GREY)
    badge(d, x + w - 78, ty - 1, item["badge"])
    return ty + 12


def draw_feat(d, page, x, y, w, item, img):
    page.paste(img, (x, y))
    num_disc(d, x + 12, y + 12, item["n"], r=10)
    ty = y + img.height + 4
    d.text((x, ty), item["kicker"], font=sansb(8), fill=RED)
    ty += 11
    for ln in wrap_text(item["head"], serifb(10), w)[:2]:
        d.text((x, ty), ln, font=serifb(10), fill=INK)
        ty += 12
    ty += 1
    for ln in wrap_text(item["summ"], sans(9), w)[:2]:
        d.text((x, ty), ln, font=sans(9), fill=(50, 48, 44))
        ty += 11
    ty += 2
    d.text((x, ty), item["src"], font=sans(7), fill=GREY)
    badge(d, x + w - 74, ty - 1, item["badge"])
    return ty + 11


def build():
    lead_imgs = [panel_lead1(), panel_lead2(), panel_lead3()]
    feat_imgs = [panel_feat4(), panel_feat5(), panel_feat6(),
                 panel_feat7(), panel_feat8(), panel_feat9(),
                 panel_feat10(), panel_feat11(), panel_feat12(),
                 panel_feat13(), panel_feat14(), panel_feat15()]
    map_img = panel_map()

    page = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(page)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=1)
    d.rectangle([10, 10, W - 11, H - 11], outline=LINE, width=1)

    y = 12
    # nameplate
    t = "MERIDIAN LEDGER"
    d.text(((W - serifb(13).getlength(t)) / 2, y), t, font=serifb(13),
           fill=INK)
    y += 15
    t = "THE WORLD, IN PICTURES"
    f = serifb(34)
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=INK)
    y += 38
    t = "SATURDAY, 5 DECEMBER 2026"
    f = serifb(23)
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=RED)
    y += 26
    t = "Thirty-five stories from one Saturday \u2014 verified from the day\u2019s reporting."
    f = serif(13)
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=(60, 56, 50))
    y += 15
    # stat strip
    d.rectangle([12, y, 1012, y + 22], fill=RED)
    f = sansb(11)
    d.text(((W - f.getlength(STAT_STRIP)) / 2, y + 4), STAT_STRIP,
           font=f, fill=(255, 255, 255))
    y += 22 + 4
    y = section_head(d, y, "THE WORLD, IN PICTURES")
    # leads
    lw = 328
    lead_y = y
    lead_bottom = lead_y
    for i, item in enumerate(LEADS):
        lead_bottom = max(lead_bottom,
                          draw_lead(d, page, 12 + i * (lw + 8), lead_y,
                                    lw, item, lead_imgs[i]))
    y = lead_bottom + 3
    y = section_head(d, y, "ALSO MAKING NEWS \u2014 STORIES 4\u201315")
    # features: 4 cols x 3 rows
    fw = 244
    for r in range(3):
        row_bottom = y
        for c in range(4):
            idx = r * 4 + c
            row_bottom = max(row_bottom,
                             draw_feat(d, page, 12 + c * (fw + 8), y, fw,
                                       FEATURES[idx], feat_imgs[idx]))
        y = row_bottom + 3
    y = section_head(d, y, "WHERE IT HAPPENED \u2014 PINS 1\u201315")
    page.paste(map_img, (12, y))
    y += 88 + 4
    y = section_head(d, y, "AND ALSO \u2014 STORIES 16\u201335")
    # briefs, two columns of ten
    bf = sans(9)
    colw = 492
    col_h = 0
    for ci in range(2):
        by = y
        for n, txt in BRIEFS[ci * 10:(ci + 1) * 10]:
            line = "%d. %s" % (n, txt)
            for ln in wrap_text(line, bf, colw):
                d.text((12 + ci * (colw + 8), by), ln, font=bf,
                       fill=(40, 38, 34))
                by += 10
            by += 1
        col_h = max(col_h, by - y)
    y += col_h + 3
    # date check box
    dc_lines = wrap_text(DATE_CHECK, sansb(10), 976)
    dc_h = 6 + 13 * len(dc_lines) + 5
    d.rectangle([12, y, 1012, y + dc_h], fill=RED)
    for i, ln in enumerate(dc_lines):
        d.text((24, y + 5 + i * 13), ln, font=sansb(10),
               fill=(255, 255, 255))
    y += dc_h + 4
    t = "Scenes are editorial illustrations, not photographs."
    f = serif(10)
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=GREY)
    y += 13
    print("final y:", y, "of", H)
    assert y <= H - 8, "layout overflow: %d" % y
    return page


def main():
    page = build()
    out = os.path.join(BASE, "entry.png")
    page.save(out, optimize=True)
    size = os.path.getsize(out)
    print("entry.png:", size, "bytes")
    if size > 1048576:
        # quantize to a 256-colour palette and re-save
        q = page.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
        q.save(out, optimize=True)
        size = os.path.getsize(out)
        print("quantized entry.png:", size, "bytes")
    assert page.size == (1024, 1024)
    assert size <= 1048576, "still over 1 MiB"


if __name__ == "__main__":
    main()
