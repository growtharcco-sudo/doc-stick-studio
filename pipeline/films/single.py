"""167 "Single for 16 years": hand-animated Reel. A crocodile, a candle for one, 14 eggs and no suspects."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.twodads import egg
from films.octoheart import confetti

# beats (briefs/167_single_for_16_years.json)
HOOK, EGGS, SAD, DNA, HOW, CLUB, MAMMAL, END = range(8)
SHOTS = [HOOK, EGGS, SAD, DNA, HOW, CLUB, MAMMAL, END]
CROC, CROC2, BELLY, MUD, LEAF, POND, SHELLC, GREEN, NIGHT = (0.46, 0.68, 0.38), (0.32, 0.52, 0.28), (0.92, 0.90, 0.66), (0.74, 0.60, 0.42), (0.36, 0.66, 0.40), (0.48, 0.76, 0.80), (0.99, 0.97, 0.90), (0.26, 0.62, 0.40), (0.24, 0.20, 0.38)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def croc(c, x, y, s, t, mood="bored", face=1, jaw=0.0, bow=True):
    """Side view facing right. (x, y) = feet. mood: bored | shock | smug | sad | happy."""
    c.save(); c.translate(x, y); c.scale(s * face, s); b = 3 * math.sin(t * 2.4); tw = 14 * math.sin(t * 2)
    for d in (-90, 74): c.move_to(d, -60); c.line_to(d - 8, -14); stroke(c, INK, 48); c.move_to(d, -60); c.line_to(d - 8, -16); stroke(c, CROC2, 30); [(c.move_to(d - 14 + 14 * i, -8), c.line_to(d - 2 + 16 * i, -4), stroke(c, INK, 7)) for i in range(3)]
    c.translate(0, b); c.move_to(-120, -150); c.curve_to(-230, -140, -290, -90, -380, -40 + tw); c.curve_to(-280, -20, -180, -30, -110, -46); c.line_to(120, -46); c.curve_to(160, -60, 160, -150, 110, -160); c.curve_to(40, -176, -60, -172, -120, -150); c.close_path(); fillstroke(c, CROC, INK, 11)
    c.move_to(-110, -50); c.curve_to(-60, -84, 60, -84, 130, -56); c.line_to(120, -48); c.line_to(-110, -48); c.close_path(); c.set_source_rgb(*BELLY); c.fill(); [(c.move_to(q - 20, -160 + abs(q + 40) * 0.16), c.line_to(q, -196 + abs(q + 40) * 0.18), c.line_to(q + 20, -160 + abs(q + 40) * 0.16), c.close_path(), fillstroke(c, CROC2, INK, 7)) for q in (-240, -190, -140, -90, -40, 10, 60)]
    c.translate(110, -150); c.rotate(-0.05); j = 0.10 + 0.34 * jaw
    c.save(); c.rotate(j); c.move_to(10, 14); c.line_to(212, 22); c.curve_to(234, 36, 226, 58, 206, 58); c.line_to(20, 62); c.close_path(); fillstroke(c, CROC2, INK, 9); [(c.move_to(70 + 30 * i, 22), c.line_to(80 + 30 * i, 2), c.line_to(90 + 30 * i, 22), c.close_path(), fillstroke(c, WHITE, INK, 4)) for i in range(5)]; c.restore()
    c.move_to(-40, 60); c.curve_to(-70, -40, -10, -90, 60, -60); c.curve_to(100, -40, 150, -34, 214, -34); c.curve_to(250, -30, 248, 12, 222, 14); c.line_to(60, 22); c.curve_to(40, 50, 0, 80, -40, 60); c.close_path(); fillstroke(c, CROC, INK, 11); [(c.move_to(84 + 32 * i, 16), c.line_to(94 + 32 * i, 36), c.line_to(104 + 32 * i, 15), c.close_path(), fillstroke(c, WHITE, INK, 4)) for i in range(4)]; [(oval(c, 212 + 14 * i, -22, 4, 6), c.set_source_rgb(*INK), c.fill()) for i in (0, 1)]
    for ex in (8, 58):
        c.arc(ex, -66, 30, 0, 7); fillstroke(c, CROC, INK, 8)
        if mood == "happy" or t % 3.1 < 0.1: c.arc(ex, -60, 14, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        else:
            c.arc(ex, -68, 20, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(ex + 5, -66, 6 if mood == "shock" else 10, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood in ("bored", "smug"): c.save(); c.arc(ex, -68, 18, 0, 7); c.clip(); c.rectangle(ex - 24, -92, 48, 24); c.set_source_rgb(*CROC); c.fill(); c.restore(); c.move_to(ex - 21, -69); c.line_to(ex + 21, -69); stroke(c, INK, 6)
            if mood == "sad": c.move_to(ex - 18, -100); c.line_to(ex + 16, -92); stroke(c, INK, 6)
        [(c.move_to(ex + 8 + 9 * i, -92 + 3 * i), c.line_to(ex + 14 + 12 * i, -108 + 5 * i)) for i in range(2)]; stroke(c, INK, 5)
    if mood in ("smug", "happy"): c.move_to(60, 24); c.curve_to(40, 34, 30, 20, 36, 8); stroke(c, INK, 6)
    if bow: c.save(); c.translate(-30, -66); c.rotate(-0.4); [(c.move_to(0, 0), c.curve_to(d * 20, -36, d * 58, -34, d * 50, 0), c.curve_to(d * 58, 34, d * 20, 36, 0, 0), c.close_path(), fillstroke(c, PINK, INK, 7)) for d in (-1, 1)]; c.arc(0, 0, 12, 0, 7); fillstroke(c, PINK, INK, 6); c.restore()
    c.restore()


def croc_egg(c, x, y, s, r=0.0, q=False):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(0, -62); c.curve_to(38, -58, 48, 0, 40, 22); c.curve_to(28, 52, -28, 52, -40, 22); c.curve_to(-48, 0, -38, -58, 0, -62); c.close_path(); fillstroke(c, SHELLC, INK, 8); c.arc(-14, -24, 7, 0, 7); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); (text(c, "?", 0, 22, 62, RED) if q else None); c.restore()


POS14 = [(-230, 0), (-138, 6), (-46, 8), (46, 8), (138, 6), (230, 0), (-184, -58), (-92, -56), (0, -54), (92, -56), (184, -58), (-92, -112), (0, -112), (92, -112)]


def nest(c, x, y, s, k, t):
    """14 eggs on a bed of leaves, popping in one by one."""
    c.save(); c.translate(x, y); c.scale(s, s); [(c.save(), c.translate(-280 + 62 * i, 44 + 10 * (i % 2)), c.rotate(-0.5 + 0.11 * i), oval(c, 0, 0, 62, 20), fillstroke(c, LEAF if i % 2 else CROC2, INK, 7), c.restore()) for i in range(10)]
    for i, (ex, ey) in enumerate(POS14): croc_egg(c, ex, ey, 1.0 * ease_back(clamp(k * 14 - i)) if k * 14 > i else 0, 0.12 * math.sin(i * 2.1))
    c.restore()


def swamp(c, t):
    [(c.move_to(x, 1562), c.curve_to(x + 20, 1300, x - 20, 1000, x + 10, 640), stroke(c, INK, w_ + 16), c.move_to(x, 1562), c.curve_to(x + 20, 1300, x - 20, 1000, x + 10, 640), stroke(c, (0.52, 0.38, 0.28), w_)) for x, w_ in ((40, 54), (1030, 62))]; [(c.save(), c.translate(x, 690), c.rotate(a + 0.04 * math.sin(t * 1.6 + a)), oval(c, 90, 0, 110, 30), fillstroke(c, LEAF, INK, 9), c.restore()) for x in (50, 1040) for a in (0.2, 1.1, 2.0, 2.9)]


def shark(c, x, y, s, t, face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s); G = (0.62, 0.70, 0.78); c.move_to(-150, 0); c.line_to(-230, -70 + 10 * math.sin(t * 5)); c.line_to(-206, 0); c.line_to(-230, 60 + 10 * math.sin(t * 5)); c.close_path(); fillstroke(c, G, INK, 10); c.move_to(-10, -80); c.line_to(20, -160); c.line_to(70, -74); c.close_path(); fillstroke(c, G, INK, 10); c.move_to(-170, 0); c.curve_to(-60, -120, 120, -110, 190, -10); c.curve_to(120, 80, -60, 80, -170, 0); c.close_path(); fillstroke(c, G, INK, 11); c.move_to(-60, 40); c.curve_to(20, 20, 100, 24, 160, 16); c.curve_to(100, 66, 0, 66, -60, 40); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(112, -30, 17, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(116, -28, 7, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(120, 14, 28, 0.1 * math.pi, 0.75 * math.pi); stroke(c, INK, 7); [(c.move_to(20 + 14 * i, -40), c.line_to(14 + 14 * i, 0)) for i in range(3)]; stroke(c, INK, 5); c.restore()


def snake(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (w_, yy) in enumerate(((150, 0), (118, -44), (84, -84))): c.save(); c.translate(0, yy); c.scale(1, 0.42); c.arc(0, 0, w_, 0, 7); c.restore(); fillstroke(c, ((0.90, 0.70, 0.34), (0.80, 0.56, 0.26))[i % 2], INK, 10)
    q = 12 * math.sin(t * 3)
    for col, w_ in ((INK, 54), ((0.90, 0.70, 0.34), 34)): c.move_to(20, -90); c.curve_to(70, -160, -30 + q, -180, 20 + q, -250); stroke(c, col, w_)
    oval(c, 34 + q, -262, 48, 34); fillstroke(c, (0.90, 0.70, 0.34), INK, 9); [(c.arc(28 + 28 * i + q, -272, 8, 0, 7), c.set_source_rgb(*INK), c.fill()) for i in (0, 1)]; c.move_to(80 + q, -256); c.line_to(108 + q, -256); c.move_to(108 + q, -256); c.line_to(122 + q, -266); c.move_to(108 + q, -256); c.line_to(122 + q, -246); stroke(c, RED, 6); c.restore()


def keeper(c, x, y, s, t, pose, face=1):
    character(c, "boy", x, y, s, pose, t, face, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b); c.move_to(-20, -176); c.line_to(20, -176); c.line_to(26, -84); c.line_to(-26, -84); c.close_path(); fillstroke(c, (0.80, 0.68, 0.44), INK, 4.5); oval(c, 0, -226, 54, 11); fillstroke(c, (0.80, 0.68, 0.44), INK, 4); c.arc(0, -226, 32, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.80, 0.68, 0.44), INK, 4); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.76); bg(c, (0.80, 0.92, 0.84), MUD); cam(c, z=1.02 + 0.03 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 12) + kick(t, m, 26), t=t); swamp(c, t); croc(c, 490, 1650 if t < m else 1600, 1.55, t, "bored" if t < m else "shock", 1, 0 if t < m else 0.9)
    if t < m:
        c.save(); c.translate(870, 1800); rrect(c, -150, -190, 300, 30, 10); fillstroke(c, WHITE, INK, 10); c.rectangle(-12, -160, 24, 160); fillstroke(c, (0.60, 0.44, 0.32), INK, 9); c.rectangle(-60, -270, 26, 80); fillstroke(c, WHITE, INK, 7); f = 3 * math.sin(t * 17); c.move_to(-47, -330 + f); c.curve_to(-22, -300, -30, -274, -47, -274); c.curve_to(-64, -274, -72, -300, -47, -330 + f); c.close_path(); fillstroke(c, GOLD, INK, 6); oval(c, 56, -200, 54, 13); fillstroke(c, WHITE, INK, 7); c.restore()
        n = min(16, 1 + int(16 * clamp((t - 0.05) / (at(ck, HOOK, 0.56) - 0.1)))); c.save(); c.translate(270, 960); c.rotate(-0.04); rrect(c, -200, -170, 400, 340, 24); fillstroke(c, WHITE, INK, 13); rrect(c, -200, -170, 400, 100, 24); fillstroke(c, PINK, INK, 13); text(c, "YEARS SINGLE", 0, -98, 52, WHITE); text(c, str(n), 0, 118, 200, INK); c.restore(); tag(c, "TABLE FOR ONE", 300, 1790, 1 if t > 0.3 else 0, 54, INK, GOLD, 0.03)
    else: nest(c, 540, 1810, 1.12, clamp((t - m) / 0.75), t); tag(c, "WHAT.", 760, 1020, ease_back((t - m) / 0.22), 120, WHITE, RED, 0.06)


def s_eggs(c, ck, lips, t):
    t0 = ck.scene_t[EGGS][0]; m = at(ck, EGGS, 0.46); bg(c, (0.80, 0.92, 0.84), MUD); cam(c, z=1.03, shake=kick(t, t0 + 0.4, 12) + kick(t, m, 14), t=t); swamp(c, t); c.save(); c.translate(540, 830); [(c.rectangle(x, 60, 24, 300), fillstroke(c, (0.56, 0.40, 0.28), INK, 9)) for x in (-250, 226)]; rrect(c, -340, -110, 680, 210, 20); fillstroke(c, (0.62, 0.44, 0.30), INK, 13); text(c, "REPTILE PARK", 0, -16, 88, WHITE); text(c, "COSTA RICA", 0, 66, 64, GOLD); c.restore()
    croc(c, 390, 1590, 1.20, t, "smug", 1); nest(c, 470, 1830, 0.92, 1, t); keeper(c, 900, 1810, 2.4, t, "shocked" if t < m else "think", -1); k = ease_back((t - t0 - 0.35) / 0.25) if t > t0 + 0.35 else 0; tag(c, "14 EGGS", 250, 1790, k, 78, WHITE, RED, -0.05)
    if t > m: speech(c, 700, 1130, "WHO'S THE DAD?", ease_back((t - m) / 0.25), (170, 150), 66)


def s_sad(c, ck, lips, t):
    t0 = ck.scene_t[SAD][0]; m = at(ck, SAD, 0.66); bg(c, (0.76, 0.82, 0.92), (0.58, 0.60, 0.66)); cam(c, z=1.03 + 0.04 * ease_inout((t - t0) / 3), shake=kick(t, m, 12), t=t); c.save(); c.translate(540, 1180); [(c.arc(0, 0, 250 + 60 * i, 0, 7), c.set_source_rgba(1, 1, 1, 0.16), c.fill()) for i in range(3)]; c.restore(); croc_egg(c, 540, 1190, 3.5); c.save(); c.translate(540, 1210); c.scale(1.25, 1.25)
    c.move_to(-46, 44); c.curve_to(-80, -10, -40, -70, 20, -60); c.curve_to(64, -50, 70, 4, 30, 22); c.curve_to(0, 34, -20, 8, 4, -6); stroke(c, INK, 40); c.move_to(-46, 44); c.curve_to(-80, -10, -40, -70, 20, -60); c.curve_to(64, -50, 70, 4, 30, 22); c.curve_to(0, 34, -20, 8, 4, -6); stroke(c, CROC, 25); c.arc(8, -8, 7, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 5); c.restore()
    croc(c, 330, 1800, 1.0, t, "sad", 1); [(c.move_to(780 + 60 * i, 1800), c.line_to(780 + 60 * i, 1690), stroke(c, GREEN, 9), [(c.arc(780 + 60 * i + 18 * math.cos(j * 1.257), 1680 + 18 * math.sin(j * 1.257), 14, 0, 7), fillstroke(c, (PINK, WHITE, GOLD)[i], INK, 4)) for j in range(5)], c.arc(780 + 60 * i, 1680, 11, 0, 7), fillstroke(c, GOLD, INK, 4)) for i in range(3)]; tag(c, "ONE LITTLE GIRL", 540, 800, ease_back((t - t0 - 0.5) / 0.35) if t0 + 0.5 < t < m else 0, 72, INK, WHITE, -0.02)
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(540, 800); SC(c, k); rrect(c, -330, -90, 660, 180, 24); fillstroke(c, BLUE, INK, 12); text(c, "DNA TEST TIME", 0, 27, 74, WHITE); c.restore()


def s_dna(c, ck, lips, t):
    t0 = ck.scene_t[DNA][0]; a, m = at(ck, DNA, 0.20), at(ck, DNA, 0.66); bg(c, (0.36, 0.22, 0.50), (0.26, 0.16, 0.34)); cam(c, z=1.03 + 0.05 * ease_inout((t - m) / 0.4), shake=kick(t, a, 16) + kick(t, m, 28), t=t); [(c.move_to(q, 600), c.line_to(q + 60, 600), c.line_to(q + 190 - 80 * i, 1560), c.line_to(q - 190 - 80 * i, 1560), c.close_path(), c.set_source_rgba(1, 1, 0.7, 0.14), c.fill()) for i, q in enumerate((250, 540, 830))]
    rrect(c, 170, 690, 740, 510, 24); fillstroke(c, PAPER, INK, 14); text(c, "THE DNA SHOW", 540, 780, 78, (0.50, 0.28, 0.66)); c.move_to(210, 812); c.line_to(870, 812); stroke(c, INK, 8); text(c, "MOM", 330, 930, 78, INK); text(c, "DAD", 330, 1100, 78, INK)
    if t > a: v = 99.9 * ease_out((t - a) / 0.8); text(c, f"{v:.1f}%", 690, 935, 104, GREEN)
    if t > m: slam(c, "NOBODY", 690, 1075, 100, t, m, -0.05)
    croc(c, 330, 1720, 1.0, t, "smug" if t < m else "happy", 1, 0 if t < m else 0.4); c.save(); c.translate(860, 1830); rrect(c, -130, -190, 260, 60, 20); fillstroke(c, RED, INK, 12); rrect(c, -130, -420, 260, 240, 40); fillstroke(c, RED, INK, 12); [(c.rectangle(d * 100 - 14, -130, 28, 130), fillstroke(c, WOOD, INK, 9)) for d in (-1, 1)]; text(c, "DAD", 0, -270, 84, WHITE); [(c.move_to(-126, -416), c.line_to(-126 + 110 * math.cos(q), -416 + 110 * math.sin(q))) for q in (0.1, 0.6, 1.1, 1.5)]; stroke(c, WHITE, 4); [(c.new_sub_path(), c.arc(-126, -416, r, 0, 1.55), stroke(c, WHITE, 4)) for r in (50, 90)]; c.restore(); (confetti(c, t, 44) if t > m else None)


WOOD = (0.56, 0.38, 0.26)


def s_how(c, ck, lips, t):
    t0 = ck.scene_t[HOW][0]; a, m = at(ck, HOW, 0.40), at(ck, HOW, 0.72); q = ease_inout((t - m) / 0.4); bg(c, (1.0, 0.90, 0.92), (0.94, 0.74, 0.78)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m + 0.4, 20), t=t); egg(c, 400, 1300, 2.5, t, "happy" if t < a or t > m else "shock"); x = 1200 - 330 * ease_out((t - a) / 0.5) - 250 * q; s = 1.05 * (1 - 0.25 * q)
    if t > a:
        c.save(); c.translate(x, 1340 + 10 * math.sin(t * 5)); c.scale(s, s); w_ = 10 * math.sin(t * 12) * (q < 1); [(c.move_to(d * 26, 70), c.line_to(d * 28 + w_ * d, 118), stroke(c, INK, 11)) for d in (-1, 1)]; c.arc(0, 0, 88, 0, 7); fillstroke(c, (1.0, 0.86, 0.72), INK, 10); [(c.arc(d * 30, -14, 17, 0, 7), fillstroke(c, WHITE, INK, 5), c.arc(d * 30 - 5, -13, 8, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; [(c.move_to(0, 18), c.curve_to(d * 14, 2, d * 44, 10, d * 58, -4), c.curve_to(d * 50, 34, d * 22, 40, 0, 26), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(0.24, 0.16, 0.12); c.fill(); c.arc(0, -40, 74, 1.12 * math.pi, 1.88 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 9); c.move_to(-60, -62); c.line_to(-112, -58); stroke(c, INK, 20); c.move_to(-60, -62); c.line_to(-108, -58); stroke(c, BLUE, 9); c.restore()
        tag(c, "TOTALLY A BOY", 780, 1060, ease_back((t - a - 0.35) / 0.25) if a + 0.35 < t < m else 0, 62, WHITE, BLUE, 0.04); tag(c, "HER OWN CELL", 800, 1540, ease_back((t - a - 0.6) / 0.25) if a + 0.6 < t < m + 0.2 else 0, 58, INK, WHITE, -0.03)
    tag(c, "HER EGG", 400, 1630, 1 if t > t0 + 0.2 else 0, 66, INK, GOLD, -0.02); (hearts(c, 520, 1100, t, 9, 300, 260), burst(c, 540, 1310, (t - m - 0.4) / 0.4, 260, 460, 16, RED, 15), tag(c, "GOOD ENOUGH!", 540, 850, ease_back((t - m - 0.35) / 0.25), 98, WHITE, RED, -0.03)) if t > m + 0.35 else tag(c, "NO SPERM? NO PROBLEM.", 540, 830, ease_back((t - t0 - 0.4) / 0.3) if t > t0 + 0.4 else 0, 64, INK, WHITE, 0.02)


def s_club(c, ck, lips, t):
    t0 = ck.scene_t[CLUB][0]; T = [at(ck, CLUB, f) for f in (0.24, 0.46, 0.72)]; bg(c, NIGHT, (0.36, 0.26, 0.44)); cam(c, z=1.03, shake=sum(kick(t, q, 13) for q in T), t=t); g = 0.75 + 0.25 * (math.sin(t * 9) > -0.6); c.save(); c.translate(540, 850); rrect(c, -400, -140, 800, 270, 40); c.set_source_rgba(1.0, 0.36, 0.62, 0.25 * g); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgba(1.0, 0.46, 0.70, g); c.set_line_width(13); c.stroke(); text(c, "NO BOYS", 0, -16, 116, (1.0, 0.72, 0.84)); text(c, "CLUB", 0, 88, 96, (0.62, 0.92, 1.0)); c.restore(); j = lambda q: 22 * abs(math.sin(t * 6 + q))
    c.save(); c.translate(280, 1270); SC(c, ease_back((t - T[0]) / 0.28) if t > T[0] else 0.001); shark(c, 0, -j(0), 1.0, t); c.restore(); c.save(); c.translate(810, 1440); SC(c, ease_back((t - T[1]) / 0.28) if t > T[1] else 0.001); snake(c, 0, -j(1) * 0.4, 1.12, t); c.restore()
    if t > T[2]: k = ease_back((t - T[2]) / 0.28); c.save(); c.translate(420, 1810); SC(c, k); croc(c, 0, -j(2), 1.0, t, "smug", 1, 0, False); c.restore()
    for T_, x, y, lab in ((T[0], 280, 1420, "SHARK"), (T[1], 810, 1555, "PYTHON"), (T[2], 760, 1840, "KOMODO DRAGON")): tag(c, lab, x, y, ease_back((t - T_) / 0.25) if t > T_ else 0, 50, INK, GOLD, -0.02)


def s_mammal(c, ck, lips, t):
    t0 = ck.scene_t[MAMMAL][0]; a, m = at(ck, MAMMAL, 0.16), at(ck, MAMMAL, 0.62); bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, a, 24) + kick(t, m, 14) + kick(t, m + 0.35, 14), t=t); character(c, "doc", 200, 1810, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); text(c, "HUMANS?", 540, 800, 120, INK); (slam(c, "NOPE.", 560, 970, 140, t, a, -0.04)); rrect(c, 400, 1130, 600, 640, 24); fillstroke(c, PAPER, INK, 13); text(c, "BABY PERMIT", 700, 1220, 68, INK)
    for i, (lab, T_, col) in enumerate((("MOM", m, PINK), ("DAD", m + 0.35, BLUE))):
        x = 555 + 290 * i; c.set_dash([18, 14]); rrect(c, x - 120, 1290, 240, 210, 18); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.set_dash([]); k = clamp((t - T_) / 0.14); z = 1 + 1.4 * (1 - ease_out(k))
        if t > T_: c.save(); c.translate(x, 1395); c.rotate(-0.12 + 0.2 * i); c.scale(z, z); c.arc(0, 0, 92, 0, 7); c.set_source_rgb(*col); c.set_line_width(13); c.stroke(); text(c, lab, 0, 24, 74, col); c.restore()
        else: text(c, lab, x, 1412, 60, (0.74, 0.70, 0.62))
    text(c, "BOTH STAMPS", 700, 1600, 62, INK); text(c, "REQUIRED", 700, 1690, 82, RED)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.58); e = ck.times[END][1] + 0.35; bg(c, (0.98, 0.88, 0.80), (0.80, 0.62, 0.54)); cam(c, z=1.03 + 0.05 * ease_inout((t - e) / 0.3), shake=kick(t, m, 14) + kick(t, e, 24), t=t); rrect(c, 90, 1330, 900, 330, 70); fillstroke(c, (0.42, 0.62, 0.80), INK, 14)
    character(c, "girl", 330, 1790, 2.5, "deadpan" if t < e else "shocked", t, 1, t % 3 < 0.1); croc(c, 720, 1640, 0.82, t, "bored" if t < e else "shock", -1, 0 if t < e else 0.8); rrect(c, 70, 1610, 940, 210, 60); fillstroke(c, (0.36, 0.56, 0.74), INK, 14); c.save(); c.translate(500, 1600); c.move_to(-60, -90); c.line_to(60, -90); c.line_to(46, 10); c.line_to(-46, 10); c.close_path(); fillstroke(c, PINK, INK, 10); [(c.arc(-30 + 30 * i, -98 - 14 * (i == 1), 30, 0, 7), fillstroke(c, (WHITE, (0.60, 0.40, 0.28), WHITE)[i], INK, 8)) for i in range(3)]; c.restore()
    if t < m: tag(c, "STILL SINGLE", 540, 860, ease_back((t - t0 - 0.35) / 0.3) if t > t0 + 0.35 else 0, 96, INK, GOLD, -0.03); tag(c, "IT'S FINE.", 540, 1080, ease_back((t - t0 - 0.9) / 0.3) if t > t0 + 0.9 else 0, 72, WHITE, GREEN, 0.03)
    else: tag(c, "RULE NO. 1: NO EGGS", 540, 860, ease_back((t - m) / 0.28), 76, WHITE, RED, -0.02)
    if t > e: q = clamp((t - e) / 0.35); croc_egg(c, 500, 1500 - 60 * ease_back(q), 1.35 * ease_back(q), 0.1 * math.sin(t * 9)); tag(c, "UH OH.", 700, 1150, ease_back((t - e) / 0.22), 104, WHITE, BLUE, 0.05)


DRAW = [s_hook, s_eggs, s_sad, s_dna, s_how, s_club, s_mammal, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"cricky": 1.8, "popeggs": 0.9, "zipk": 0.4, "qmark": 0.5, "softp": 1.6, "labb": 0.5, "drumr": 1.1, "crowdoh": 0.9, "tiptoe": 0.9, "kissp": 0.35, "beatc": 2.2, "popk2": 0.2, "wrongb": 0.5, "stmpk": 0.3, "spoon": 0.7, "eggdrop": 0.45}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; m = A(MAMMAL, 0.62)
    ev = [(0.05, "cricky"), (A(HOOK, 0.76), "popeggs"), (S(EGGS) + 0.35, "zipk"), (A(EGGS, 0.46), "qmark"), (S(SAD) + 0.2, "softp"), (A(SAD, 0.66), "labb"), (A(DNA, 0.66) - 1.05, "drumr"), (A(DNA, 0.66), "crowdoh"), (A(HOW, 0.40), "tiptoe"), (A(HOW, 0.72) + 0.4, "kissp"), (S(CLUB) + 0.1, "beatc"), (A(MAMMAL, 0.16), "wrongb"), (m, "stmpk"), (m + 0.35, "stmpk"), (S(END) + 0.35, "spoon"), (ck.times[END][1] + 0.35, "eggdrop")]
    ev += [(A(CLUB, f), "popk2") for f in (0.24, 0.46, 0.72)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "cricky": return 0.04 * S(4300) * (np.sin(2 * np.pi * 27 * t) > 0) * ((t % 0.6) < 0.3)
    if kind == "popeggs": q = t % 0.055; return 0.10 * S(500 + 600 * t / d + 4000 * q) * np.exp(-q * 60)
    if kind == "zipk": return 0.10 * S(400 + 1000 * t / d) * fade
    if kind == "qmark": return 0.11 * S(360 + 420 * t / d) * fade
    if kind == "softp": return arp((523, 494, 440, 392), 0.34, 0.045, 3)
    if kind == "labb": return 0.07 * S(np.where((t % 0.24) < 0.12, 988, 1319)) * fade
    if kind == "drumr": return 0.09 * (nz - lo(6)) * (0.55 + 0.45 * np.sign(S(24))) * np.linspace(0.3, 1, n) * 0.7
    if kind == "crowdoh": return 0.05 * sum(S(f * (1.15 - 0.2 * t / d)) for f in (220, 277, 330)) * fade + 0.03 * lo(9) * fade
    if kind == "tiptoe": q = t % 0.15; return 0.10 * S(720 + 120 * (np.floor(t / 0.15) % 2)) * np.exp(-q * 38)
    if kind == "kissp": return 0.14 * S(650 + 1700 * t / d) * fade
    if kind == "beatc": q = t % 0.36; return (0.14 * S(70) * np.exp(-q * 18) + 0.03 * nz * np.exp(-((t + 0.18) % 0.36) * 60)) * np.minimum(1, (d - t) * 3)
    if kind == "popk2": return 0.12 * S(480 + 1500 * t) * np.exp(-t * 24)
    if kind == "wrongb": return 0.08 * np.sign(S(140)) * 0.6 * np.minimum(1, (d - t) * 7)
    if kind == "stmpk": return 0.21 * S(110) * np.exp(-t * 24) + 0.07 * lo(5) * np.exp(-t * 40)
    if kind == "spoon": return 0.05 * (S(2600) + 0.5 * S(3900)) * np.exp(-(t % 0.35) * 16)
    return 0.13 * S(260 + 900 * t) * np.exp(-t * 10) + 0.08 * S(140) * np.exp(-t * 18)
