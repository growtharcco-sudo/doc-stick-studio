"""188 "Preheat" (series "Nobody Explained This", episode 1: foreplay): a frozen pizza, a cold oven and a very dry water slide."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.brakes import her, him, block, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2

# beats (briefs/188_preheat_the_oven.json)
HOOK, BODY, CHANGE, RUSH, MYTH, TIE, WANT, END = range(8)
SHOTS = [HOOK, BODY, CHANGE, RUSH, MYTH, TIE, WANT, END]
KITCH, TILE, ICE, HOT, CRUST, CHEESE, FROZE, FROZE2, CELL, CELL2, BOX, TEALB = (0.99, 0.93, 0.80), (0.82, 0.60, 0.44), (0.62, 0.76, 0.88), (1.0, 0.56, 0.18), (0.84, 0.56, 0.28), (1.0, 0.82, 0.36), (0.72, 0.84, 0.94), (0.56, 0.68, 0.84), (0.92, 0.28, 0.30), (0.70, 0.14, 0.20), (0.86, 0.68, 0.44), (0.40, 0.66, 0.90)
mix = lambda a, b, u: tuple(p + (q - p) * clamp(u) for p, q in zip(a, b))


# ------------------------------------------------------------------ props
def face(c, x, y, s, mood="happy", t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-1, 1):
        if mood == "love": heart(c, d * 34, 0, 0.42, RED); continue
        if mood == "happy": c.new_sub_path(); c.arc(d * 34, 6, 15, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 9); continue
        c.arc(d * 34, 0, 19, 0, 7); fillstroke(c, WHITE, INK, 7); c.arc(d * 34, 2, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood in ("happy", "love"): c.new_sub_path(); c.arc(0, 22, 24, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 9)
    elif mood == "cold": c.move_to(-30, 46); [c.line_to(-30 + 12 * j, 46 + (9 if j % 2 else -3)) for j in range(6)]; stroke(c, INK, 8)
    else: c.move_to(-20, 44); c.line_to(20, 44); stroke(c, INK, 9)
    c.restore()


def oven(c, x, y, s, t, heat=0.0, body=WHITE, mood="flat", label=None):
    """Oven person, 420 wide, 560 tall. (x, y) = bottom centre. heat 0..1."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, -3 * abs(math.sin(t * 6)) * heat)
    [(c.rectangle(d * 160 - 22, -30, 44, 30), fillstroke(c, INK, INK, 6)) for d in (-1, 1)]; rrect(c, -210, -560, 420, 536, 34); fillstroke(c, body, INK, 14); face(c, 0, -470, 1.05, mood, t); c.move_to(-210, -370); c.line_to(210, -370); stroke(c, INK, 10)
    for d in (-1, 1): c.arc(d * 160, -468, 30, 0, 7); fillstroke(c, STEEL, INK, 8); a = -2.3 + 3.8 * heat; c.move_to(d * 160, -468); c.line_to(d * 160 + 22 * math.sin(a), -468 - 22 * math.cos(a)); stroke(c, RED, 9)
    rrect(c, -165, -310, 330, 230, 22); g = cairo.LinearGradient(0, -310, 0, -80); [g.add_color_stop_rgb(o, *mix((0.24, 0.28, 0.40), q, heat)) for o, q in ((0, (1.0, 0.76, 0.30)), (1, (0.98, 0.36, 0.14)))]; c.set_source(g); c.fill_preserve(); stroke(c, INK, 12)
    if heat > 0.15: [(c.move_to(q, -96), c.curve_to(q - 22, -120, q + 6, -130, q, -96 - 70 * heat - 12 * math.sin(t * 10 + q)), c.curve_to(q + 12, -130, q + 28, -116, q + 26, -96), c.close_path(), c.set_source_rgb(*YEL), c.fill()) for q in (-130, -80, -30, 20, 70, 110)]
    else: [(c.move_to(q, -308), c.line_to(q + 13, -262 - 10 * (q % 3)), c.line_to(q + 26, -308), c.close_path(), fillstroke(c, (0.86, 0.95, 1.0), INK, 5)) for q in (-130, -70, 10, 90)]
    c.move_to(-140, -340); c.line_to(140, -340); stroke(c, INK, 22); c.move_to(-140, -340); c.line_to(140, -340); stroke(c, STEEL, 10); text(c, label, 0, -172, 74, WHITE) if label else None; c.restore()


def pizza(c, x, y, s, t, warm=0.0, mood="cold", r=0.0):
    """Whole pizza with a face. (x, y) = centre, radius 150. warm 0 (frozen) .. 1 (golden)."""
    if s < 0.03: return
    j = 5 * math.sin(t * 46) * (1 - warm) if mood == "cold" else 0; c.save(); c.translate(x + j, y); c.rotate(r); c.scale(s, s); c.arc(0, 0, 150, 0, 7); fillstroke(c, mix(FROZE2, CRUST, warm), INK, 13); c.arc(0, 0, 122, 0, 7); c.set_source_rgb(*mix(FROZE, CHEESE, warm)); c.fill()
    for i in range(7): a = i * 0.9 + 0.3; c.arc(92 * math.cos(a), 92 * math.sin(a), 21, 0, 7); fillstroke(c, mix((0.60, 0.50, 0.66), (0.86, 0.26, 0.20), warm), INK, 5)
    face(c, 0, -14, 1.05, mood, t)
    if warm < 0.3: [(c.move_to(q - 13, 132 - abs(q) * 0.28), c.line_to(q, 186 - abs(q) * 0.3), c.line_to(q + 13, 132 - abs(q) * 0.28), c.close_path(), fillstroke(c, (0.88, 0.96, 1.0), INK, 5)) for q in (-80, -36, 14, 66)]
    c.restore()


def cell(c, x, y, s, t, lab=None, i=0):
    """Red blood cell courier, box on its head. (x, y) = feet."""
    if s < 0.03: return
    p = t * 13 + i * 1.7; c.save(); c.translate(x, y - 11 * s * abs(math.sin(p))); c.scale(s, s); [(c.move_to(d * 26, -40), c.line_to(d * 26 + 22 * math.sin(p) * d, 0), c.line_to(d * 26 + 22 * math.sin(p) * d + 18, 0)) for d in (-1, 1)]; stroke(c, INK, 10)
    [(c.move_to(d * 74, -100), c.line_to(d * 96, -160), c.line_to(d * 62, -206)) for d in (-1, 1)]; stroke(c, INK, 11); oval(c, 0, -100, 92, 72); fillstroke(c, CELL, INK, 12); oval(c, 0, -76, 46, 22); c.set_source_rgba(*CELL2, 0.45); c.fill(); face(c, 0, -120, 0.72, "happy", t); rrect(c, -76, -318, 152, 112, 10); fillstroke(c, BOX, INK, 10); c.move_to(0, -318); c.line_to(0, -206); stroke(c, (0.98, 0.90, 0.72), 16) if not lab else c.new_path(); text(c, lab, 0, -246, 46, INK) if lab else None; c.restore()


def tiles(c):
    bg(c, KITCH, TILE)
    for i in range(12): c.move_to(-60 + 110 * i, 900); c.line_to(-60 + 110 * i, 1560)
    for j in range(7): c.move_to(-100, 900 + 110 * j); c.line_to(1200, 900 + 110 * j)
    c.set_source_rgba(0.80, 0.66, 0.48, 0.28); c.set_line_width(6); c.stroke()


# ------------------------------------------------------------------ shots
def badge(c, t, t0=0.0): tag(c, "NOBODY EXPLAINED THIS", 540, 745, pop(t, t0 + 0.05) if t0 else 1, 70, WHITE, INK, -0.015); tag(c, "EPISODE 1: FOREPLAY", 540, 868, pop(t, t0 + 0.25) if t0 else 1, 72, INK, YEL, 0.012)


def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.50); tiles(c); cam(c, z=1.02, shake=kick(t, m, 26), t=t); oven(c, 350, 1850, 1.38, t, 0.0, WHITE, "flat" if t < m else "cold"); u = ease_inout((t - m + 0.5) / 0.5); pizza(c, 850 - 70 * u, 1500 + 70 * u + 8 * math.sin(t * 3), 1.32, t, 0.0, "cold", 0.06 * math.sin(t * 2)); badge(c, t); random.seed(4)
    for i in range(16): q = (random.random() + t * 0.13 * (0.6 + random.random())) % 1; c.arc(1080 * random.random() + 20 * math.sin(t * 2 + i), 960 + 900 * q, 7 + 6 * random.random(), 0, 7); c.set_source_rgba(1, 1, 1, 0.95); c.fill_preserve(); stroke(c, ICE, 3)
    speech(c, 760, 1090, "B-B-BRRR!", pop(t, m), (60, 180), 80)


def s_body(c, ck, lips, t):
    t0 = ck.scene_t[BODY][0]; m = at(ck, BODY, 0.52)
    if t < m:
        bg(c, (1.0, 0.90, 0.90), (0.95, 0.74, 0.74)); cam(c, z=1.03, t=t); n = 0.10 * math.sin(t * 2.4); her(c, 340, 1870, 3.0, t, "love", ((-44, -98), (66, -128)), lean=n * 0.4); him(c, 740, 1870, 3.0, t, "love", ((-66, -128), (44, -98)), lean=-n * 0.4); hearts(c, 540, 1230, t, 9, 330, 300); tag(c, "ALL OF IT COUNTS", 540, 770, pop(t, t0 + 0.12), 90, WHITE, RED, -0.02); return
    bg(c, (0.99, 0.82, 0.80), (0.86, 0.46, 0.46)); cam(c, z=1.03, shake=5, t=t); [(c.move_to(-60, y), c.curve_to(300, y - 34, 760, y + 34, 1140, y), stroke(c, CELL2, 20)) for y in (985, 1880)]
    for row, (y, s, v) in enumerate(((1430, 1.05, 420), (1845, 1.35, 560))): [cell(c, ((i * 330 + (t - m) * v + row * 160) % 1650) - 280, y, s, t, None, i) for i in range(5)]
    tag(c, "SPECIAL DELIVERY!", 540, 770, pop(t, m), 90, WHITE, CELL2, -0.02)


def s_change(c, ck, lips, t):
    t0 = ck.scene_t[CHANGE][0]; a, b, m = at(ck, CHANGE, 0.22), at(ck, CHANGE, 0.48), at(ck, CHANGE, 0.66); tiles(c); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, b, 12) + kick(t, m + 0.4, 16), t=t); h1, h2 = ease_inout((t - t0) / 2.4), ease_inout((t - m) / 1.5)
    oven(c, 285, 1850, 1.12, t, h1, (1.0, 0.76, 0.84), "happy", "HER"); oven(c, 795, 1850, 1.12, t, h2, TEALB, "happy" if t > m else "flat", "HIM"); block(c, 285, 1130, pop(t, a), "OWN LUBE", (0.36, 0.60, 0.84), -0.02, 390); block(c, 285, 1000, pop(t, b), "MORE ROOM", (0.86, 0.34, 0.54), 0.02, 420); block(c, 795, 1130, pop(t, m + 0.4), "BLOOD FLOW", CELL2, 0.02, 440); tag(c, "PREHEATING...", 540, 770, pop(t, t0 + 0.1), 108, WHITE, HOT, -0.02)


def s_rush(c, ck, lips, t):
    t0 = ck.scene_t[RUSH][0]; a, m, d = at(ck, RUSH, 0.40), at(ck, RUSH, 0.62), at(ck, RUSH, 0.97); bg(c, SKYB, (0.52, 0.80, 0.88)); cam(c, z=1.03, shake=kick(t, a, 30) + (4 if t0 + 0.5 < t < a else 0), t=t); c.arc(930, 960, 70, 0, 7); fillstroke(c, YEL, INK, 11)
    [(c.move_to(x, y), c.line_to(x, 1980), stroke(c, INK, 36), c.move_to(x, y), c.line_to(x, 1980), stroke(c, STEEL, 18)) for x, y in ((110, 1300), (450, 1560), (760, 1780))]
    P = lambda: (c.move_to(-60, 1180), c.curve_to(300, 1290, 420, 1660, 1140, 1850)); P(); stroke(c, INK, 104); P(); stroke(c, (0.98, 0.66, 0.24), 80); P(); stroke(c, (1.0, 0.80, 0.44), 30)
    u = ease_out((t - t0) / max(a - t0, 0.1)); q = 0.10 + 0.52 * u; bz = lambda p: tuple((1 - p) ** 3 * k0 + 3 * (1 - p) ** 2 * p * k1 + 3 * (1 - p) * p * p * k2 + p ** 3 * k3 for k0, k1, k2, k3 in ((-60, 300, 420, 1140), (1180, 1290, 1660, 1850))); x, y = bz(q); x2, y2 = bz(q + 0.02); ang = math.atan2(y2 - y, x2 - x); jit = 3 * math.sin(t * 50) if t < a else 0
    him(c, x + jit, y - 30, 2.05, t, "shock" if t < a else "sick", ((-70, -200 + 8 * math.sin(t * 20)), (70, -200 - 8 * math.sin(t * 20))), lean=ang * 0.35 - 0.25 * (1 if t < a else 0.4)); [puff(c, x - 70 + 60 * i, y - 20, ((t * 1.3 + i / 3) % 1), 0.8, seed=i + 3) for i in range(3)] if t > a - 0.5 else None
    c.save(); c.translate(880, 1300); SC(c, pop(t, t0 + 0.3)); c.move_to(0, 60); c.line_to(0, 330); stroke(c, WOOD2, 24); rrect(c, -170, -90, 340, 170, 16); fillstroke(c, WHITE, INK, 13); text(c, "WATER:", 0, -14, 58, INK); text(c, "OFF", 0, 56, 68, RED); c.restore()
    if t > d: tag(c, "KEEPS HURTING?", 540, 755, pop(t, d), 84, INK, WHITE, -0.015); tag(c, "SEE A DOCTOR", 540, 890, pop(t, d + 0.15), 94, WHITE, GO2, 0.015)
    else: tag(c, "NOT READY YET" if t < a else ("SQUEEEEAK!" if t < m else "FRICTION. OUCH."), 540, 770, pop(t, t0 + 0.12 if t < a else (a if t < m else m)), 100 if t < a else (120 if t < m else 98), INK if t < a else WHITE, WHITE if t < a else RED, -0.02)


def ghost(c, x, y, s, t, u):
    """Thermal camera blob: fully clothed heat silhouette, just head and shoulders."""
    c.save(); c.translate(x, y); c.scale(s, s); g = cairo.RadialGradient(0, -60, 8, 0, -40, 210); [g.add_color_stop_rgb(o, *mix((0.24, 0.20, 0.58), q, u)) for o, q in ((0, (1, 0.98, 0.66)), (0.35, (1.0, 0.66, 0.16)), (0.7, (0.92, 0.22, 0.30)), (1, (0.56, 0.12, 0.52)))]; c.arc(0, -130, 82, 0, 7); c.set_source(g); c.fill(); c.move_to(-150, 150); c.curve_to(-150, -20, -90, -40, 0, -40); c.curve_to(90, -40, 150, -20, 150, 150); c.close_path(); c.set_source(g); c.fill(); face(c, 0, -140, 0.8, "happy", t); c.restore()


def s_myth(c, ck, lips, t):
    t0 = ck.scene_t[MYTH][0]; x_, m = at(ck, MYTH, 0.46), at(ck, MYTH, 0.56)
    if t < m:
        bg(c, (0.93, 0.90, 1.0), (0.74, 0.68, 0.88)); cam(c, z=1.03, shake=kick(t, x_, 26), t=t); her(c, 540, 1890, 2.6, t, "flat", ((-62, -120), (62, -120))); c.save(); c.translate(540, 1090); c.rotate(-0.03); SC(c, pop(t, t0 + 0.1)); rrect(c, -440, -190, 880, 330, 24); fillstroke(c, PAPER, INK, 14); text(c, "WOMEN TAKE", 0, -44, 112, INK); text(c, "WAY LONGER", 0, 82, 112, INK); c.restore(); tag(c, "THE MYTH", 540, 790, pop(t, t0 + 0.2), 96, INK, YEL, 0.02)
        if t > x_: k = clamp((t - x_) / 0.16); c.move_to(150, 920); c.line_to(150 + 780 * k, 920 + 330 * k); c.move_to(930, 920); c.line_to(930 - 780 * k, 920 + 330 * k); stroke(c, RED, 40)
        return
    bg(c, (0.20, 0.18, 0.34), (0.28, 0.24, 0.42)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); [(c.move_to(540, 1500), c.line_to(q, 1890), stroke(c, INK, 30), c.move_to(540, 1500), c.line_to(q, 1890), stroke(c, STEEL, 14)) for q in (330, 540, 750)]; rrect(c, 70, 930, 940, 640, 40); fillstroke(c, STEEL, INK, 16); c.save(); rrect(c, 115, 975, 850, 550, 22); c.clip_preserve(); c.set_source_rgb(0.14, 0.12, 0.42); c.fill(); u = 0.35 + 0.65 * ease_inout((t - m) / 1.6); ghost(c, 330, 1385, 1.12, t, u); ghost(c, 750, 1385, 1.12, t, u)
    y = 975 + 550 * ((t * 0.5) % 1); c.rectangle(115, y, 850, 10); c.set_source_rgba(1, 1, 1, 0.35); c.fill(); c.restore(); rrect(c, 115, 975, 850, 550, 22); stroke(c, INK, 11); c.arc(915, 1022, 15, 0, 7); c.set_source_rgb(*RED); c.fill(); tag(c, "HEAT CAMERA", 540, 770, pop(t, m), 104, WHITE, (0.92, 0.36, 0.22), -0.02)


def s_tie(c, ck, lips, t):
    t0 = ck.scene_t[TIE][0]; a, b, m = at(ck, TIE, 0.34), at(ck, TIE, 0.70), at(ck, TIE, 0.86); bg(c, SKYB, GRASS); cam(c, z=1.02, shake=kick(t, m, 24), t=t)
    for i, (y, col, lab, tt, num) in enumerate(((1260, TEALB, "HIM", a, "11 MIN"), (1640, (1.0, 0.66, 0.78), "HER", b, "12 MIN"))):
        c.rectangle(-100, y - 150, 1300, 330); fillstroke(c, col, INK, 12); [(c.rectangle(890 + 40 * j, y - 144 + 40 * k_, 40, 40), c.set_source_rgb(*((INK, WHITE)[(j + k_) % 2])), c.fill()) for j in range(2) for k_ in range(8)]; u = ease_out((t - t0 + 0.1) / (tt - t0 + 0.1)) if t < tt else 1; x = 160 + 590 * u; pizza(c, x, y + 20 - 10 * abs(math.sin(t * 10)) * (t < tt), 0.88, t, 1.0, "happy", 0 if t > tt else 0.35 * math.sin(t * 9)); text(c, lab, 100, y - 70, 74, INK) if x > 400 else None; tag(c, num, 330, y + 60, pop(t, tt), 104, INK, WHITE, -0.02)
    tag(c, "BASICALLY A TIE" if t > m else "TIME TO PEAK AROUSAL", 540, 770, pop(t, m if t > m else t0 + 0.12), 100 if t > m else 76, WHITE if t > m else INK, RED if t > m else WHITE, -0.02); confetti(c, t, 26) if t > m else None


def tinyslice(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); oval(c, 0, 12, 96, 20); fillstroke(c, WHITE, INK, 9); c.move_to(-26, 0); c.line_to(26, 0); c.line_to(0, -46); c.close_path(); fillstroke(c, CHEESE, INK, 8); c.arc(0, -14, 8, 0, 7); c.set_source_rgb(*RED); c.fill(); c.restore()


def s_want(c, ck, lips, t):
    t0 = ck.scene_t[WANT][0]; a = at(ck, WANT, 0.42); m = at(ck, WANT, 0.62); bg(c, CREAM, WOOD); cam(c, z=1.03, shake=kick(t, m, 12), t=t)
    her(c, 270, 1880, 2.8, t, "flat", ((-58, -128), (58, -128))); him(c, 810, 1880, 2.8, t, "flat", ((-58, -128), (58, -128))); tinyslice(c, 270, 1880 - 128 * 2.8 - 14, 1.5); tinyslice(c, 810, 1880 - 128 * 2.8 - 14, 1.5); speech(c, 285, 1050, "THAT'S IT?", pop(t, a), (0, 120), 66); speech(c, 795, 1050, "SAME.", pop(t, m), (0, 120), 72); tag(c, "152 COUPLES" if t < m else "BOTH WANTED MORE", 540, 780, pop(t, t0 + 0.12 if t < m else m), 112 if t < m else 80, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a, m = at(ck, END, 0.24), at(ck, END, 0.78); e = ck.times[END][1] + 0.9
    if t > e:
        bg(c, NIGHT, (0.26, 0.22, 0.42)); cam(c, z=1.02, shake=kick(t, e, 16), t=t); c.save(); c.translate(540, 1300); c.scale(1 + 0.03 * math.sin(t * 5), 1 + 0.03 * math.sin(t * 5)); [(tag(c, s, 0, y, pop(t, e + d), z, f, b, r)) for s, y, d, z, f, b, r in (("WHICH POSITION", -190, 0.15, 104, INK, WHITE, -0.02), ("GETS YOU PREGNANT", 0, 0.35, 84, WHITE, RED, 0.015), ("FASTEST?", 200, 0.55, 140, INK, YEL, -0.03))]; c.restore(); tag(c, "NEXT: EPISODE 2", 540, 770, pop(t, e), 96, WHITE, (0.52, 0.38, 0.80), -0.02); return
    tiles(c); cam(c, z=1.03, shake=kick(t, m, 22), t=t)
    if t < m: her(c, 270, 1880, 2.8, t, "happy", ((-44, -98), (64, -132))); him(c, 810, 1880, 2.8, t, "happy", ((-64, -132), (44, -98))); speech(c, 340, 960, "DO YOU LIKE THIS?", pop(t, a), (-60, 220), 56); speech(c, 780, 1110, "YES. YOU?", pop(t, at(ck, END, 0.46)), (30, 90), 60); tag(c, "JUST ASK", 540, 770, pop(t, t0 + 0.12), 116, WHITE, GO2, -0.02) if t < a else tag(c, "JUST ASK", 540, 770, 1, 116, WHITE, GO2, -0.02); return
    oven(c, 330, 1850, 1.35, t, 1.0, WHITE, "happy"); pizza(c, 800, 1530 - 40 * abs(math.sin(t * 6)), 1.35, t, 1.0, "love"); hearts(c, 800, 1230, t, 7, 200, 240); tag(c, "DING!", 540, 800, pop(t, m, 0.2), 170, WHITE, HOT, -0.03)


DRAW = [s_hook, s_body, s_change, s_rush, s_myth, s_tie, s_want, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"icy": 1.6, "brr": 0.9, "lovely8": 1.4, "march": 2.6, "whoomp": 1.2, "blip8": 0.4, "slidey": 1.2, "squeak8": 1.1, "ouch8": 0.6, "care": 0.8, "smug": 0.8, "xbuzz": 0.6, "scan": 1.8, "roll8": 1.6, "tick8": 0.4, "tieup": 1.2, "plate": 0.5, "sameb": 0.5, "askb": 0.5, "yesb": 0.5, "dingd": 1.6, "tease": 1.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.9
    ev = [(0.05, "icy"), (A(HOOK, 0.50), "brr"), (S(BODY) + 0.1, "lovely8"), (A(BODY, 0.52), "march"), (S(CHANGE) + 0.1, "whoomp"), (A(CHANGE, 0.22), "blip8"), (A(CHANGE, 0.48), "blip8"), (A(CHANGE, 0.66), "whoomp"), (S(RUSH) + 0.05, "slidey"), (A(RUSH, 0.40) - 0.25, "squeak8"), (A(RUSH, 0.62), "ouch8"), (A(RUSH, 0.97), "care"), (S(MYTH) + 0.15, "smug"), (A(MYTH, 0.46), "xbuzz"), (A(MYTH, 0.56), "scan"), (S(TIE) + 0.05, "roll8"), (A(TIE, 0.34), "tick8"), (A(TIE, 0.70), "tick8"), (A(TIE, 0.86), "tieup"), (S(WANT) + 0.15, "plate"), (A(WANT, 0.42), "sameb"), (A(WANT, 0.62), "sameb"), (A(END, 0.24), "askb"), (A(END, 0.46), "yesb"), (A(END, 0.78), "dingd"), (e, "tease")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "icy": return arp((2093, 1760, 2349, 1568, 1976), 0.17, 0.035, 4) + 0.03 * lo(9) * fade
    if kind == "brr": return 0.10 * S(240 + 26 * np.sign(np.sin(2 * np.pi * 17 * t))) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * t)) * fade
    if kind == "lovely8": return arp((523, 659, 784, 1047, 1319), 0.12, 0.045, 3)
    if kind == "march": return sum((0.13 * S(130 if i % 2 else 98) * np.exp(-np.maximum(0, t - i * 0.24) * 18) + 0.05 * lo(4) * np.exp(-np.maximum(0, t - i * 0.24) * 45)) * (t > i * 0.24) for i in range(10)) * end
    if kind == "whoomp": return 0.16 * S(60 + 50 * t) * fade + 0.09 * lo(16) * fade
    if kind == "blip8": return arp((784, 1175), 0.08, 0.08, 9)
    if kind == "slidey": return 0.08 * S(900 - 420 * t) * fade
    if kind == "squeak8": return 0.075 * S(1250 + 260 * np.sin(2 * np.pi * 5 * t) + 500 * t) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 27 * t))) * fade
    if kind == "ouch8": return 0.11 * (S(np.where(t < 0.2, 233, 165)) + 0.4 * S(np.where(t < 0.2, 466, 330))) * np.exp(-(t % 0.2 if False else t) * 4) * end
    if kind == "care": return arp((523, 659), 0.18, 0.08, 4)
    if kind == "smug": return arp((294, 277, 262), 0.17, 0.08, 6)
    if kind == "xbuzz": return 0.10 * (S(139) + 0.5 * S(277) + 0.3 * S(416)) * ((t < 0.18) | (t > 0.26)) * end
    if kind == "scan": return 0.035 * S(700 + 260 * np.sin(2 * np.pi * 1.1 * t)) * fade + arp((1568, 1568), 0.8, 0.03, 9)
    if kind == "roll8": return 0.10 * lo(24) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * 2 * fade
    if kind == "tick8": return arp((1047, 1568), 0.05, 0.09, 11)
    if kind == "tieup": return arp((523, 659, 784, 1047), 0.10, 0.07, 3)
    if kind == "plate": return arp((1900, 2400), 0.06, 0.05, 14)
    if kind == "sameb": return 0.10 * S(330 - 90 * t) * np.exp(-t * 6) * end
    if kind == "askb": return 0.09 * S(np.where(t < 0.18, 440, 587)) * np.exp(-t * 4) * end
    if kind == "yesb": return arp((587, 880), 0.11, 0.08, 7)
    if kind == "dingd": return 0.12 * (S(1568) + 0.5 * S(3136) + 0.3 * S(4190)) * np.exp(-t * 2.8) * end
    return arp((220, 262, 330, 392, 523), 0.16, 0.07, 2.5) + 0.02 * lo(12) * fade
