"""152 "Malaria for an STD": hand-animated Reel. Villain: a smug corkscrew germ. Hired hand: a mosquito with a doctor's bag. The body is a sauna."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.clarity import brain
from films.octoheart import confetti

# beats (briefs/152_malaria_for_an_std.json)
HOOK, BRAINB, FRENCH, NEAP, IDEA, GAVE, HOT, STOP, RESULT, NOBEL, TODAY, EIGHT, TEST = range(13)
SHOTS = [HOOK, BRAINB, FRENCH, IDEA, GAVE, STOP, RESULT, NOBEL, TODAY, EIGHT]
GERM, GERMD, SEPIA, SEPIAF, HOTC, COOL, WOOD, SICK = (0.66, 0.46, 0.84), (0.46, 0.28, 0.66), (0.95, 0.88, 0.76), (0.78, 0.66, 0.52), (1.0, 0.56, 0.34), (0.78, 0.91, 0.98), (0.72, 0.50, 0.32), (0.76, 0.88, 0.62)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def germ(c, x, y, s, t, mood="smug", r=0.0, hat=True, seed=0, melt=0.0, face=1):
    """Sir Corkscrew: a spiral bacterium with a top hat and a monocle. (x, y) = middle of the face."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s * (1 - 0.45 * melt)); sp = 9 if mood == "hot" else 4
    for lw, col in ((44, INK), (28, GERM)):
        c.move_to(0, 30)
        for i in range(1, 61): u = i / 60; c.line_to((46 - 16 * u) * math.sin(u * 15 + t * sp + seed) * min(1, u * 5), 30 + 230 * u)
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(lw); c.set_source_rgb(*col); c.stroke()
    c.arc(0, 0, 66, 0, 7); fillstroke(c, GERM, INK, 9); [(oval(c, a, b, q, q * 0.8), c.set_source_rgb(*GERMD), c.fill()) for a, b, q in ((-44, 22, 8), (46, 26, 7), (-34, -34, 6))]
    for d in (-1, 1):
        if mood == "dead": [(c.move_to(d * 26 - 11, -6 - 11 * q), c.line_to(d * 26 + 11, -6 + 11 * q)) for q in (-1, 1)]; stroke(c, INK, 7); continue
        c.arc(d * 26, -6, 20, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 26 + 4, -4, 9 if mood != "hot" else 6, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "smug": c.rectangle(d * 26 - 22, -29, 44, 16); c.set_source_rgb(*GERM); c.fill(); c.move_to(d * 26 - 21, -13); c.line_to(d * 26 + 21, -13); stroke(c, INK, 6)
    if mood == "smug" and hat: c.arc(26, -6, 27, 0, 7); stroke(c, GOLD, 6); c.move_to(48, 10); c.curve_to(66, 40, 60, 70, 44, 84); stroke(c, GOLD, 4)
    if mood == "smug": c.move_to(-18, 32); c.curve_to(-4, 44, 16, 42, 28, 26); stroke(c, INK, 7)
    elif mood == "hot": oval(c, 0, 36, 14, 12); c.set_source_rgb(*INK); c.fill(); [(lambda v: (oval(c, d * (66 + 24 * v), -30 + 80 * v * v, 8, 13), c.set_source_rgba(0.30, 0.62, 0.95, 1 - v), c.fill()))((t * 1.3 + 0.5 * (d > 0)) % 1) for d in (-1, 1)]
    else: c.move_to(-16, 34); c.line_to(16, 34); stroke(c, INK, 7)
    if hat: c.save(); c.translate(-6, -58); c.rotate(-0.10 - 0.5 * (mood in ("hot", "dead"))); c.rectangle(-34, -72, 68, 74); fillstroke(c, (0.16, 0.16, 0.22), INK, 7); c.rectangle(-34, -20, 68, 16); c.set_source_rgb(*RED); c.fill(); rrect(c, -58, -6, 116, 15, 7); fillstroke(c, (0.16, 0.16, 0.22), INK, 6); c.restore()
    c.restore()


def mosquito(c, x, y, s, t, bag=True, face=1, mood="cool"):
    c.save(); c.translate(x + 7 * math.sin(t * 9), y + 9 * math.sin(t * 7)); c.scale(s * face, s); q = 0.3 + 0.7 * abs(math.sin(t * 40))
    for r in (-0.9, -0.35): c.save(); c.translate(-16, -34); c.rotate(r); c.scale(1, q); oval(c, -66, 0, 74, 24); c.restore(); c.set_source_rgba(0.90, 0.96, 1, 0.9); c.fill_preserve(); stroke(c, INK, 6)
    for lx in (-30, -6, 18): c.move_to(lx, 20); c.line_to(lx - 18, 62); c.line_to(lx - 4, 104)
    stroke(c, INK, 6); c.save(); c.rotate(0.30); oval(c, -62, 8, 62, 23); c.restore(); fillstroke(c, (0.52, 0.52, 0.60), INK, 8); [(c.move_to(-86 + 26 * i, -36 + 8 * i), c.line_to(-94 + 26 * i, 6 + 8 * i)) for i in range(3)]; stroke(c, INK, 6); oval(c, 6, -8, 40, 36); fillstroke(c, (0.62, 0.62, 0.70), INK, 8); c.arc(62, -26, 37, 0, 7); fillstroke(c, (0.62, 0.62, 0.70), INK, 8)
    c.move_to(92, -10); c.line_to(150, 34); stroke(c, INK, 11); [(c.arc(56 + d * 18, -34, 15, 0, 7), fillstroke(c, WHITE, INK, 5), c.arc(59 + d * 18, -32, 7, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.move_to(48, -8); c.curve_to(58, 0, 70, 0, 78, -10); stroke(c, INK, 5); c.arc(60, -66, 15, 0, 7); fillstroke(c, (0.82, 0.86, 0.90), INK, 6); c.arc(60, -66, 4, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.move_to(26, -46); c.line_to(94, -52); stroke(c, INK, 6)
    if bag: c.move_to(14, 104); c.line_to(14, 118); rrect(c, -44, 112, 112, 78, 12); fillstroke(c, (0.42, 0.28, 0.20), INK, 9); c.rectangle(4, 132, 16, 42); c.rectangle(-9, 145, 42, 16); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()


def thermo(c, x, y, h, k, lab):
    rrect(c, x - 42, y - h, 84, h, 42); fillstroke(c, WHITE, INK, 11); f = (h - 70) * k; rrect(c, x - 18, y - 30 - f, 36, f + 40, 18); c.set_source_rgb(*RED); c.fill(); c.arc(x, y + 18, 66, 0, 7); fillstroke(c, RED, INK, 11); [(c.move_to(x + 46, y - 60 - i * (h - 110) / 7), c.line_to(x + 72, y - 60 - i * (h - 110) / 7)) for i in range(8)]; stroke(c, INK, 6); rrect(c, x - 110, y + 100, 220, 96, 18); fillstroke(c, (0.14, 0.14, 0.20), INK, 10); text(c, lab, x, y + 172, 66, (1.0, 0.62, 0.44))


def flames(c, x, y, w, t, n=7, s=1.0):
    for col, k in ((RED, 1.0), (GOLD, 0.58)):
        for i in range(n): X = x + w * ((i + 0.5) / n - 0.5); h = s * k * (120 + 40 * math.sin(t * 9 + i * 1.9)); b = s * k * 52; c.move_to(X - b, y); c.curve_to(X - b, y - h * 0.5, X - 6, y - h * 0.5, X + 8 * math.sin(t * 11 + i), y - h); c.curve_to(X + 8, y - h * 0.5, X + b, y - h * 0.5, X + b, y); c.close_path(); fillstroke(c, col, INK if k == 1 else col, 7 if k == 1 else 1)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    d0, d1 = ck.times[HOOK]; m = d0 + (d1 - d0) * 0.70; bg(c, SEPIA, SEPIAF); cam(c, z=1.02 + 0.04 * clamp(t / 3) + 0.02 * (t > m), shake=kick(t, 0.03, 12) + kick(t, m, 24), t=t)
    rrect(c, 60, 700, 330, 140, 22); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "1917", 225, 806, 116, GOLD)
    character(c, "boy", 370, 1810, 2.5, "deadpan" if t < m else "shocked", t, 1, t % 3 < 0.1); character(c, "doc", 850, 1810, 2.5, "point", t, -1, t % 3.3 < 0.1, lips.level(t)); mosquito(c, 590, 1130 + 20 * math.sin(t * 2), 1.75, t, True, -1)
    tag(c, "YOUR MEDICINE", 640, 900, ease_back((t - m) / 0.25) if t > m else 0, 80, WHITE, RED, -0.03); (germ(c, 118, 1230, 0.85, t, "smug", 0.08, True) if t < m else germ(c, 118, 1230, 0.85, t, "hot", 0.08, True))


def s_brain(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(BRAINB)][0]; d0, d1 = ck.times[BRAINB]; m = d0 + (d1 - d0) * 0.60; bg(c, (0.99, 0.86, 0.88), (0.99, 0.86, 0.88), False); cam(c, z=1.03 + 0.04 * ease_inout((t - m) / 0.4), shake=kick(t, m, 20), t=t); q = ease_inout((t - m + 0.35) / 0.5)
    brain(c, 730, 1180 + 8 * math.sin(t * 2), 270, 0.4 + 0.05 * math.sin(t), t, (-0.8, 0.5)); germ(c, 270 + 160 * q, 1310 - 170 * q, 1.55 - 0.1 * q, t, "smug", 0.10 * math.sin(t * 2), True); tag(c, "SYPHILIS", 330, 830, ease_back((t - t0 - 0.35) / 0.3) if t0 + 0.35 < t < m + 0.05 else 0, 92, WHITE, GERMD, -0.04); speech(c, 690, 775, "WHO LET YOU IN?", ease_back((t - m - 0.1) / 0.25) if t > m + 0.1 else 0, (10, 130), 58)


def s_blame(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(FRENCH)][0]; d0, d1 = ck.times[FRENCH]; n0, n1 = ck.times[NEAP]; a, b = d0 + (d1 - d0) * 0.52, n0 + (n1 - n0) * 0.42; bg(c, (0.98, 0.92, 0.78), (0.80, 0.70, 0.52)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, b, 14), t=t)
    for x, kd, lab, col, f, T in ((190, "boy", "ITALY", (0.24, 0.62, 0.36), 1, a), (890, "girl", "FRANCE", (0.26, 0.44, 0.80), -1, b)):
        character(c, kd, x, 1810, 2.45, "point" if t > T else "deadpan", t, f, t % (2.8 + 0.3 * f) < 0.1); tag(c, lab, x + 10 * f, 1210, ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0, 58, WHITE, col, 0)
    germ(c, 540, 1420 + 10 * math.sin(t * 2), 1.35, t, "smug", 0.06 * math.sin(t * 3), True)
    for T, lab, x, y, tx in ((a, "THE FRENCH DISEASE", 455, 800, -200), (b, "THE NEAPOLITAN DISEASE", 575, 990, 250)): speech(c, x, y, lab, ease_back((t - T) / 0.25) if t > T else 0, (tx, 160 if tx > 0 else 330), 58 if tx < 0 else 54)


def s_idea(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(IDEA)][0]; d0, d1 = ck.times[IDEA]; m = d1 - 0.42; bg(c, SEPIA, SEPIAF); cam(c, z=1.03 + 0.05 * ease_out((t - m) / 0.2) * (t > m), shake=kick(t, m, 24), t=t); rrect(c, 60, 700, 330, 140, 22); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "1917", 225, 806, 116, GOLD); character(c, "doc", 390, 1810, 2.8, "think" if t < m else "wave", t, 1, t % 3 < 0.1, lips.level(t)); on = t > m
    c.save(); c.translate(760, 1060); (([(c.move_to(200 * math.cos(a), 200 * math.sin(a)), c.line_to((260 + 14 * math.sin(t * 9)) * math.cos(a), (260 + 14 * math.sin(t * 9)) * math.sin(a))) for a in [i * math.pi / 6 for i in range(12)]], stroke(c, HOTC, 15)) if on else None); c.arc(0, 0, 150, 0.75 * math.pi, 2.25 * math.pi); c.line_to(62, 170); c.line_to(-62, 170); c.close_path(); fillstroke(c, (1, 0.88, 0.40) if on else (0.90, 0.92, 0.94), INK, 13); rrect(c, -58, 172, 116, 84, 14); fillstroke(c, (0.70, 0.72, 0.78), INK, 11); c.restore()
    if on: flames(c, 760, 1160, 170, t, 3, 1.15); tag(c, "FEVER", 740, 1420, ease_back((t - m) / 0.25), 110, WHITE, RED, -0.04)


def s_gave(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(GAVE)][0]; d0, d1 = ck.times[GAVE]; h0, h1 = ck.times[HOT]; bite = d0 + (d1 - d0) * 0.55
    if t < h0 - 0.05:
        bg(c, SEPIA, SEPIAF); cam(c, z=1.03, shake=kick(t, bite, 18), t=t); rrect(c, 360, 1540, 660, 90, 26); fillstroke(c, WHITE, INK, 12); [c.rectangle(x, 1630, 32, 200) or fillstroke(c, (0.60, 0.46, 0.34), INK, 9) for x in (410, 930)]; rrect(c, 380, 1450, 170, 96, 40); fillstroke(c, (0.92, 0.95, 1.0), INK, 10); c.save(); c.translate(480, 1488); c.rotate(-math.pi / 2); c.translate(0, 210 * 1.9); hot = t > bite; c.restore()
        c.save(); c.translate(1000, 1480); c.rotate(-math.pi / 2 + 0.02 * math.sin(t * 30) * hot); character(c, "boy", 0, 0, 2.4, "deadpan" if not hot else "shocked", t, 1, t % 2 < 0.1); c.restore(); rrect(c, 620, 1400, 410, 160, 50); fillstroke(c, (0.62, 0.76, 0.88), INK, 12); q = ease_inout((t - t0 - 0.1) / max(0.4, bite - t0 - 0.1)); mosquito(c, 120 + 150 * q, 1000 + 270 * q, 1.65, t, True, 1); tag(c, "ON PURPOSE", 560, 830, ease_back((t - bite) / 0.25) if t > bite else 0, 104, WHITE, RED, -0.03); (burst(c, 480, 1390, (t - bite) / 0.35, 30, 130, 10, RED, 11) if t > bite else None); return
    u = ease_inout((t - h0) / max(0.6, (h1 - h0) * 0.7)); pop = h1 - 0.45; M = lambda a, b: tuple(p + (q - p) * u for p, q in zip(a, b)); bg(c, M((1.0, 0.88, 0.70), (1.0, 0.58, 0.36)), M((0.86, 0.62, 0.40), (0.72, 0.34, 0.22))); cam(c, z=1.03, shake=5 * u + kick(t, pop, 24), t=t)
    for i in range(7): c.move_to(-200, 700 + 130 * i); c.line_to(1300, 700 + 130 * i)
    c.set_source_rgba(0.50, 0.22, 0.12, 0.28); c.set_line_width(8); c.stroke(); thermo(c, 900, 1500, 760, 0.35 + 0.62 * u, f"{37 + 4 * u:.0f}°C"); flames(c, 420, 1850, 760, t, 7, 0.5 + 0.9 * u); dead = t > pop; [germ(c, x, y + 40 * dead, s, t, "dead" if dead else "hot" if u > 0.25 else "smug", r + 0.4 * dead * d, True, i, 0.6 * u * (0.6 + 0.4 * math.sin(t * 9 + i)) if not dead else 0.75) for i, (x, y, s, r, d) in enumerate(((250, 1130, 1.25, 0.05, 1), (560, 1260, 1.45, -0.05, -1)))]
    tag(c, "BODY SAUNA", 390, 790, ease_back((t - h0 - 0.2) / 0.3) if t > h0 + 0.2 else 0, 88, INK, GOLD, -0.03)


def s_stop(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(STOP)][0]; d0, d1 = ck.times[STOP]; m = d0 + (d1 - d0) * 0.62; bg(c, COOL, (0.60, 0.78, 0.88)); cam(c, z=1.03, shake=kick(t, m, 20), t=t); q = ease_in((t - m) / 0.35); f = clamp((t - m) / 0.6); mosquito(c, 760 + 60 * f, 1080 + 420 * f * f, 1.75, t if t < m else m, False, -1); character(c, "doc", 260, 1810, 2.5, "point", t, 1, t % 3 < 0.1, lips.level(t))
    c.save(); c.translate(560, 1500 if t < m else 1500); rrect(c, -86, -170, 172, 260, 22); fillstroke(c, (0.60, 0.36, 0.20), INK, 12); rrect(c, -100, -210, 200, 54, 12); fillstroke(c, WHITE, INK, 10); rrect(c, -86, -90, 172, 120, 0); fillstroke(c, WHITE, INK, 8); text(c, "QUININE", 0, -14, 40, INK); c.restore()
    if t > m: burst(c, 760, 1080, (t - m) / 0.4, 60, 230, 14, WHITE, 15); tag(c, "MALARIA: OFF", 640, 830, ease_back((t - m) / 0.25), 90, WHITE, (0.24, 0.62, 0.40), -0.03)


def s_result(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(RESULT)][0]; d0, d1 = ck.times[RESULT]; a, b = d0 + (d1 - d0) * 0.42, d0 + (d1 - d0) * 0.76; bg(c, (0.92, 0.90, 0.86), (0.76, 0.72, 0.66)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, b, 18), t=t)
    for i in range(4):
        x = 160 + 253 * i; well = i == 0; character(c, "boy" if i % 2 == 0 else "girl", x, 1720, 2.0, "wave" if well and t > a else "deadpan", t + i, 1, (t + i) % 2.9 < 0.1)
        if well and t > a: k = ease_back((t - a) / 0.25); c.arc(x, 1180, 56 * max(k, 0.01), 0, 7); fillstroke(c, (0.24, 0.70, 0.40), INK, 9); c.move_to(x - 25, 1182); c.line_to(x - 6, 1204); c.line_to(x + 28, 1156); stroke(c, WHITE, 13)
    if t > a: tag(c, "1 IN 4 RECOVERED", 540, 850, ease_back((t - a) / 0.25), 90, WHITE, (0.24, 0.62, 0.40), -0.02)
    if t > b: tag(c, "SOME DIED", 650, 1010, ease_back((t - b) / 0.25), 90, WHITE, INK, 0.03)


def s_nobel(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(NOBEL)][0]; d0, d1 = ck.times[NOBEL]; m = d0 + (d1 - d0) * 0.66; bg(c, (0.30, 0.34, 0.62), (0.62, 0.44, 0.26)); cam(c, z=1.03 + 0.04 * ease_out((t - m) / 0.3) * (t > m), shake=kick(t, m, 22), t=t)
    for i in range(12): a = i * math.pi / 6 + t * 0.3; c.move_to(540, 1180); c.line_to(540 + 1600 * math.cos(a), 1180 + 1600 * math.sin(a)); c.line_to(540 + 1600 * math.cos(a + 0.26), 1180 + 1600 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 0.92, 0.60, 0.16); c.fill()
    c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 9); rrect(c, 290, 1500, 500, 420, 14); fillstroke(c, GOLD, INK, 13); text(c, "1927", 540, 1690, 150, INK); mosquito(c, 520, 1330, 2.0, t, False, 1); tag(c, "NOBEL PRIZE", 540, 840, ease_back((t - m) / 0.25) if t > m else 0, 122, INK, GOLD, -0.03)
    if t > m: k = ease_back((t - m) / 0.3); c.save(); c.translate(540, 1060); SC(c, k); c.restore(); c.save(); c.translate(870, 1230 + 8 * math.sin(t * 3)); SC(c, k); [(c.move_to(d * 44, -190), c.line_to(d * 12, -60)) for d in (-1, 1)]; stroke(c, BLUE, 26); c.arc(0, 0, 92, 0, 7); fillstroke(c, GOLD, INK, 12); c.arc(0, 0, 70, 0, 7); stroke(c, (0.72, 0.50, 0.12), 6); text(c, "#1", 0, 28, 80, INK); c.restore(); confetti(c, t)
    character(c, "doc", 170, 1810, 1.9, "wave", t, 1, t % 3 < 0.1, 0)


def s_today(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(TODAY)][0]; d0, d1 = ck.times[TODAY]; m = d0 + (d1 - d0) * 0.66; bg(c, (0.84, 0.95, 0.92), (0.60, 0.80, 0.76)); cam(c, z=1.03, shake=kick(t, m, 26), t=t); fl = clamp((t - m) / 0.7); germ(c, 760 + 420 * fl, 1330 - 420 * math.sin(math.pi * 0.7 * fl), 1.6, t, "smug" if t < m else "dead", 7 * fl, True); character(c, "doc", 210, 1810, 2.5, "point", t, 1, t % 3 < 0.1, lips.level(t))
    X = 430 + 150 * ease_in((t - m + 0.12) / 0.12) - 90 * ease_out((t - m) / 0.4) * (t > m); c.save(); c.translate(X, 1430); c.rotate(-0.10); rrect(c, -110, -62, 220, 124, 62); fillstroke(c, WHITE, INK, 12); c.save(); c.rectangle(0, -80, 140, 160); c.clip(); rrect(c, -110, -62, 220, 124, 62); fillstroke(c, RED, INK, 12); c.restore(); [(c.arc(d * 24 - 20, -10, 10, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.move_to(-38, 16); c.line_to(0, 16); stroke(c, INK, 7); [(c.move_to(d * 40, 60), c.line_to(d * 50 + 14 * math.sin(t * 12 + d), 118)) for d in (-1, 1)]; stroke(c, INK, 11); c.restore()
    if t > m: burst(c, 720, 1330, (t - m) / 0.4, 90, 280, 15, GOLD, 15)
    tag(c, "ANTIBIOTICS", 540, 820, ease_back((t - t0 - 0.6) / 0.3) if t > t0 + 0.6 else 0, 104, WHITE, (0.24, 0.62, 0.40), -0.03)


def s_eight(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(EIGHT)][0]; d0, d1 = ck.times[EIGHT]; hit = d0 + (d1 - d0) * 0.42; e0, e1 = ck.times[TEST]; m = e0 + (e1 - e0) * 0.34; bg(c, (0.90, 0.86, 0.97), (0.72, 0.64, 0.84)); cam(c, z=1.03 + 0.03 * ease_inout((t - e0) / 0.4), shake=kick(t, hit, 20) + kick(t, m, 14), t=t)
    if t < e0 - 0.05:
        for i in range(24): k = ease_back((t - t0 - 0.05 * i) / 0.25) if t > t0 + 0.05 * i else 0; k > 0.03 and germ(c, 110 + 172 * (i % 6) + 10 * math.sin(t * 2 + i), 1080 + 220 * (i // 6), 0.56 * k, t, "smug", 0.12 * math.sin(t * 3 + i), i % 5 == 0, i)
        p = 1 + 0.5 * math.exp(-max(0, t - hit) * 8) * (t > hit); c.save(); c.translate(540, 810); c.scale(p, p); rrect(c, -400, -100, 800, 200, 28); fillstroke(c, WHITE, INK, 12); text(c, f"{8 * ease_out((t - t0) / max(0.3, hit - t0)):.0f} MILLION", 0, 14, 124, RED); text(c, "ADULTS, IN 2022", 0, 72, 50, INK); c.restore(); return
    character(c, "boy", 230, 1810, 2.4, "deadpan" if t < m else "wave", t, 1, t % 2.8 < 0.1); (germ(c, 440, 1330, 0.75, t, "smug", 0.08, True) if t < m else None); mosquito(c, 815, 1440, 1.4, t, True, -1); tag(c, "FEELS FINE", 330, 1090, ease_back((t - e0 - 0.1) / 0.25) if e0 + 0.1 < t < m else 0, 64, INK, WHITE, 0.05)
    if t > m: k = ease_back((t - m) / 0.3); c.save(); c.translate(540, 900); c.rotate(-0.02); SC(c, k); rrect(c, -410, -160, 820, 320, 28); fillstroke(c, WHITE, INK, 13); text(c, "GET TESTED", 0, -24, 126, RED); text(c, "IT BEATS MALARIA", 0, 92, 74, INK); c.restore(); speech(c, 800, 1200, "RUDE.", ease_back((t - m - 0.7) / 0.25) if t > m + 0.7 else 0, (-20, 130), 66)


DRAW = [s_hook, s_brain, s_blame, s_idea, s_gave, s_stop, s_result, s_nobel, s_today, s_eight]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"mozz": 1.2, "stampr": 0.3, "evil": 0.7, "blipa": 0.2, "bulb": 0.4, "bitep": 0.25, "fire": 1.7, "meltd": 0.6, "splatq": 0.4, "dingr": 0.4, "tolls": 0.8, "fan": 1.0, "punch": 0.35, "count": 0.8, "okk": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "mozz"), (F(HOOK, 0.70), "stampr"), (F(BRAINB, 0.60), "evil"), (F(FRENCH, 0.52), "blipa"), (F(NEAP, 0.42), "blipa"), (E(IDEA) - 0.40, "bulb"), (S(GAVE) + 0.1, "mozz"), (F(GAVE, 0.55), "bitep"), (at(HOT, 0.1), "fire"), (E(HOT) - 0.43, "meltd"), (F(STOP, 0.62), "splatq"), (F(RESULT, 0.42), "dingr"), (F(RESULT, 0.76), "tolls"), (F(NOBEL, 0.66), "fan"), (F(TODAY, 0.66) - 0.02, "punch"), (S(EIGHT) + 0.1, "count"), (F(TEST, 0.34), "okk")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "mozz": return 0.035 * np.sign(S(520 + 50 * S(5) + 60 * t)) * fade
    if kind == "stampr": return 0.24 * S(110) * np.exp(-t * 24) + 0.13 * lo(4) * np.exp(-t * 40)
    if kind == "evil": return 0.08 * (S(233 - 60 * t) + S(277 - 60 * t)) * fade * (0.6 + 0.4 * S(9))
    if kind == "blipa": return 0.11 * S(620 + 500 * t / d) * fade
    if kind == "bulb": return 0.09 * (S(1319) + 0.6 * S(1976)) * np.exp(-t * 9)
    if kind == "bitep": return 0.15 * S(1100 - 3000 * t) * np.exp(-t * 16)
    if kind == "fire": return 0.05 * lo(6) * fade * (0.7 + 0.3 * S(7)) * 1.6
    if kind == "meltd": return 0.10 * S(620 - 480 * t / d + 20 * S(15)) * fade
    if kind == "splatq": return 0.18 * lo(6) * np.exp(-t * 17) + 0.10 * S(230 - 340 * t) * np.exp(-t * 15)
    if kind == "dingr": return 0.08 * S(1175) * np.exp(-t * 8)
    if kind == "tolls": return 0.10 * (S(196) + 0.5 * S(392)) * np.exp(-t * 4)
    if kind == "fan": return 0.05 * sum(S(f) * (t > i * 0.12) * np.exp(-np.maximum(0, t - i * 0.12) * 4) for i, f in enumerate((523, 659, 784, 1047)))
    if kind == "punch": return 0.24 * S(140 - 160 * t) * np.exp(-t * 15) + 0.13 * lo(4) * np.exp(-t * 26)
    if kind == "count": return 0.06 * S(500 + 700 * t / d) * (0.5 + 0.5 * np.sign(S(22))) * fade
    return 0.07 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 8) for i, f in enumerate((784, 1047)))
