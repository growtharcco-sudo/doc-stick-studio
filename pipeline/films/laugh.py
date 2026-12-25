"""171 "The laugh that closed 14 schools": hand-animated Reel. Three giggling girls, one very bad idea, and a doctor who must not laugh."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.alien import halfbrain

# beats (briefs/171_the_laugh_that_closed_schools.json)
HOOK, FIRST, SPREAD, HOME, THOU, STRESS, BRAIN, END = range(8)
SHOTS = [HOOK, FIRST, SPREAD, HOME, THOU, STRESS, BRAIN, END]
UNI, UNI2, WALL, WALL2, BOARD, WOOD, WOOD2, LAND, LAKE, GREEN, GLOOM, STEEL, HAIRC = (0.28, 0.52, 0.80), (0.20, 0.40, 0.66), (0.98, 0.90, 0.70), (0.74, 0.54, 0.40), (0.20, 0.40, 0.34), (0.66, 0.46, 0.30), (0.46, 0.30, 0.20), (0.94, 0.82, 0.56), (0.48, 0.74, 0.90), (0.26, 0.62, 0.40), (0.40, 0.42, 0.52), (0.80, 0.84, 0.88), (0.16, 0.12, 0.12)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def face(c, x, y, r, t, mood="calm", seed=0.0):
    """A face only. mood: calm | laugh | worry | tears (laughing and crying) | strict."""
    c.save(); c.translate(x, y); s = r / 30.0; c.scale(s, s)
    if mood in ("laugh", "tears"):
        for d in (-1, 1): c.move_to(d * 5, -7); c.line_to(d * 12, -12); c.line_to(d * 19, -6); stroke(c, INK, 4)
        o = 0.75 + 0.25 * math.sin(t * 26 + seed); c.move_to(-14, 1); c.curve_to(-12, 1 + 26 * o, 12, 1 + 26 * o, 14, 1); c.close_path(); fillstroke(c, (0.50, 0.10, 0.14), INK, 3.5); c.save(); c.move_to(-14, 1); c.curve_to(-12, 1 + 26 * o, 12, 1 + 26 * o, 14, 1); c.close_path(); c.clip(); c.rectangle(-14, 0, 28, 5); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        if mood == "tears" or True:
            for d in (-1, 1): q = (t * 1.6 + seed + 0.5 * (d > 0)) % 1; oval(c, d * (22 + 8 * q), -4 + 30 * q, 3.5, 5.5); c.set_source_rgba(0.36, 0.70, 0.96, 1 - q); c.fill()
    else:
        for d in (-1, 1): c.arc(d * 10, -3, 4, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "worry": [(c.move_to(d * 5, -15), c.line_to(d * 17, -10), stroke(c, INK, 3.4)) for d in (-1, 1)]; c.move_to(-9, 14); c.curve_to(-5, 7, 5, 7, 9, 14); stroke(c, INK, 3.6)
        elif mood == "strict": [(c.move_to(d * 4, -10), c.line_to(d * 17, -14), stroke(c, INK, 3.6)) for d in (-1, 1)]; c.move_to(-8, 12); c.line_to(8, 12); stroke(c, INK, 3.6)
        else: c.move_to(-8, 11); c.line_to(8, 11); stroke(c, INK, 3.6)
    c.restore()


def kid(c, x, y, s, t, mood="calm", seed=0.0, hair=0, legs=True):
    """A schoolgirl in uniform. (x, y) = feet."""
    if s < 0.02: return
    L = mood in ("laugh", "tears"); b = 5 * abs(math.sin(t * 13 + seed)) if L else 1.4 * math.sin(t * 2.2 + seed); c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 13 + seed) if L else 0); c.scale(s, s)
    if legs: [(c.move_to(d * 10, -52), c.line_to(d * 13, -4), c.line_to(d * 22, -2)) for d in (-1, 1)]; stroke(c, INK, 6)
    c.translate(0, -b); c.move_to(-16, -138); c.line_to(16, -138); c.line_to(36, -48); c.line_to(-36, -48); c.close_path(); fillstroke(c, UNI, INK, 5); [(c.move_to(0, -120), c.line_to(d * 18, -140), c.line_to(d * 20, -118), c.close_path(), fillstroke(c, WHITE, INK, 3.5)) for d in (-1, 1)]
    A = ((-14, -92), (14, -86)) if L else ((-34, -76), (34, -76)); [(c.move_to(d * 18, -128), c.line_to(d * (40 if L else 34), -100), c.line_to(*p)) for d, p in zip((-1, 1), A)]; stroke(c, INK, 6)
    c.translate(0, -168); c.rotate((-0.16 + 0.07 * math.sin(t * 13 + seed)) if L else 0)
    if hair == 0: [(c.arc(d * 27, -20, 13, 0, 7), fillstroke(c, HAIRC, INK, 3)) for d in (-1, 1)]
    if hair == 1: c.arc(0, -36, 15, 0, 7); fillstroke(c, HAIRC, INK, 3)
    c.arc(0, 0, 30, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(0, -3, 31, 1.08 * math.pi, 1.92 * math.pi); c.curve_to(12, -21, -12, -21, -29, -13); c.close_path(); fillstroke(c, HAIRC, INK, 3)
    if hair == 2: c.rectangle(-30, -20, 60, 7); c.set_source_rgb(*GOLD); c.fill()
    face(c, 0, 0, 30, t, mood, seed); c.restore()


def teacher(c, x, y, s, t, mood="strict", face_=1):
    if s < 0.02: return
    c.save(); c.translate(x, y); c.scale(s * face_, s); b = 1.4 * math.sin(t * 2); [(c.move_to(d * 9, -40), c.line_to(d * 11, -2), c.line_to(d * 22, 0)) for d in (-1, 1)]; stroke(c, INK, 6); c.translate(0, b); c.move_to(-20, -172); c.line_to(20, -172); c.line_to(32, -38); c.line_to(-32, -38); c.close_path(); fillstroke(c, (0.58, 0.36, 0.56), INK, 5); c.move_to(-20, -160); c.line_to(-40, -120); c.line_to(-12, -104); c.move_to(20, -160); c.line_to(42, -126); c.line_to(14, -108); stroke(c, INK, 6); c.arc(0, -244, 16, 0, 7); fillstroke(c, (0.40, 0.38, 0.40), INK, 4); c.arc(0, -204, 31, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(0, -207, 32, 1.05 * math.pi, 1.95 * math.pi); c.curve_to(12, -230, -12, -230, -30, -217); c.close_path(); fillstroke(c, (0.40, 0.38, 0.40), INK, 3.5); face(c, 0, -204, 30, t, mood)
    [(c.new_sub_path(), c.arc(d * 11, -207, 10, 0, 7)) for d in (-1, 1)]; stroke(c, INK, 3); c.restore()


def ha(c, x, y, s, r=0.0, col=RED, a=1.0, lab="HA"):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.push_group(); text(c, lab, 4, 4, 74, INK); [text(c, lab, dx, dy, 74, WHITE) for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 4))]; text(c, lab, 0, 0, 74, col); c.pop_group_to_source(); c.paint_with_alpha(clamp(a)); c.restore()


def has(c, x, y, t, n=7, R=330, seed=1, s=1.0, up=1.0):
    """HA particles flying out of a laughing crowd."""
    q = random.Random(seed)
    for i in range(n):
        k = (t * q.uniform(0.7, 1.1) + i / n) % 1; a = q.uniform(-0.95 * math.pi, -0.05 * math.pi) * up; ha(c, x + R * (0.38 + 0.62 * k) * math.cos(a), y + R * (0.38 + 0.62 * k) * math.sin(a), s * (0.5 + 0.7 * k), q.uniform(-0.5, 0.5), (RED, GOLD, BLUE, PINK)[i % 4], 1.4 * (1 - k))


def school(c, x, y, s, shut=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -100, -90, 200, 90, 6); fillstroke(c, WALL, INK, 8); c.move_to(-122, -88); c.line_to(0, -160); c.line_to(122, -88); c.close_path(); fillstroke(c, (0.82, 0.40, 0.32), INK, 8); rrect(c, -20, -62, 40, 62, 5); fillstroke(c, WOOD2, INK, 7); [(c.rectangle(q, -64, 34, 32), fillstroke(c, LAKE, INK, 6)) for q in (-78, 44)]; c.restore()
    if shut > 0: k = clamp(shut / 0.14); z = 1 + 1.4 * (1 - k); c.save(); c.translate(x, y - 52 * s); c.rotate(-0.14); c.scale(z * s, z * s); rrect(c, -112, -34, 224, 68, 8); fillstroke(c, WHITE, RED, 10); text(c, "CLOSED", 0, 19, 54, RED); c.restore()


def classroom(c, t, lab="SILENCE PLEASE"):
    c.rectangle(130, 700, 820, 330); fillstroke(c, WOOD, INK, 13); c.rectangle(155, 725, 770, 280); fillstroke(c, BOARD, INK, 7); text(c, lab, 540, 885, 82, WHITE); c.move_to(230, 930); c.line_to(850, 930); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(6); c.stroke()


def desk(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); [(c.rectangle(q, 0, 16, 130), fillstroke(c, WOOD2, INK, 6)) for q in (-86, 70)]; rrect(c, -105, -22, 210, 30, 8); fillstroke(c, WOOD, INK, 8); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.52)
    if t < m:
        bg(c, WALL, WALL2); cam(c, z=1.02 + 0.03 * t, shake=kick(t, 0.05, 12) + 3, t=t); classroom(c, t); [kid(c, x, 1700, 2.7, t, "laugh", i * 1.3, i) for i, x in enumerate((230, 540, 850))]; [desk(c, x, 1650, 1.35) for x in (230, 540, 850)]; has(c, 540, 1230, t, 9, 520, 2, 1.25)
    else:
        bg(c, (0.72, 0.88, 0.96), (0.76, 0.80, 0.50)); T = t - m; st = 0.085;  cam(c, z=1.03, shake=9 * clamp(1 - (T - 14 * st) / 0.2) if T < 14 * st + 0.2 else 0, t=t); n = 0
        P = [(170 + 247 * i, 900 + 268 * j) for j in range(3) for i in range(4)] + [(417, 1704), (664, 1704)]
        for i, (x, y) in enumerate(P): school(c, x, y, 0.98, T - 0.1 - st * i); n += T > 0.1 + st * i
        kid(c, 170, 1880, 1.75, t, "laugh", 0, 0); has(c, 170, 1590, t, 4, 170, 4, 0.8)
        c.save(); c.translate(900, 1690); c.rotate(0.05); rrect(c, -125, -120, 250, 210, 24); fillstroke(c, RED, INK, 12); text(c, str(n), 0, 45, 160, WHITE); c.restore()


def s_first(c, ck, lips, t):
    t0 = ck.scene_t[FIRST][0]; a, m = at(ck, FIRST, 0.46), at(ck, FIRST, 0.76)
    if t < a:
        bg(c, LAKE, LAKE); cam(c, z=1.03 + 0.10 * ease_inout((t - t0) / (a - t0)), t=t); A_ = [(330, 690), (450, 655), (570, 660), (680, 710), (800, 715), (850, 850), (900, 980), (990, 1010), (930, 1130), (860, 1230), (858, 1400), (790, 1500), (760, 1620), (680, 1760), (590, 1790), (540, 1660), (505, 1500), (530, 1360), (475, 1230), (340, 1200), (240, 1190), (150, 1080), (150, 940), (220, 800)]; c.new_path(); M = [((A_[q][0] + A_[(q + 1) % 24][0]) / 2, (A_[q][1] + A_[(q + 1) % 24][1]) / 2) for q in range(24)]; c.move_to(*M[-1])
        for q in range(24): (x0, y0), (x1, y1), (x2, y2) = M[q - 1], A_[q], M[q]; c.curve_to(x0 + (x1 - x0) * 0.67, y0 + (y1 - y0) * 0.67, x2 + (x1 - x2) * 0.67, y2 + (y1 - y2) * 0.67, x2, y2)
        c.close_path(); fillstroke(c, LAND, INK, 15); oval(c, 775, 1240, 42, 38); fillstroke(c, LAKE, INK, 8)
        k = clamp((t - t0 - 0.3) / 0.22); y = 1185 - 420 * (1 - k) ** 2; c.save(); c.translate(722, y + 60); c.move_to(0, 60); c.curve_to(-20, 10, -56, -10, -56, -50); c.arc(0, -50, 56, math.pi, 2 * math.pi); c.curve_to(56, -10, 20, 10, 0, 60); c.close_path(); fillstroke(c, RED, INK, 11); c.arc(0, -50, 23, 0, 7); fillstroke(c, WHITE, INK, 8); c.restore() if True else None; tag(c, "NOW TANZANIA", 640, 1390, pop(t, t0 + 0.7), 76, INK, WHITE, -0.03); tag(c, "1962", 240, 1640, pop(t, t0 + 0.35), 110, WHITE, RED, 0.05); return
    bg(c, WALL, WALL2); cam(c, z=1.03, shake=kick(t, m, 12) + 2, t=t); classroom(c, t, "WHO STARTED IT?"); f = clamp((t - m + 0.3) / 0.3); kid(c, 210, 1800, 2.7, t, "laugh", 0, 0); kid(c, 540, 1800, 2.7, t, "laugh" if t > m else "calm", 1.2, 1); kid(c, 870, 1800, 2.7, t, "laugh" if t > m + 0.45 else "worry", 2.4, 2); has(c, 210, 1330, t, 5, 240, 4)
    if 0 < f < 1: ha(c, 280 + 220 * f, 1340 - 120 * math.sin(math.pi * f), 1.5, 5 * f)
    g = clamp((t - m - 0.15) / 0.3); (ha(c, 610 + 220 * g, 1340 - 120 * math.sin(math.pi * g), 1.5, 5 * g, BLUE) if 0 < g < 1 else None); (burst(c, 540, 1340, (t - m) / 0.35, 90, 220, 12, GOLD, 12), burst(c, 870, 1340, (t - m - 0.45) / 0.35, 90, 220, 12, GOLD, 12)); tag(c, "CAUGHT IT!", 540, 1110, pop(t, m), 80, WHITE, RED, -0.04)


def s_spread(c, ck, lips, t):
    t0 = ck.scene_t[SPREAD][0]; m = at(ck, SPREAD, 0.58); bg(c, (0.99, 0.93, 0.80), (0.99, 0.93, 0.80)); cam(c, z=1.03, shake=3 * (t < m) + kick(t, m, 16), t=t); rrect(c, 60, 690, 960, 720, 26); fillstroke(c, WHITE, INK, 13); k = ease_inout((t - t0 - 0.1) / (m - t0 - 0.2)); n = int(round(3 + 92 * k)); G = [(i, j) for j in range(11) for i in range(15) if not (j == 10 and i >= 9)]
    order = sorted(range(159), key=lambda q: math.hypot(G[q][0] - 3, G[q][1] - 4) + 1.7 * random.Random(q).random())[:n]; on = set(order)
    for q, (i, j) in enumerate(G):
        x, y = 107 + 62 * i, 732 + 63 * j; L = q in on; c.arc(x, y - (4 * abs(math.sin(t * 13 + q)) if L else 0), 25, 0, 7); fillstroke(c, (1.0, 0.84, 0.36) if L else (0.93, 0.93, 0.95), INK, 4.5); face(c, x, y - (4 * abs(math.sin(t * 13 + q)) if L else 0), 23, t, "laugh" if L else "calm", q * 0.7)
    tag(c, f"{n} OF 159", 540, 1500, 1, 96, WHITE, RED, -0.02) if t < m else None
    if t > m: [teacher(c, x, 1890, 1.4 * max(pop(t, m + 0.1 * i), 0.01), t, "strict") for i, x in enumerate((230, 540, 850))]; tag(c, "TEACHERS: IMMUNE", 540, 1462, pop(t, m + 0.25), 80, WHITE, BLUE, -0.02)


def s_home(c, ck, lips, t):
    t0 = ck.scene_t[HOME][0]; a, m = at(ck, HOME, 0.42), at(ck, HOME, 0.70); bg(c, (0.72, 0.88, 0.96), (0.86, 0.72, 0.48)); cam(c, z=1.03, shake=kick(t, a, 24) + 3 * (t > a), t=t); c.arc(890, 800, 80, 0, 7); fillstroke(c, GOLD, INK, 10); school(c, 250, 1580, 1.7, t - t0 - 0.35); c.move_to(-60, 1800); c.line_to(1140, 1800); c.set_dash([60, 44], -t * 330); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); c.set_dash([])
    x = 1500 - 940 * ease_out((t - t0 - 0.2) / 1.0) + (-60 * math.sin(t * 2) if t > a else 0); j = 14 * abs(math.sin(t * 15)) if t > a else 3 * math.sin(t * 20); c.save(); c.translate(x, 1760 - j); c.rotate(0.03 * math.sin(t * 15) * (t > a)); rrect(c, -390, -420, 780, 370, 46); fillstroke(c, GOLD, INK, 15); c.rectangle(-390, -170, 780, 26); c.set_source_rgb(*INK); c.fill()
    for i in range(4): X = -290 + 170 * i; rrect(c, X - 70, -385, 140, 180, 18); fillstroke(c, (0.80, 0.93, 0.98), INK, 10); c.save(); rrect(c, X - 70, -385, 140, 180, 18); c.clip(); kid(c, X, -60, 1.42, t, "laugh" if t > a else "calm", i * 1.1, i % 3, False); c.restore(); rrect(c, X - 70, -385, 140, 180, 18); stroke(c, INK, 10)
    text(c, "SCHOOL BUS", -20, -84, 62, INK); c.restore(); [(c.arc(x + q, 1762, 66, 0, 7), fillstroke(c, INK, INK, 6), c.arc(x + q, 1762, 28, 0, 7), fillstroke(c, STEEL, INK, 6)) for q in (-230, 240)]
    if t > a: has(c, x, 1330, t, 10, 520, 6, 1.35)
    if t < a: tag(c, "GO HOME, EVERYONE", 450, 760, pop(t, t0 + 0.3), 70, INK, WHITE, -0.02)
    else: slam(c, "BAD IDEA", 480, 790, 140, t, a, -0.04)


def s_thou(c, ck, lips, t):
    t0 = ck.scene_t[THOU][0]; m = at(ck, THOU, 0.54); k = ease_in((t - t0) / (m - t0 - 0.15)); n = min(1000, int(95 + 905 * clamp(k))); bg(c, LAND, LAND); cam(c, z=1.03, shake=kick(t, m, 18), t=t); q = random.Random(9); V = [(q.uniform(120, 960), q.uniform(1000, 1500)) for _ in range(11)]; V[0] = (300, 1130)
    c.set_dash([22, 18]); [(c.move_to(*V[0]), c.curve_to((V[0][0] + x) / 2, V[0][1] - 90, (V[0][0] + x) / 2, y - 60, V[0][0] + (x - V[0][0]) * clamp(k * 3 - 0.18 * i), V[0][1] + (y - V[0][1]) * clamp(k * 3 - 0.18 * i)), stroke(c, RED, 9)) for i, (x, y) in enumerate(V[1:]) if k * 3 > 0.18 * i]; c.set_dash([])
    for i, (x, y) in enumerate(V):
        z = pop(t, t0 + (m - t0) * (0.08 * i + 0.05)); (c.save(), c.translate(x, y), SC(c, z), c.arc(0, 0, 52, 0, 7), fillstroke(c, (1.0, 0.84, 0.36), INK, 9), face(c, 0, 0, 46, t, "laugh", i), c.restore()) if z else None
    rrect(c, 130, 690, 820, 220, 30); fillstroke(c, INK, INK, 10); text(c, f"{n:,}" if n >= 1000 else str(n), 355, 845, 140, RED); text(c, "CASES", 745, 838, 100, WHITE)
    if t > m:
        c.save(); c.translate(540, 1560); SC(c, pop(t, m)); c.rotate(-0.03); rrect(c, -330, -240, 660, 500, 26); fillstroke(c, WHITE, INK, 14); rrect(c, -330, -240, 660, 120, 26); fillstroke(c, RED, INK, 14); d = min(16, 1 + int((t - m) / 0.075)); text(c, "STILL LAUGHING", 0, -152, 66, WHITE); text(c, f"DAY {d}", 0, 100, 150, INK); c.restore(); kid(c, 170, 1890, 1.7, t, "tears", 0, 0); kid(c, 910, 1890, 1.7, t, "tears", 1, 2)


def s_stress(c, ck, lips, t):
    t0 = ck.scene_t[STRESS][0]; a, m = at(ck, STRESS, 0.30), at(ck, STRESS, 0.60); g = ease_inout((t - a) / 0.5); bg(c, tuple(u + (v - u) * g for u, v in zip((1.0, 0.88, 0.60), (0.66, 0.70, 0.80))), tuple(u + (v - u) * g for u, v in zip((0.90, 0.68, 0.40), (0.42, 0.44, 0.54)))); cam(c, z=1.03 + 0.04 * g, shake=kick(t, a, 10) + kick(t, m, 12), t=t)
    kid(c, 540, 1830, 3.3, t if t < a else 0.4, "worry", 0, 0); hy = 1830 - 168 * 3.3
    if g < 1: c.save(); c.translate(540 + 520 * g, hy + 200 * g * g); c.rotate(1.2 * g); c.arc(0, 0, 112, 0, 7); fillstroke(c, (1.0, 0.86, 0.42), INK, 13); face(c, 0, 0, 104, t, "laugh"); c.move_to(-112, -6); c.line_to(-150, -20); c.move_to(112, -6); c.line_to(150, -20); stroke(c, INK, 8); c.restore()
    if t > a + 0.2: k = pop(t, a + 0.25, 0.35); c.save(); c.translate(540, 930); SC(c, k); [(c.arc(q, yy, r, 0, 7), c.set_source_rgb(*INK), c.fill()) for q, yy, r in ((-250, 10, 118), (-100, -60, 138), (90, -66, 142), (250, 8, 122), (0, 40, 150))]; [(c.arc(q, yy, r - 13, 0, 7), c.set_source_rgb(*GLOOM), c.fill()) for q, yy, r in ((-250, 10, 118), (-100, -60, 138), (90, -66, 142), (250, 8, 122), (0, 40, 150))]; text(c, "STRESS", 0, 36, 140, WHITE); c.restore(); [(c.move_to(270 + 62 * i, 1090 + (t * 520 + 97 * i) % 420), c.line_to(262 + 62 * i, 1120 + (t * 520 + 97 * i) % 420)) for i in range(10) if abs(270 + 62 * i - 540) > 130]; c.set_source_rgba(0.80, 0.88, 0.98, 0.9); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if t > m: [(kid(c, x, 1850, 2.0 * pop(t, m + 0.12 * i), t, "worry", i + 1, i % 3), None) for i, x in enumerate((200, 880))]; tag(c, "IT SPREADS TOO", 540, 1730, pop(t, m + 0.2), 78, WHITE, BLUE, -0.02)
    elif t < a: tag(c, "FUNNY?", 540, 800, pop(t, t0 + 0.15), 120, INK, GOLD, -0.03)


def s_brain(c, ck, lips, t):
    t0 = ck.scene_t[BRAIN][0]; a, m = at(ck, BRAIN, 0.38), at(ck, BRAIN, 0.68); u = ease_inout((t - m) / 0.7); bg(c, (0.90, 0.95, 0.99), (0.70, 0.80, 0.90)); cam(c, z=1.03, shake=kick(t, a, 10), t=t); c.arc(560, 1310, 400, 0, 7); fillstroke(c, WHITE, INK, 20); c.arc(560, 1270, 412, 1.04 * math.pi, 1.96 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 16); c.save(); c.translate(560, 1050); c.scale(1.0, 0.92); c.arc(0, 0, 180, 0, 7); fillstroke(c, (1, 1, 1), INK, 10); c.restore(); halfbrain(c, 478, 1055, 1.12, -1, t, "plain"); halfbrain(c, 642, 1055, 1.12, 1, t, "plain")
    c.save(); c.translate(148, 1330); c.scale(0.7, 1); c.arc(0, 0, 76, 0, 7); c.restore(); fillstroke(c, WHITE, INK, 15); [(c.arc(560 + d * 140, 1340, 30, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; y = 1540; cu = -46 + 170 * u; c.move_to(390, y - 60 * u); c.curve_to(450, y + cu * 0.7, 670, y + cu * 0.7, 730, y - 60 * u); stroke(c, INK, 20)
    if t > a:
        for d in (-1, 1): c.move_to(560 + d * 170, y - 60 * u); c.line_to(560 + d * 250, 1160); stroke(c, INK, 13); c.move_to(560 + d * 170, y - 60 * u); c.line_to(560 + d * 250, 1160); stroke(c, GOLD, 5); c.save(); c.translate(560 + d * 250, 1160); c.rotate(d * (t * 5 if m < t < m + 0.8 else 0)); c.arc(0, 0, 36, 0, 7); fillstroke(c, GOLD, INK, 10); [(c.move_to(0, 0), c.line_to(30 * math.cos(q), 30 * math.sin(q))) for q in (0, 2.09, 4.19)]; stroke(c, INK, 6); c.restore()
    for i in range(4):
        k = (t * 0.9 + i / 4) % 1; ha(c, -60 + 200 * k, 1330 + 26 * math.sin(k * 9 + i), 0.95, 0.3 * math.sin(i), (RED, GOLD, BLUE, PINK)[i], 1.8 * (1 - k) + 0.1)
    tag(c, "BRAIN: SMILE, NOW", 560, 740, pop(t, a), 74, WHITE, RED, -0.02); tag(c, "YOU, RIGHT NOW", 560, 1800, pop(t, m + 0.3), 78, INK, GOLD, 0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a, m = at(ck, END, 0.30), at(ck, END, 0.66); e = ck.times[END][1] + 0.55; bg(c, (0.99, 0.88, 0.82), (0.80, 0.60, 0.54)); T = clamp((t - m) / (e - m)) if t > m else 0; cam(c, z=1.03 + 0.10 * T, shake=5 * T * (t < e) + kick(t, e, 34) + 4 * (t > e), t=t)
    if t > a: L = "laugh"; [kid(c, x, 1720, 2.0 * min(pop(t, a + 0.09 * i), 1.1), t, L, i, i % 3) for i, x in enumerate((130, 330, 760, 960))]; character(c, "boy", 215, 1890, 2.1, "wave", t, 1, True); character(c, "girl", 880, 1890, 2.1, "wave", t, -1, True); has(c, 540, 1230, t, 9, 560, 3, 1.2)
    X = 540 + (6 * math.sin(t * 70) * T if t < e else 0); character(c, "doc", X, 1860, 3.3, "deadpan" if t < e else "shrug", t, 1, t > e, 0 if t < e else 2 if math.sin(t * 24) > -0.2 else 1)
    if t < a: tag(c, "ALONE: MEH", 540, 800, pop(t, t0 + 0.2), 90, INK, WHITE, -0.02)
    elif t < m: slam(c, "30x MORE", 540, 810, 140, t, a, -0.03)
    elif t < e: tag(c, "MUST. NOT. LAUGH.", 540, 800, pop(t, m), 86, WHITE, BLUE, -0.02); [(c.move_to(X + d * 130, 1100 + 30 * i), c.line_to(X + d * 165, 1090 + 34 * i)) for d in (-1, 1) for i in range(3)]; c.set_source_rgba(*INK, T); c.set_line_width(8); c.stroke()
    else: has(c, 540, 1230, t, 10, 470, 8, 1.3); k = pop(t, e, 0.18); c.save(); c.translate(540, 850); SC(c, k); ha(c, 0, 0, 3.4, -0.05, RED, 1, "HA!"); c.restore()


DRAW = [s_hook, s_first, s_spread, s_home, s_thou, s_stress, s_brain, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"gigg3": 1.6, "stamps14": 1.3, "pinn": 0.5, "gigg1": 0.9, "gigg2": 0.9, "giggbig": 2.2, "hmmh": 0.6, "horn": 0.6, "engine": 2.0, "tally": 1.6, "daysup": 1.3, "maskoff": 0.7, "thunderq": 1.4, "pulley": 0.8, "strain": 1.6, "dochaha": 1.5}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.55; m = A(HOOK, 0.52)
    ev = [(0.05, "gigg3"), (m + 0.1, "stamps14"), (S(FIRST) + 0.45, "pinn"), (A(FIRST, 0.46), "gigg1"), (A(FIRST, 0.76), "gigg2"), (S(SPREAD) + 0.1, "giggbig"), (A(SPREAD, 0.58), "hmmh"), (S(HOME) + 0.35, "stmp2"), (S(HOME) + 0.6, "horn"), (S(HOME) + 0.3, "engine"), (A(HOME, 0.42), "gigg3"), (S(THOU) + 0.1, "tally"), (A(THOU, 0.54), "daysup"), (S(STRESS) + 0.05, "gigg1"), (A(STRESS, 0.30), "maskoff"), (A(STRESS, 0.30) + 0.35, "thunderq"), (S(BRAIN) + 0.1, "gigg2"), (A(BRAIN, 0.68), "pulley"), (A(END, 0.30), "gigg3"), (A(END, 0.66), "strain"), (e, "dochaha"), (e + 0.1, "giggbig")]
    ev = [(q, "pinn" if k == "stmp2" else k) for q, k in ev]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)

    def giggle(f0, rate, a, off=0.0, drop=0.25):
        """A cartoon ha-ha-ha: breathy pulses with a vowel colour, each note a little lower."""
        tt = np.maximum(0, t - off); q = (tt * rate) % 1; i = np.floor(tt * rate); f = f0 * (1 - drop * tt / d) * (1.10 - 0.16 * q) * (1 + 0.03 * np.sin(i * 2.3)); ph = 2 * np.pi * np.cumsum(f) / sr; v = sum(np.sin(k * ph) * np.exp(-((k * f0 - 850) / 520) ** 2) for k in range(1, 7)); env = np.clip(q * 14, 0, 1) * np.exp(-np.maximum(0, q - 0.12) * 5) * (t > off)
        return a * (v + 0.35 * (nz - lo(5)) * (q < 0.16)) * env * np.minimum(1, (d - t) * 5)
    if kind == "gigg3": return giggle(420, 6.2, 0.045) + giggle(500, 7.0, 0.036, 0.12) + giggle(360, 5.6, 0.036, 0.25)
    if kind == "gigg1": return giggle(450, 6.6, 0.055)
    if kind == "gigg2": return giggle(380, 6.0, 0.05) + giggle(530, 7.2, 0.035, 0.3)
    if kind == "giggbig": return sum(giggle(f, r, 0.022, o) for f, r, o in ((340, 5.4, 0), (410, 6.1, 0.1), (470, 6.8, 0.25), (540, 7.3, 0.4), (380, 5.9, 0.6), (600, 7.7, 0.8)))
    if kind == "dochaha": return giggle(165, 4.6, 0.11, 0, 0.1)
    if kind == "stamps14": q = t % 0.085; return (0.17 * S(130) * np.exp(-q * 60) + 0.08 * lo(4) * np.exp(-q * 80)) * (t < 14 * 0.085)
    if kind == "pinn": return 0.16 * S(700 - 500 * t) * np.exp(-t * 16) + 0.10 * lo(4) * np.exp(-t * 40)
    if kind == "hmmh": return 0.09 * (S(196) + 0.5 * S(392)) * fade
    if kind == "horn": return 0.07 * (S(392) + S(494)) * ((t < 0.2) | (t > 0.28)) * np.minimum(1, (d - t) * 9)
    if kind == "engine": return 0.09 * lo(26) * fade + 0.06 * np.sign(S(62)) * 0.5 * fade
    if kind == "tally": q = (t * (8 + 14 * t / d)) % 1; return 0.07 * S(900 + 700 * t / d) * np.exp(-q * 6) * np.minimum(1, (d - t) * 9)
    if kind == "daysup": q = t % 0.075; return 0.08 * S(500 + 60 * np.floor(t / 0.075)) * np.exp(-q * 50) * (t < 1.2)
    if kind == "maskoff": return 0.09 * S(620 - 460 * t / d) * fade
    if kind == "thunderq": return 0.22 * lo(60) * np.exp(-t * 2.4) * np.minimum(1, t * 14)
    if kind == "pulley": return 0.05 * S(520 + 420 * t / d + 60 * np.sign(np.sin(2 * np.pi * 14 * t))) * fade
    return 0.05 * S(240 + 380 * (t / d) ** 2 + 16 * np.sin(2 * np.pi * 19 * t)) * np.minimum(1, t * 4) * np.minimum(1, (d - t) * 14)
