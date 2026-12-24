"""145 "The 30 year old newborn": hand-animated Reel. An embryo with a face waits in a freezer while the world changes."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.guest import baby
from films.space import oval, heart, hearts

# beats (briefs/145_thirty_year_old_newborn.json)
NEWBORN, MADE, FREEZER, PAUSE, WORLD, TODDLER, SISTER, PLAY, UNCLE, BDAY = range(10)
SHOTS = [NEWBORN, MADE, FREEZER, WORLD, TODDLER, SISTER, PLAY, UNCLE]
CELL, CELL2, ICE, STEEL, STEEL2, LAB, LABF, CAKE = (1.0, 0.80, 0.74), (1.0, 0.70, 0.66), (0.72, 0.90, 1.0), (0.80, 0.84, 0.90), (0.62, 0.68, 0.77), (0.84, 0.94, 0.90), (0.60, 0.76, 0.72), (1.0, 0.86, 0.88)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def embryo(c, x, y, s, t, mood="happy", ice=0.0, r=0.0):
    """A little ball of cells with a face. (x, y) = centre."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); w = 0 if ice > 0.5 else 5 * math.sin(t * 5)
    c.arc(0, 0, 132, 0, 7); c.set_source_rgba(1, 1, 1, 0.55); c.fill_preserve(); stroke(c, INK, 8)
    for i in range(7): a = i * 2 * math.pi / 7 + 0.2; c.arc((66 + w) * math.cos(a), (66 + w) * math.sin(a), 47, 0, 7); fillstroke(c, CELL2 if i % 2 else CELL, INK, 7)
    c.arc(0, 0, 66, 0, 7); fillstroke(c, CELL, INK, 7)
    for d in (-1, 1):
        if mood == "sleep": c.arc(d * 25, -6, 13, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
        elif mood == "happy": c.arc(d * 25, -2, 13, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 6)
        else: c.arc(d * 25, -8, 18, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(d * 25, -8, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "shock": c.arc(0, 28, 12, 0, 7); c.set_source_rgb(*INK); c.fill()
    elif mood == "sleep": c.move_to(-10, 26); c.line_to(10, 26); stroke(c, INK, 6)
    else: c.arc(0, 14, 20, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
    if ice > 0: rrect(c, -158, -158, 316, 316, 34); c.set_source_rgba(*ICE, 0.60 * ice); c.fill_preserve(); c.set_source_rgba(*INK, ice); c.set_line_width(10); c.stroke(); [(c.move_to(q, -124), c.line_to(q - 42, -58)) for q in (-92, -58, 122)]; c.set_source_rgba(1, 1, 1, 0.95 * ice); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


def zzz(c, x, y, t):
    for i in range(3): v = (t * 0.45 + i / 3) % 1; text(c, "Z", x + 70 * v + 12 * math.sin(t * 2 + i), y - 170 * v, 44 + 46 * v, (0.24, 0.42, 0.70)) if 0.06 < v < 0.94 else None


def tank(c, x, y, s, t, window=True, lid=0.0):
    """Liquid nitrogen tank. (x, y) = foot centre."""
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -210, -560, 420, 560, 90); fillstroke(c, STEEL, INK, 13); c.move_to(-150, -470); c.line_to(-150, -110); stroke(c, WHITE, 20); c.move_to(-208, -90); c.line_to(208, -90); stroke(c, STEEL2, 14)
    rrect(c, -92, -640, 184, 96, 14); fillstroke(c, STEEL2, INK, 12); c.save(); c.translate(100, -640); c.rotate(-1.9 * lid if False else 1.5 * lid); rrect(c, -210, -46, 220, 52, 20); fillstroke(c, (0.30, 0.52, 0.80), INK, 11); c.restore()
    if window: c.arc(20, -300, 150, 0, 7); fillstroke(c, (0.86, 0.95, 1.0), INK, 13)
    c.restore()


def fog(c, x, y, t, n=9, spread=420):
    for i in range(n): v = (t * 0.22 + i / n) % 1; c.arc(x + spread * (((i * 0.618) % 1) - 0.5) * (0.4 + 1.2 * v), y - 30 * math.sin(i + t), 46 + 60 * v, 0, 7); c.set_source_rgba(1, 1, 1, 0.60 * math.sin(math.pi * v)); c.fill()


def cake(c, x, y, s, t, label="30", lit=True):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -170, -150, 340, 150, 22); fillstroke(c, CAKE, INK, 11); c.move_to(-170, -110); [c.curve_to(-170 + 68 * i, -60, -102 + 68 * i, -60, -102 + 68 * i, -110) for i in range(5)]; c.line_to(170, -150); c.line_to(-170, -150); c.close_path(); fillstroke(c, WHITE, INK, 9)
    text(c, label, 0, -165, 150, RED, outline=16)
    if lit:
        for d in (-1, 1): c.save(); c.translate(d * 46, -300); c.scale(1, 1.3 + 0.2 * math.sin(t * 19 + d)); c.move_to(0, -34); c.curve_to(24, -4, 18, 20, 0, 20); c.curve_to(-18, 20, -24, -4, 0, -34); c.restore(); fillstroke(c, GOLD, INK, 6)
    c.restore()


def device(c, k, x, y, s, r):
    """0 floppy, 1 CRT computer, 2 CD, 3 flip phone, 4 music player, 5 smartphone, 6 robot."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    if k == 0: rrect(c, -80, -80, 160, 160, 10); fillstroke(c, (0.24, 0.30, 0.48), INK, 9); c.rectangle(-44, -80, 88, 58); fillstroke(c, STEEL, INK, 7); c.rectangle(-54, 4, 108, 76); fillstroke(c, WHITE, INK, 7)
    elif k == 1: rrect(c, -110, -100, 220, 170, 16); fillstroke(c, (0.90, 0.86, 0.74), INK, 10); rrect(c, -86, -78, 172, 116, 12); fillstroke(c, (0.10, 0.30, 0.24), INK, 7); text(c, ":)", 0, 6, 64, (0.40, 0.95, 0.55)); rrect(c, -90, 74, 180, 32, 8); fillstroke(c, (0.80, 0.76, 0.64), INK, 8)
    elif k == 2: c.arc(0, 0, 92, 0, 7); fillstroke(c, (0.84, 0.88, 0.97), INK, 9); c.move_to(0, 0); c.arc(0, 0, 80, 0.3, 0.8); c.close_path(); c.set_source_rgb(0.96, 0.78, 0.92); c.fill(); c.arc(0, 0, 26, 0, 7); fillstroke(c, WHITE, INK, 8)
    elif k == 3: rrect(c, -52, -128, 104, 120, 18); fillstroke(c, PINK, INK, 9); c.rectangle(-32, -108, 64, 70); fillstroke(c, (0.80, 0.94, 0.98), INK, 6); rrect(c, -52, 0, 104, 128, 18); fillstroke(c, PINK, INK, 9); [c.arc(-26 + 26 * (i % 3), 34 + 28 * (i // 3), 8, 0, 7) or fillstroke(c, WHITE, INK, 3) for i in range(9)]
    elif k == 4: rrect(c, -66, -112, 132, 224, 22); fillstroke(c, WHITE, INK, 9); c.rectangle(-44, -90, 88, 66); fillstroke(c, (0.70, 0.88, 0.74), INK, 6); c.arc(0, 46, 44, 0, 7); fillstroke(c, STEEL, INK, 7); c.arc(0, 46, 14, 0, 7); fillstroke(c, WHITE, INK, 5)
    elif k == 5: rrect(c, -66, -124, 132, 248, 24); fillstroke(c, (0.12, 0.12, 0.17), INK, 9); rrect(c, -52, -106, 104, 212, 12); fillstroke(c, (0.42, 0.66, 0.98), INK, 4); [(rrect(c, -40 + 44 * (i % 2), -86 + 48 * (i // 2), 36, 36, 9), fillstroke(c, (RED, GOLD, WHITE, PINK, (0.5, 0.85, 0.5), WHITE)[i], INK, 3)) for i in range(6)]
    else: c.move_to(0, -84); c.line_to(0, -120); stroke(c, INK, 9); c.arc(0, -128, 14, 0, 7); fillstroke(c, RED, INK, 6); rrect(c, -88, -84, 176, 132, 28); fillstroke(c, STEEL, INK, 10); [c.arc(d * 36, -26, 19, 0, 7) or fillstroke(c, (0.40, 0.90, 0.98), INK, 6) for d in (-1, 1)]; c.move_to(-30, 20); c.line_to(30, 20); stroke(c, INK, 8); rrect(c, -56, 54, 112, 66, 14); fillstroke(c, STEEL2, INK, 9)
    c.restore()


# ------------------------------------------------------------------ shots
def s_newborn(c, ck, lips, t):
    hit = ck.times[NEWBORN][1] - 0.62; bg(c, (1.0, 0.87, 0.72), (0.92, 0.62, 0.46), False); cam(c, z=1.02 + 0.03 * clamp(t / 3) + 0.02 * (t > hit), shake=kick(t, 0.05, 12) + kick(t, hit, 26), t=t)
    for i in range(12): a = i * math.pi / 6 + t * 0.2; c.move_to(CX, 1250); c.line_to(CX + 1800 * math.cos(a), 1250 + 1800 * math.sin(a)); c.line_to(CX + 1800 * math.cos(a + 0.26), 1250 + 1800 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.30); c.fill()
    for i in range(5): c.save(); c.translate(100 + 220 * i, 690); c.rotate(0.12 * math.sin(t * 2 + i)); c.move_to(-60, 0); c.line_to(60, 0); c.line_to(0, 96); c.close_path(); fillstroke(c, (RED, BLUE, GOLD, PINK, (0.5, 0.8, 0.5))[i], INK, 8); c.restore()
    baby(c, 370, 1730 + 5 * abs(math.sin(t * 5)), 2.35, t, "smug", 0, "hips"); cake(c, 800, 1740, 1.15, t)
    c.save(); c.translate(785, 960); c.rotate(0.05); k = ease_back((t + 0.3) / 0.4); SC(c, max(0.7, k)); rrect(c, -220, -130, 440, 260, 20); fillstroke(c, PAPER, INK, 11); text(c, "BORN: 2025", 0, -34, 64, INK); text(c, "AGE: 30", 0, 76, 92, RED) if t > hit else text(c, "AGE: ...", 0, 76, 92, INK); c.restore()
    if t > hit: burst(c, 800, 960, (t - hit) / 0.4, 240, 420, 16, RED, 13)


def s_made(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(MADE)][0]; d0, d1 = ck.times[MADE]; y94 = d0 + (d1 - d0) * 0.55; bg(c, LAB, LABF); cam(c, z=1.03 + 0.04 * ease_inout((t - t0) / 2), shake=kick(t, y94, 20), t=t); u = t - t0
    rrect(c, 60, 700, 330, 330, 18); fillstroke(c, WHITE, INK, 11); rrect(c, 60, 700, 330, 86, 18); fillstroke(c, RED, INK, 11); text(c, "MAY", 225, 762, 60, WHITE)
    if t > y94: p = 1 + 0.5 * math.exp(-(t - y94) * 9); c.save(); c.translate(225, 905); c.scale(p, p); text(c, "1994", 0, 40, 124, INK); c.restore()
    else: text(c, "????", 225, 945, 110, (0.7, 0.7, 0.7))
    device(c, 1, 820, 1420, 1.25, 0); rrect(c, 420, 1560, 760, 60, 10); fillstroke(c, (0.80, 0.62, 0.44), INK, 11); c.rectangle(1010, 1620, 40, 260); fillstroke(c, (0.80, 0.62, 0.44), INK, 9); c.rectangle(470, 1620, 40, 260); fillstroke(c, (0.80, 0.62, 0.44), INK, 9)
    character(c, "doc", 220, 1800, 2.1, "point", t, 1, t % 3 < 0.1, lips.level(t)); k = ease_back((u - 0.35) / 0.35) if u > 0.35 else 0
    c.save(); c.translate(670, 1000); c.arc(0, 0, 250, 0, 7); fillstroke(c, (0.93, 0.98, 1.0), INK, 13); c.arc(0, 0, 222, 0, 7); stroke(c, (0.70, 0.84, 0.90), 8); c.move_to(186, 186); c.line_to(330, 330); stroke(c, INK, 44); c.move_to(186, 186); c.line_to(330, 330); stroke(c, GOLD, 24); c.restore()
    embryo(c, 670, 1000 + 8 * math.sin(t * 3), 1.3 * k, t, "happy", 0, 0.08 * math.sin(t * 2)); tag(c, "HIM", 860, 780, ease_back((u - 0.9) / 0.3) if u > 0.9 else 0, 76, INK, GOLD, 0.08)


def s_freezer(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(FREEZER)][0]; d0, d1 = ck.times[FREEZER]; p0 = ck.at([PAUSE, 0]); p1 = ck.times[PAUSE][1] - 0.45; dr = ease_in((t - t0 - 0.5) / 0.45); fz = clamp((t - t0 - 1.0) / 0.3); tt = min(t, p1); bg(c, (0.70, 0.82, 0.94), (0.52, 0.64, 0.80)); cam(c, z=1.02 + 0.03 * ease_inout((t - p0) / 0.6), y=CY + 40, shake=kick(t, t0 + 0.98, 20) + kick(t, p1, 18), t=t)
    r = random.Random(2)
    for i in range(30): x, y = r.uniform(0, 1080), (r.uniform(0, 1300) + 120 * tt) % 1300 + 640; c.arc(x + 14 * math.sin(tt * 2 + i), y, r.uniform(4, 10), 0, 7); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    tank(c, 640, 1780, 1.28, t, True, 1 - ease_inout((t - t0 - 0.85) / 0.25)); wx, wy = 640 + 20 * 1.28, 1780 - 300 * 1.28
    if dr < 1: embryo(c, 625, 760 + 260 * dr, 0.62, t, "shock", 0, 3 * dr)
    else: embryo(c, wx, wy, 1.02, tt, "shock" if fz < 0.6 else "sleep", fz, 0.05 * math.sin(tt * 1.4)); (zzz(c, wx + 130, wy - 120, tt) if t > p0 else None)
    fog(c, 640, 1790, tt, 10, 700); c.save(); c.translate(190, 1500); rrect(c, -46, -720, 92, 760, 46); fillstroke(c, WHITE, INK, 11); q = ease_inout((t - t0 - 0.8) / max(0.5, d1 - t0 - 1.0)); hh = 600 * (1 - 0.94 * q); rrect(c, -20, -40 - hh, 40, hh + 60, 20); c.set_source_rgb(*(RED if q < 0.5 else (0.26, 0.48, 0.90))); c.fill(); c.arc(0, 40, 74, 0, 7); fillstroke(c, RED if q < 0.5 else (0.26, 0.48, 0.90), INK, 11); [(c.move_to(50, -640 + 80 * i), c.line_to(78, -640 + 80 * i)) for i in range(8)]; stroke(c, INK, 7); c.restore()
    n = int(37 - 233 * q); rrect(c, 50, 1660, 320, 130, 20); fillstroke(c, (0.12, 0.16, 0.30), INK, 11); text(c, f"{n}°C", 210, 1754, 82, (0.55, 0.90, 1.0))
    if t > p1: k = ease_back((t - p1) / 0.25); c.save(); c.translate(540, 1240); SC(c, k); c.arc(0, 0, 210, 0, 7); c.set_source_rgba(0.08, 0.08, 0.14, 0.80); c.fill(); [(rrect(c, d * 62 - 34, -105, 68, 210, 12), c.set_source_rgb(1, 1, 1), c.fill()) for d in (-1, 1)]; c.restore()


def s_world(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(WORLD)]; u = clamp((t - t0 - 0.1) / max(0.5, e - t0 - 0.5)); g = 2 * math.pi * u; bg(c, (0.98, 0.88, 0.62), (0.78, 0.60, 0.42)); cam(c, z=1.03, shake=3, t=t)
    for i in range(7):
        v = (u * 8.6 - i) / 2.6
        if 0 < v < 1: a = -math.pi * (1 - v); device(c, i, 540 + 620 * math.cos(a) * -1 * (1 if True else 1), 1390 + 520 * math.sin(a), 1.25, 0.6 * (v - 0.5))
    y = 1994 + int(31 * u); rrect(c, 300, 1230 - 45, 480, 0.1, 1); c.new_path()
    tank(c, 540, 1810, 0.98, t, True, 0); embryo(c, 560, 1810 - 294, 0.78, t, "sleep", 1.0, 0); zzz(c, 640, 1400, t); c.save(); c.translate(540, 1140); p = 1 + 0.05 * abs(math.sin(u * 31 * math.pi)); c.scale(p, p); rrect(c, -190, -78, 380, 156, 24); fillstroke(c, (0.12, 0.12, 0.17), INK, 11); text(c, str(y), 0, 48, 136, GOLD); c.restore()


def s_toddler(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(TODDLER)][0]; d0, d1 = ck.times[TODDLER]; hit = d0 + (d1 - d0) * 0.66; u = t - t0; bg(c, (0.76, 0.90, 0.98), (0.56, 0.78, 0.48)); z = ease_inout((t - hit + 0.15) / 0.4); cam(c, x=540 - 20 * z, y=CY + 60 * z, z=1.03 + 0.10 * z, shake=kick(t, hit, 22), t=t); c.arc(890, 760, 74, 0, 7); fillstroke(c, GOLD, INK, 9)
    k = ease_back((u - 0.1) / 0.3) if u > 0.1 else 0; c.save(); c.translate(560, 1690); c.rotate(0.05 * math.sin(t * 5))
    [(c.arc(q, 0, rr, 0, 7), fillstroke(c, WHITE, INK, 13), [(c.move_to(q, 0), c.line_to(q + rr * math.cos(a + t * 4), rr * math.sin(a + t * 4))) for a in (0, 2.09, 4.19)], stroke(c, INK, 6)) for q, rr in ((170, 100), (-150, 66))]
    c.move_to(-150, 0); c.line_to(-60, -110); c.line_to(120, -130); c.move_to(170, 0); c.line_to(116, -210); c.line_to(60, -226); stroke(c, INK, 34); c.move_to(-150, 0); c.line_to(-60, -110); c.line_to(120, -130); c.move_to(170, 0); c.line_to(116, -210); c.line_to(60, -226); stroke(c, RED, 18); character(c, "girl", -40, 20, 1.75, "wave", t, 1, t % 2.6 < 0.1); c.restore()
    c.move_to(690, 1330); c.curve_to(740, 1200, 780, 1150, 800, 1040); stroke(c, INK, 6); oval(c, 806, 950, 84, 100); fillstroke(c, PINK, INK, 10); c.arc(784, 920, 16, 0, 7); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    tag(c, "HIS FUTURE MOM", 400, 880, ease_back((u - 0.35) / 0.3) if u > 0.35 else 0, 66, INK, WHITE, -0.04); c.move_to(400, 945); c.curve_to(400, 1010, 420, 1060, 470, 1120); c.move_to(470, 1120); c.line_to(466, 1068); c.move_to(470, 1120); c.line_to(420, 1104); (stroke(c, INK, 11) if u > 0.6 and t < hit else c.new_path()); slam(c, "TODDLER", 330, 1140, 104, t, hit, r=-0.08)


def s_sister(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SISTER)][0]; d0, d1 = ck.times[SISTER]; F = lambda f: d0 + (d1 - d0) * f; g0, kid = F(0.42), F(0.82); bg(c, (0.95, 0.86, 0.95), (0.72, 0.58, 0.76)); cam(c, z=1.03, shake=kick(t, kid, 16), t=t); u = t - t0
    rrect(c, 110, 760, 860, 260, 30); fillstroke(c, STEEL, INK, 12); text(c, "SAME BATCH", 540, 735, 60, INK)
    for i in range(4): x = 230 + 206 * i; c.arc(x, 890, 88, 0, 7); fillstroke(c, (0.92, 0.97, 1.0), INK, 9); (embryo(c, x, 890, 0.56, t, "sleep", 1.0, 0) if i != 1 or t < g0 - 0.35 else None)
    tag(c, "HIM", 848, 1070, 1, 50, INK, GOLD, 0.04); q = clamp((t - g0 + 0.35) / 0.35)
    if 0 < q < 1: embryo(c, 436 - 0 * q, 890 + 640 * ease_in(q), 0.56, t, "happy", 0, 2 * q)
    if q >= 1:
        gr = ease_inout((t - g0) / max(0.4, kid - g0 - 0.25)); s = 0.75 + 1.65 * gr; character(c, "girl", 430, 1790, s, "wave", t, 1, t % 2.7 < 0.1); puff(c, 430, 1740, (t - g0) / 0.5, 1.6, 9, 3); tag(c, f"AGE {int(30 * gr)}", 170, 1420, 1, 58, INK, WHITE, -0.05); text(c, "HIS SISTER", 200, 1530, 50, INK)
    if t > kid: k = ease_back((t - kid) / 0.3); character(c, "girl", 800, 1790, 1.45 * k + 0.01, "wave", t + 1, -1, t % 2.2 < 0.1); tag(c, "HER KID", 800, 1330, k, 58, RED, WHITE, 0.05)


def s_play(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(PLAY)][0]; d0, d1 = ck.times[PLAY]; press = d1 - 0.42; bg(c, (0.70, 0.82, 0.94), (0.52, 0.64, 0.80)); cam(c, z=1.03 + 0.05 * (t > press), shake=kick(t, press, 30), t=t); rrect(c, 330, 690, 420, 150, 24); fillstroke(c, (0.12, 0.12, 0.17), INK, 11); text(c, "2025", 540, 812, 130, GOLD)
    v = t - press; dn = clamp((t - press + 0.10) / 0.10) * (1 - 0.6 * ease_out((v - 0.05) / 0.2))
    if v < 0: embryo(c, 540, 1130, 1.45, t, "sleep", 1.0, 0.04 * math.sin(t * 40) * (t > press - 0.3)); zzz(c, 700, 960, t)
    else:
        embryo(c, 540, 1130 - 70 * abs(math.sin(v * 7)), 1.5, t, "happy", 0, 0.12 * math.sin(t * 7)); burst(c, 540, 1130, v / 0.45, 190, 460, 18, WHITE, 16); r = random.Random(4)
        for i in range(14): a = r.uniform(0, 6.28); d = 200 + 900 * v * r.uniform(0.5, 1); c.save(); c.translate(540 + d * math.cos(a), 1130 + d * math.sin(a) + 700 * v * v); c.rotate(i + 6 * v); c.move_to(-34, 20); c.line_to(6, -36); c.line_to(36, 26); c.close_path(); c.restore(); fillstroke(c, ICE, INK, 7)
    c.save(); c.translate(540, 1660 + 26 * dn); oval(c, 0, 60 - 26 * dn, 250, 118); fillstroke(c, STEEL2, INK, 12); oval(c, 0, 0, 205, 96); fillstroke(c, (0.30, 0.76, 0.42), INK, 12); c.move_to(-46, -50); c.line_to(72, 0); c.line_to(-46, 50); c.close_path(); fillstroke(c, WHITE, INK, 8); c.restore()
    h = ease_inout((t - t0 - 0.3) / 0.5); hx, hy = 1180 - 380 * h, 1500 + 40 * dn; c.move_to(1300, 1360); c.line_to(hx, hy); stroke(c, INK, 40); c.move_to(hx, hy); c.line_to(hx - 80, hy + 74); stroke(c, INK, 28)


def s_uncle(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(UNCLE)][0]; d0, d1 = ck.times[UNCLE]; un = d0 + (d1 - d0) * 0.40; b0 = ck.at([BDAY, 0]); u = t - t0; bg(c, (1.0, 0.87, 0.72), (0.92, 0.62, 0.46)); z = ease_inout((t - b0 + 0.1) / 0.4); cam(c, z=1.03 + 0.03 * z, shake=kick(t, un, 18) + kick(t, b0 + 0.1, 16), t=t)
    for i in range(5): c.save(); c.translate(100 + 220 * i, 690); c.rotate(0.12 * math.sin(t * 2 + i)); c.move_to(-60, 0); c.line_to(60, 0); c.line_to(0, 96); c.close_path(); fillstroke(c, (RED, BLUE, GOLD, PINK, (0.5, 0.8, 0.5))[i], INK, 8); c.restore()
    character(c, "girl", 800, 1800, 2.55, "wave", t, -1, t % 2.6 < 0.1); baby(c, 330, 1800, 1.55, t, "smug" if t < b0 else "bliss", 0, "hips" if t < b0 else "up")
    c.save(); c.translate(330, 1800 - 1.55 * 232 + 62); c.scale(1.4, 1.4); [(c.move_to(0, -6), c.curve_to(d * 14, -20, d * 40, -14, d * 58, -26), c.curve_to(d * 52, 8, d * 22, 16, 0, 5), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(0.62, 0.62, 0.66); c.fill(); c.restore()
    tag(c, "AGE 10", 850, 1035, 1 if u > 0.2 else 0, 54, INK, WHITE, 0.04) if t < b0 else None; speech(c, 610, 860, "HI, UNCLE!", ease_back((t - un) / 0.25) if un < t < b0 else 0, (110, 260), 74)
    if t > b0:
        k = ease_back((t - b0) / 0.3); cake(c, 545, 1840, 1.05 * k + 0.01, t); c.save(); c.translate(540, 930); c.rotate(-0.04); SC(c, k); rrect(c, -400, -84, 800, 168, 24); fillstroke(c, WHITE, INK, 11); text(c, "0 YEARS OLD. OR 30.", 0, 26, 68, RED); c.restore(); r = random.Random(8)
        for i in range(46): x, y = r.uniform(0, 1080), 640 + (r.uniform(0, 1200) + 320 * (t - b0)) % 1250; c.save(); c.translate(x, y); c.rotate(t * 4 + i); c.rectangle(-11, -6, 22, 12); c.restore(); c.set_source_rgb(*(RED, GOLD, BLUE, PINK)[i % 4]); c.fill()


DRAW = [s_newborn, s_made, s_freezer, s_world, s_toddler, s_sister, s_play, s_uncle]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"stampr": 0.3, "blip": 0.35, "drop": 0.4, "lid": 0.25, "chill": 0.9, "pausek": 0.25, "zipby": 0.22, "bikebell": 0.6, "grow": 0.9, "press": 0.2, "shatter": 0.8, "horn": 0.7, "twinkle": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f; a, b = ck.scene_t[SHOTS.index(WORLD)]
    ev = [(0.0, "twinkle"), (E(NEWBORN) - 0.60, "stampr"), (S(MADE) + 0.4, "blip"), (S(FREEZER) + 0.5, "drop"), (S(FREEZER) + 1.0, "lid"), (S(FREEZER) + 1.2, "chill"), (E(PAUSE) - 0.43, "pausek"), (S(TODDLER) + 0.25, "bikebell"), (F(TODDLER, 0.66), "stampr"), (F(SISTER, 0.42), "grow"), (F(SISTER, 0.82), "pop"), (E(PLAY) - 0.44, "press"), (E(PLAY) - 0.36, "shatter"), (F(UNCLE, 0.40), "pop"), (at(BDAY, 0.05), "horn")]
    ev += [(a + 0.25 + (b - a - 0.7) * i / 6, "zipby") for i in range(6)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "stampr": return 0.28 * S(110) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 40)
    if kind == "blip": return 0.10 * S(500 + 700 * t / d) * fade
    if kind == "drop": return 0.10 * S(1100 - 800 * t / d) * fade
    if kind == "lid": return 0.28 * S(95) * np.exp(-t * 22) + 0.09 * S(1250) * np.exp(-t * 26)
    if kind == "chill": return 0.05 * (S(2500 - 900 * t) + S(3300 - 1300 * t)) * np.exp(-t * 4) + 0.05 * (nz - lo(3)) * fade
    if kind == "pausek": return 0.16 * S(np.where(t < 0.1, 880, 587)) * np.minimum(1, (d - t) * 14)
    if kind == "zipby": return 0.07 * lo(3) * fade + 0.05 * S(700 + 900 * t / d) * fade
    if kind == "bikebell": return 0.07 * (S(2093) + S(2637)) * (np.exp(-(t % 0.2) * 14)) * np.exp(-t * 3)
    if kind == "grow": return 0.08 * S(260 + 760 * t / d) * fade
    if kind == "press": return 0.24 * S(170) * np.exp(-t * 30) + 0.10 * lo(3) * np.exp(-t * 60)
    if kind == "shatter": return 0.14 * (nz - lo(3)) * np.exp(-t * 12) + 0.06 * sum(S(f) * np.exp(-t * 8) for f in (2093, 2793, 3520))
    if kind == "horn": return 0.07 * np.sign(S(392 + 10 * S(24))) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 8)
    return 0.05 * sum(S(f) * (t > i * 0.08) * np.exp(-np.maximum(0, t - i * 0.08) * 6) for i, f in enumerate((1047, 1319, 1568, 2093)))
