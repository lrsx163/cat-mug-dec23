"""Draw 'Clearly Not Me' — a very innocent cat beside a toppled mug.

Procedural Pillow illustration, rendered at 2048x2048 and downscaled to
the 1024x1024 entry.png for clean anti-aliased edges. Composition, in
judge order: the story reads instantly (toppled teal mug, coffee still
spilling toward the viewer, steam curling up); the cat sells innocence
(paws primly together, huge wide eyes in a level stare at the viewer,
raised brows, tiny flat mouth); the evidence betrays it (a trail of
coffee paw prints from the puddle to its own damp paw, one droplet
still clinging to a whisker). Warm kitchen light, clean square frame.
"""

import math
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2048
random.seed(23)

# palette
CREAM = (252, 238, 214)
WALL_TOP = (250, 226, 190)
WALL_BOT = (243, 201, 158)
TABLE_TOP = (176, 116, 72)
TABLE_BOT = (138, 84, 48)
WOOD_LINE = (120, 70, 38)
FUR = (238, 150, 62)
FUR_DARK = (205, 108, 38)
FUR_DEEP = (172, 82, 28)
FUR_LIGHT = (252, 196, 120)
CHEST = (255, 240, 216)
PINK = (244, 150, 150)
NOSE = (226, 96, 104)
EYE_GREEN = (84, 158, 92)
COFFEE = (92, 52, 30)
COFFEE_LIGHT = (140, 88, 48)
COFFEE_FOAM = (198, 148, 96)
MUG = (24, 128, 134)
MUG_DARK = (16, 96, 104)
MUG_LIGHT = (72, 172, 176)
INK = (74, 44, 28)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(top, bottom, y0=0, y1=S):
    img = Image.new("RGB", (S, S))
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        d.line([(0, y), (S, y)], fill=lerp(top, bottom, (y - y0) / max(1, y1 - y0)))
    return img


def blob(d, cx, cy, rx, ry, wobble, phase, fill):
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r = 1 + wobble * math.sin(3 * a + phase) + 0.5 * wobble * math.sin(5 * a + phase * 2)
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    d.polygon(pts, fill=fill)
    return pts


def thick_line(d, pts, width, fill):
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def curve_pts(x0, y0, x1, y1, x2, y2, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * x1 + t * t * x2
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * y1 + t * t * y2
        pts.append((x, y))
    return pts


def draw_room(img):
    d = ImageDraw.Draw(img, "RGBA")
    horizon = 1250
    # sunlit window, upper right, kept quiet so the joke owns the frame
    wx0, wy0, wx1, wy1 = 1390, 120, 1930, 760
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.rounded_rectangle([wx0 - 60, wy0 - 60, wx1 + 60, wy1 + 60], 70, fill=(255, 236, 180, 90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(60))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([wx0, wy0, wx1, wy1], 36, fill=(255, 244, 205), outline=(196, 140, 92), width=22)
    d.line([(1660, wy0), (1660, wy1)], fill=(196, 140, 92), width=18)
    d.line([(wx0, 440), (wx1, 440)], fill=(196, 140, 92), width=18)
    # soft hills and sun through the glass, clipped to the pane
    pane = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pd2 = ImageDraw.Draw(pane)
    pd2.ellipse([1760, 180, 1890, 310], fill=(255, 205, 96))
    pd2.ellipse([1360, 500, 1780, 860], fill=(168, 204, 140))
    pd2.ellipse([1540, 550, 1980, 920], fill=(140, 186, 120))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([wx0, wy0, wx1, wy1], 36, fill=255)
    img.paste(Image.alpha_composite(img.convert("RGBA"), Image.composite(
        pane, Image.new("RGBA", (S, S), (0, 0, 0, 0)), mask)).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([wx0, wy0, wx1, wy1], 36, outline=(196, 140, 92), width=22)
    d.line([(1660, wy0), (1660, wy1)], fill=(196, 140, 92), width=16)
    d.line([(wx0, 440), (wx1, 440)], fill=(196, 140, 92), width=16)
    # hanging plant, upper left
    d.line([(240, 0), (240, 210)], fill=(140, 96, 60), width=10)
    d.polygon([(150, 210), (330, 210), (292, 360), (188, 360)], fill=(198, 96, 64))
    d.rectangle([142, 196, 338, 238], fill=(176, 80, 52))
    for ang, ln in [(-70, 300), (-40, 360), (-12, 320), (18, 370), (48, 330), (76, 280)]:
        a = math.radians(ang - 90)
        ex, ey = 240 + ln * math.cos(a), 230 + ln * math.sin(a) + 130
        pts = curve_pts(240, 220, 240 + ln * 0.55 * math.cos(a), 220 + ln * 0.4 * math.sin(a), ex, ey)
        thick_line(d, pts, 13, (92, 150, 84))
        for t in (0.45, 0.7, 0.95):
            i = int(t * (len(pts) - 1))
            x, y = pts[i]
            d.ellipse([x - 30, y - 15, x + 30, y + 15], fill=(110, 172, 96))
    # little wall clock, far left — breakfast time, obviously
    d.ellipse([90, 560, 330, 800], fill=(255, 250, 238), outline=(150, 100, 62), width=18)
    for k in range(12):
        a = 2 * math.pi * k / 12
        d.line([(210 + 86 * math.cos(a), 680 + 86 * math.sin(a)),
                (210 + 102 * math.cos(a), 680 + 102 * math.sin(a))], fill=INK, width=8)
    thick_line(d, [(210, 680), (210, 600)], 14, INK)
    thick_line(d, [(210, 680), (272, 716)], 11, INK)
    d.ellipse([196, 666, 224, 694], fill=NOSE)
    # tabletop with plank seams running to a soft horizon
    for y in range(horizon, S):
        d.line([(0, y), (S, y)], fill=lerp(TABLE_TOP, TABLE_BOT, (y - horizon) / (S - horizon)))
    d.rectangle([0, horizon - 14, S, horizon + 10], fill=(206, 150, 96))
    for i, x in enumerate(range(-500, S + 600, 420)):
        d.line([(x, horizon), (x - 260, S)], fill=WOOD_LINE + (110,), width=7)
    for y in (1420, 1640, 1890):
        d.line([(0, y), (S, y)], fill=WOOD_LINE + (70,), width=6)
    # warm light pool on the table
    pool = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pool)
    pd.ellipse([180, 1180, 1980, 2030], fill=(255, 214, 150, 64))
    return Image.alpha_composite(img.convert("RGBA"), pool.filter(ImageFilter.GaussianBlur(90)))


def soft_shadow(img, box, alpha=110, blur=42):
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse(box, fill=(70, 38, 20, alpha))
    return Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(blur)))


def draw_cat(img):
    d = ImageDraw.Draw(img, "RGBA")
    cx = 800  # cat centre; mug owns the right foreground
    # tail curled neatly around the left haunch, tip striped, very composed
    tail = curve_pts(560, 1560, 330, 1720, 470, 1870) + curve_pts(470, 1870, 700, 1960, 940, 1900)[1:]
    thick_line(d, tail, 118, FUR_DARK)
    thick_line(d, tail, 92, FUR)
    for t in (0.55, 0.72, 0.88):
        i = int(t * (len(tail) - 1))
        x, y = tail[i]
        d.line([(x - 34, y - 52), (x + 30, y + 54)], fill=FUR_DEEP, width=30)
    # haunches and pear body
    d.ellipse([430, 1240, 800, 1900], fill=FUR_DARK)
    d.ellipse([800, 1240, 1170, 1900], fill=FUR_DARK)
    d.pieslice([470, 880, 1130, 1960], 0, 360, fill=FUR)
    d.ellipse([470, 980, 1130, 1920], fill=FUR)
    # cream chest bib
    d.pieslice([620, 1010, 980, 1750], 0, 360, fill=CHEST)
    d.ellipse([645, 1120, 955, 1780], fill=CHEST)
    # tabby stripes on the flanks
    for side in (-1, 1):
        for k, yy in enumerate((1220, 1360, 1500)):
            x0 = cx + side * 300
            pts = curve_pts(x0, yy, x0 + side * 70, yy + 60, x0 - side * 10, yy + 130)
            thick_line(d, pts, 34 - k * 4, FUR_DARK)
    # front legs straight down, paws primly together — a cat with an alibi
    for lx in (672, 836):
        d.rounded_rectangle([lx, 1420, lx + 128, 1880], 58, fill=FUR)
        d.ellipse([lx - 26, 1808, lx + 154, 1924], fill=FUR_LIGHT)
        for toe in (-34, 0, 34):
            d.line([(lx + 64 + toe, 1856), (lx + 64 + toe, 1902)], fill=FUR_DEEP, width=10)
    d.line([(800, 1470), (800, 1840)], fill=FUR_DARK, width=10)
    # ears, upright and alert
    for side in (-1, 1):
        ex = cx + side * 255
        d.polygon([(ex - side * 150, 560), (ex + side * 30, 250), (ex + side * 185, 600)], fill=FUR)
        d.polygon([(ex - side * 78, 540), (ex + side * 28, 350), (ex + side * 112, 560)], fill=PINK)
        d.polygon([(ex - side * 40, 520), (ex + side * 26, 410), (ex + side * 70, 530)], fill=(250, 190, 190))
    # big round head with cheek fluff
    d.ellipse([455, 430, 1145, 1120], fill=FUR)
    for side in (-1, 1):
        for k in range(3):
            y = 860 + k * 70
            x = cx + side * 320
            d.polygon([(x, y), (x + side * 95, y + 42), (x - side * 20, y + 78)], fill=FUR)
    d.ellipse([560, 820, 1040, 1115], fill=FUR_LIGHT)  # muzzle glow
    # forehead tabby M
    for dx, ln in ((-150, 110), (-52, 140), (52, 140), (150, 110)):
        thick_line(d, curve_pts(cx + dx, 470, cx + dx * 0.92, 470 + ln * 0.6, cx + dx * 0.8, 470 + ln), 30, FUR_DARK)
    # raised brows: the whole defence, in two arcs
    for side in (-1, 1):
        ex = cx + side * 168
        d.arc([ex - 118, 560, ex + 118, 700], 195, 345, fill=FUR_DEEP, width=26)
    # huge wide innocent eyes, level stare straight at the viewer
    for side in (-1, 1):
        ex, ey = cx + side * 168, 770
        d.ellipse([ex - 112, ey - 128, ex + 112, ey + 128], fill=(255, 255, 250))
        d.ellipse([ex - 88, ey - 104, ex + 88, ey + 104], fill=EYE_GREEN)
        d.ellipse([ex - 88, ey - 104, ex + 88, ey + 20], fill=(58, 128, 72))
        d.ellipse([ex - 52, ey - 78, ex + 52, ey + 78], fill=(30, 26, 24))
        d.ellipse([ex - 44, ey - 88, ex + 6, ey - 38], fill=(255, 255, 255))
        d.ellipse([ex + 18, ey + 26, ex + 52, ey + 60], fill=(255, 255, 255, 220))
        d.arc([ex - 112, ey - 128, ex + 112, ey + 128], 180, 360, fill=INK, width=16)
    # tiny nose and a small, flat, absolutely-not-guilty mouth
    d.polygon([(cx - 42, 932), (cx + 42, 932), (cx, 982)], fill=NOSE)
    d.line([(cx, 982), (cx, 1006)], fill=INK, width=10)
    d.arc([cx - 78, 968, cx - 2, 1032], 20, 130, fill=INK, width=11)
    d.arc([cx + 2, 968, cx + 78, 1032], 50, 160, fill=INK, width=11)
    # blush and whiskers; one whisker carries a coffee droplet
    for side in (-1, 1):
        d.ellipse([cx + side * 300 - 78, 920, cx + side * 300 + 78, 1000], fill=(248, 160, 140, 110))
        for k, dy in enumerate((-46, 0, 46)):
            x0, y0 = cx + side * 120, 950 + dy // 2
            pts = curve_pts(x0, y0, cx + side * 330, y0 + dy, cx + side * 500, y0 + dy * 2 - 14)
            thick_line(d, pts, 9, (255, 252, 244, 235))
    drop_x, drop_y = cx + 468, 1006
    d.ellipse([drop_x - 17, drop_y - 26, drop_x + 17, drop_y + 26], fill=COFFEE)
    d.ellipse([drop_x - 8, drop_y - 16, drop_x + 3, drop_y - 2], fill=COFFEE_FOAM)
    return img


def paw_print(d, x, y, scale, angle, alpha=215):
    ca, sa = math.cos(angle), math.sin(angle)

    def place(dx, dy, rx, ry):
        px, py = x + (dx * ca - dy * sa) * scale, y + (dx * sa + dy * ca) * scale
        d.ellipse([px - rx * scale, py - ry * scale, px + rx * scale, py + ry * scale],
                  fill=COFFEE + (alpha,))

    place(0, 16, 30, 24)
    for dx, dy in ((-38, -14), (-14, -30), (14, -30), (38, -14)):
        place(dx, dy, 13, 17)


def draw_mug_and_spill(img):
    d = ImageDraw.Draw(img, "RGBA")
    # the spill: a glossy river running from the mug toward the viewer
    blob(d, 1500, 1810, 520, 190, 0.16, 0.7, COFFEE)
    blob(d, 1330, 1700, 380, 130, 0.2, 2.1, COFFEE)
    blob(d, 1720, 1930, 430, 150, 0.14, 4.0, COFFEE)
    blob(d, 1480, 1790, 430, 140, 0.15, 1.2, COFFEE_LIGHT)
    blob(d, 1400, 1730, 260, 84, 0.18, 3.3, COFFEE)
    # foam flecks and a bright reflection streak in the coffee
    for _ in range(46):
        x = random.gauss(1500, 330)
        y = random.gauss(1800, 105)
        r = random.uniform(5, 17)
        d.ellipse([x - r, y - r * 0.55, x + r, y + r * 0.55], fill=COFFEE_FOAM + (170,))
    thick_line(d, curve_pts(1220, 1896, 1480, 1840, 1760, 1890), 11, (255, 226, 180, 90))
    # splash droplets flung across the table
    for x, y, r in [(1080, 1620, 20), (1160, 1560, 13), (1880, 1580, 17), (1960, 1700, 12),
                    (1010, 1740, 11), (1830, 1460, 10), (1250, 1500, 9)]:
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=COFFEE)
    # paw-print trail: from the puddle, straight to the suspect
    paw_print(d, 1205, 1800, 1.15, -0.5, 215)
    paw_print(d, 1105, 1900, 1.05, -0.9, 190)
    paw_print(d, 1025, 1825, 0.95, -0.4, 165)
    # toppled mug on its side, mouth toward the spill, handle kicked up
    mx, my = 1480, 1430
    d.arc([mx + 60, my - 370, mx + 460, my + 30], 290, 165, fill=MUG_DARK, width=66)
    d.arc([mx + 60, my - 370, mx + 460, my + 30], 290, 165, fill=MUG, width=46)
    d.rounded_rectangle([mx - 300, my - 225, mx + 250, my + 235], 70, fill=MUG)
    d.rounded_rectangle([mx - 300, my + 80, mx + 250, my + 235], 70, fill=MUG_DARK)
    d.rectangle([mx - 300, my + 80, mx + 250, my + 150], fill=MUG_DARK)
    thick_line(d, [(mx - 230, my - 158), (mx + 190, my - 158)], 34, MUG_LIGHT)
    # a cream stripe and a little sun emblem, now sideways like everything else
    d.rectangle([mx + 70, my - 205, mx + 150, my + 218], fill=CREAM)
    sx, sy = mx - 30, my + 10
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.4
        thick_line(d, [(sx + 62 * math.cos(a), sy + 62 * math.sin(a)),
                       (sx + 96 * math.cos(a), sy + 96 * math.sin(a))], 17, (255, 196, 80))
    d.ellipse([sx - 54, sy - 54, sx + 54, sy + 54], fill=(255, 205, 92))
    # mug mouth: dark rim, last of the coffee pouring out
    d.ellipse([mx - 395, my - 245, mx - 205, my + 275], fill=MUG_DARK)
    d.ellipse([mx - 372, my - 218, mx - 228, my + 248], fill=(240, 248, 246))
    d.ellipse([mx - 350, my - 120, mx - 250, my + 248], fill=COFFEE)
    d.ellipse([mx - 338, my + 120, mx - 262, my + 238], fill=COFFEE_LIGHT)
    pour = curve_pts(mx - 320, my + 230, mx - 350, my + 330, mx - 300, my + 400)
    thick_line(d, pour, 46, COFFEE)
    thick_line(d, pour, 20, COFFEE_LIGHT)
    # base ring of the mug, facing right
    d.ellipse([mx + 205, my - 158, mx + 295, my + 222], fill=MUG_DARK)
    d.ellipse([mx + 220, my - 128, mx + 282, my + 192], fill=MUG)
    # steam curls rising off the spill — it happened seconds ago
    steam = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(steam)
    for x0, ph in ((1190, 0.0),):
        pts = [(x0 + 54 * math.sin(ph + t * 4.6), 1640 - t * 400) for t in
               [i / 40 for i in range(41)]]
        thick_line(sd, pts, 26, (255, 253, 248, 205))
    img = Image.alpha_composite(img, steam.filter(ImageFilter.GaussianBlur(10)))
    return img


def main():
    img = vertical_gradient(WALL_TOP, WALL_BOT)
    img = draw_room(img)
    img = soft_shadow(img, [360, 1780, 1240, 1990], 120)
    img = soft_shadow(img, [1080, 1560, 2010, 1830], 100)
    img = draw_cat(img)
    d = ImageDraw.Draw(img, "RGBA")
    # damp coffee sheen on the suspect's right paw — the smoking gun
    d.ellipse([884, 1864, 978, 1918], fill=COFFEE + (205,))
    d.ellipse([906, 1874, 944, 1896], fill=COFFEE_FOAM + (190,))
    img = draw_mug_and_spill(img)
    # gentle vignette to hold the square frame together
    vig = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-420, -420, S + 420, S + 420], outline=(90, 50, 24, 130), width=360)
    img = Image.alpha_composite(img, vig.filter(ImageFilter.GaussianBlur(180)))
    out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", optimize=True)
    print("entry.png", out.size)


if __name__ == "__main__":
    main()
