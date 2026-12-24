"""146 "Twins, two dads": hand-animated Reel. A paternity talk show, an egg vending machine, a sperm waiting room, and a cat with no regrets."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.guest import baby
from films.space import oval, heart, hearts

# beats (briefs/146_twins_two_dads.json)
TWINS, SAME, ONE, TWO, WAIT, MEET, TEST, OFONE, TWENTY, CATS, FDAY = range(11)
SHOTS = [TWINS, SAME, ONE, WAIT, MEET, TEST, TWENTY, CATS]
GREEN, CURT, CURT2, STAGE, SOFA, SOFA2, EGG, CREAMW = (0.36, 0.72, 0.42), (0.55, 0.30, 0.66), (0.47, 0.24, 0.58), (0.86, 0.64, 0.44), (0.98, 0.72, 0.36), (0.88, 0.58, 0.26), (1.0, 0.92, 0.80), (0.98, 0.94, 0.88)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def dad(c, x, y, s, t, which, pose="deadpan", face=1):
    """which 0: blue cap, moustache. which 1: green cap, beard."""
    character(c, "boy", x, y, s, pose, t, face, t % (2.7 + which) < 0.1); bob = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, bob)
    if which: c.arc(0, -214, 30, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, GREEN, INK, 3.5); c.move_to(20, -214); c.line_to(52, -212); stroke(c, INK, 8); c.move_to(20, -214); c.line_to(50, -212); stroke(c, GREEN, 4); c.move_to(-22, -194); c.curve_to(-20, -166, 20, -166, 22, -194); c.curve_to(14, -184, -14, -184, -22, -194); c.close_path(); fillstroke(c, (0.42, 0.28, 0.20), INK, 2)
    else: [(c.move_to(0, -200), c.curve_to(d * 5, -206, d * 13, -204, d * 19, -207), c.curve_to(d * 17, -196, d * 7, -194, 0, -197), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(0.42, 0.28, 0.20); c.fill()
    c.restore()


def twin(c, x, y, s, t, which, mood="smug", arms="hips", seed=0):
    baby(c, x, y, s, t + seed, mood, 0, arms); hy = y + s * (-232 + 3 * math.sin((t + seed) * 3)); c.save(); c.translate(x, hy); c.scale(s, s); col = GREEN if which else BLUE
    c.move_to(-84, -34); c.curve_to(-72, -124, 72, -124, 84, -34); c.curve_to(40, -52, -40, -52, -84, -34); c.close_path(); fillstroke(c, col, INK, 8); c.arc(0, -108, 17, 0, 7); fillstroke(c, WHITE, INK, 7); c.restore()


def swimmer(c, x, y, s, t, which, r=0.0, mood="calm", seed=0):
    """One tadpole with a cap. Faces right; tail streams left."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-44, 0); [c.line_to(-44 - 9 * i, 15 * math.sin(t * 11 + seed - i * 0.55) * i / 13) for i in range(1, 19)]; stroke(c, INK, 20); c.move_to(-44, 0); [c.line_to(-44 - 9 * i, 15 * math.sin(t * 11 + seed - i * 0.55) * i / 13) for i in range(1, 18)]; stroke(c, WHITE, 8)
    oval(c, 0, 0, 66, 52); fillstroke(c, WHITE, INK, 9)
    for ex in (12, 42): c.arc(ex, -4, 13, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(ex + 4, -3, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "love": c.arc(30, 16, 13, 0.05 * math.pi, 0.95 * math.pi); stroke(c, INK, 6)
    else: c.move_to(18, 24); c.line_to(42, 24); stroke(c, INK, 6)
    c.save(); c.translate(8, -34); c.rotate(0.10); c.arc(0, 0, 42, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, GREEN if which else BLUE, INK, 7); c.move_to(34, 0); c.line_to(74, 2); stroke(c, INK, 15); c.move_to(34, 0); c.line_to(72, 2); stroke(c, GREEN if which else BLUE, 6); c.restore(); c.restore()


def egg(c, x, y, s, t, mood="happy", r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.arc(0, 0, 118, 0, 7); c.set_source_rgba(1, 1, 1, 0.6); c.fill_preserve(); stroke(c, INK, 7); c.arc(0, 0, 96, 0, 7); fillstroke(c, EGG, INK, 8)
    for d in (-1, 1):
        if mood == "happy": c.arc(d * 32, -6, 14, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        else: c.arc(d * 32, -10, 18, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(d * 32, -10, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
        oval(c, d * 58, 18, 15, 10); c.set_source_rgba(*PINK, 0.55); c.fill()
    c.arc(0, 14, 20, 0.1 * math.pi, 0.9 * math.pi) if mood == "happy" else c.arc(0, 30, 11, 0, 7); stroke(c, INK, 7); c.restore()


def cat(c, x, y, s, t, col, face=1, mood="smug", stripes=True, bow=False, gift=False, seed=0):
    """Sitting cat. (x, y) = floor centre."""
    c.save(); c.translate(x, y); c.scale(s * face, s); w = 18 * math.sin(t * 2.6 + seed); D = tuple(v * 0.74 for v in col)
    for lw, k in ((38, INK), (21, col)): c.move_to(-66, -24); c.curve_to(-150, -10, -170 + w, -90, -128 + w, -150); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*k); c.stroke()
    c.move_to(-84, 0); c.curve_to(-110, -120, -52, -190, 0, -190); c.curve_to(52, -190, 100, -120, 78, 0); c.close_path(); fillstroke(c, col, INK, 9); oval(c, 6, -66, 40, 58); c.set_source_rgb(*WHITE); c.fill()
    for d in (-1, 1): oval(c, 6 + d * 34, -8, 27, 15); fillstroke(c, WHITE, INK, 7)
    c.translate(0, -226 + 2 * math.sin(t * 3 + seed))
    for d in (-1, 1): c.move_to(d * 80, -20); c.line_to(d * 76, -104); c.line_to(d * 20, -66); c.close_path(); fillstroke(c, col, INK, 9); c.move_to(d * 66, -42); c.line_to(d * 66, -82); c.line_to(d * 40, -62); c.close_path(); c.set_source_rgb(*PINK); c.fill()
    oval(c, 0, 0, 92, 74); fillstroke(c, col, INK, 9)
    if stripes: [(c.move_to(q, -70), c.line_to(q * 0.7, -40)) for q in (-24, 0, 24)]; stroke(c, D, 10)
    if mood == "smug": [(rrect(c, d * 36 - 30, -24, 60, 36, 12), c.set_source_rgb(0.08, 0.08, 0.11), c.fill(), c.move_to(d * 36 - 16, -15), c.line_to(d * 36 - 4, -15), stroke(c, WHITE, 5)) for d in (-1, 1)]; c.move_to(-60, -17); c.line_to(60, -17); stroke(c, (0.08, 0.08, 0.11), 8)
    else: [(c.arc(d * 34, -8, 18, 0, 7), fillstroke(c, (0.88, 0.95, 0.55), INK, 5), oval(c, d * 34 + 3, -8, 5, 13), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]
    c.move_to(-9, 17); c.line_to(9, 17); c.line_to(0, 27); c.close_path(); fillstroke(c, PINK, INK, 4); [(c.move_to(0, 27), c.curve_to(d * 4, 42, d * 22, 42, d * 26, 30)) for d in (-1, 1)]; stroke(c, INK, 5)
    [(c.move_to(d * 58, 18 + 11 * q), c.line_to(d * 116, 10 + 19 * q)) for d in (-1, 1) for q in (0, 1)]; stroke(c, INK, 4)
    if bow: c.save(); c.translate(56, -70); [(c.move_to(0, 0), c.line_to(d * 34, -24), c.line_to(d * 34, 22), c.close_path()) for d in (-1, 1)]; fillstroke(c, RED, INK, 6); c.arc(0, 0, 10, 0, 7); fillstroke(c, RED, INK, 5); c.restore()
    if gift: c.translate(0, 226); rrect(c, 34, -92, 92, 78, 6); fillstroke(c, GOLD, INK, 7); c.rectangle(74, -92, 14, 78); c.set_source_rgb(*RED); c.fill(); [(c.move_to(81, -92), c.line_to(81 + d * 24, -116), c.line_to(81 + d * 28, -94), c.close_path()) for d in (-1, 1)]; fillstroke(c, RED, INK, 5)
    c.restore()


def stage(c, t, sign=True):
    """Talk show set, drawn after cam()."""
    for i in range(-3, 13): x = i * 110 - 60; c.move_to(x, -300); c.curve_to(x + 26, 500, x - 14, 1000, x + 8, GROUND); c.line_to(x + 60, GROUND); c.curve_to(x + 44, 1000, x + 74, 500, x + 56, -300); c.close_path(); c.set_source_rgb(*CURT2); c.fill()
    c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 9)
    if sign:
        c.save(); c.translate(540, 790); rrect(c, -390, -90, 780, 180, 30); fillstroke(c, (0.14, 0.12, 0.22), INK, 12); text(c, "WHO'S THE DAD?", 0, 28, 78, GOLD)
        for i in range(22): u = i / 22 * 1920; x, y = (-390 + u, -90) if u < 780 else (390, -90 + u - 780) if u < 960 else (390 - (u - 960), 90) if u < 1740 else (-390, 90 - (u - 1740)); c.arc(x, y, 13, 0, 7); fillstroke(c, GOLD if (i + int(t * 6)) % 2 else WHITE, INK, 4)
        c.restore()


def sofa(c, x, y, w):
    rrect(c, x - w / 2, y - 330, w, 270, 60); fillstroke(c, SOFA, INK, 12); [rrect(c, x + d * (w / 2 - 20) - 55, y - 240, 110, 230, 44) or fillstroke(c, SOFA2, INK, 12) for d in (-1, 1)]; rrect(c, x - w / 2 + 60, y - 140, w - 120, 110, 26); fillstroke(c, SOFA2, INK, 12)


# ------------------------------------------------------------------ shots
def s_twins(c, ck, lips, t):
    d0, d1 = ck.times[TWINS]; hit = d0 + (d1 - d0) * 0.55; bg(c, CURT, STAGE, False); cam(c, z=1.02 + 0.04 * clamp(t / 3), shake=kick(t, 0.05, 12) + kick(t, hit, 26), t=t); stage(c, t); sofa(c, 540, 1740, 640)
    twin(c, 420, 1660, 1.30, t, 0, "smug", "hips"); twin(c, 665, 1660, 1.30, t, 1, "smug", "hips", 0.9)
    k = ease_out((t - hit + 0.12) / 0.22); dad(c, 120 - 300 * (1 - k), 1800, 2.1, t, 0, "shocked", 1); dad(c, 960 + 300 * (1 - k), 1800, 2.1, t, 1, "shocked", -1)
    if t > hit: tag(c, "DAD 1", 150, 1215, ease_back((t - hit) / 0.25), 58, WHITE, BLUE, -0.06); tag(c, "DAD 2", 925, 1215, ease_back((t - hit - 0.12) / 0.25) if t > hit + 0.12 else 0, 58, WHITE, GREEN, 0.06)


def s_same(c, ck, lips, t):
    d0, d1 = ck.times[SAME]; T = [d0 + (d1 - d0) * f for f in (0.10, 0.42, 0.74)]; bg(c, (1.0, 0.88, 0.86), (0.92, 0.66, 0.64)); cam(c, z=1.03, shake=sum(kick(t, x, 14, 0.2) for x in T), t=t)
    character(c, "girl", 300, 1800, 2.6, "wave", t, 1, t % 2.9 < 0.1); twin(c, 620, 1800, 1.3, t, 0, "bliss", "up"); twin(c, 890, 1800, 1.3, t, 1, "bliss", "up", 0.7)
    for i, (s, x, y, r) in enumerate((("SAME MOM", 355, 760, -0.05), ("SAME WOMB", 700, 930, 0.04), ("SAME BIRTHDAY", 600, 1110, -0.03))):
        if t > T[i]: k = ease_back((t - T[i]) / 0.22); c.save(); c.translate(x, y); c.rotate(r); SC(c, k); w = text_w(c, s, 70) + 160; rrect(c, -w / 2, -64, w, 128, 18); fillstroke(c, WHITE, INK, 10); text(c, s, 42, 25, 70, INK); c.move_to(-w / 2 + 34, 2); c.line_to(-w / 2 + 56, 28); c.line_to(-w / 2 + 96, -30); stroke(c, (0.20, 0.66, 0.34), 17); c.restore()


def s_egg(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(ONE)][0]; a, b0, b1 = ck.times[ONE][1] - 0.55, ck.at([TWO, 0]), ck.times[TWO][1]; bb = b1 - 0.50; bg(c, (0.76, 0.90, 0.94), (0.54, 0.72, 0.78)); jam = 7 * math.sin(t * 60) * (b0 < t < bb); cam(c, z=1.03 + 0.03 * ease_inout((t - b0) / 0.5), shake=kick(t, a + 0.3, 12) + kick(t, bb + 0.3, 24), t=t)
    c.save(); c.translate(540 + jam, 1800); rrect(c, -300, -1070, 600, 1070, 44); fillstroke(c, PINK, INK, 14); rrect(c, -262, -870, 380, 500, 20); fillstroke(c, (0.90, 0.97, 1.0), INK, 11); text(c, "OVARY", 0, -920, 100, WHITE, outline=0) if False else text(c, "EGGS", 0, -912, 112, WHITE)
    for i in range(9): x, y = -196 + 124 * (i % 3), -790 + 160 * (i // 3); (i == 6 and t > a) or (i == 7 and t > bb) or (i == 8 and t > bb) or (egg(c, x, y, 0.42, t, "happy", 0.1 * math.sin(t * 3 + i)))
    [(c.move_to(-262, -712 + 160 * i), c.line_to(118, -712 + 160 * i)) for i in range(3)]; stroke(c, INK, 8); rrect(c, 150, -840, 120, 150, 14); fillstroke(c, (0.14, 0.12, 0.22), INK, 9); text(c, "1" if t < bb else "2", 210, -724, 118, GOLD if t < bb else RED); text(c, "A MONTH" if t < bb else "OOPS", 210, -640, 28 if t < bb else 40, WHITE)
    [c.arc(180 + 58 * (i % 2), -580 + 62 * (i // 2), 21, 0, 7) or fillstroke(c, (GOLD, WHITE)[(i + int(t * 4)) % 2], INK, 6) for i in range(6)]; rrect(c, -230, -290, 460, 190, 24); fillstroke(c, (0.20, 0.16, 0.26), INK, 12); c.restore()
    def fall(t1, x): q = clamp((t - t1) / 0.3); v = max(0, t - t1 - 0.3); return x, 1430 + 175 * ease_in(q) - 34 * abs(math.sin(v * 9)) * math.exp(-v * 4)
    if a < t < b0 + 0.05: egg(c, *fall(a, 540), 0.74, t, "happy", 0.1 * math.sin(t * 4))
    if t > bb: egg(c, *fall(bb, 430), 0.74, t, "shock", -0.1); egg(c, *fall(bb + 0.07, 650), 0.74, t, "happy", 0.1); burst(c, 540, 1600, (t - bb - 0.3) / 0.35, 190, 380, 16, RED, 13)


def s_wait(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(WAIT)]; d0, d1 = ck.times[WAIT]; u = t - t0; day = min(5, 1 + int(clamp((t - t0 - 0.35) / max(0.6, d1 - t0 - 0.7)) * 4.99)); bg(c, (0.98, 0.84, 0.82), (0.86, 0.60, 0.60)); cam(c, z=1.03, shake=0, t=t)
    rrect(c, 90, 700, 500, 120, 18); fillstroke(c, WHITE, INK, 11); text(c, "WAITING ROOM", 340, 780, 58, INK); f = (t - t0 - 0.35) / max(0.6, d1 - t0 - 0.7) * 4.99; p = 1 + 0.12 * math.exp(-((f % 1) * 7)) * (0 < f < 5); c.save(); c.translate(800, 860); rrect(c, -150, -160, 300, 320, 20); fillstroke(c, WHITE, INK, 11); rrect(c, -150, -160, 300, 80, 20); fillstroke(c, RED, INK, 11); text(c, "DAY", 0, -100, 58, WHITE); SC(c, p); text(c, str(day), 0, 112, 170, INK); c.restore()
    for i, x in enumerate((300, 760)):
        rrect(c, x - 180, 1290, 360, 260, 40); fillstroke(c, (BLUE, GREEN)[i], INK, 12); rrect(c, x - 200, 1520, 400, 90, 26); fillstroke(c, tuple(v * 0.8 for v in (BLUE, GREEN)[i]), INK, 12); [c.move_to(x + d * 150, 1610) or c.line_to(x + d * 150, 1740) for d in (-1, 1)]; stroke(c, INK, 18); (c.save(), c.translate(x + (24 if i == 0 else -24), 1425 + 5 * math.sin(t * 2 + i)), c.scale(1 if i == 0 else -1, 1), swimmer(c, 0, 0, 1.75, t * 0.35, i, 0, "calm", i * 2), c.restore())
        if i == 0: c.save(); c.translate(x + 60, 1530); c.rotate(0.03 * math.sin(t * 2)); [(c.move_to(0, 0), c.line_to(d * 110, -26), c.line_to(d * 110, 90), c.line_to(0, 112), c.close_path(), fillstroke(c, PAPER, INK, 8), [(c.move_to(d * 22, 12 + 24 * q), c.line_to(d * 92, -4 + 24 * q)) for q in range(4)], stroke(c, (0.6, 0.58, 0.54), 5)) for d in (-1, 1)]; c.restore()
        else: c.save(); c.translate(x - 70, 1550); rrect(c, -44, -60, 88, 90, 14); fillstroke(c, WHITE, INK, 9); c.arc(56, -16, 24, -1.4, 1.4); stroke(c, INK, 10); [(c.move_to(q, -80 - 14 * math.sin(t * 3 + q)), c.curve_to(q + 14, -104, q - 14, -122, q, -146)) for q in (-14, 16)]; c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(8); c.stroke(); c.restore()
    c.save(); c.translate(530, 1080); c.arc(0, 0, 88, 0, 7); fillstroke(c, WHITE, INK, 11); a = u * 7; c.move_to(0, 0); c.line_to(60 * math.sin(a), -60 * math.cos(a)); c.move_to(0, 0); c.line_to(38 * math.sin(a / 12), -38 * math.cos(a / 12)); stroke(c, INK, 10); c.restore()


def s_meet(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(MEET)][0]; d0, d1 = ck.times[MEET]; m = d0 + (d1 - d0) * 0.62; bg(c, (0.99, 0.80, 0.84), (0.99, 0.80, 0.84), False); cam(c, z=1.03 + 0.04 * ease_inout((t - m) / 0.4), shake=kick(t, m, 12) + kick(t, m + 0.22, 14), t=t); c.move_to(540, 660); c.line_to(540, 1900); c.set_dash([30, 24]); stroke(c, WHITE, 12); c.set_dash([])
    for i, (x, y, mm) in enumerate(((330, 1000, m), (760, 1430, m + 0.22))):
        d = 1 if i == 0 else -1; q = ease_inout((t - t0 - 0.2) / max(0.4, mm - t0 - 0.2)); r0 = (700 if i == 0 else 450) * (1 - q); a = (math.pi / 2 + 0.25 * math.sin(q * 9)) if i == 0 else (-math.pi / 2 + 0.25 * math.sin(q * 9)); sx, sy = x + 90 * math.sin(q * 12 + i) * (1 - q), y + (1 if i == 0 else -1) * (r0 + 190)
        egg(c, x, y + 8 * math.sin(t * 2.4 + i), 1.35, t, "happy" if t > mm else "shock", 0.06 * math.sin(t * 3 + i)); swimmer(c, sx, sy, 1.15, t * (1.6 if t < mm else 0.7), i, -math.pi / 2 if i == 0 else math.pi / 2, "love" if t > mm else "calm", i)
        if t > mm: hearts(c, x, y - 130, t + i, 6, 150, 190); tag(c, f"TWIN {i + 1}", x + (0 if i else -10), y + (230 if i else -235), ease_back((t - mm) / 0.25), 62, WHITE, GREEN if i else BLUE, 0.05 * (-1) ** i)


def s_test(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(TEST)][0]; d0, d1 = ck.times[TEST]; joy = d1 - 0.30; o0 = ck.at([OFONE, 0]); hit = o0 + 0.12; bg(c, CURT, STAGE, False); cam(c, z=1.03 + 0.05 * ease_inout((t - o0) / 0.3), shake=kick(t, joy, 16) + kick(t, hit, 30), t=t); stage(c, t, False)
    for d in (-1, 1): x = 540 + d * 420; c.move_to(x - 30, -100); c.line_to(x + 30, -100); c.line_to(540 + 300 + 80 * math.sin(t * 2), GROUND + 200); c.line_to(540 - 300 + 80 * math.sin(t * 2), GROUND + 200); c.close_path(); c.set_source_rgba(1, 0.95, 0.7, 0.13); c.fill()
    character(c, "doc", 190, 1800, 2.3, "point", t, 1, t % 3 < 0.1, lips.level(t)); jump = 70 * abs(math.sin((t - joy) * 9)) * (joy < t < hit); dad(c, 830, 1800 - jump, 2.3, t, 0, "wave" if joy < t < hit else ("shocked" if t > hit else "think"), -1)
    k = ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0; c.save(); c.translate(540, 910); c.rotate(-0.03); SC(c, k); rrect(c, -380, -210, 760, 430, 18); fillstroke(c, PAPER, INK, 12); text(c, "DNA RESULTS", 0, -120, 76, INK); c.move_to(-330, -92); c.line_to(330, -92); stroke(c, INK, 6)
    for i in range(2):
        y = -4 + 128 * i; text(c, f"TWIN {i + 1}", -200, y + 28, 70, INK); q = joy if i == 0 else hit
        if t > q: p = 1 + 0.4 * math.exp(-(t - q) * 12); c.save(); c.translate(150, y); c.scale(p, p); text(c, "YOURS" if i == 0 else "NOPE", 0, 32, 90, (0.20, 0.66, 0.34) if i == 0 else RED); c.restore()
        else: text(c, "...", 150, y + 28, 80, (0.6, 0.6, 0.6))
    c.restore(); r = random.Random(5)
    if joy < t: [(c.save(), c.translate(r.uniform(0, 1080), 650 + r.uniform(0, 700) + 520 * (min(t, hit) - joy) + 900 * max(0, t - hit)), c.rotate(t * 4 + i), c.rectangle(-11, -6, 22, 12), c.restore(), c.set_source_rgb(*(RED, GOLD, BLUE, PINK)[i % 4]), c.fill()) for i in range(40)]


def s_twenty(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(TWENTY)][0]; d0, d1 = ck.times[TWENTY]; hit = d0 + (d1 - d0) * 0.55; bg(c, (0.70, 0.84, 0.96), (0.70, 0.84, 0.96), False); cam(c, z=1.03, shake=kick(t, hit, 20), t=t); c.arc(540, 1240, 420, 0, 7); fillstroke(c, (0.36, 0.64, 0.90), INK, 14); c.save(); c.arc(540, 1240, 413, 0, 7); c.clip(); s = 40 * math.sin(t * 0.7)
    for px, py, rx, ry, ro in ((-190, -160, 190, 120, 0.4), (-120, 170, 90, 170, -0.2), (170, -60, 130, 210, 0.2), (240, -260, 170, 90, 0.1), (300, 220, 90, 60, 0)): oval(c, 540 + px + s, 1240 + py, rx, ry, ro); fillstroke(c, (0.52, 0.80, 0.46), INK, 7)
    c.restore(); c.arc(540, 1240, 420, 0, 7); stroke(c, INK, 14); r = random.Random(11); n = int(20 * ease_out((t - t0 - 0.2) / max(0.4, hit - t0 - 0.2)))
    for i in range(n):
        a, q = i * 2.4, 370 * math.sqrt((i + 0.6) / 20); x, y = 540 + q * math.cos(a), 1240 + q * math.sin(a); y -= 6 * abs(math.sin(t * 5 + i))
        for d, col in ((-1, BLUE), (1, GREEN)): c.arc(x + d * 19, y, 23, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(x + d * 19, y - 4, 23, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, col, INK, 4); [c.arc(x + d * 19 + e * 7, y + 4, 3, 0, 7) or c.set_source_rgb(*INK) or c.fill() for e in (-1, 1)]
    p = 1 + 0.6 * math.exp(-max(0, t - hit) * 8) * (t > hit); c.save(); c.translate(540, 755); c.scale(p, p); rrect(c, -330, -78, 660, 150, 24); fillstroke(c, WHITE, INK, 11); text(c, f"ABOUT {n}" if t > hit else f"{n}", 0, 44, 122, RED); c.restore()


COATS = [((0.96, 0.62, 0.28), True), ((0.62, 0.62, 0.68), True), ((0.30, 0.30, 0.36), False), ((0.98, 0.92, 0.82), False), ((0.72, 0.50, 0.34), True)]


def s_cats(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(CATS)][0]; d0, d1 = ck.times[CATS]; m = d0 + (d1 - d0) * 0.60; f0 = ck.at([FDAY, 0]); bg(c, (0.42, 0.44, 0.72), (0.58, 0.58, 0.66)); cam(c, z=1.02 + 0.03 * ease_inout((t - f0) / 0.4), shake=kick(t, m, 14) + kick(t, f0 + 0.1, 14), t=t); c.arc(900, 760, 80, 0, 7); fillstroke(c, (1, 0.95, 0.72), INK, 9); r = random.Random(3)
    for i, (x, w, h) in enumerate(((-60, 250, 520), (210, 230, 660), (460, 260, 440), (740, 210, 560), (960, 260, 400))):
        c.rectangle(x, GROUND - h, w, h); fillstroke(c, (0.30, 0.30, 0.50), INK, 9)
        for j in range(int(h // 110)): [c.rectangle(x + 36 + 84 * q, GROUND - h + 34 + 110 * j, 46, 58) or c.set_source_rgb(*((1, 0.88, 0.50) if r.random() < 0.55 else (0.20, 0.20, 0.36))) or c.fill() for q in range(2)]
    z = ease_inout((t - m + 0.1) / 0.35)
    for i in range(5): k = ease_back((t - m - 0.10 * i) / 0.28) if t > m + 0.10 * i else 0; k > 0.02 and cat(c, 115 + 212 * i, 1500 + 16 * (i % 2), 0.80 * k, t, COATS[i][0], 1 if i < 3 else -1, "alert", COATS[i][1], False, t > f0, i)
    cat(c, 540, 1690, 1.0, t, (0.97, 0.80, 0.62), 1, "smug", True, True)
    for i in range(5): x = 130 + 205 * i; k = ease_back((t - t0 - 0.2 - 0.07 * i) / 0.25) if t > t0 + 0.2 + 0.07 * i else 0; k > 0.02 and cat(c, x, 1850 + 5 * math.sin(t * 6 + i), 0.52 * k, t, COATS[i][0], 1 if i % 2 else -1, "alert", COATS[i][1], False, False, i * 1.4)
    if m < t < f0: tag(c, "THE DADS", 540, 1090, ease_back((t - m - 0.3) / 0.25) if t > m + 0.3 else 0, 72, INK, GOLD, -0.03)
    if t > f0: k = ease_back((t - f0) / 0.3); c.save(); c.translate(540, 950); c.rotate(0.02 * math.sin(t * 2)); SC(c, k); rrect(c, -440, -90, 880, 180, 24); fillstroke(c, WHITE, INK, 12); text(c, "HAPPY FATHER'S DAY", 0, 26, 72, RED); c.restore()


DRAW = [s_twins, s_same, s_egg, s_wait, s_meet, s_test, s_twenty, s_cats]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"stingr": 0.7, "tick2": 0.09, "plop": 0.25, "jam": 0.8, "alarm": 0.45, "smooch": 0.18, "cheer": 0.8, "buzzer": 0.6, "meow": 0.6, "hornp": 0.6, "count": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "stingr"), (F(TWINS, 0.55), "pop"), (E(ONE) - 0.27, "plop"), (at(TWO, 0.02), "jam"), (E(TWO) - 0.20, "plop"), (E(TWO) - 0.06, "alarm"), (F(MEET, 0.62), "smooch"), (F(MEET, 0.62) + 0.22, "smooch"), (E(TEST) - 0.28, "cheer"), (at(OFONE, 0.10), "buzzer"), (S(TWENTY) + 0.2, "count"), (S(CATS) + 0.25, "meow"), (F(CATS, 0.62), "pop"), (at(FDAY, 0.05), "hornp")]
    ev += [(F(SAME, f), "pop") for f in (0.10, 0.42, 0.74)] + [(S(WAIT) + 0.35 + (E(WAIT) - S(WAIT) - 0.7) * i / 5, "tick2") for i in range(1, 5)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "stingr": return 0.07 * sum(S(f) for f in (196, 247, 294, 392)) * np.exp(-t * 5)
    if kind == "tick2": return 0.15 * S(1900) * np.exp(-t * 70)
    if kind == "plop": return 0.18 * S(520 - 1300 * t) * np.exp(-t * 14)
    if kind == "jam": return 0.05 * lo(6) * (0.5 + 0.5 * np.sign(S(17))) * fade * 2 + 0.04 * S(95) * fade
    if kind == "alarm": return 0.08 * S(np.where((t % 0.2) < 0.1, 988, 740)) * np.minimum(1, (d - t) * 12)
    if kind == "smooch": return 0.13 * S(700 + 1500 * t / d) * fade
    if kind == "cheer": return 0.07 * lo(2) * fade * (0.7 + 0.3 * S(9)) + 0.05 * sum(S(f) * (t > i * 0.08) * np.exp(-np.maximum(0, t - i * 0.08) * 5) for i, f in enumerate((784, 988, 1175)))
    if kind == "buzzer": return 0.08 * np.sign(S(146)) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 10)
    if kind == "meow": return 0.09 * (S(620 + 330 * np.sin(np.pi * t / d)) + 0.4 * S(1240 + 660 * np.sin(np.pi * t / d))) * fade
    if kind == "count": return 0.07 * S(500 + 700 * t / d) * (0.5 + 0.5 * np.sign(S(22))) * fade
    return 0.07 * np.sign(S(392 + 10 * S(24))) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 8)
