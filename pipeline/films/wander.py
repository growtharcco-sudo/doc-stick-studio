"""165 "The womb went for a walk": hand-animated Reel. A womb with a sun hat, a Greek doctor with a stink pot, and a word we still use."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.hiswomb import womb
from films.general import suitcase
from films.octoheart import confetti

# beats (briefs/165_the_womb_went_for_a_walk.json)
HOOK, ANIMAL, BLAME, SMELL, MARRY, WORD, UNTIL, REAL = range(8)
SHOTS = [HOOK, ANIMAL, BLAME, SMELL, MARRY, WORD, UNTIL, REAL]
SKIN, SKIN2, LUNG, BONE, MARBLE, OLIVE, SKYG, SANDG, STINK, PERF, GREEN = (1.0, 0.90, 0.82), (0.96, 0.78, 0.68), (0.96, 0.66, 0.68), (0.98, 0.96, 0.90), (0.94, 0.93, 0.92), (0.46, 0.56, 0.30), (0.78, 0.90, 0.98), (0.92, 0.82, 0.62), (0.56, 0.70, 0.28), (0.96, 0.62, 0.80), (0.26, 0.62, 0.40)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def wanderer(c, x, y, s, t, mood="happy", arms="wave", walk=True, hat=True, case=False, r=0.0, leash=None):
    """The womb on tour. (x, y) = feet."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for d in (-1, 1): w_ = 20 * math.sin(t * 14) * d * walk; c.move_to(d * 17, -54); c.line_to(d * 22 + w_, -8); c.line_to(d * 22 + w_ + 20, -5); stroke(c, INK, 12)
    c.translate(0, -160 + 6 * abs(math.sin(t * 14)) * -1 * walk); womb(c, 0, 0, 1.0, t, mood, arms)
    if hat: c.save(); c.translate(4, -112); c.rotate(-0.08); oval(c, 0, 0, 104, 21); fillstroke(c, (0.96, 0.82, 0.46), INK, 8); c.move_to(-54, -4); c.curve_to(-50, -74, 50, -74, 54, -4); c.close_path(); fillstroke(c, (0.96, 0.82, 0.46), INK, 8); c.move_to(-54, -14); c.curve_to(-20, 0, 20, 0, 54, -14); stroke(c, RED, 14); c.restore()
    c.restore()
    if case: suitcase(c, x + 190 * s, y, s * 0.72)


def greek(c, x, y, s, t, pose="point", face=1):
    """A doctor in a toga: beard, laurel, total confidence."""
    b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); [(c.move_to(0, -82 + b), c.line_to(d * 22, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5); c.translate(0, b); _limbs(c, pose, t, 5.5, "boy"); c.arc(0, -210, 28, 0, 7); fillstroke(c, WHITE, INK, 5.5)
    for d in (-1, 1): (c.move_to(d * 10 - 5, -207), c.line_to(d * 10 + 5, -207), stroke(c, INK, 3)) if (t + x) % 3 < 0.1 else (c.arc(d * 10, -207, 3.6, 0, 7), c.set_source_rgb(*INK), c.fill())
    c.move_to(-20, -176); c.line_to(18, -178); c.line_to(38, -30); c.line_to(-36, -30); c.close_path(); fillstroke(c, WHITE, INK, 4.5); c.move_to(-20, -174); c.curve_to(10, -140, 26, -110, 32, -70); stroke(c, (0.62, 0.30, 0.52), 9); [(c.move_to(-14 + 14 * i, -100 + 6 * i), c.line_to(-20 + 18 * i, -36), stroke(c, (0.80, 0.80, 0.84), 3)) for i in range(3)]
    c.arc(0, -218, 29, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.80, 0.80, 0.86), INK, 4); c.new_path()
    c.move_to(-29, -206); c.curve_to(-32, -158, 32, -158, 29, -206); c.curve_to(18, -190, -18, -190, -29, -206); c.close_path(); fillstroke(c, (0.80, 0.80, 0.86), INK, 4); c.move_to(-8, -190); c.line_to(8, -190); stroke(c, INK, 3); [(c.save(), c.translate(d * (12 + 11 * i), -238 + 4.5 * i), c.rotate(d * (1.0 + 0.2 * i)), oval(c, 0, 0, 5, 11), fillstroke(c, GOLD, INK, 2.5), c.restore()) for d in (-1, 1) for i in range(2)]; c.restore()


def patient(c, t, x=540, mood="open", k=1.0):
    """A huge see-through woman: head, neck, torso with the furniture inside. Hips at y 1800."""
    c.save(); c.translate(x, 0); hair = 6 * math.sin(t * 2); c.move_to(-120, 800); c.curve_to(-250, 830, -260 + hair, 1010, -210 + hair, 1120); stroke(c, INK, 34)
    c.move_to(-60, 1010); c.line_to(-60, 1090); c.curve_to(-250, 1100, -330, 1160, -330, 1290); c.line_to(-250, 1330); c.curve_to(-230, 1480, -210, 1540, -270, 1700); c.curve_to(-300, 1800, -290, 2000, -290, 2300); c.line_to(290, 2300); c.curve_to(290, 2000, 300, 1800, 270, 1700); c.curve_to(210, 1540, 230, 1480, 250, 1330); c.line_to(330, 1290); c.curve_to(330, 1160, 250, 1100, 60, 1090); c.line_to(60, 1010); c.close_path(); fillstroke(c, SKIN, INK, 15)
    c.arc(0, 860, 165, 0, 7); fillstroke(c, WHITE, INK, 16); c.move_to(-160, 800); c.curve_to(-120, 660, 120, 650, 162, 830); c.curve_to(80, 760, -60, 760, -160, 800); c.close_path(); fillstroke(c, (0.34, 0.24, 0.20), INK, 10)
    for d in (-1, 1): c.move_to(d * 34, 1140); c.curve_to(d * 150, 1130, d * 180, 1260, d * 160, 1380); c.curve_to(d * 110, 1390, d * 50, 1370, d * 34, 1320); c.close_path(); fillstroke(c, LUNG, INK, 9)
    heart(c, 30, 1260, 0.62 + 0.05 * math.sin(t * 7), RED); c.save(); c.translate(0, 1500); [(c.move_to(-110, -40 + 36 * i), c.curve_to(-40, -66 + 36 * i, 40, -14 + 36 * i, 110, -40 + 36 * i), stroke(c, INK, 30), c.move_to(-110, -40 + 36 * i), c.curve_to(-40, -66 + 36 * i, 40, -14 + 36 * i, 110, -40 + 36 * i), stroke(c, SKIN2, 17)) for i in range(3)]; c.restore()
    for d in (-1, 1):
        ex, ey = d * 56, 868
        if mood == "shock": c.arc(ex, ey, 36, 0, 7); fillstroke(c, WHITE, INK, 9); c.arc(ex, ey + 14, 12, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif mood == "sleep": c.arc(ex, ey - 6, 22, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 9)
        else: c.arc(ex, ey, 15, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "shock": oval(c, 0, 950, 22, 28); c.set_source_rgb(*INK); c.fill()
    else: c.move_to(-34, 946); c.line_to(34, 946); stroke(c, INK, 10)
    c.restore()


def puffs(c, x, y, t, col, dy=-1, n=6, L=260, s=1.0, a=1.0, seed=0):
    for i in range(n): v = (t * 0.7 + i / n + seed * 0.2) % 1; c.arc(x + 34 * math.sin(t * 2 + i * 1.7 + seed) * v, y + dy * L * v, (14 + 34 * v) * s, 0, 7); c.set_source_rgba(*INK, 0.8 * a * (1 - v)); c.set_line_width(6); c.stroke_preserve(); c.set_source_rgba(*col, a * (1 - v)); c.fill()


def temple(c, t):
    for x in (90, 990): c.rectangle(x - 56, 900, 112, 700); fillstroke(c, MARBLE, INK, 11); [(c.move_to(x - 28 + 28 * i, 940), c.line_to(x - 28 + 28 * i, 1560), stroke(c, (0.78, 0.77, 0.76), 8)) for i in range(3)]; rrect(c, x - 84, 846, 168, 60, 10); fillstroke(c, MARBLE, INK, 10); rrect(c, x - 84, 1560, 168, 60, 10); fillstroke(c, MARBLE, INK, 10)
    c.move_to(-20, 850); c.line_to(540, 670); c.line_to(1100, 850); c.close_path(); fillstroke(c, MARBLE, INK, 12)


# ------------------------------------------------------------------ shots
PATH = [(0.0, 540, 1840), (0.30, 640, 1660), (0.50, 440, 1480), (0.74, 610, 1410), (1.0, 540, 1345)]


def along(v):
    for (a, x0, y0), (b, x1, y1) in zip(PATH, PATH[1:]):
        if v <= b: u = ease_inout((v - a) / (b - a)); return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    return PATH[-1][1:]


def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.44); u = clamp((t - m) / max(0.8, ck.times[HOOK][1] + 0.2 - m)); bg(c, (0.86, 0.92, 1.0), (0.72, 0.78, 0.92)); cam(c, z=1.02 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, 0.03, 12) + kick(t, m, 18), t=t); patient(c, t, 540, "open" if t < m + 0.3 else "shock"); x, y = along(u)
    [(c.arc(*along(i / 30), 8, 0, 7), c.set_source_rgb(*RED), c.fill()) for i in range(31) if i / 30 < u]; wanderer(c, x, y, 0.98, t, "sleep" if t < m - 0.2 else "happy", "down" if t < m - 0.2 else "wave", t > m and u < 1, t > m)
    if t < m: text(c, "Z z", 690 + 8 * math.sin(t * 2), 1680, 66, INK)
    if t > m: tag(c, "BYE!", 860, 1560, ease_back((t - m - 0.05) / 0.25), 92, WHITE, RED, 0.08); tag(c, "OFF ON A TRIP", 245, 1830, ease_back((t - m - 0.6) / 0.25) if t > m + 0.6 else 0, 46, INK, GOLD, -0.04)


def s_animal(c, ck, lips, t):
    t0 = ck.scene_t[ANIMAL][0]; m = at(ck, ANIMAL, 0.50); bg(c, SKYG, SANDG); cam(c, z=1.03, shake=kick(t, t0 + 0.4, 14) + kick(t, m, 14), t=t); temple(c, t); greek(c, 230, 1810, 2.5, t, "point", 1); character(c, "girl", 900, 1810, 2.3, "deadpan" if t < m else "shocked", t, -1, t % 3 < 0.1)
    j = 50 * abs(math.sin(t * 6)); wanderer(c, 580, 1800 - j, 1.35, t, "happy", "wave", False, False); [(c.save(), c.translate(580 + d * 84, 1800 - j - 330), c.rotate(d * 0.4), oval(c, 0, 0, 24, 42), fillstroke(c, (0.90, 0.46, 0.56), INK, 9), c.restore()) for d in (-1, 1)]; c.save(); c.translate(690, 1800 - j - 120); c.rotate(0.5 * math.sin(t * 16)); c.move_to(0, 0); c.curve_to(50, -20, 60, -70, 40, -100); stroke(c, INK, 26); c.move_to(0, 0); c.curve_to(50, -20, 60, -70, 40, -100); stroke(c, (0.98, 0.56, 0.64), 13); c.restore()
    c.move_to(360, 1500); c.curve_to(430, 1640, 480, 1650, 540, 1800 - j - 150); stroke(c, INK, 9); tag(c, "WILD ANIMAL", 580, 1190, ease_back((t - t0 - 0.35) / 0.25) if t > t0 + 0.35 else 0, 76, WHITE, RED, -0.03)
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(540, 960); SC(c, k); rrect(c, -350, -100, 700, 200, 20); fillstroke(c, PAPER, INK, 12); text(c, "2ND CENTURY", 0, -14, 78, INK); text(c, "MEDICAL TEXTBOOK", 0, 62, 56, RED); c.restore()


def s_blame(c, ck, lips, t):
    t0 = ck.scene_t[BLAME][0]; q = [at(ck, BLAME, f) for f in (0.02, 0.36, 0.72)]; n = max(0, sum(t > a for a in q) - 1); a = q[n]; s = a + (0.55 if n < 2 else 0.5); bg(c, ((0.90, 0.94, 0.86), (0.94, 0.88, 0.96), (0.99, 0.90, 0.80))[n], ((0.70, 0.78, 0.64), (0.76, 0.66, 0.80), (0.86, 0.70, 0.54))[n]); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, s, 22), t=t); character(c, "girl", 250, 1810, 2.8, "shocked" if n == 0 else "think" if n == 1 else "shrug", t, 1, t % 3 < 0.1); greek(c, 830, 1810, 2.6, t, "point" if t > s else "think", -1)
    lab = ("CAN'T BREATHE?", "LOST YOUR VOICE?", "ANYTHING ELSE?")[n]; tag(c, lab, 540, 780, ease_back((t - a) / 0.22), 80, INK, WHITE, -0.02)
    if n == 1 and t < s + 0.6: speech(c, 300, 1070, "...", ease_back((t - a) / 0.22), (-20, 150), 92)
    if t > s: k = ease_back((t - s) / 0.2); slam(c, "WOMB." if n < 2 else "ALSO WOMB.", 540, 960, 140 if n < 2 else 118, t, s, -0.05); wanderer(c, 540, 1840, 0.95 * k, t, "shock", "wave", False, False)
    [(c.arc(400 + 140 * i, 1905 - 25, 22, 0, 7), fillstroke(c, RED if i <= n and (i < n or t > s) else WHITE, INK, 8)) for i in range(3)] if False else None


def s_smell(c, ck, lips, t):
    t0 = ck.scene_t[SMELL][0]; a, b = at(ck, SMELL, 0.24), at(ck, SMELL, 0.64); bg(c, (0.92, 0.94, 0.88), (0.76, 0.78, 0.66)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, b, 14), t=t); patient(c, t, 600, "open" if t < a else "shock"); u = clamp((t - a - 0.4) / max(0.6, b + 0.9 - a)); x, y = along(1 - u)
    wanderer(c, x + 60, y, 0.92, t, "happy" if t < a + 0.3 else "shock" if t < b + 0.3 else "happy", "wave", 0 < u < 1, True)
    if t > a: k = ease_back((t - a) / 0.3); c.save(); c.translate(270, 1010); SC(c, k); c.move_to(-86, -70); c.line_to(86, -70); c.curve_to(96, 40, 50, 70, 0, 70); c.curve_to(-50, 70, -96, 40, -86, -70); c.close_path(); fillstroke(c, (0.56, 0.38, 0.28), INK, 12); rrect(c, -100, -92, 200, 34, 12); fillstroke(c, (0.56, 0.38, 0.28), INK, 10); c.restore(); puffs(c, 270, 910, t, STINK, -1, 6, 200, 1.0, clamp((t - a) / 0.3)); puffs(c, 350, 940, t, STINK, -0.3, 4, 160, 0.7, clamp((t - a) / 0.3), 2); tag(c, "STINKY", 205, 1160, k, 62, WHITE, (0.42, 0.54, 0.20), -0.05)
    if t > b: k = ease_back((t - b) / 0.3); c.save(); c.translate(150, 1740); SC(c, k); rrect(c, -80, -110, 160, 150, 26); fillstroke(c, PERF, INK, 12); rrect(c, -30, -154, 60, 46, 8); fillstroke(c, GOLD, INK, 9); heart(c, 0, -34, 0.55, WHITE); c.restore(); [(c.save(), c.translate(260 + 170 * ((t * 0.6 + i / 5) % 1), 1640 + 60 * math.sin(i * 2.1 + t * 2)), heart(c, 0, 0, 0.32, PERF), c.restore()) for i in range(5)]; tag(c, "PERFUME", 205, 1535, k, 56, WHITE, (0.86, 0.36, 0.60), 0.04)


def s_marry(c, ck, lips, t):
    t0 = ck.scene_t[MARRY][0]; z = at(ck, MARRY, 0.20); m = at(ck, MARRY, 0.66); bg(c, (1.0, 0.90, 0.90) if t > m else SKYG, (0.90, 0.72, 0.72) if t > m else SANDG); cam(c, z=1.03, shake=kick(t, z, 30) + kick(t, m, 18), t=t); ach = t0 + 0.05 < t < z
    if t < m: character(c, "girl", 330, 1810, 3.0, "think" if t < z else "shocked", t, 1, t < z); greek(c, 860, 1810, 2.4, t, "wave" if t > z else "think", -1); burst(c, 440, 1190, (t - z) / 0.5, 60, 340, 16, BLUE, 14); (slam(c, "ACHOO!", 640, 900, 150, t, z, 0.06)); u = clamp((t - z) / 0.6); (wanderer(c, 440 + 150 * u, 1330 + 500 * u - 260 * math.sin(math.pi * u), 0.72, t, "shock", "wave", False, False, False, 6.283 * ease_inout(u)) if t > z else None); tag(c, "DID IT MOVE?", 330, 1840, ease_back((t - z - 0.7) / 0.25) if t > z + 0.7 else 0, 56, INK, GOLD, -0.03)
    else:
        confetti(c, t, 44); character(c, "girl", 350, 1810, 2.7, "deadpan", t, 1, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(350, 1810); c.scale(2.7, 2.7); c.translate(0, b); c.move_to(-24, -236); c.curve_to(-70, -200, -66, -110, -58, -60); c.line_to(-30, -70); c.curve_to(-40, -130, -36, -190, -16, -226); c.close_path(); fillstroke(c, WHITE, INK, 4); [(c.arc(-20 + 13 * i, -240, 7, 0, 7), fillstroke(c, PINK if i % 2 else WHITE, INK, 3)) for i in range(4)]; c.restore(); character(c, "boy", 730, 1810, 2.7, "wave", t, -1, t % 3.1 < 0.1); heart(c, 540, 1130, 1.3 + 0.1 * math.sin(t * 6), RED); tag(c, "Rx: ONE HUSBAND", 540, 860, ease_back((t - m) / 0.28), 88, WHITE, RED, -0.03); wanderer(c, 545, 1830, 0.62, t, "sleep", "down", False, False)


def s_word(c, ck, lips, t):
    t0 = ck.scene_t[WORD][0]; a, b = at(ck, WORD, 0.40), at(ck, WORD, 0.80); bg(c, (0.99, 0.94, 0.82), (0.86, 0.76, 0.60)); cam(c, z=1.03, shake=kick(t, a, 20) + kick(t, b, 18), t=t); rrect(c, 80, 690, 920, 760, 24); fillstroke(c, PAPER, INK, 14); c.move_to(540, 700); c.line_to(540, 1440); stroke(c, (0.86, 0.80, 0.68), 9)
    k = ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0; c.save(); c.translate(540, 840); SC(c, k); text(c, "HYSTERICAL", 0, 20, 118, RED); c.restore()
    if t > a: q = ease_out((t - a) / 0.35); c.save(); c.translate(540, 960); c.move_to(-372, -80); c.line_to(-372 + 455 * q, -80); stroke(c, BLUE, 15); c.restore(); c.move_to(540, 910); c.line_to(540, 910 + 110 * q); stroke(c, INK, 13); c.move_to(506, 990); c.line_to(540, 1030); c.line_to(574, 990); stroke(c, INK, 13); c.save(); c.translate(540, 1140); SC(c, ease_back((t - a - 0.2) / 0.3) if t > a + 0.2 else 0); text(c, "HYSTERA", 0, 20, 130, BLUE); c.restore()
    if t > b: k = ease_back((t - b) / 0.28); c.save(); c.translate(540, 1330); SC(c, k); text(c, "= WOMB", 0, 30, 126, INK); c.restore()
    wanderer(c, 540, 1830, 1.12, t, "happy" if t < b else "shock", "wave", False, True); greek(c, 200, 1830, 1.7, t, "point", 1); character(c, "girl", 890, 1830, 1.8, "deadpan" if t < b else "shocked", t, -1, t % 3 < 0.1)


def s_until(c, ck, lips, t):
    t0 = ck.scene_t[UNTIL][0]; m = at(ck, UNTIL, 0.78); bg(c, (0.96, 0.82, 0.62), (0.70, 0.44, 0.32)); cam(c, z=1.03, shake=kick(t, m, 28), t=t); [(c.arc(170 + 250 * i, 760 + 190 * j, 70, 0, 7), c.set_source_rgba(0.92, 0.52, 0.30, 0.35), c.fill()) for i in range(4) for j in range(3)]
    yr = int(-400 + 2380 * ease_out((t - t0 - 0.1) / max(0.4, m - t0 - 0.1))) if t < m else 1980; lab = f"{-yr} BC" if yr < 0 else f"{yr}"; p = 1 + 0.22 * math.exp(-max(0, t - m) * 7) * (t > m); c.save(); c.translate(540, 930); c.scale(p, p); rrect(c, -330, -140, 660, 260, 30); fillstroke(c, WHITE, INK, 14); text(c, lab, 0, 56, 190, RED if t > m else INK); c.restore()
    character(c, "boy", 250, 1810, 2.6, "point", t, 1, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(250, 1810); c.scale(2.6, 2.6); c.translate(0, b); c.arc(0, -216, 43, 0.96 * math.pi, 2.04 * math.pi); c.curve_to(36, -196, 32, -222, 24, -226); c.line_to(-24, -226); c.curve_to(-34, -222, -36, -196, -43, -210); c.close_path(); fillstroke(c, (0.36, 0.22, 0.16), INK, 4.5); c.move_to(0, -118); c.line_to(-26, -62); c.line_to(26, -62); c.close_path() if False else c.new_path(); c.restore()
    rrect(c, 560, 1330, 400, 480, 20); fillstroke(c, BLUE, INK, 14); rrect(c, 590, 1360, 340, 420, 12); stroke(c, WHITE, 6); text(c, "OFFICIAL", 760, 1460, 60, WHITE); text(c, "DIAGNOSES", 760, 1535, 50, WHITE); text(c, "HYSTERIA", 760, 1665, 60, GOLD)
    if t > m: q = ease_out((t - m - 0.1) / 0.25); c.move_to(605, 1642); c.line_to(605 + 310 * q, 1642); stroke(c, RED, 18); tag(c, "DELETED", 760, 1250, ease_back((t - m - 0.3) / 0.25) if t > m + 0.3 else 0, 84, WHITE, RED, 0.05)


def s_real(c, ck, lips, t):
    t0 = ck.scene_t[REAL][0]; a, b, e = at(ck, REAL, 0.30), at(ck, REAL, 0.56), at(ck, REAL, 0.84); bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, b, 16) + kick(t, e, 14), t=t); character(c, "doc", 200, 1810, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); X, Y = 680, 1560; rrect(c, X - 260, Y + 20, 520, 170, 50); fillstroke(c, (0.36, 0.56, 0.74), INK, 13); rrect(c, X - 220, Y - 210, 440, 260, 60); fillstroke(c, (0.42, 0.62, 0.80), INK, 13); wanderer(c, X, Y + 120, 1.45, t, "happy" if t < b else "shock" if t < b + 0.6 else "sleep" if t > e + 0.5 else "happy", "wave" if t < b else "down", False, t < b)
    if t > a: k = ease_back((t - a) / 0.28); c.save(); c.translate(920, 1330); SC(c, k); c.move_to(-96, 0); c.curve_to(-70, -80, 70, -80, 96, 0); c.curve_to(70, 80, -70, 80, -96, 0); c.close_path(); fillstroke(c, (1.0, 0.88, 0.30), INK, 11); c.arc(-34, -28, 10, 0, 7); c.set_source_rgba(1, 1, 1, 0.8); c.fill(); c.restore(); tag(c, "LEMON SIZED", 700, 905, k, 74, INK, GOLD, -0.02)
    if t > b: q = ease_out((t - b) / 0.2); [(c.move_to(X - d * 220, Y - 190), c.line_to(X - d * 220 + d * 440 * q, Y - 190 + 300 * q), stroke(c, INK, 44), c.move_to(X - d * 220, Y - 190), c.line_to(X - d * 220 + d * 440 * q, Y - 190 + 300 * q), stroke(c, GREEN, 27)) for d in (-1, 1)]; rrect(c, X - 48, Y - 82, 96, 82, 12) if q >= 1 else None; (fillstroke(c, GREY, INK, 10) if q >= 1 else c.new_path()); tag(c, "BUCKLED IN BY LIGAMENTS", 660, 1050, ease_back((t - b - 0.1) / 0.25) if t > b + 0.1 else 0, 46, WHITE, GREEN, 0.02)
    if t > e: slam(c, "STAYING HOME", 620, 745, 80, t, e, -0.03)


GREY = (0.78, 0.80, 0.84)
DRAW = [s_hook, s_animal, s_blame, s_smell, s_marry, s_word, s_until, s_real]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"steps": 2.0, "yawnp": 0.4, "yelp": 0.45, "scrollq": 0.5, "thudw": 0.35, "stinkb": 0.8, "sparkp": 0.7, "sneeze": 0.8, "wedd": 1.3, "pageq": 0.5, "zapw": 0.5, "rollq": 1.4, "stampw": 0.35, "lemonp": 0.25, "clickb": 0.35, "sigh": 1.0}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(A(HOOK, 0.44) - 0.1, "yawnp"), (A(HOOK, 0.44) + 0.15, "steps"), (S(ANIMAL) + 0.35, "yelp"), (A(ANIMAL, 0.50), "scrollq"), (A(SMELL, 0.24), "stinkb"), (A(SMELL, 0.64), "sparkp"), (A(MARRY, 0.20) - 0.35, "sneeze"), (A(MARRY, 0.66), "wedd"), (S(WORD) + 0.15, "pageq"), (A(WORD, 0.40), "zapw"), (A(WORD, 0.80), "stampw"), (S(UNTIL) + 0.1, "rollq"), (A(UNTIL, 0.78), "stampw"), (A(REAL, 0.30), "lemonp"), (A(REAL, 0.56), "clickb"), (A(REAL, 0.84) + 0.3, "sigh")]
    q = [A(BLAME, f) for f in (0.02, 0.36, 0.72)]; ev += [(a + (0.55 if i < 2 else 0.5), "thudw") for i, a in enumerate(q)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "steps": q = t % 0.22; return 0.09 * S(320 + 160 * np.floor(t / 0.22) % 3) * np.exp(-q * 40) * np.minimum(1, (d - t) * 3)
    if kind == "yawnp": return 0.10 * S(300 + 700 * t / d) * fade
    if kind == "yelp": return 0.10 * S(700 + 600 * np.abs(np.sin(2 * np.pi * 4.5 * t))) * ((t % 0.22) < 0.13) * fade
    if kind == "scrollq": return 0.09 * lo(3) * fade * np.abs(S(9))
    if kind == "thudw": return 0.22 * S(120 - 60 * t) * np.exp(-t * 16) + 0.06 * S(500) * np.exp(-t * 30)
    if kind == "stinkb": return 0.06 * np.sign(S(95 - 25 * t / d + 12 * np.sin(2 * np.pi * 8 * t))) * 0.6 * fade
    if kind == "sparkp": return arp((1047, 1319, 1568, 2093), 0.09, 0.04, 6)
    if kind == "sneeze": return 0.07 * lo(6) * (t < 0.32) * np.minimum(1, t * 4) * 1.5 + 0.20 * (nz - lo(4)) * (t > 0.35) * np.exp(-np.maximum(0, t - 0.35) * 14) * 0.8
    if kind == "wedd": return arp((392, 523, 523, 523, 392, 587, 494, 523), 0.15, 0.045, 5)
    if kind == "pageq": return 0.09 * (nz - lo(3)) * fade * np.minimum(1, t * 6) * 0.7
    if kind == "zapw": return 0.10 * S(1100 - 800 * t / d) * fade
    if kind == "rollq": return 0.07 * S(1400) * np.exp(-(t % 0.06) * 120) * np.minimum(1, (d - t) * 4)
    if kind == "stampw": return 0.21 * S(105) * np.exp(-t * 20) + 0.07 * lo(5) * np.exp(-t * 36)
    if kind == "lemonp": return 0.11 * S(600 + 1200 * t) * np.exp(-t * 18)
    if kind == "clickb": return 0.15 * S(1700) * np.exp(-(t % 0.09) * 70) * (t < 0.18)
    return 0.06 * S(620 - 260 * t / d) * fade + 0.03 * lo(10) * fade
