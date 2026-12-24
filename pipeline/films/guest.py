"""141 "The worst hotel guest": hand-animated Reel, sequel to films/hotel.py. The guest is you, before you were born."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.angler import tag
from films.iceberg import speech
from films.hotel import builder, hardhat, ROSE, ROSE2, WALL, DUSK, DUSK2

# beats (briefs/141_worst_hotel_guest.json)
WORST, YOU, NINE, POOL, DRANK, HAIR, ATE, KICKED, BONES, LEFT, POOP, STARS, CALL = range(13)
SHOTS = [WORST, NINE, POOL, HAIR, KICKED, LEFT, STARS]
CARPET, CREAM, TEAL, PEE, BROWN, ROBE = (0.66, 0.34, 0.40), (0.98, 0.86, 0.78), (0.42, 0.80, 0.88), (0.98, 0.86, 0.30), (0.42, 0.28, 0.20), (0.97, 0.97, 1.0)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ the guest
def baby(c, x, y, s, t, mood="smug", hair=0.0, arms="hips", legs=True, r=0.0, look=(0, 0), face=1):
    """Big head, tiny hotel robe. (x, y) = feet. hair 0..1 covers him in fluff, moustache included."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s); hy = -232 + 3 * math.sin(t * 3)
    if legs: [(c.move_to(d * 22, -52), c.line_to(d * 26, -4), c.line_to(d * 26 + 16, -2)) for d in (-1, 1)]; stroke(c, INK, 11)
    A = {"hips": [(-1, -84, -92, -44, -76), (1, 84, -92, 44, -76)], "up": [(d, d * 78, -150, d * 104, -196 - 10 * math.sin(t * 13 + d)) for d in (-1, 1)], "front": [(d, 66 + 8 * d, -84, 104, -112 + 14 * d) for d in (-1, 1)], "chill": [(-1, -96, -160, -62, -222), (1, 96, -160, 62, -222)], "down": [(-1, -64, -84, -66, -48), (1, 64, -84, 66, -48)]}[arms]
    if arms == "chill": [(c.move_to(d * 40, -122), c.line_to(a, b), c.line_to(e, f)) for d, a, b, e, f in A]; stroke(c, INK, 11)
    c.move_to(-40, -146); c.curve_to(-62, -100, -62, -70, -58, -44); c.line_to(58, -44); c.curve_to(62, -70, 62, -100, 40, -146); c.close_path(); fillstroke(c, ROBE, INK, 8); c.move_to(-26, -144); c.line_to(6, -92); c.line_to(28, -144); c.move_to(-58, -84); c.line_to(58, -84); stroke(c, ROSE, 7)
    if arms != "chill": [(c.move_to(d * 44, -122), c.line_to(a, b), c.line_to(e, f)) for d, a, b, e, f in A]; stroke(c, INK, 11)
    rn = random.Random(3)
    if hair > 0:
        for i in range(74):
            a = 2 * math.pi * i / 74 + rn.uniform(-0.03, 0.03); L = (24 + 20 * rn.random()) * clamp(hair * 1.6 - 0.6 * rn.random()); w = 0.10 * math.sin(t * 6 + i)
            if L > 1: c.move_to(88 * math.cos(a), hy + 88 * math.sin(a)); c.line_to((88 + L) * math.cos(a + w), hy + (88 + L) * math.sin(a + w))
        for i in range(26):
            u = i / 25; sx = -1 if i % 2 else 1; yy = -146 + 100 * u; xx = sx * (42 + 18 * u); L = (18 + 14 * rn.random()) * clamp(hair * 2 - 0.8 - 0.3 * rn.random()); L > 1 and (c.move_to(xx, yy), c.line_to(xx + sx * L, yy + 9))
        stroke(c, BROWN, 6)
    c.arc(0, hy, 90, 0, 7); fillstroke(c, WHITE, INK, 9); c.move_to(4, hy - 90); c.curve_to(34, hy - 128, 52, hy - 98, 26, hy - 92); stroke(c, INK, 7)
    if hair > 0.3:
        for i in range(40): a, q = rn.uniform(0, 7), 86 * math.sqrt(rn.random()); xx, yy = q * math.cos(a), q * math.sin(a); (abs(xx) > 48 or yy < -34 or yy > 46) and clamp(hair * 2 - 0.6 - rn.random() * 0.4) > 0.3 and (c.move_to(xx, hy + yy), c.line_to(xx + 5, hy + yy + 13))
        stroke(c, BROWN, 4)
    ey = hy + 4
    if mood == "smug": [(rrect(c, d * 32 - 29, ey - 22, 58, 38, 13), c.set_source_rgb(0.08, 0.08, 0.11), c.fill(), c.move_to(d * 32 - 15, ey - 13), c.line_to(d * 32 - 4, ey - 13), stroke(c, WHITE, 5)) for d in (-1, 1)]; c.move_to(-62, ey - 14); c.line_to(62, ey - 14); stroke(c, (0.08, 0.08, 0.11), 9)
    elif mood == "bliss": [c.arc(d * 32, ey, 15, 1.1 * math.pi, 1.9 * math.pi) or stroke(c, INK, 7) for d in (-1, 1)]
    else:
        for d in (-1, 1): c.arc(d * 32, ey, 17, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 32 + 7 * look[0], ey + 7 * look[1], 9, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "angry": [(c.move_to(d * 14, ey - 18), c.line_to(d * 50, ey - 34)) for d in (-1, 1)]; stroke(c, INK, 8)
    for d in (-1, 1): c.save(); c.translate(d * 60, hy + 34); c.scale(1.4, 1); c.arc(0, 0, 11, 0, 7); c.restore(); c.set_source_rgba(*PINK, 0.55); c.fill()
    if mood in ("smug", "bliss"): c.move_to(-20, hy + 40); c.curve_to(-6, hy + 54, 14, hy + 52, 26, hy + 34); stroke(c, INK, 7)
    elif mood == "shock": c.arc(0, hy + 46, 13, 0, 7); c.set_source_rgb(*INK); c.fill()
    else: c.move_to(-20, hy + 46); c.line_to(20, hy + 46); stroke(c, INK, 7)
    m = clamp((hair - 0.12) * 5)                                           # it starts with the moustache
    if m > 0: c.save(); c.translate(0, hy + 27); SC(c, m); [(c.move_to(0, -6), c.curve_to(d * 14, -20, d * 40, -14, d * 58, -26), c.curve_to(d * 52, 8, d * 22, 16, 0, 5), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(*BROWN); c.fill(); c.restore()
    c.restore()


def stars(c, x, y, s, n, pops=None, t=0):
    for i in range(5):
        k = 1 if pops is None else 1 + 0.6 * math.exp(-max(0, t - pops[i]) * 7) * (t > pops[i]); c.save(); c.translate(x + (i - 2) * 2.35 * s, y); c.scale(k, k); c.new_path(); [c.line_to((s if m % 2 == 0 else 0.44 * s) * math.sin(m * math.pi / 5), -(s if m % 2 == 0 else 0.44 * s) * math.cos(m * math.pi / 5)) for m in range(10)]; c.close_path(); fillstroke(c, GOLD if i < n else (0.88, 0.86, 0.84), INK, 0.14 * s); c.restore()


def wallpaper(c, col=CREAM, floor=CARPET):
    bg(c, col, floor, False)


def lines(c):
    for x in range(-300, 1500, 130): c.rectangle(x, -300, 54, 300 + GROUND)
    c.set_source_rgba(1, 1, 1, 0.30); c.fill(); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)


# ------------------------------------------------------------------ shots
def s_worst(c, ck, lips, t):
    y0, e = ck.at([YOU, 0]), ck.times[YOU][1]; hit = y0 + 0.05; wallpaper(c); cam(c, z=1.03 + 0.05 * clamp(t / 3) + 0.10 * ease_out((t - hit) / 0.2), y=CY + 30, shake=kick(t, 0.05, 12) + kick(t, hit, 26), t=t); lines(c)
    c.save(); c.translate(540, 865); c.rotate(-0.03); rrect(c, -410, -165, 820, 330, 18); fillstroke(c, PAPER, INK, 11); text(c, "GUEST REVIEW", 0, -78, 82, INK); stars(c, 0, 20, 48, 1); text(c, "WORST. GUEST. EVER.", 0, 128, 62, RED); c.restore()
    ap = ease_back((t + 0.3) / 0.4); baby(c, 515, 1790 + 5 * abs(math.sin(t * 5)), 2.15 * max(0.8, ap), t, "smug", 0, "hips"); c.save(); c.translate(195, 1790); rrect(c, -100, -190, 200, 180, 22); fillstroke(c, (0.36, 0.60, 0.74), INK, 11); c.arc(0, -190, 36, math.pi, 2 * math.pi); stroke(c, INK, 13); c.move_to(-100, -110); c.line_to(100, -110); stroke(c, INK, 7); rrect(c, -46, -86, 92, 50, 10); fillstroke(c, GOLD, INK, 6); [c.arc(d * 60, -4, 13, 0, 7) or fillstroke(c, INK, INK, 3) for d in (-1, 1)]; c.restore()
    if t > hit: k = ease_back((t - hit) / 0.25); tag(c, "YOU", 850, 1270, k, 84, INK, GOLD, 0.06); c.move_to(820, 1362); c.line_to(738, 1398); stroke(c, INK, 24); c.move_to(820, 1362); c.line_to(738, 1398); stroke(c, WHITE, 12); c.move_to(772, 1360); c.line_to(736, 1399); c.line_to(790, 1410); stroke(c, WHITE, 12)


def s_nine(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(NINE)]; d0, d1 = ck.times[NINE]; pay = d0 + (d1 - d0) * 0.66; u = t - t0; wallpaper(c, (1.0, 0.86, 0.82), (0.74, 0.40, 0.46)); cam(c, z=1.03, shake=kick(t, pay, 20), t=t); lines(c)
    n = int(clamp((t - t0 - 0.2) / max(0.3, pay - t0 - 0.5)) * 8.99) + 1; c.save(); c.translate(300, 860); rrect(c, -190, -150, 380, 330, 20); fillstroke(c, WHITE, INK, 11); rrect(c, -190, -150, 380, 84, 20); fillstroke(c, RED, INK, 11); text(c, "MONTH", 0, -88, 58, WHITE); SC(c, 1 + 0.12 * abs(math.sin(t * 14)) * (n < 9)); text(c, f"{n}", 0, 128, 210, INK); c.restore()
    c.save(); c.translate(562, 1720); rrect(c, -430, -430, 66, 430, 18); fillstroke(c, ROSE2, INK, 11); rrect(c, -390, -190, 850, 130, 26); fillstroke(c, WHITE, INK, 11); rrect(c, -365, -280, 220, 110, 44); fillstroke(c, WHITE, INK, 10); c.restore(); baby(c, 590, 1540, 1.6, t, "smug", 0, "chill", True, -1.50); c.save(); c.translate(562, 1720); rrect(c, -40, -250, 500, 180, 48); fillstroke(c, ROSE, INK, 11); [c.rectangle(x, -62, 30, 72) or fillstroke(c, ROSE2, INK, 9) for x in (-360, 410)]; c.restore()
    for w, col in ((46, INK), (28, (0.98, 0.62, 0.62))): c.move_to(1100, 1130); c.curve_to(960, 1130 + 20 * math.sin(t * 3), 900, 1250, 830, 1350); c.curve_to(800, 1400, 780, 1450, 770, 1490); c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
    tag(c, "ROOM SERVICE", 820, 1190, ease_back((u - 0.5) / 0.3) if u > 0.5 else 0, 50, INK, GOLD, -0.05)
    if t > pay: k = ease_back((t - pay) / 0.25); c.save(); c.translate(770, 880); c.rotate(0.05); SC(c, k); rrect(c, -200, -140, 400, 280, 14); fillstroke(c, PAPER, INK, 10); text(c, "BILL", 0, -72, 62, INK); text(c, "PAID: $0", 0, 34, 76, RED); c.move_to(-150, 84); c.line_to(150, 84); stroke(c, (0.7, 0.66, 0.6), 7); c.restore()


def s_pool(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(POOL)]; d0 = ck.at([DRANK, 0]); hit = ck.times[DRANK][1] - 0.45; u = t - t0; q = ease_inout((u - 0.55) / 2.3); bg(c, (0.86, 0.95, 0.96), (0.86, 0.95, 0.96), False); cam(c, z=1.02 + 0.08 * ease_inout((t - d0 + 0.2) / 0.6), y=CY + 40, shake=kick(t, hit, 24), t=t)
    for x in range(-200, 1400, 120): c.move_to(x, -200); c.line_to(x, 1300)
    for y in range(-200, 1300, 120): c.move_to(-300, y); c.line_to(1400, y)
    c.set_source_rgba(0.55, 0.78, 0.82, 0.55); c.set_line_width(6); c.stroke(); rrect(c, 90, 730, 400, 150, 16); fillstroke(c, WHITE, INK, 10); text(c, "NO PEEING", 290, 796, 62, RED); text(c, "IN THE POOL", 290, 854, 50, INK); builder(c, 890, 1330, 1.75, "shocked" if u > 1.1 else "point", t, -1); c.rectangle(-300, 1300, 1700, 60); fillstroke(c, WHITE, INK, 10)
    c.rectangle(-300, 1360, 1700, 900); c.set_source_rgb(*TEAL); c.fill_preserve(); bx, by = 440, 1500 + 12 * math.sin(t * 2.4); g = cairo.RadialGradient(bx, by + 90, 10, bx, by + 90, 120 + 1000 * q); g.add_color_stop_rgba(0, *PEE, 0.95 * clamp(q * 5)); g.add_color_stop_rgba(0.55, *PEE, 0.85 * clamp(q * 5)); g.add_color_stop_rgba(1, *PEE, 0); c.set_source(g); c.fill()
    baby(c, bx, by + 170, 1.75, t, "bliss" if t < d0 else "smug", 0, "up" if t < d0 else "down", False, 0.05 * math.sin(t * 2)); c.save(); c.translate(bx, by + 40); c.scale(1, 0.36); c.arc(0, 0, 205, 0, math.pi); c.arc_negative(0, -30, 118, math.pi, 0); c.close_path(); c.restore(); fillstroke(c, RED, INK, 11)
    for i in range(-1, 2): a = math.pi / 2 + i * 0.62; c.move_to(bx + 122 * math.cos(a), by + 28 + 44 * math.sin(a)); c.line_to(bx + 200 * math.cos(a), by + 40 + 72 * math.sin(a)); stroke(c, WHITE, 26)
    for i in range(5): y = 1440 + 96 * i; c.move_to(-300, y); [c.line_to(x, y + 9 * math.sin(x * 0.022 + t * 3 + i)) for x in range(-300, 1420, 24) if True]; c.set_source_rgba(1, 1, 1, 0.45); c.set_line_width(8); c.stroke() if i > 1 else c.new_path()
    if t > d0 - 0.1:                                                       # the straw
        k = ease_back((t - d0 + 0.1) / 0.3); hx, hy = bx + 20, by + 170 - 1.75 * 188
        for w, col in ((34, INK), (20, WHITE)): c.move_to(hx, hy); c.line_to(hx + 190 * k, hy - 30 * k); c.line_to(hx + 270 * k, hy + 330 * k); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        for i in range(6): v = (t * 1.6 + i / 6) % 1; X, Y = (hx + 270 - 80 * v / 0.65, hy + 330 - 360 * v / 0.65) if v < 0.65 else (hx + 190 * (1 - (v - 0.65) / 0.35), hy - 30 * (1 - (v - 0.65) / 0.35)); c.arc(X, Y, 9, 0, 7); c.set_source_rgb(0.92, 0.72, 0.10); c.fill()
        speech(c, 200, 1130, "SLURP", ease_back((t - d0 - 0.25) / 0.25) if t > d0 + 0.25 else 0, (130, 90), 60)
    slam(c, "EVERY DAY", 640, 1010, 118, t, hit, r=-0.06)


def s_hair(c, ck, lips, t):
    t0, a0 = ck.scene_t[SHOTS.index(HAIR)][0], ck.at([ATE, 0]); d0, d1 = ck.times[HAIR]; u = t - t0; fall = clamp((t - a0) / 0.9); grow = 0.24 * ease_out((t - d0 - 0.2) / 0.3) + 0.76 * ease_inout((t - d0 - 0.6) / max(0.5, d1 - d0 - 0.9)); wallpaper(c, (0.80, 0.90, 0.88), (0.52, 0.66, 0.66)); cam(c, z=1.03 + 0.05 * ease_inout(u / 3), shake=3 * (0 < grow < 1), y=CY + 20, t=t); lines(c)
    rrect(c, 190, 770, 700, 800, 60); fillstroke(c, GOLD, INK, 12); rrect(c, 226, 806, 628, 728, 40); fillstroke(c, (0.90, 0.97, 1.0), INK, 8); c.move_to(300, 1010); c.line_to(460, 850); c.move_to(320, 1110); c.line_to(560, 860); stroke(c, WHITE, 18)
    baby(c, 540, 1740, 2.5, t, "shock" if t < a0 and grow > 0.1 else "smug" if t < a0 else "bliss", grow * (1 - fall), "up" if t < a0 else "down"); r = random.Random(6)
    if t > a0:                                                             # it all falls into the soup
        for i in range(60):
            a, v = r.uniform(0, 7), clamp((t - a0 - r.uniform(0, 0.55)) / 0.7); x0, y0 = 540 + 250 * math.cos(a) * r.uniform(0.6, 1), 1200 + 240 * math.sin(a); x = x0 + (540 + r.uniform(-150, 150) - x0) * v; y = y0 + (1660 - y0) * v * v
            if v < 1: c.move_to(x, y); c.line_to(x + 20 * math.cos(t * 5 + i), y + 20 * math.sin(t * 5 + i)); stroke(c, BROWN, 7)
        k = ease_back((t - a0 + 0.1) / 0.3); c.save(); c.translate(540, 1690 + 400 * (1 - k)); c.move_to(-235, -50); c.curve_to(-220, 110, 220, 110, 235, -50); c.close_path(); fillstroke(c, RED, INK, 12); c.save(); c.scale(1, 0.24); c.arc(0, -208, 235, 0, 7); c.restore(); fillstroke(c, (0.96, 0.84, 0.50), INK, 10)
        for i in range(int(26 * clamp((t - a0 - 0.3) / 0.8))): a = r.uniform(0, 7); q = r.uniform(0.2, 0.85); c.move_to(210 * q * math.cos(a) - 14, -50 + 48 * q * math.sin(a)); c.rel_curve_to(9, -9, 18, 9, 28, 0); stroke(c, BROWN, 6)
        text(c, "HAIR SOUP", 0, 44, 52, WHITE); c.restore(); sp = 0.5 + 0.5 * math.sin((t - a0) * 9); sx, sy = 700 - 120 * sp, 1600 - 270 * sp; c.move_to(sx + 150, sy + 60); c.line_to(sx + 26, sy); stroke(c, INK, 26); c.move_to(sx + 150, sy + 60); c.line_to(sx + 26, sy); stroke(c, (0.80, 0.84, 0.90), 12); c.save(); c.translate(sx, sy); c.scale(1.35, 0.85); c.arc(0, 0, 30, 0, 7); c.restore(); fillstroke(c, (0.80, 0.84, 0.90), INK, 9)


def s_kick(c, ck, lips, t):
    t0, b0 = ck.scene_t[SHOTS.index(KICKED)][0], ck.at([BONES, 0]); u = t - t0; pull = b0 + 1.35; wallpaper(c, (0.86, 0.62, 0.64), (0.58, 0.30, 0.38)); ks = [t0 + 0.35 + 0.42 * i for i in range(4)]; cam(c, z=1.03, shake=sum(kick(t, x, 22, 0.2) for x in ks) + kick(t, pull, 26), t=t); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)
    for i in range(5):                                                     # the building is held up by her bones
        y = 800 + 150 * i; gone = i == 2 and t > pull - 0.02
        if gone: rrect(c, 640, y - 46, 400, 92, 40); c.set_source_rgb(0.44, 0.20, 0.28); c.fill(); c.set_dash([18, 14]); rrect(c, 640, y - 46, 400, 92, 40); stroke(c, INK, 6); c.set_dash([])
        else: bone(c, 840, y, 1.0, 0.012 * math.sin(t * 50) * (t > b0 and i == 2) * 3)
    fl = max([math.exp(-max(0, t - x) * 9) * (t > x - 0.1) for x in ks] + [0]) if t < b0 else 0
    for i, x in enumerate(ks):
        if t > x and x < b0: px, py = 660 - 6 * i, 1160 + 90 * ((i * 2) % 3); burst(c, px, py, (t - x) / 0.35, 40, 150, 10, GOLD, 11); [c.move_to(px, py) or c.line_to(px + 70 * math.cos(a), py + 60 * math.sin(a)) for a in (0.3, 1.5, 2.6, 4.0, 5.2)]; stroke(c, INK, 7)
    if t < b0: baby(c, 330 + 60 * fl, 1700 - 90 * fl, 2.0, t, "angry", 0, "up", True, -0.55 * fl, (1, 0)); c.move_to(400 + 60 * fl, 1560 - 90 * fl); c.line_to(480 + 150 * fl, 1540 - 170 * fl); stroke(c, INK, 24) if fl > 0.15 else c.new_path()
    else:
        k = clamp((t - pull) / 0.25); w = 6 * math.sin(t * 46) * (b0 + 0.3 < t < pull); bx = 330 - 60 * k; baby(c, bx + w, 1740, 2.0, t, "angry" if t < pull else "smug", 0, "front", True, -0.18 * (t < pull)); (bone(c, bx + 270, 1500, 0.72, -0.35) if t > pull else None)
        if b0 + 0.2 < t < pull: c.move_to(bx + 208 + w, 1520); c.line_to(660, 1110); stroke(c, INK, 13); c.move_to(bx + 208 + w, 1520); c.line_to(660, 1110); stroke(c, GOLD, 5)
        tag(c, "MOM'S CALCIUM", 755, 1620, ease_back((t - pull - 0.1) / 0.25) if t > pull + 0.1 else 0, 52, INK, GOLD, -0.04)


def bone(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-140, -26); c.curve_to(-160, -78, -226, -50, -200, 0); c.curve_to(-226, 50, -160, 78, -140, 26); c.line_to(140, 26); c.curve_to(160, 78, 226, 50, 200, 0); c.curve_to(226, -50, 160, -78, 140, -26); c.close_path(); fillstroke(c, (0.99, 0.97, 0.90), INK, 11); c.restore()


def s_left(c, ck, lips, t):
    t0, p0 = ck.scene_t[SHOTS.index(LEFT)][0], ck.at([POOP, 0]); u = t - t0; land = p0 + 0.35; hit = ck.times[POOP][1] - 0.5; wallpaper(c); cam(c, z=1.03 + 0.05 * ease_inout((t - p0) / 0.6), y=CY + 30 * ease_inout((t - p0) / 0.6), shake=kick(t, t0 + 1.0, 18) + kick(t, land, 26), t=t); lines(c)
    op = ease_inout(u / 0.35) * (1 - ease_in((u - 0.85) / 0.15)); rrect(c, 350, 740, 380, 820, 14); fillstroke(c, (1.0, 0.96, 0.76), INK, 13); q = ease_inout((u - 0.15) / 0.75)
    if u < 1.0: c.save(); c.rectangle(357, 748, 366, 806); c.clip(); baby(c, 540, 1560 - 60 * q, 1.35 - 0.7 * q, t, "smug", 0, "up"); c.restore()
    w = 366 * (1 - 0.92 * op); c.rectangle(357, 748, max(w, 6), 806); fillstroke(c, ROSE2, INK, 9); w > 300 and (c.arc(680, 1170, 18, 0, 7), fillstroke(c, GOLD, INK, 7)); (rrect(c, 380, 640, 320, 86, 12), fillstroke(c, (0.22, 0.56, 0.34), INK, 10), text(c, "CHECKOUT", 540, 702, 54, WHITE)) if t < p0 - 0.05 else None
    builder(c, 160, 1770, 1.9, "deadpan" if t < land else "shocked", t)
    if t > p0:                                                             # a parting gift
        y = 1740 - 1100 * (1 - ease_in((t - p0) / 0.35)); sq = 1 + 0.25 * math.exp(-max(0, t - land) * 7) * math.cos((t - land) * 24) * (t > land); c.save(); c.translate(650, y); c.scale(1.35 * sq, 1.35 / sq); G = (0.22, 0.27, 0.16)
        for ww, yy, hh in ((190, 0, 92), (140, -78, 82), (86, -146, 72)): c.save(); c.translate(0, yy - hh / 2); c.scale(ww, hh * 0.62); c.arc(0, 0, 1, 0, 7); c.restore(); fillstroke(c, G, INK, 9)
        c.move_to(-46, -200); c.curve_to(-40, -250, 20, -240, 14, -282); c.curve_to(50, -250, 50, -220, 44, -196); c.close_path(); fillstroke(c, G, INK, 9); r = random.Random(2)
        for i in range(24): a = r.uniform(-150, 150); b = r.uniform(-150, -10); abs(a) < 180 + b * 0.75 and (c.move_to(a, b), c.rel_curve_to(8, -14, 14, 6, 22, -8))
        stroke(c, BROWN, 6)
        for d in (-1, 1): c.arc(d * 40, -92, 21, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 40, -90, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.arc(0, -60, 28, 0.1 * math.pi, 0.9 * math.pi); stroke(c, WHITE, 8); c.restore(); puff(c, 650, 1750, (t - land) / 0.5, 1.8, 11, 4)
        for i in range(3): x = 530 + 120 * i; v = (t * 0.6 + i / 3) % 1; c.move_to(x, 1330 - 120 * v); c.curve_to(x + 30, 1290 - 120 * v, x - 30, 1250 - 120 * v, x, 1210 - 120 * v); c.set_source_rgba(0.45, 0.60, 0.25, 0.8 * math.sin(math.pi * v) * (t > land)); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        tag(c, "PEE + HAIR + MORE", 690, 1130, ease_back((t - hit) / 0.25) if t > hit else 0, 56, RED, r=-0.04)


def s_stars(c, ck, lips, t):
    t0, c0 = ck.scene_t[SHOTS.index(STARS)][0], ck.at([CALL, 0]); d0, d1 = ck.times[STARS]; u = t - t0; pops = [d0 + (d1 - d0) * (0.35 + 0.13 * i) for i in range(5)]; n = sum(t > p for p in pops); wallpaper(c, (1.0, 0.90, 0.78), (0.86, 0.56, 0.50)); cam(c, z=1.02 + 0.06 * ease_inout(u / 4), shake=sum(kick(t, p, 8, 0.15) for p in pops), t=t)
    for i in range(12): a = i * math.pi / 6 + t * 0.25; c.move_to(CX, 1300); c.line_to(CX + 1800 * math.cos(a), 1300 + 1800 * math.sin(a)); c.line_to(CX + 1800 * math.cos(a + 0.26), 1300 + 1800 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.32); c.fill()
    c.save(); c.translate(540, 840); c.rotate(-0.02); rrect(c, -410, -150, 820, 300, 18); fillstroke(c, PAPER, INK, 11); text(c, "MOM'S REVIEW", 0, -62, 78, INK); stars(c, 0, 58, 64, n, pops, t); c.restore()
    character(c, "girl", 380, 1800, 2.35, "shrug" if False else "wave", t, 1, t % 3 < 0.1); baby(c, 640, 1650 + 6 * math.sin(t * 3), 1.32, t, "bliss", 0, "up" if t > pops[4] else "hips"); c.move_to(390, 1800 - 150 * 2.35); c.curve_to(520, 1530, 575, 1600, 640, 1618); stroke(c, INK, 15)
    for i in range(7):
        v = (t * 0.4 + i / 7) % 1; x, y = 560 + 60 * math.sin(i * 2.4 + t) + (i - 3) * 85, 1420 - 340 * v; k = 0.36 * math.sin(math.pi * v)
        if n >= 5 and k > 0.02: c.save(); c.translate(x, y); c.scale(k, k); c.move_to(0, 70); c.curve_to(-90, 10, -80, -70, -35, -70); c.curve_to(-15, -70, 0, -55, 0, -40); c.curve_to(0, -55, 15, -70, 35, -70); c.curve_to(80, -70, 90, 10, 0, 70); c.set_source_rgb(*RED); c.fill(); c.restore()
    if t > c0 - 0.05:                                                      # ring ring
        k = ease_back((t - c0 + 0.05) / 0.3); c.save(); c.translate(925, 1225); c.rotate(0.07 * math.sin(t * 60) * (math.sin(t * 9) > -0.2) + 0.05); SC(c, 0.78 * k); rrect(c, -145, -250, 290, 500, 42); fillstroke(c, (0.14, 0.14, 0.18), INK, 11); rrect(c, -124, -222, 248, 444, 24); fillstroke(c, (0.30, 0.62, 0.94), INK, 5); c.arc(0, -96, 62, 0, 7); fillstroke(c, WHITE, INK, 7); [c.arc(d * 20, -104, 6, 0, 7) or c.fill() for d in (-1, 1)]; c.arc(0, -86, 22, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6); text(c, "MOM", 0, 42, 78, WHITE); c.arc(0, 136, 46, 0, 7); fillstroke(c, (0.24, 0.74, 0.38), INK, 7); text(c, "CALL", 0, 149, 32, WHITE); c.restore()


DRAW = [s_worst, s_nine, s_pool, s_hair, s_kick, s_left, s_stars]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"stampr": 0.3, "fill": 1.6, "slurp": 1.3, "sprout": 0.8, "rustle": 0.9, "kickw": 0.22, "strain": 0.9, "door": 0.3, "splat": 0.4, "twink": 0.35, "ring": 1.0, "snap": 0.15, "bell2": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; n0, n1 = ck.times[NINE]; s0, s1 = ck.times[STARS]
    ev = [(0.0, "stampr"), (at(YOU, 0.03), "bell2"), (S(NINE) + 0.5, "pop"), (n0 + (n1 - n0) * 0.66, "ding"), (S(POOL) + 0.6, "fill"), (at(DRANK, 0.15), "slurp"), (E(DRANK) - 0.42, "thud"), (S(HAIR) + 0.35, "sprout"), (at(ATE, 0.1), "rustle")]
    ev += [(S(KICKED) + 0.35 + 0.42 * i, "kickw") for i in range(4) if S(KICKED) + 0.35 + 0.42 * i < at(BONES)] + [(at(BONES, 0.35), "strain"), (at(BONES, 1.35), "snap"), (S(LEFT) + 0.98, "door"), (at(POOP, 0.35), "splat"), (E(POOP) - 0.48, "pop")]
    ev += [(s0 + (s1 - s0) * (0.35 + 0.13 * i), "twink") for i in range(5)] + [(at(CALL, 0.45), "ring")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "stampr": return 0.28 * S(110) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 40)
    if kind == "bell2": return 0.09 * (S(1568) + 0.5 * S(3136)) * np.exp(-t * 6)
    if kind == "fill": return 0.08 * lo(3) * fade * (0.7 + 0.3 * S(13)) + 0.04 * S(300 + 260 * t / d) * fade
    if kind == "slurp": return 0.13 * lo(5) * fade * (0.5 + 0.5 * np.sign(S(24))) + 0.05 * S(260 + 420 * (t / d) ** 2) * fade
    if kind == "sprout": return 0.08 * S(300 + 900 * t / d) * (0.5 + 0.5 * np.sign(S(26))) * fade
    if kind == "rustle": return 0.10 * (nz - lo(4)) * fade * (0.6 + 0.4 * S(9))
    if kind == "kickw": return 0.34 * S(85) * np.exp(-t * 26) + 0.16 * lo(8) * np.exp(-t * 34)
    if kind == "strain": return 0.08 * S(190 + 130 * t / d + 14 * S(19)) * np.minimum(1, t * 8) * np.minimum(1, (d - t) * 12)
    if kind == "snap": return 0.26 * lo(2) * np.exp(-t * 75) + 0.16 * S(620) * np.exp(-t * 60)
    if kind == "door": return 0.34 * S(70) * np.exp(-t * 20) + 0.20 * lo(6) * np.exp(-t * 32)
    if kind == "splat": return 0.24 * lo(7) * np.exp(-t * 17) + 0.15 * S(230 - 340 * t) * np.exp(-t * 15)
    if kind == "twink": return 0.09 * (S(1319) + 0.6 * S(1976)) * np.exp(-t * 12)
    return 0.06 * (S(1400) + S(1760)) * (0.5 + 0.5 * np.sign(S(20))) * ((t % 0.55) < 0.38) * np.minimum(1, (d - t) * 8)
