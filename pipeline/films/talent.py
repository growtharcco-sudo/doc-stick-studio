"""211 "Talent": a talent show for aphrodisiacs. Judge: Doc Stick. Contestants: an oyster, a chocolate bar and a very shady honey pack."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.brakes import her, him, block, dish, suds, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2
from films.preheat import face, mix
from films.podium import stage
from films.trial import bench
from films.dash import cross

# beats (briefs/211_aphrodisiac_test.json)
HOOK, OYSTER, CHOC, PLACEBO, HONEY, DROP, HELP, END = range(8)
SHOTS = [HOOK, OYSTER, CHOC, PLACEBO, HONEY, DROP, HELP, END]
SHELL, SHELL2, PEARL, MEAT, COCOA, COCOA2, FOIL, HONEYC, HONEY2, COAT, DUSK, TABLE = (0.62, 0.66, 0.74), (0.46, 0.50, 0.60), (0.98, 0.96, 0.99), (0.86, 0.88, 0.92), (0.50, 0.30, 0.20), (0.38, 0.21, 0.14), (0.90, 0.30, 0.42), (1.0, 0.74, 0.22), (0.90, 0.54, 0.10), (0.34, 0.32, 0.42), (0.30, 0.22, 0.38), (0.96, 0.94, 0.90)


# ------------------------------------------------------------------ props
def oyster(c, x, y, s, t, mood="happy", legs=True, open_=1.0):
    """A pearl with a face sitting in an open shell. (x, y) = bottom centre, about 340 wide."""
    if s < 0.03: return
    c.save(); c.translate(x, y - 8 * s * abs(math.sin(t * 5))); c.scale(s, s)
    if legs: [(c.move_to(d * 50, -40), c.line_to(d * 54, 0), c.line_to(d * 82, 0)) for d in (-1, 1)]; stroke(c, INK, 12)
    h = 210 * open_; c.move_to(-170, -130); [c.curve_to(-170 + 68 * i - 6, -130 - h * (0.75 + 0.25 * math.sin(math.pi * (i + 0.5) / 5)) - 34, -170 + 68 * (i + 1) + 6, -130 - h * (0.75 + 0.25 * math.sin(math.pi * (i + 0.5) / 5)) - 34, -170 + 68 * (i + 1), -130 - h * (0.72 + 0.26 * math.sin(math.pi * (i + 1) / 5)) if i < 4 else -130) for i in range(5)]; c.close_path(); fillstroke(c, SHELL, INK, 14); [(c.move_to(0, -130), c.line_to(-136 + 68 * i, -130 - h * 0.78), stroke(c, SHELL2, 9)) for i in range(1, 4)]
    c.move_to(-184, -142); c.curve_to(-170, -20, 170, -20, 184, -142); c.close_path(); fillstroke(c, SHELL, INK, 14); [(c.move_to(q, -134), c.line_to(q * 0.7, -62), stroke(c, SHELL2, 9)) for q in (-100, -36, 36, 100)]; c.arc(0, -196, 78, 0, 7); fillstroke(c, PEARL, INK, 12); c.arc(-34, -238, 13, 0, 7); c.set_source_rgba(1, 1, 1, 1); c.fill(); face(c, 0, -204, 0.85, mood, t); c.restore()


def choc(c, x, y, s, t, mood="happy"):
    """Chocolate bar person in a half torn wrapper. (x, y) = bottom centre, about 260 wide, 420 tall."""
    if s < 0.03: return
    c.save(); c.translate(x, y - 8 * s * abs(math.sin(t * 5 + 1))); c.scale(s, s); [(c.move_to(d * 46, -40), c.line_to(d * 50, 0), c.line_to(d * 78, 0)) for d in (-1, 1)]; stroke(c, INK, 12); [(c.move_to(d * 126, -170), c.line_to(d * 176, -220 - 20 * math.sin(t * 7 + d))) for d in (-1, 1)]; stroke(c, INK, 13)
    rrect(c, -128, -420, 256, 390, 18); fillstroke(c, COCOA, INK, 14); [(rrect(c, -108 + 112 * i, -400 + 96 * j, 100, 84, 10), c.set_source_rgb(*COCOA2), c.fill()) for i in range(2) for j in range(2)]; c.move_to(-138, -210); [c.line_to(-138 + 46 * i, -210 - (30 if i % 2 else 0)) for i in range(7)]; c.line_to(138, -26); c.line_to(-138, -26); c.close_path(); fillstroke(c, FOIL, INK, 13); text(c, "CHOC", 0, -66, 62, WHITE); face(c, 0, -312, 1.15, mood, t); c.restore()


def honey(c, x, y, s, t, mood="flat", coat=True, leak=0.0):
    """Shady honey sachet in a trench coat and sunglasses. (x, y) = bottom centre, about 440 tall."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 2)); c.scale(s, s); [(c.move_to(d * 44, -50), c.line_to(d * 48, 0), c.line_to(d * 78, 0)) for d in (-1, 1)]; stroke(c, INK, 13); c.move_to(-120, -430); [c.line_to(-120 + 30 * i, -430 - (16 if i % 2 else 0)) for i in range(9)]; c.line_to(120, -50); c.line_to(-120, -50); c.close_path(); fillstroke(c, HONEYC, INK, 14); rrect(c, -96, -388, 192, 64, 10); fillstroke(c, HONEY2, INK, 9); text(c, "HONEY", 0, -340, 48, WHITE)
    if coat:
        for d in (-1, 1): c.move_to(d * 132, -210); c.line_to(d * 30, -196); c.line_to(d * 52, -36); c.line_to(d * 150, -36); c.close_path(); fillstroke(c, COAT, INK, 13); c.move_to(d * 136, -190); c.line_to(d * 178, -110); stroke(c, INK, 36); c.move_to(d * 136, -190); c.line_to(d * 178, -110); stroke(c, COAT, 16)
    [(rrect(c, d * 44 - 36, -304, 72, 46, 14), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.move_to(-90, -290); c.line_to(90, -290); stroke(c, INK, 11); c.move_to(-26, -226); c.line_to(30, -236); stroke(c, INK, 10)
    if leak: [(rrect(c, d * 92 - 30, -170 + 50 * k, 60, 34, 17), fillstroke(c, (0.36, 0.60, 0.94), INK, 8)) for d in (-1, 1) for k in range(2)]
    c.restore()


def casanova(c, x, y, s, t, mood="love"):
    him(c, x, y, s, t, mood, ((-62, -140), (62, -140))); c.save(); c.translate(x, y - 206 * s); c.scale(s, s); [(c.arc(d * 47, 4 + 17 * k, 13, 0, 7), fillstroke(c, WHITE, INK, 4)) for d in (-1, 1) for k in range(3)]; c.move_to(-44, -30); c.curve_to(-42, -88, 42, -88, 44, -30); c.close_path(); fillstroke(c, (0.30, 0.20, 0.46), INK, 5); c.move_to(-68, -74); c.curve_to(-46, -50, -22, -58, 0, -76); c.curve_to(22, -58, 46, -50, 68, -74); c.curve_to(64, -34, 34, -30, 0, -30); c.curve_to(-34, -30, -64, -34, -68, -74); c.close_path(); fillstroke(c, (0.42, 0.28, 0.60), INK, 5); c.restore()


def score(c, x, y, k, s, col=RED):
    if k < 0.03: return
    c.save(); c.translate(x, y); c.rotate(0.06); SC(c, k); rrect(c, -130, -150, 260, 250, 20); fillstroke(c, WHITE, INK, 14); text(c, s, 0, 40, 170, col); c.restore()


def warn(c, x, y, k):
    if k < 0.03: return
    c.save(); c.translate(x, y); SC(c, k); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(0, -78); c.line_to(84, 66); c.line_to(-84, 66); c.close_path(); fillstroke(c, YEL, INK, 15); text(c, "!", 0, 52, 120, INK); c.restore()


def dinner(c): bg(c, DUSK, (0.22, 0.15, 0.28))


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.58); d = at(ck, HOOK, 0.86)
    if t < m:
        bg(c, (0.98, 0.90, 0.76), (0.80, 0.62, 0.48)); cam(c, z=1.02, shake=kick(t, 0.12, 14), t=t); casanova(c, 300, 1880, 3.0, t); n = int(4 + 9 * clamp(t / 2.2)); [(oyster(c, 790 + 14 * math.sin(i * 2) + i * 0.6 * math.sin(t * 5), 1880 - 74 * i, 0.50, t + i, "happy", False, 0.25)) for i in range(n)]; tag(c, "50 OYSTERS. DAILY.", 540, 770, 1, 88, WHITE, RED, -0.02); return
    stage(c, t); cam(c, z=1.03, shake=kick(t, m, 24), t=t); oyster(c, 220, 1870, 0.98 * pop(t, m + 0.1), t); choc(c, 560, 1870, 1.0 * pop(t, m + 0.25), t); honey(c, 880, 1870, 1.0 * pop(t, m + 0.4), t); tag(c, "DO THEY WORK?" if t < d else "THE BIG TEST", 540, 790, pop(t, m if t < d else d), 112, INK, YEL, -0.02)


def s_oyster(c, ck, lips, t):
    t0 = ck.scene_t[OYSTER][0]; a, m = at(ck, OYSTER, 0.36), at(ck, OYSTER, 0.67); stage(c, t); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 22), t=t); oyster(c, 760, 1880, 1.55, t, "happy" if t < m else "cold"); bench(c, 270, 1890, 0.92, t, lips, "deadpan" if t < m else "point", m); block(c, 760, 1230, pop(t, a), "+ ZINC", (0.30, 0.54, 0.78), 0.02, 330) if t < m else score(c, 760, 1180, pop(t, m), "NO", RED); tag(c, "CONTESTANT 1: OYSTER" if t < a else ("GOOD FOR YOU, YES" if t < m else "NO TRIALS PROVE IT"), 540, 770, pop(t, t0 + 0.12 if t < a else (a if t < m else m)), 68 if t < a else 84, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)


def s_choc(c, ck, lips, t):
    t0 = ck.scene_t[CHOC][0]; a, m = at(ck, CHOC, 0.28), at(ck, CHOC, 0.68)
    if t < m: stage(c, t); cam(c, z=1.03, shake=kick(t, a, 12), t=t); choc(c, 750, 1880, 1.5, t, "happy" if t < a else "love"); bench(c, 270, 1890, 0.92, t, lips, "deadpan"); hearts(c, 750, 1230, t, 6, 200, 160) if t > a else None; tag(c, "CONTESTANT 2: CHOC" if t < a else "LOOKS PROMISING...", 540, 770, pop(t, t0 + 0.12 if t < a else a), 72 if t < a else 84, INK if t < a else WHITE, WHITE if t < a else GO2, -0.02); return
    bg(c, (0.92, 0.95, 1.0), (0.72, 0.78, 0.90)); cam(c, z=1.03, shake=kick(t, m, 22), t=t)
    for x, l, n, col, d in ((290, "CHOCOLATE", "35", COCOA, 0), (790, "NO CHOCOLATE", "40", (0.50, 0.56, 0.66), 0.25)):
        k = pop(t, m + 0.1 + d)
        if k > 0.03: c.save(); c.translate(x, 1420); SC(c, k); rrect(c, -225, -330, 450, 700, 30); fillstroke(c, WHITE, INK, 14); rrect(c, -205, -310, 410, 96, 18); fillstroke(c, col, INK, 10); text(c, l, 0, -246, 46, WHITE); text(c, "AVERAGE AGE", 0, -130, 52, INK); text(c, n, 0, 110, 250, RED if n == "35" else INK); c.restore()
    choc(c, 290, 1790, 0.52, t, "cold"); tag(c, "OH. JUST YOUNGER.", 540, 770, pop(t, m), 82, INK, YEL, -0.02)


def table(c, t, w=0.0):
    [(c.rectangle(x, 1740, 30, 200), fillstroke(c, WOOD2, INK, 10)) for x in (350, 700)]; rrect(c, 230, 1670, 620, 90, 20); fillstroke(c, TABLE, INK, 14); [(rrect(c, x - 18, 1510, 36, 160, 7), fillstroke(c, CREAM, INK, 9), oval(c, x, 1478, 13, 28 + 4 * math.sin(t * 13 + x)), fillstroke(c, YEL, INK, 7)) for x in (480, 600)]


def s_placebo(c, ck, lips, t):
    t0 = ck.scene_t[PLACEBO][0]; a, m = at(ck, PLACEBO, 0.34), at(ck, PLACEBO, 0.60); dinner(c); cam(c, z=1.03, shake=kick(t, a, 14), t=t); c.arc(540, 1480, 330 + 12 * math.sin(t * 7), 0, 7); c.set_source_rgba(1, 0.76, 0.34, 0.16); c.fill(); her(c, 190, 1890, 2.6, t, "love" if t > m else "happy"); him(c, 890, 1890, 2.6, t, "love" if t > m else "happy"); table(c, t); oyster(c, 540, 1672, 0.52, t, "happy", False); hearts(c, 540, 1260, t, 8, 300, 170) if t > m else None; tag(c, "THEN WHY...?" if t < a else ("PLACEBO EFFECT" if t < m else "THE REAL MAGIC"), 540, 780, pop(t, t0 + 0.12 if t < a else (a if t < m else m)), 108 if t < a else 100, INK if t < m else WHITE, WHITE if t < a else (YEL if t < m else (0.86, 0.34, 0.50)), -0.02)


def s_honey(c, ck, lips, t):
    t0 = ck.scene_t[HONEY][0]; a, m = at(ck, HONEY, 0.34), at(ck, HONEY, 0.72); bg(c, (0.18, 0.20, 0.30), (0.12, 0.13, 0.20)); cam(c, z=1.03, shake=kick(t, m, 28), t=t); c.move_to(540, 840); c.line_to(120, 1900); c.line_to(960, 1900); c.close_path(); c.set_source_rgba(1, 0.96, 0.7, 0.18); c.fill(); honey(c, 540, 1880, 1.75, t, leak=1.0 if t > m else 0); speech(c, 765, 1060, "ALL NATURAL.", pop(t, a), (-100, 120), 60) if a < t < m else None; [warn(c, x, 1120, pop(t, m + 0.1)) for x in (150, 930)]; tag(c, "WATCH OUT" if t < a else ("SHADY HONEY PACKS" if t < m else "HIDDEN DRUGS!"), 540, 780, pop(t, t0 + 0.12 if t < a else (a if t < m else m)), 124 if t < a else (74 if t < m else 112), INK if t < m else WHITE, YEL if t < m else RED, -0.02)


def s_drop(c, ck, lips, t):
    t0 = ck.scene_t[DROP][0]; a, m = at(ck, DROP, 0.50), at(ck, DROP, 0.80); bg(c, (1.0, 0.92, 0.92), (0.92, 0.72, 0.74)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, m, 20), t=t)
    if t < m:
        heart(c, 290, 1560, 2.1 + 0.07 * math.sin(t * 8), RED); face(c, 290, 1500 + 30, 1.5, "flat" if t < a else "cold", t); g = ease_in((t - a) / 1.6) if t > a else 0; rrect(c, 620, 980, 360, 820, 30); fillstroke(c, WHITE, INK, 15); rrect(c, 720, 1040, 160, 620, 30); fillstroke(c, (0.90, 0.92, 0.96), INK, 12); H = 540 - 450 * g; rrect(c, 734, 1646 - H, 132, H, 20); c.set_source_rgb(*mix((0.36, 0.72, 0.42), RED, g)); c.fill(); text(c, "PRESSURE", 800, 1750, 56, INK); tag(c, "+ HEART MEDICINES" if t < a else "DANGEROUSLY LOW", 540, 770, pop(t, t0 + 0.12 if t < a else a), 80, INK if t < a else WHITE, WHITE if t < a else RED, -0.02); return
    honey(c, 540, 1880, 1.6, t, leak=1.0); c.arc(540, 1480, 380, 0, 7); stroke(c, INK, 76); c.arc(540, 1480, 380, 0, 7); stroke(c, RED, 48); k = clamp((t - m) / 0.15); c.move_to(272, 1212); c.line_to(272 + 536 * k, 1212 + 536 * k); stroke(c, INK, 76); c.move_to(272, 1212); c.line_to(272 + 536 * k, 1212 + 536 * k); stroke(c, RED, 48); tag(c, "NO MYSTERY HONEY", 540, 770, pop(t, m), 80, WHITE, RED, -0.02)


def s_help(c, ck, lips, t):
    t0 = ck.scene_t[HELP][0]; m = at(ck, HELP, 0.42); bg(c, (0.90, 0.97, 0.96), (0.68, 0.84, 0.82)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); him(c, 320, 1880, 3.0, t, "flat" if t < m else "happy"); her(c, 770, 1880, 3.0, t, "happy", ((-62, -136), (44, -98))) if t > m else None; cross(c, 545, 1080, pop(t, m + 0.1)); speech(c, 620, 1120, "MY DESIRE IS GONE.", pop(t, t0 + 0.4), (-190, 120), 54) if t0 + 0.4 < t < m else None; tag(c, "IF IT BOTHERS YOU" if t < m else "TALK TO A DOCTOR", 540, 770, pop(t, t0 + 0.12 if t < m else m), 90, INK if t < m else WHITE, WHITE if t < m else GO2, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; T_ = [at(ck, END, f) for f in (0.32, 0.46, 0.62)]; i = sum(t > q for q in T_); e = ck.times[END][1] + 0.7
    if i < 3: dinner(c); cam(c, z=1.03, shake=sum(kick(t, q, 10) for q in T_[:2]), t=t); her(c, 190, 1890, 2.6, t, "happy"); him(c, 890, 1890, 2.6, t, "happy"); table(c, t); (text(c, "?", 540, 1400, 320, WHITE) if i == 0 else (dish(c, 540, 1656, 0.9), hearts(c, 540, 1300, t, 6, 200, 160)) if i == 1 else [text(c, "Z", x, 1240 - 20 * math.sin(t * 3 + x), 130, WHITE) for x in (190, 890)]); tag(c, ("THE REAL WINNER", "DINNER", "GOOD SLEEP")[i], 540, 780, pop(t, t0 + 0.1 if i == 0 else T_[i - 1]), (94, 150, 120)[i], INK, YEL, -0.02); return
    stage(c, t); cam(c, z=1.03, shake=kick(t, T_[2], 24) + kick(t, e, 20), t=t); him(c, 330, 1880, 3.0, t, "happy", ((-44, -98), (84, -122 + 8 * math.sin(t * 13)))); dish(c, 640, 1880 - 128 * 3.0, 1.05, 0.1 * math.sin(t * 9), dirt=False); suds(c, 620, 1540, t, 8, 150); her(c, 890, 1880, 2.6, t, "love"); hearts(c, 890, 1240, t, 7, 140, 200); confetti(c, t, 50) if t > e else None; score(c, 610, 1090, pop(t, e), "10", GO2) if t > e else None; tag(c, "DOES THE DISHES" if t < e else "WE HAVE A WINNER", 540, 780, pop(t, T_[2] if t < e else e), 98 if t < e else 92, WHITE, RED if t < e else GO2, -0.03)


DRAW = [s_hook, s_oyster, s_choc, s_placebo, s_honey, s_drop, s_help, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"harpsi": 2.8, "slurp": 0.5, "show1": 1.5, "ping1": 0.6, "wrong1": 0.7, "gavel1": 0.4, "aww1": 1.2, "record": 0.7, "hm1": 0.6, "candle1": 1.6, "shady": 1.9, "siren1": 1.3, "fall1": 1.6, "stamp1": 0.5, "doc1": 0.9, "tick1": 0.4, "win1": 1.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.7
    ev = [(0.05, "harpsi"), (0.7, "slurp"), (1.3, "slurp"), (1.9, "slurp"), (A(HOOK, 0.58), "show1"), (S(OYSTER) + 0.1, "tick1"), (A(OYSTER, 0.36), "ping1"), (A(OYSTER, 0.67), "gavel1"), (A(OYSTER, 0.67) + 0.15, "wrong1"), (S(CHOC) + 0.1, "tick1"), (A(CHOC, 0.28), "aww1"), (A(CHOC, 0.68), "record"), (S(PLACEBO) + 0.1, "hm1"), (A(PLACEBO, 0.34), "ping1"), (A(PLACEBO, 0.60), "candle1"), (S(HONEY) + 0.1, "shady"), (A(HONEY, 0.72), "siren1"), (S(DROP) + 0.1, "hm1"), (A(DROP, 0.50), "fall1"), (A(DROP, 0.80), "stamp1"), (S(HELP) + 0.3, "hm1"), (A(HELP, 0.42), "doc1"), (S(END) + 0.1, "tick1"), (A(END, 0.32), "ping1"), (A(END, 0.46), "ping1"), (A(END, 0.62), "aww1"), (e, "win1")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "harpsi": return 0.022 * sum((S(f) + 0.8 * S(2 * f) + 0.6 * S(3 * f) + 0.4 * S(5 * f)) * (t > i * 0.17) * np.exp(-np.maximum(0, t - i * 0.17) * 9) for i, f in enumerate((392, 494, 587, 494, 440, 523, 659, 523, 370, 440, 587, 440, 392, 494, 784))) * end
    if kind == "slurp": return 0.11 * lo(6) * np.minimum(1, t * 6) * end * (0.6 + 0.4 * np.sin(2 * np.pi * 26 * t)) + 0.05 * S(300 + 900 * t) * fade
    if kind == "show1": return arp((523, 659, 784, 1047, 784, 1047), 0.12, 0.05, 4)
    if kind == "ping1": return arp((988, 1319), 0.08, 0.06, 7)
    if kind == "wrong1": return 0.08 * (S(147) + 0.5 * S(294) + 0.3 * S(441)) * ((t < 0.2) | (t > 0.28)) * end
    if kind == "gavel1": return 0.28 * S(190) * np.exp(-t * 24) + 0.14 * lo(4) * np.exp(-t * 48)
    if kind == "aww1": return arp((523, 659, 784, 988), 0.13, 0.045, 3.2)
    if kind == "record": return 0.10 * (nz - lo(3)) * 0.6 * np.exp(-t * 6) + 0.08 * S(900 * np.exp(-t * 5) + 120) * np.exp(-t * 4) * end
    if kind == "hm1": return arp((392, 466), 0.18, 0.06, 5)
    if kind == "candle1": return arp((440, 554, 659, 880), 0.20, 0.045, 2.6)
    if kind == "shady": return arp((165, 175, 165, 156, 147, 156), 0.28, 0.08, 6)
    if kind == "siren1": return 0.05 * S(np.where((t * 4).astype(int) % 2, 659, 880)) * np.minimum(1, t * 20) * end
    if kind == "fall1": return 0.09 * S(900 * np.exp(-t * 1.3) + 90) * np.minimum(1, t * 20) * end
    if kind == "stamp1": return 0.28 * S(82) * np.exp(-t * 12) + 0.11 * lo(5) * np.exp(-t * 24)
    if kind == "doc1": return arp((659, 784, 988), 0.12, 0.06, 5)
    if kind == "tick1": return arp((784, 1047), 0.07, 0.06, 9)
    return arp((523, 659, 784, 1047, 1319, 1568), 0.09, 0.05, 2.4) + 0.05 * lo(6) * fade
