"""153 "Soy sauce, for science": hand-animated Reel. Lefty and Righty are two round food critics who sit on chairs. Nothing anatomical is drawn."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.clarity import brain
from films.twodads import swimmer
from films.octoheart import confetti

# beats (briefs/153_soy_sauce_science.json)
DIP, HEARD, TRUE_, CABLE, SKIN, NOTHING, MICE, STERILE, BACK, BABIES, SUSHI = range(11)
SHOTS = [DIP, HEARD, CABLE, NOTHING, MICE, BABIES, SUSHI]
PEACH, PEACHD, SOY, SOY2, RICE, SALMON, NORI, WALLC, TILE, LABW, LABF = (1.0, 0.84, 0.68), (0.93, 0.70, 0.54), (0.30, 0.16, 0.10), (0.46, 0.26, 0.16), (0.99, 0.98, 0.94), (1.0, 0.60, 0.42), (0.16, 0.26, 0.20), (1.0, 0.90, 0.78), (0.86, 0.66, 0.50), (0.84, 0.94, 0.96), (0.62, 0.78, 0.84)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def ball(c, x, y, s, t, who=0, mood="deadpan", gear="tache", arms="down", soy=0.0, look=0.0, r=0.0, legs=True):
    """Lefty (0) or Righty (1): a round critic with limbs. (x, y) = feet."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); b = 3 * math.sin(t * 2.6 + who * 1.3)
    if legs: [(c.move_to(d * 26, -44), c.line_to(d * 30, -4), c.line_to(d * 30 + d * 20, -2)) for d in (-1, 1)]; stroke(c, INK, 10)
    c.translate(0, b); A = {"down": (-108, -74, -96, -34), "up": (-118, -170, -134, -226), "hips": (-128, -104, -84, -74), "hold": (-104, -84, -52, -66)}[arms]; [(c.move_to(d * 80, -124), c.line_to(-d * A[0], A[1]), c.line_to(-d * A[2], A[3] - (8 * math.sin(t * 12 + d) if arms == "up" else 0))) for d in (-1, 1)]; stroke(c, INK, 10)
    c.arc(0, -130, 98, 0, 7); fillstroke(c, PEACH, INK, 10)
    if soy > 0: c.save(); c.arc(0, -130, 93, 0, 7); c.clip(); yy = -32 - 130 * soy; c.move_to(-120, yy); [c.line_to(-120 + 12 * i, yy + 7 * math.sin(i * 0.9 + t * 4)) for i in range(21)]; c.line_to(120, 20); c.line_to(-120, 20); c.close_path(); c.set_source_rgba(*SOY2, 0.88); c.fill(); c.restore(); c.arc(0, -130, 98, 0, 7); stroke(c, INK, 10)
    c.arc(-34, -176, 13, 0, 7); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    for d in (-1, 1):
        ex, ey = d * 32, -142
        if mood == "happy": c.arc(ex, ey + 4, 14, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        elif mood == "dead": [(c.move_to(ex - 11, ey - 11 * q), c.line_to(ex + 11, ey + 11 * q)) for q in (-1, 1)]; stroke(c, INK, 7)
        else:
            c.arc(ex, ey, 21, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(ex + 8 * look, ey + 2, 7 if mood == "shock" else 10, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "deadpan": c.rectangle(ex - 24, ey - 24, 48, 18); c.set_source_rgb(*PEACH); c.fill(); c.move_to(ex - 23, ey - 6); c.line_to(ex + 23, ey - 6); stroke(c, INK, 7)
        oval(c, d * 62, -112, 14, 9); c.set_source_rgba(*PINK, 0.55); c.fill()
    if gear == "tache" and mood != "shock": [(c.move_to(0, -112), c.curve_to(d * 14, -126, d * 38, -118, d * 52, -130), c.curve_to(d * 46, -98, d * 20, -94, 0, -104), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(0.34, 0.22, 0.16); c.fill()
    if mood == "shock": oval(c, 0, -94, 13, 16); c.set_source_rgb(*INK); c.fill()
    elif mood == "happy": c.arc(0, -98, 20, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)
    elif gear != "tache": c.move_to(-18, -88); c.line_to(18, -88); stroke(c, INK, 7)
    if gear == "goggles": [(c.arc(d * 32, -142, 31, 0, 7), c.set_source_rgba(0.55, 0.85, 1, 0.45), c.fill_preserve(), stroke(c, BLUE, 9)) for d in (-1, 1)]; c.move_to(-94, -152); c.line_to(-62, -146); c.move_to(94, -152); c.line_to(62, -146); stroke(c, BLUE, 11)
    if gear == "tache": c.move_to(-46, -52); c.line_to(0, -26); c.line_to(46, -52); c.line_to(30, 6); c.line_to(-30, 6); c.close_path(); fillstroke(c, WHITE, INK, 7)
    if gear == "hat": c.arc(0, -206, 62, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, GOLD, INK, 9); rrect(c, -80, -212, 160, 18, 9); fillstroke(c, GOLD, INK, 7)
    c.restore()


def bowl(c, x, y, s, t, k=1.0):
    """Soy sauce dish. (x, y) = foot."""
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-250, -130); c.curve_to(-230, 10, -90, 0, -70, 0); c.line_to(70, 0); c.curve_to(90, 0, 230, 10, 250, -130); c.close_path(); fillstroke(c, WHITE, INK, 11); [(c.move_to(q, -70), c.curve_to(q + 20, -90, q + 36, -90, q + 56, -70)) for q in (-150, -60, 30, 110)]; stroke(c, BLUE, 8); c.restore()


def soyb(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-54, 0); c.line_to(-54, -120); c.curve_to(-54, -160, -22, -170, -22, -200); c.line_to(22, -200); c.curve_to(22, -170, 54, -160, 54, -120); c.line_to(54, 0); c.close_path(); fillstroke(c, SOY, INK, 10); rrect(c, -30, -236, 60, 42, 10); fillstroke(c, RED, INK, 9); c.rectangle(-54, -110, 108, 70); fillstroke(c, WHITE, INK, 7); text(c, "SOY", 0, -58, 44, INK); c.restore()


def sushi(c, x, y, s, t, mood="happy", seed=0):
    c.save(); c.translate(x, y + 4 * math.sin(t * 3 + seed)); c.scale(s, s); rrect(c, -100, -80, 200, 80, 34); fillstroke(c, RICE, INK, 9); c.move_to(-116, -64); c.curve_to(-120, -132, 120, -132, 116, -64); c.curve_to(60, -86, -60, -86, -116, -64); c.close_path(); fillstroke(c, SALMON, INK, 9); [(c.move_to(q, -108), c.line_to(q - 14, -80)) for q in (-54, -10, 34, 74)]; stroke(c, (1, 0.80, 0.68), 7); c.rectangle(-18, -118, 36, 118); fillstroke(c, NORI, INK, 7)
    for d in (-1, 1): c.arc(d * 50, -44, 9 if mood != "shock" else 14, 0, 7); (fillstroke(c, WHITE, INK, 5) if mood == "shock" else None); c.arc(d * 50, -44, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.restore()


def mouse(c, x, y, s, t, mood="happy", face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s); g = (0.80, 0.80, 0.84); c.move_to(-90, -30); c.curve_to(-170, -20, -160, -90 + 14 * math.sin(t * 4), -200, -70); stroke(c, INK, 13); c.move_to(-90, -30); c.curve_to(-170, -20, -160, -90 + 14 * math.sin(t * 4), -200, -70); stroke(c, PINK, 6); c.move_to(-100, -6); c.curve_to(-130, -150, 70, -170, 100, -60); c.curve_to(110, -20, 90, -4, 60, -4); c.close_path(); fillstroke(c, g, INK, 9)
    for ex in (24, 74): c.arc(ex, -138, 34, 0, 7); fillstroke(c, g, INK, 8); c.arc(ex, -138, 17, 0, 7); c.set_source_rgb(*PINK); c.fill()
    oval(c, 86, -74, 62, 48); fillstroke(c, g, INK, 9); c.arc(146, -66, 13, 0, 7); fillstroke(c, PINK, INK, 6); c.arc(98, -90, 9 if mood == "happy" else 14, 0, 7)
    if mood == "happy": c.set_source_rgb(*INK); c.fill(); c.arc(112, -58, 14, 0.1 * math.pi, 0.8 * math.pi); stroke(c, INK, 6)
    else: fillstroke(c, WHITE, INK, 5); c.arc(98, -88, 6, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(116, -40, 10, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 6)
    c.restore()


# ------------------------------------------------------------------ shots
def s_dip(c, ck, lips, t):
    d0, d1 = ck.times[DIP]; j = d0 + (d1 - d0) * 0.52; land = j + 0.55; bg(c, WALLC, TILE); cam(c, z=1.02 + 0.04 * clamp(t / 3), shake=kick(t, 0.03, 12) + kick(t, land, 28), t=t)
    for y in (760, 960, 1160, 1360): c.move_to(-200, y); c.line_to(1300, y)
    c.set_source_rgba(0.80, 0.60, 0.44, 0.28); c.set_line_width(7); c.stroke(); rrect(c, 60, 705, 300, 124, 22); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "2020", 210, 800, 106, GOLD)
    if (t * 2) % 1 < 0.6: c.arc(860, 768, 22, 0, 7); c.set_source_rgb(*RED); c.fill()
    text(c, "REC", 950, 792, 68, RED); c.move_to(-40, 1200); c.line_to(430, 1200); stroke(c, INK, 44); c.move_to(-40, 1200); c.line_to(424, 1200); stroke(c, BLUE, 24); c.rectangle(60, 1220, 40, 700); fillstroke(c, (0.70, 0.74, 0.80), INK, 10); after = t > land; [ball(c, 700 + d * 125, 1722 + 8 * math.sin(t * 5 + i), 1.10, t, i, "deadpan", "goggles", "up", 0.45, 0, 0, False) for i, d in enumerate((-1, 1))] if after else None
    c.save(); c.translate(700, 1660); c.scale(1, 0.13); c.arc(0, 0, 330, 0 if after else 0, math.pi if after else 7); c.restore(); c.set_source_rgb(*SOY2); c.fill(); bowl(c, 700, 1850, 1.34, t)
    if not after:
        for i in range(2):
            q = clamp((t - j - 0.10 * i) / 0.45); x0 = 330 - 190 * i; x = x0 + (700 + (125 if i == 0 else -125) - x0) * q; y = 1180 - 330 * math.sin(math.pi * min(q, 1) * 0.72) + 640 * q * q; hop = 14 * abs(math.sin(t * 6 + i)) * (t < j); ball(c, x, y - hop, 1.0, t, i, "deadpan" if t < j else "shock", "goggles", "down" if t < j else "up", 0, 0.6 if t < j else 0, 5 * q)
    else:
        v = t - land; r = random.Random(4)
        for i in range(26): a = r.uniform(-2.6, -0.5); sp = r.uniform(700, 1500); x, y = 700 + r.uniform(-200, 200) + sp * math.cos(a) * v, 1640 + sp * math.sin(a) * v + 1900 * v * v; y < 2000 and (oval(c, x, y, 17, 23), fillstroke(c, SOY2, INK, 6))
        tag(c, "FOR SCIENCE", 600, 1010, ease_back((t - land - 0.15) / 0.25) if t > land + 0.15 else 0, 100, WHITE, RED, -0.04)


def s_heard(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HEARD)][0]; a0, a1 = ck.times[TRUE_]; m = a0 + (a1 - a0) * 0.42; bg(c, (0.86, 0.93, 1.0), (0.66, 0.76, 0.90)); cam(c, z=1.03, shake=kick(t, m, 26), t=t)
    ball(c, 330, 1800, 1.6, t, 0, "deadpan" if t < m else "happy", "tache", "hold", 0, 0.5); ball(c, 740, 1812, 1.6, t, 1, "deadpan" if t < m else "happy", "tache", "hold", 0, -0.5); mx, my = 535 + 200 * math.sin(t * 1.8), 1590 + 24 * math.cos(t * 1.4)
    if t < m: c.move_to(mx + 74, my + 74); c.line_to(mx + 150, my + 150); stroke(c, INK, 34); c.arc(mx, my, 108, 0, 7); c.set_source_rgba(0.85, 0.96, 1, 0.55); c.fill_preserve(); stroke(c, INK, 20); [(c.save(), c.translate(mx - 44 + 44 * i, my + 6 * math.sin(t * 6 + i)), rrect(c, -17, -34, 34, 62, 17), fillstroke(c, PINK, INK, 6), c.move_to(0, -22), c.line_to(0, 6), stroke(c, INK, 4), c.restore()) for i in range(3)]
    k = ease_back((t - t0 - 0.5) / 0.3) if t > t0 + 0.5 else 0; c.save(); c.translate(540, 900); c.rotate(-0.02); SC(c, k); rrect(c, -410, -160, 820, 320, 26); fillstroke(c, WHITE, INK, 12); text(c, "TASTE RECEPTORS", 0, -48, 74, INK); text(c, "IN TESTICLES", 0, 60, 74, INK); c.restore(); slam(c, "TRUE", 760, 1120, 170, t, m, r=-0.10, col=(0.20, 0.62, 0.32))


def s_cable(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(CABLE)][0]; d0, d1 = ck.times[CABLE]; m = d0 + (d1 - d0) * 0.45; s0, s1 = ck.times[SKIN]; g = clamp((t - s0 + 0.1) / 0.3); bg(c, (0.96, 0.90, 0.98), (0.78, 0.68, 0.84)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); brain(c, 540, 900 + 6 * math.sin(t * 2), 175, 0.3, t, (0, 0.6)); C = (0.26, 0.68, 0.40)
    pts = lambda: (c.move_to(220, 1430), c.curve_to(200, 1200, 260, 1010, 380, 950)); pts(); stroke(c, INK, 34); pts(); stroke(c, C, 17)
    for i in range(4): v = (t * 0.9 + i / 4) % 1; u = 1 - v; x = u ** 3 * 220 + 3 * u * u * v * 200 + 3 * u * v * v * 260 + v ** 3 * 380; y = u ** 3 * 1430 + 3 * u * u * v * 1200 + 3 * u * v * v * 1010 + v ** 3 * 950; c.arc(x, y, 14, 0, 7); fillstroke(c, GOLD, INK, 5)
    c.save(); c.translate(220, 1560); c.rotate(0.05 * math.sin(t * 4)); c.move_to(-86, -130); c.curve_to(-110, 90, -60, 170, 0, 170); c.curve_to(60, 170, 110, 90, 86, -130); c.close_path(); fillstroke(c, PINK, INK, 11); c.move_to(0, -100); c.line_to(0, 40); stroke(c, INK, 8); [(c.arc(d * 34, 60, 12, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.arc(0, 88, 18, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7); c.restore(); text(c, "TONGUE", 220, 1810, 56, INK)
    ball(c, 660, 1790, 1.12, t, 0, "deadpan" if t < m else "shock", "none", "down"); ball(c, 900, 1802, 1.12, t, 1, "deadpan" if t < m else "shock", "none", "down"); q = 10 * math.sin(t * 3)
    if g < 0.5: P2 = lambda: (c.move_to(780, 1500), c.curve_to(800, 1390, 900 + q, 1360, 850 + q, 1240)); P2(); stroke(c, INK, 34); P2(); stroke(c, (0.62, 0.64, 0.70), 17); c.save(); c.translate(850 + q, 1236); c.rotate(-0.4); rrect(c, -40, -70, 80, 80, 16); fillstroke(c, (0.62, 0.64, 0.70), INK, 10); [(c.move_to(d * 18, -70), c.line_to(d * 18, -108)) for d in (-1, 1)]; stroke(c, INK, 13); c.restore(); tag(c, "NOT PLUGGED IN", 700, 1068, ease_back((t - m) / 0.25) if t > m and g <= 0 else 0, 62, WHITE, RED, 0.04)
    if g > 0:
        c.save(); c.translate(780, 1470 - 40 * (1 - g)); SC(c, 0.90 * ease_back(g)); c.move_to(-300, 0); c.curve_to(-280, -250, 280, -250, 300, 0); [c.curve_to(300 - 100 * i - 25, -36, 300 - 100 * i - 75, -36, 300 - 100 * i - 100, 0) for i in range(6)]; c.close_path(); fillstroke(c, PEACHD, INK, 12); text(c, "SKIN", 0, -76, 80, INK); c.restore()
        soyb(c, 930, 1010, 1.05, -2.3)
        for i in range(9):
            v = (t * 1.5 + i / 9) % 1; x = 640 + 34 * i; y0 = 1010; hit = 0.6
            if v < hit: oval(c, x, y0 + (1290 - y0) * (v / hit) ** 2, 10, 17)
            else: w = (v - hit) / (1 - hit); d = -1 if i < 5 else 1; oval(c, x + d * 150 * w, 1290 - 90 * w + 190 * w * w, 11, 11)
            fillstroke(c, SOY2, INK, 4)


def s_nothing(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(NOTHING)][0]; d0, d1 = ck.times[NOTHING]; m = d0 + (d1 - d0) * 0.36; st = d0 + (d1 - d0) * 0.80; bg(c, WALLC, TILE); cam(c, z=1.03, shake=kick(t, m, 14) + kick(t, st, 14), t=t)
    for i, x in enumerate((330, 750)): rrect(c, x - 130, 1230, 260, 420, 60); fillstroke(c, RED, INK, 12); ball(c, x, 1640 + 8 * i, 1.35, t, i, "deadpan", "tache", "hold", 0.38, 0, 0, False)
    c.rectangle(60, 1600, 960, 60); fillstroke(c, WHITE, INK, 12); c.move_to(80, 1660); c.line_to(1000, 1660); c.line_to(960, 1900); c.line_to(120, 1900); c.close_path(); fillstroke(c, (0.96, 0.94, 0.90), INK, 11); soyb(c, 540, 1602, 0.86); sushi(c, 185, 1602, 0.72, t, "happy" if t < st else "shock"); sushi(c, 900, 1602, 0.72, t, "happy" if t < st else "shock", 2)
    if t > m:
        k = ease_back((t - m) / 0.25); c.save(); c.translate(540, 830); c.rotate(-0.02); SC(c, k); rrect(c, -370, -130, 740, 260, 24); fillstroke(c, WHITE, INK, 12); text(c, "TASTE: NOTHING", 0, -28, 72, RED)
        for i in range(5): c.save(); c.translate(-200 + 100 * i, 66); c.new_path(); [c.line_to((40 if j % 2 == 0 else 18) * math.sin(j * math.pi / 5), -(40 if j % 2 == 0 else 18) * math.cos(j * math.pi / 5)) for j in range(10)]; c.close_path(); fillstroke(c, (0.88, 0.86, 0.84), INK, 6); c.restore()
        c.restore()
    if t > st: [(lambda v: (c.move_to(x, 1220 - 130 * v), c.curve_to(x + 26, 1180 - 130 * v, x - 26, 1150 - 130 * v, x, 1110 - 130 * v), c.set_source_rgba(*SOY2, 0.8 * math.sin(math.pi * v)), c.set_line_width(12), c.set_line_cap(cairo.LINE_CAP_ROUND), c.stroke()))((t * 0.8 + i / 4) % 1) for i, x in enumerate((270, 390, 690, 810))]; speech(c, 300, 1050, "YOU STINK.", ease_back((t - st) / 0.25), (-120, 380), 56) if False else None


def s_mice(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(MICE)][0]; d0, d1 = ck.times[MICE]; off = d0 + (d1 - d0) * 0.80; s0, s1 = ck.times[STERILE]; b0, b1 = ck.times[BACK]; on = b0 + (b1 - b0) * 0.35; o = clamp((t - off) / 0.15) * (1 - clamp((t - on) / 0.15)); M = lambda a, b: tuple(p + (q - p) * o for p, q in zip(a, b)); bg(c, M(LABW, (0.52, 0.54, 0.68)), M(LABF, (0.38, 0.39, 0.52))); cam(c, z=1.03, shake=kick(t, off, 24) + kick(t, on, 20), t=t); bad = o > 0.5
    rrect(c, 700, 900, 300, 560, 30); fillstroke(c, (0.80, 0.83, 0.88), INK, 13); text(c, "TASTE", 850, 975, 62, INK); text(c, "RECEPTORS", 850, 1025, 46, INK); rrect(c, 800, 1060, 100, 300, 50); fillstroke(c, (0.30, 0.31, 0.38), INK, 11); c.save(); c.translate(850, 1210); c.rotate(math.pi * o); c.move_to(0, 0); c.line_to(0, -120); stroke(c, INK, 40); c.move_to(0, 0); c.line_to(0, -120); stroke(c, WHITE, 20); c.arc(0, -124, 48, 0, 7); fillstroke(c, RED if bad else (0.24, 0.70, 0.40), INK, 11); c.restore(); text(c, "OFF" if bad else "ON", 850, 1435, 70, RED if bad else (0.16, 0.52, 0.28))
    mouse(c, 330, 1810, 2.0, t, "sad" if bad else "happy"); rrect(c, 60, 700, 560, 640, 40); fillstroke(c, M((0.90, 0.97, 1.0), (0.74, 0.76, 0.84)), INK, 13); text(c, "HIS SPERM", 340, 778, 64, INK); r = random.Random(2)
    c.save(); rrect(c, 66, 706, 548, 628, 36); c.clip()
    for i in range(9):
        if not bad: x = (r.uniform(0, 700) + 150 * t * r.uniform(0.7, 1.3)) % 760 - 60; y = 850 + 54 * i; swimmer(c, x, y, 0.52, t, i % 2, 0.12 * math.sin(t * 3 + i), "love", i)
        else:
            r.uniform(0, 1); r.uniform(0, 1)
            if i % 3 == 0: swimmer(c, 170 + 60 * i * 0.8, 900 + 48 * i + 10 * math.sin(t + i), 0.62, 0.3, i % 2, 2.2 + i + 0.1 * math.sin(t * 1.5), "calm", i)
    c.restore()
    if s0 + 0.1 < t < on: tag(c, "STERILE", 340, 1240, ease_back((t - s0 - 0.35) / 0.25) if t > s0 + 0.35 else 0, 92, WHITE, RED, -0.05)
    if t > on: tag(c, "FERTILE AGAIN", 340, 1250, ease_back((t - on - 0.15) / 0.25) if t > on + 0.15 else 0, 64, WHITE, (0.24, 0.62, 0.40), -0.03)


def s_babies(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(BABIES)][0]; d0, d1 = ck.times[BABIES]; m = d0 + (d1 - d0) * 0.62; bg(c, (0.99, 0.92, 0.72), (0.84, 0.72, 0.50)); cam(c, z=1.03, shake=2 + kick(t, m, 16), t=t); rrect(c, 330, 980, 420, 560, 30); fillstroke(c, (0.58, 0.66, 0.80), INK, 13); rrect(c, 380, 1040, 320, 130, 16); fillstroke(c, WHITE, INK, 9); text(c, "SPERM", 540, 1098, 58, INK); text(c, "FACTORY", 540, 1150, 48, INK)
    for i, x in enumerate((430, 540, 650)): c.save(); c.translate(x, 1290); c.rotate(t * (2 if i % 2 else -2)); [(c.save(), c.rotate(a * math.pi / 4), c.rectangle(-11, -66, 22, 30), c.restore()) for a in range(8)]; c.set_source_rgb(*INK); c.fill(); c.arc(0, 0, 48, 0, 7); fillstroke(c, GOLD, INK, 9); c.arc(0, 0, 15, 0, 7); fillstroke(c, INK, INK, 3); c.restore()
    for x in (420, 640): c.rectangle(x - 26, 880, 52, 104); fillstroke(c, (0.70, 0.46, 0.38), INK, 10); [(lambda v: heart(c, x + 20 * math.sin(3 * v + x), 860 - 130 * v, 0.5 * math.sin(math.pi * v)))((t * 0.6 + j / 3) % 1) for j in range(3)]
    rrect(c, -100, 1480, 1400, 60, 12); fillstroke(c, (0.36, 0.36, 0.44), INK, 11); [swimmer(c, (i * 260 + 260 * t) % 1560 - 220, 1425 - 6 * abs(math.sin(t * 8 + i)), 0.92, t, i % 2, 0, "love", i) for i in range(6)]
    ball(c, 200, 1860, 1.22, t, 0, "deadpan" if t < m else "happy", "hat", "hips" if t < m else "up"); ball(c, 880, 1868, 1.22, t, 1, "deadpan" if t < m else "happy", "hat", "hips" if t < m else "up"); tag(c, "THE REAL JOB", 540, 770, ease_back((t - m) / 0.25) if t > m else 0, 100, WHITE, RED, -0.03)


def s_sushi(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SUSHI)][0]; d0, d1 = ck.times[SUSHI]; m = d0 + (d1 - d0) * 0.72; bg(c, (0.80, 0.93, 0.84), (0.58, 0.78, 0.66)); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, m, 14), t=t); c.save(); c.translate(540, 1660); c.scale(1, 0.18); c.arc(0, 0, 480, 0, 7); c.restore(); fillstroke(c, WHITE, INK, 13)
    for i, (x, y) in enumerate(((270, 1650), (540, 1690), (810, 1650))): sushi(c, x, y, 1.12, t, "happy", i)
    q = ease_inout((t - t0 - 0.3) / 0.5); soyb(c, 830 - 60 * q, 1120, 1.35, -2.25 * q)
    if q > 0.95: c.move_to(560, 1230); c.curve_to(545, 1320, 545, 1450, 540, 1565); stroke(c, INK, 27); c.move_to(560, 1230); c.curve_to(545, 1320, 545, 1450, 540, 1565); stroke(c, SOY2, 14)
    ball(c, 150, 1500, 0.85, t, 0, "happy", "tache", "up"); ball(c, 940, 1500, 0.85, t, 1, "happy", "tache", "up"); tag(c, "SUSHI ONLY", 540, 800, ease_back((t - m) / 0.25) if t > m else 0, 126, WHITE, RED, -0.03)


DRAW = [s_dip, s_heard, s_cable, s_nothing, s_mice, s_babies, s_sushi]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"recb": 0.25, "fall": 0.55, "splashy": 0.8, "stampr": 0.3, "zapoff": 0.5, "pit": 1.2, "dud": 0.6, "lever": 0.4, "powerup": 0.6, "machine": 1.6, "pourr": 0.9, "yum": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "recb"), (F(DIP, 0.52), "fall"), (F(DIP, 0.52) + 0.53, "splashy"), (S(HEARD) + 0.5, "pop"), (F(TRUE_, 0.42), "stampr"), (F(CABLE, 0.45), "zapoff"), (at(SKIN, 0.1), "pit"), (F(NOTHING, 0.36), "dud"), (F(MICE, 0.80), "lever"), (F(BACK, 0.35), "powerup"), (S(BABIES) + 0.1, "machine"), (F(BABIES, 0.62), "pop"), (S(SUSHI) + 0.75, "pourr"), (F(SUSHI, 0.72), "yum")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "recb": return 0.09 * S(1175) * np.minimum(1, (d - t) * 20)
    if kind == "fall": return 0.09 * S(1300 - 900 * t / d) * fade
    if kind == "splashy": return 0.15 * lo(3) * np.exp(-t * 6) + 0.10 * S(240 - 150 * t) * np.exp(-t * 9)
    if kind == "stampr": return 0.22 * S(110) * np.exp(-t * 24) + 0.12 * lo(4) * np.exp(-t * 40)
    if kind == "zapoff": return 0.09 * S(600 - 480 * t / d) * fade * (0.6 + 0.4 * np.sign(S(38)))
    if kind == "pit": return 0.10 * S(1250) * np.exp(-(t % 0.12) * 60) * fade
    if kind == "dud": return 0.10 * S(np.where(t < 0.25, 311, 233)) * np.exp(-(t % 0.25) * 6)
    if kind == "lever": return 0.20 * lo(3) * np.exp(-t * 45) + 0.11 * S(360 - 460 * t) * np.exp(-t * 7)
    if kind == "powerup": return 0.09 * S(260 + 760 * t / d) * fade
    if kind == "machine": return 0.05 * S(92) * (0.6 + 0.4 * np.sign(S(5))) * fade + 0.03 * lo(5) * fade
    if kind == "pourr": return 0.05 * lo(4) * fade + 0.03 * S(420 + 260 * t / d) * fade
    return 0.07 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 7) for i, f in enumerate((784, 988, 1175)))
