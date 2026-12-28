"""201 "Yes-O-Meter" (series "Nobody Explained This", episode 6, finale: consent): a grumpy machine that buzzes at everything that is not a yes."""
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
from films.preheat import face, mix, pizza
from films.podium import swimmer, stage
from films.castle import castle
from films.alarm import alarm
from films.dash import light

# beats (briefs/201_yes_o_meter.json)
HOOK, NOPE, SOFT, FREEZE, CANT, YES, TICKET, END = range(8)
SHOTS = [HOOK, NOPE, SOFT, FREEZE, CANT, YES, TICKET, END]
LAB, LABF, MACH, MACH2, PURP, ICE = (0.88, 0.94, 0.96), (0.62, 0.72, 0.78), (0.30, 0.62, 0.70), (0.18, 0.42, 0.50), (0.52, 0.38, 0.80), (0.66, 0.82, 0.96)


# ------------------------------------------------------------------ props
def meter(c, x, y, s, t, v=0.5, mood="flat", buzz=0.0, win=0.0):
    """The Yes-O-Meter: 640 wide, 800 tall. (x, y) = bottom centre. v: needle 0 (no) .. 1 (yes)."""
    if s < 0.03: return
    j = 9 * buzz * math.sin(t * 70); c.save(); c.translate(x + j, y - 14 * win * abs(math.sin(t * 8))); c.scale(s, s)
    [(rrect(c, d * 210 - 44, -40, 88, 40, 8), fillstroke(c, INK, INK, 6)) for d in (-1, 1)]; [(c.move_to(d * 120, -770), c.line_to(d * 150, -850), stroke(c, INK, 13), c.arc(d * 154, -862, 27, 0, 7), fillstroke(c, ((1.0, 0.25, 0.22) if d < 0 and buzz > 0.05 else (0.36, 0.86, 0.42) if d > 0 and win > 0.05 else (0.70, 0.72, 0.76)), INK, 10)) for d in (-1, 1)]
    rrect(c, -320, -770, 640, 740, 54); fillstroke(c, MACH, INK, 16); rrect(c, -270, -330, 540, 210, 24); fillstroke(c, MACH2, INK, 11); face(c, 0, -236, 1.7, mood, t); rrect(c, -190, -98, 380, 42, 10); fillstroke(c, INK, INK, 5)
    c.new_sub_path(); c.arc(0, -400, 236, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, WHITE, INK, 13)
    for i, col in enumerate(((0.92, 0.28, 0.26), (0.98, 0.56, 0.26), (0.98, 0.80, 0.34), (0.36, 0.76, 0.42))): c.new_sub_path(); c.arc(0, -400, 186, math.pi * (1 + i / 4) + 0.02, math.pi * (1 + (i + 1) / 4) - 0.02); stroke(c, col, 48)
    a = math.pi * (1 + clamp(v, 0.04, 0.96) if False else 1 + min(0.95, max(0.05, v))); c.move_to(0, -400); c.line_to(196 * math.cos(a), -400 + 196 * math.sin(a)); stroke(c, INK, 17); c.arc(0, -400, 26, 0, 7); c.set_source_rgb(*INK); c.fill(); rrect(c, -240, -745, 480, 92, 16); fillstroke(c, YEL, INK, 11); text(c, "YES-O-METER", 0, -678, 62, INK); c.restore()


def lab(c): bg(c, LAB, LABF); [(c.move_to(-60, y), c.line_to(1140, y)) for y in range(930, 1560, 126)]; [(c.move_to(x, 860), c.line_to(x, 1560)) for x in range(60, 1140, 160)]; c.set_source_rgba(0.60, 0.74, 0.80, 0.30); c.set_line_width(6); c.stroke()


def cross_(c, x, y, k, s=1.0):
    if k <= 0: return
    c.move_to(x - 90 * s, y - 70 * s); c.line_to(x - 90 * s + 180 * s * k, y - 70 * s + 140 * s * k); c.move_to(x + 90 * s, y - 70 * s); c.line_to(x + 90 * s - 180 * s * k, y - 70 * s + 140 * s * k); stroke(c, RED, 26 * s)


def person(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-62, 0); c.curve_to(-62, -120, 62, -120, 62, 0); c.close_path(); fillstroke(c, col, INK, 11); c.arc(0, -138, 44, 0, 7); fillstroke(c, col, INK, 11); c.restore()


def badge(c): tag(c, "NOBODY EXPLAINED THIS", 540, 720, 1, 66, WHITE, INK, -0.015); tag(c, "EPISODE 6: CONSENT", 540, 830, 1, 72, INK, YEL, 0.012)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.74), ck.times[HOOK][1] - 0.05; lab(c); cam(c, z=1.02, shake=kick(t, m, 24, 0.6), t=t); bz = 1.0 if m < t < m + 0.8 else 0; v = 0.5 + 0.32 * math.sin(t * 2.4) if t < a else (0.5 + 0.2 * math.sin(t * 16) if t < m else 0.05); meter(c, 720, 1880, 0.95, t, v, "happy" if t < a else ("flat" if t < m else "cold"), bz); her(c, 185, 1880, 2.5, t, "flat"); speech(c, 300, 985, "UM... I GUESS?", pop(t, a), (-90, 250), 58) if t > a else None; badge(c)


def s_nope(c, ck, lips, t):
    T_ = [ck.scene_t[NOPE][0] + 0.05, at(ck, NOPE, 0.17), at(ck, NOPE, 0.42), at(ck, NOPE, 0.66)]; i = max(0, sum(t > q for q in T_) - 1); q = T_[i]; h = q + (0.55 if i else 0.0) + (0.35 if i == 3 else 0); hit = t > h; lab(c); cam(c, z=1.03, shake=kick(t, h, 24, 0.4), t=t)
    meter(c, 720, 1880, 0.95, t, 0.05 if hit else 0.5 + 0.2 * math.sin(t * 16), "cold" if hit else "flat", 1.0 if hit and t < h + 0.5 else 0); (him if i == 2 else her)(c, 185, 1880, 2.5, t, "flat"); L = ("UM... I GUESS?", "MAYBE LATER.", "I'M TIRED.", ". . .")[i]; Z = (58, 62, 72, 96)[i]; speech(c, 300, 985, L, pop(t, q) if i else 1, (-90, 250), Z); cross_(c, 300, 985, clamp((t - h) / 0.15), 0.80) if hit else None
    tag(c, "BZZZT! NOT A YES" if hit else "TESTING...", 540, 780, pop(t, h if hit else q, 0.18), 94 if hit else 108, WHITE if hit else INK, RED if hit else WHITE, -0.025 if hit else 0.01)


def s_soft(c, ck, lips, t):
    t0 = ck.scene_t[SOFT][0]; T_ = [at(ck, SOFT, f) for f in (0.42, 0.53, 0.68)]; m = at(ck, SOFT, 0.84); bg(c, (1.0, 0.93, 0.80), (0.88, 0.72, 0.52)); cam(c, z=1.03, shake=sum(kick(t, q, 9) for q in T_) + kick(t, m, 18), t=t)
    if t < T_[0] - 0.1: her(c, 540, 1880, 3.1, t, "flat", ((-58, -120), (58, -120))); speech(c, 540, 1000, "SO, THE THING IS...", pop(t, t0 + 0.2), (0, 125), 68)
    else:
        for i, (q, l, z) in enumerate(zip(T_, ("UMMM...", "I'D LOVE TO, BUT", "EARLY MORNING!"), (74, 56, 58))):
            y = 1060 + 270 * i; k = pop(t, q); speech(c, 370, y, l, k, (-150, 110), z) if k > 0.03 else None; kk = pop(t, m + 0.09 * i)
            if kk > 0.03: c.move_to(700, y); c.line_to(770, y); c.move_to(745, y - 28); c.line_to(776, y); c.line_to(745, y + 28); stroke(c, INK, 13); block(c, 905, y, kk, "NO", RED, 0.03 * (-1) ** i, 220)
    tag(c, "HUMAN TRANSLATOR" if t < m else "IT STILL MEANS NO", 540, 780, pop(t, t0 + 0.12 if t < m else m), 86, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)


def s_freeze(c, ck, lips, t):
    t0 = ck.scene_t[FREEZE][0]; a, m = at(ck, FREEZE, 0.50), at(ck, FREEZE, 0.78); bg(c, (0.86, 0.91, 0.98), (0.70, 0.78, 0.90)); cam(c, z=1.02, t=t); n = 7 * clamp((t - a) / 1.0)
    for i in range(10): person(c, 170 + 185 * (i % 5), 1330 + 330 * (i // 5), 1.12, mix((0.90, 0.92, 0.95), (0.36, 0.56, 0.84), clamp(n - i)))
    tag(c, "SOME PEOPLE FREEZE" if t < a else ("7 IN 10" if t < m else "FREEZING ISN'T A YES"), 540, 790, pop(t, t0 + 0.2 if t < a else (a if t < m else m), 0.45), 82 if t < a else (140 if t < m else 78), INK if t < a else WHITE, WHITE if t < a else (0.30, 0.46, 0.72), 0)


def s_cant(c, ck, lips, t):
    t0 = ck.scene_t[CANT][0]; T_ = [t0 + 0.25, at(ck, CANT, 0.28), at(ck, CANT, 0.63)]; m = at(ck, CANT, 0.86); lab(c); cam(c, z=1.03, shake=sum(kick(t, q, 12) for q in T_) + kick(t, m, 22), t=t); meter(c, 540, 1890, 0.80, t, 0.05, "sad" if t < m else "cold", 1.0 if m < t < m + 0.5 else 0.0)
    [block(c, 540, (945, 1065, 1185)[i] - 0, pop(t, q), l, col, (-0.02, 0.015, -0.01)[i], w) for i, (q, l, col, w) in enumerate(zip(T_, ("ASLEEP", "VERY DRUNK OR HIGH", "PRESSURED INTO IT"), ((0.26, 0.34, 0.62), (0.70, 0.42, 0.16), (0.60, 0.26, 0.46)), (360, 760, 720)))]; tag(c, "DOES NOT COUNT", 540, 780, pop(t, t0 + 0.12), 98, WHITE, RED, -0.02)


def s_yes(c, ck, lips, t):
    t0 = ck.scene_t[YES][0]; T_ = [at(ck, YES, f) for f in (0.27, 0.36, 0.50)]; i = sum(t > q for q in T_); win = i > 0; lab(c); cam(c, z=1.03, shake=sum(kick(t, q, 14) for q in T_[:2]), t=t); meter(c, 720, 1880, 0.95, t, 0.95 if win else 0.5 + 0.25 * math.sin(t * 9), "love" if win else "flat", 0, 1.0 if win else 0); (him if i == 2 else her)(c, 185, 1880, 2.5, t, "love" if win else "flat", ((-44, -98), (62, -150)) if win else ((-44, -98), (44, -98)))
    if win: L, Z = (("YES!", 96), ("I WANT THIS.", 60), ("KEEP KISSING ME.", 56))[i - 1]; speech(c, 320, 985, L, pop(t, T_[i - 1]), (-110, 250), Z); confetti(c, t, 50); hearts(c, 700, 1130, t, 6, 260, 180)
    tag(c, "SO WHAT PASSES?" if not win else ("DING DING DING!" if t < at(ck, YES, 0.70) else "CLEAR. FREE. HAPPY."), 540, 780, pop(t, t0 + 0.12 if not win else (T_[0] if t < at(ck, YES, 0.70) else at(ck, YES, 0.70))), 98 if t < at(ck, YES, 0.70) else 80, INK if not win else WHITE, WHITE if not win else GO2, -0.02)


def s_ticket(c, ck, lips, t):
    t0 = ck.scene_t[TICKET][0]; a, m = at(ck, TICKET, 0.32), at(ck, TICKET, 0.64); bg(c, (1.0, 0.90, 0.92), (0.90, 0.68, 0.74)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 14), t=t)
    if t < m:
        c.save(); c.translate(540, 1300); c.rotate(-0.06 + 0.02 * math.sin(t * 3)); SC(c, pop(t, t0 + 0.05)); c.move_to(-440, -200); c.line_to(440, -200); c.line_to(440, -60); c.arc_negative(440, 0, 60, -math.pi / 2, math.pi / 2); c.line_to(440, 200); c.line_to(-440, 200); c.line_to(-440, 60); c.arc_negative(-440, 0, 60, math.pi / 2, -math.pi / 2); c.close_path(); fillstroke(c, YEL, INK, 15); c.move_to(230, -180); c.line_to(230, 180); c.set_dash([26, 20]); stroke(c, INK, 9); c.set_dash([]); text(c, "GOOD FOR", -90, -86, 62, INK); text(c, "KISSING", -90, 54, 126, RED); text(c, "TODAY ONLY", -90, 146, 58, INK); heart(c, 330, 0, 0.9, RED); c.restore(); block(c, 540, 1680, pop(t, a), "NOT AN ALL ACCESS PASS", (0.42, 0.30, 0.62), 0.015, 880)
    else: him(c, 280, 1880, 2.9, t, "happy"); her(c, 800, 1880, 2.9, t, "flat" if t < m + 1.0 else "happy", ((-44, -98), (62, -150))); speech(c, 700, 970, "CHANGED MY MIND.", pop(t, m), (70, 240), 58); speech(c, 290, 1120, "NO PROBLEM!", pop(t, m + 1.0), (-10, 120), 60) if t > m + 1.0 else None
    tag(c, "ONE YES, ONE THING" if t < m else "ANYTIME", 540, 780, pop(t, t0 + 0.12 if t < m else m), 84 if t < m else 140, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a, b, m = at(ck, END, 0.10), at(ck, END, 0.36), at(ck, END, 0.62); e = ck.times[END][1] + 0.9
    if t > e:
        stage(c, t); cam(c, z=1.02, shake=kick(t, e, 18), t=t); K = [pop(t, e + 0.12 * i) for i in range(6)]; castle(c, 540, 1600, 0.62 * K[0], t, 1.0, "love"); alarm(c, 170, 1130, 0.44 * K[1], t, 0.0, "happy"); light(c, 905, 1140, 0.52 * K[2], t, 0.0, "happy", (1.0, 0.72, 0.24)); meter(c, 540, 1895, 0.44 * K[3], t, 0.95, "love", 0, 1.0); pizza(c, 190, 1760, 0.95 * K[4], t, 1.0, "happy"); swimmer(c, 890, 1690, 1.15 * K[5], t, "happy"); confetti(c, t, 60)
        tag(c, "THAT'S SEASON ONE" if t < e + 1.7 else "WHAT'S NEXT? COMMENT!", 540, 780, pop(t, e if t < e + 1.7 else e + 1.7), 86 if t < e + 1.7 else 72, INK if t < e + 1.7 else WHITE, YEL if t < e + 1.7 else RED, -0.02); return
    bg(c, (1.0, 0.92, 0.86), (0.92, 0.72, 0.62)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); him(c, 290, 1880, 3.0, t, "happy", ((-44, -98), (62, -140))); her(c, 790, 1880, 3.0, t, "happy" if t < m else "love", ((-62, -140), (44, -98))); speech(c, 330, 970, "IS THIS OKAY?", pop(t, a), (-40, 240), 64); speech(c, 790, 1110, "YES.", pop(t, b), (0, 110), 84) if t > b else None; hearts(c, 540, 1500, t, 8, 130, 200) if t > m else None; tag(c, "JUST ASK" if t < b else ("TWO SECONDS" if t < m else "VERY ATTRACTIVE"), 540, 780, pop(t, t0 + 0.08 if t < b else (b if t < m else m)), 120 if t < b else (112 if t < m else 94), INK if t < m else WHITE, YEL if t < m else RED, -0.02)


DRAW = [s_hook, s_nope, s_soft, s_freeze, s_cant, s_yes, s_ticket, s_end]
CUT = {1}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"boot6": 1.6, "think6": 0.8, "buzz6": 0.7, "pop6": 0.35, "type6": 0.9, "calm6": 5.0, "thud6": 0.4, "jack6": 1.8, "plink6": 0.6, "ticket6": 0.7, "ok6": 0.8, "love6": 1.4, "finale6": 3.2}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.9
    ev = [(0.05, "boot6"), (A(HOOK, 0.74), "think6"), (ck.times[HOOK][1] - 0.05, "buzz6")] + [(A(NOPE, f), "think6") for f in (0.17, 0.42, 0.66)] + [(A(NOPE, f) + d, "buzz6") for f, d in ((0.17, 0.55), (0.42, 0.55), (0.66, 0.90))] + [(S(SOFT) + 0.2, "type6")] + [(A(SOFT, f), "pop6") for f in (0.42, 0.53, 0.68)] + [(A(SOFT, 0.84), "thud6"), (S(FREEZE) + 0.1, "calm6"), (S(CANT) + 0.25, "thud6"), (A(CANT, 0.28), "thud6"), (A(CANT, 0.63), "thud6"), (A(CANT, 0.86), "buzz6"), (S(YES) + 0.1, "think6"), (A(YES, 0.27), "jack6"), (A(YES, 0.50), "plink6"), (S(TICKET) + 0.05, "ticket6"), (A(TICKET, 0.32), "thud6"), (A(TICKET, 0.64), "pop6"), (A(TICKET, 0.64) + 1.0, "ok6"), (A(END, 0.10), "pop6"), (A(END, 0.36), "ok6"), (A(END, 0.62), "love6"), (e, "finale6")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT and i != FREEZE]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "boot6": return arp((262, 330, 392, 523, 392, 659), 0.18, 0.05, 6) + 0.03 * S(90 + 60 * t) * fade
    if kind == "think6": return 0.045 * S(np.where((t * 12).astype(int) % 2, 620, 780)) * fade
    if kind == "buzz6": return 0.075 * (np.sign(S(118)) * 0.5 + S(118) + 0.4 * S(354)) * np.minimum(1, t * 60) * end * (t < 0.55)
    if kind == "pop6": return 0.13 * S(380 + 900 * t) * np.exp(-t * 15)
    if kind == "type6": return 0.09 * lo(3) * (np.sin(2 * np.pi * 9 * t) > 0.75) * end
    if kind == "calm6": return 0.026 * (S(262) + S(330) + S(392) + 0.5 * S(494)) * fade
    if kind == "thud6": return 0.22 * S(98) * np.exp(-t * 17) + 0.07 * lo(6) * np.exp(-t * 30)
    if kind == "jack6": return arp((784, 1047, 1319, 784, 1047, 1319, 1568, 2093), 0.13, 0.05, 6)
    if kind == "plink6": return arp((1047, 1319, 1568), 0.09, 0.05, 6)
    if kind == "ticket6": return 0.11 * lo(3) * (np.sin(2 * np.pi * 14 * t) > 0) * np.exp(-t * 3) * end
    if kind == "ok6": return arp((523, 784), 0.13, 0.08, 5)
    if kind == "love6": return arp((523, 659, 784, 988, 1175), 0.13, 0.045, 3)
    return arp((392, 523, 659, 784, 659, 784, 1047, 1047, 1319), 0.19, 0.05, 2.4) + 0.05 * lo(8) * np.exp(-t * 1.6)
