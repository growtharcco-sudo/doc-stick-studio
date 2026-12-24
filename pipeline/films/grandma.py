"""157 "You were inside your grandma": hand-animated Reel. Nesting dolls, a very patient egg in a blue cap, and a sperm who turns up decades late."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.guest import baby
from films.space import oval, heart, hearts
from films.twodads import egg, swimmer
from films.octoheart import granny, confetti

# beats (briefs/157_inside_your_grandma.json)
INSIDE, PREG, SEVEN, HALF, AGE, SCHOOL, KISS, PICKED, CALL = range(9)
SHOTS = [INSIDE, PREG, HALF, SCHOOL, PICKED, CALL]
GREY, PLUM, ROSEC, WARM, WARMF, WOMB, WOMB2, TEALC, HAIR = (0.80, 0.80, 0.86), (0.62, 0.48, 0.78), (0.95, 0.52, 0.62), (1.0, 0.90, 0.78), (0.90, 0.70, 0.54), (1.0, 0.78, 0.78), (0.98, 0.66, 0.68), (0.36, 0.72, 0.72), (0.36, 0.24, 0.20)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def you(c, x, y, s, t, mood="happy", r=0.0, cap=True):
    """The egg that becomes you: blue cap."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); egg(c, 0, 0, s, t, "happy" if mood in ("happy", "hide") else "shock"); c.scale(s, s)
    if cap: c.arc(0, -46, 74, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 9); c.move_to(56, -46); c.line_to(134, -42); stroke(c, INK, 22); c.move_to(56, -46); c.line_to(130, -42); stroke(c, BLUE, 10)
    if mood == "hide": [(c.arc(d * 32, -4, 27, 0, 7), fillstroke(c, (1.0, 0.92, 0.80), INK, 7), [(c.move_to(d * 32 - 10 + 10 * q, -20), c.line_to(d * 32 - 10 + 10 * q, 2)) for q in range(3)], stroke(c, INK, 5)) for d in (-1, 1)]
    c.restore()


def doll(c, x, y, s, t, kind, lift=0.0, wob=0.0, inside=None, side=0.0):
    """Nesting doll. (x, y) = foot. kind: 'granny' | 'mom'. lift: how high the top half flies. inside() draws between the halves."""
    col = PLUM if kind == "granny" else ROSEC; c.save(); c.translate(x, y); c.rotate(wob); c.scale(s, s)
    c.save(); c.scale(1, 0.24); c.arc(0, -190 / 0.24, 142, 0, 7); c.restore(); fillstroke(c, (0.34, 0.22, 0.24), INK, 9) if lift > 0.02 else c.new_path()
    if inside and lift > 0.02: inside()
    c.move_to(-142, -190); c.curve_to(-160, -90, -130, 0, -92, 0); c.line_to(92, 0); c.curve_to(130, 0, 160, -90, 142, -190); c.save(); c.translate(0, -190); c.scale(1, 0.24); c.arc(0, 0, 142, 0, math.pi); c.restore(); c.close_path(); fillstroke(c, col, INK, 11)
    for i in range(5): a = -84 + 42 * i; c.save(); c.translate(a, -66 - 8 * (i % 2)); [(c.arc(15 * math.cos(q * 1.257), 15 * math.sin(q * 1.257), 10, 0, 7), c.set_source_rgb(*WHITE), c.fill()) for q in range(5)]; c.arc(0, 0, 8, 0, 7); c.set_source_rgb(*GOLD); c.fill(); c.restore()
    c.save(); c.translate(side, -lift); c.translate(0, -300); c.rotate(0.0 if lift < 5 else 0.05 * math.sin(t * 6) + 0.0011 * side); c.translate(0, 300); c.move_to(-142, -190); c.curve_to(-150, -260, -110, -290, -112, -360); c.curve_to(-116, -500, 116, -500, 112, -360); c.curve_to(110, -290, 150, -260, 142, -190); c.save(); c.translate(0, -190); c.scale(1, 0.24); c.arc(0, 0, 142, 0, math.pi); c.restore(); c.close_path(); fillstroke(c, col, INK, 11)
    c.arc(0, -362, 82, 0, 7); fillstroke(c, WHITE, INK, 9); h = GREY if kind == "granny" else HAIR; c.move_to(-80, -372); c.curve_to(-70, -462, 70, -462, 80, -372); c.curve_to(40, -420, 10, -424, 0, -430); c.curve_to(-10, -424, -40, -420, -80, -372); c.close_path(); fillstroke(c, h, INK, 7)
    bl = (t + (kind == "mom")) % 2.9 < 0.1
    for d in (-1, 1):
        if bl: c.move_to(d * 30 - 9, -362); c.line_to(d * 30 + 9, -362); stroke(c, INK, 6)
        else: c.arc(d * 30, -362, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
        if kind == "granny": c.arc(d * 30, -362, 24, 0, 7); stroke(c, INK, 6)
        oval(c, d * 52, -332, 13, 9); c.set_source_rgba(*PINK, 0.65); c.fill()
    if kind == "granny": c.move_to(-7, -362); c.line_to(7, -362); stroke(c, INK, 6)
    c.arc(0, -340, 20, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 7); heart(c, 0, -236, 0.34, WHITE); c.restore(); c.restore()


def xray(c, x, y, r, t, mood="happy"):
    """The window on mom's tummy: you, waiting."""
    c.arc(x, y, r, 0, 7); fillstroke(c, WOMB, INK, 10); c.arc(x, y, r - 14, 0, 7); stroke(c, WHITE, 6); you(c, x, y + 0.10 * r + 4 * math.sin(t * 3), 0.0056 * r, t, mood, 0.05 * math.sin(t * 2))


# ------------------------------------------------------------------ shots
def s_inside(c, ck, lips, t):
    d0, d1 = ck.times[INSIDE]; a = d0 + (d1 - d0) * 0.62; b = a + 0.42; e = b + 0.34; bg(c, WARM, WARMF); cam(c, z=1.02 + 0.05 * clamp(t / 3), shake=kick(t, 0.03, 12) + kick(t, a, 16) + kick(t, b, 16) + kick(t, e, 20), t=t)
    for i in range(12): q = i * math.pi / 6 + t * 0.2; c.move_to(540, 1300); c.line_to(540 + 1800 * math.cos(q), 1300 + 1800 * math.sin(q)); c.line_to(540 + 1800 * math.cos(q + 0.26), 1300 + 1800 * math.sin(q + 0.26)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.30); c.fill()
    L1 = 250 * ease_back((t - a) / 0.3) if t > a else 0; L2 = 190 * ease_back((t - b) / 0.3) if t > b else 0; k = ease_back((t - e) / 0.3) if t > e else 0; w = 0.05 * math.sin(t * 13) * (t < a)
    def inner(): doll(c, 0, -70 - 60 * clamp((t - a) / 0.3), 0.74, t, "mom", L2, 0, lambda: you(c, 0, -205 - 90 * k, 1.25 * max(k, 0.03), t, "happy"), 335 * clamp(L2 / 190))
    doll(c, 540, 1810, 1.92 - 0.57 * ease_out((t - a) / 0.3), t, "granny", L1, w, inner, -245 * clamp(L1 / 250))
    if t > e: burst(c, 540, 1370, (t - e) / 0.4, 170, 300, 14, GOLD, 14); tag(c, "YOU", 540, 1090, ease_back((t - e) / 0.25), 120, WHITE, RED, -0.04)


def s_preg(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(PREG)][0]; d0, d1 = ck.times[PREG]; s0, s1 = ck.times[SEVEN]; h = s0 + (s1 - s0) * 0.30; y = s0 + (s1 - s0) * 0.78; z = ease_inout((t - t0 - 0.9) / 0.5); bg(c, WARM, WARMF); cam(c, z=1.03, shake=kick(t, h, 16) + kick(t, y, 22), t=t)
    if z < 1: c.save(); c.translate(540, 1420); q = 1 + 5 * z * z; c.scale(q, q); c.translate(-540, -1420); granny(c, 540, 1810, 2.75, t, "wave", 1); c.arc(560, 1500, 104, 0, 7); fillstroke(c, PLUM, INK, 11); c.arc(560, 1500, 74, 0, 7); fillstroke(c, WOMB, INK, 7); baby(c, 560, 1552, 0.36, t, "bliss", 0, "up"); c.restore(); tag(c, "GRANDMA, PREGNANT", 540, 860, (ease_back((t - t0 - 0.15) / 0.3) if t > t0 + 0.15 else 0) * (1 - z), 62, INK, GOLD, -0.03)
    if z <= 0.3: return
    c.push_group(); c.rectangle(-300, -300, 1700, 2600); c.set_source_rgb(*WOMB); c.fill(); [(c.arc(540, 1300, 360 + 150 * i + 12 * math.sin(t * 2 + i), 0, 7), c.set_source_rgba(1, 1, 1, 0.25), c.set_line_width(34), c.stroke()) for i in range(5)]
    baby(c, 300, 1720, 2.0, t, "bliss" if t < y else "smug", 0, "front"); tag(c, "YOUR MOM", 290, 1810, 1, 62, WHITE, ROSEC, -0.03); n = clamp((t - t0 - 1.0) / max(0.5, h - t0 - 1.0)); r = random.Random(6)
    for i in range(int(6 + 26 * n)): v = clamp((t - t0 - 1.0 - 0.05 * i) / 0.45); tx, ty = 552 + 104 * (i % 5) - 30 * (i // 5 % 2), 1790 - 104 * (i // 5); ty > 900 and v > 0 and egg(c, 520 + (tx - 520) * v, 1480 + (ty - 1480) * v - 200 * math.sin(math.pi * v), 0.44, t, "happy", 0.1 * math.sin(t * 3 + i))
    p = 1 + 0.5 * math.exp(-max(0, t - h) * 8) * (t > h); c.save(); c.translate(540, 780); c.scale(p, p); rrect(c, -400, -92, 800, 184, 28); fillstroke(c, WHITE, INK, 12); text(c, "7 MILLION" if t > h else "MAKING EGGS", 0, 38, 124 if t > h else 96, RED if t > h else INK); c.restore()
    if t > y: k = ease_back((t - y) / 0.3); burst(c, 760, 1310, (t - y) / 0.4, 160, 300, 14, GOLD, 14); you(c, 760, 1310, 1.35 * k, t, "happy", 0.08 * math.sin(t * 4)); tag(c, "YOU", 760, 1090, k, 100, WHITE, RED, 0.05)
    c.pop_group_to_source(); c.paint_with_alpha(clamp((z - 0.3) / 0.6))


def s_half(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HALF)][0]; d0, d1 = ck.times[HALF]; lt = d0 + (d1 - d0) * 0.55; a0, a1 = ck.times[AGE]; m1, m2 = a0 + (a1 - a0) * 0.28, a0 + (a1 - a0) * 0.80; bg(c, (0.88, 0.90, 1.0), (0.70, 0.72, 0.90)); cam(c, z=1.03, shake=kick(t, lt + 0.45, 12) + kick(t, m1, 14) + kick(t, m2, 18), t=t); q = ease_out((t - lt) / 0.45); g = ease_inout((t - a0 + 0.1) / 0.4)
    you(c, 300, 1330 + 6 * math.sin(t * 2), 1.45, t, "happy" if t < lt or t > lt + 1 else "shock", 0.04 * math.sin(t * 2)); [(oval(c, 300, 1565, 170, 22), c.set_source_rgba(0, 0, 0, 0.14), c.fill()) for _ in (0,)]
    if q > 0: c.save(); c.translate(1300 - 510 * q, 1340 - 12 * abs(math.sin(t * 9)) * (1 - g)); c.scale(-1, 1); swimmer(c, 0, 0, 1.75, t * (1.5 if g < 0.5 else 0.6), 1, 0, "calm"); c.restore(); rrect(c, 1300 - 510 * q - 70, 1440, 150, 104, 16); fillstroke(c, (0.62, 0.42, 0.28), INK, 10); c.arc(1300 - 510 * q + 5, 1440, 30, math.pi, 2 * math.pi); stroke(c, INK, 10)
    speech(c, 700, 1060, "SORRY I'M LATE!", ease_back((t - lt - 0.4) / 0.25) if lt + 0.4 < t < a0 else 0, (80, 150), 66); tag(c, "HALF OF YOU", 330, 860, ease_back((t - t0 - 0.25) / 0.3) if t0 + 0.25 < t < a0 else 0, 78, INK, WHITE, -0.03)
    for T_, x, l1, l2, col in ((m1, 285, "AS OLD AS", "YOUR MOM", BLUE), (m2, 790, "ABOUT", "2 MONTHS", (0.30, 0.64, 0.38))):
        if t > T_: k = ease_back((t - T_) / 0.25); c.save(); c.translate(x, 890); c.rotate(-0.02 if x < 500 else 0.02); SC(c, k); rrect(c, -230, -140, 460, 280, 26); fillstroke(c, WHITE, INK, 12); text(c, l1, 0, -34, 58, INK); text(c, l2, 0, 72, 70, col); c.restore()


def s_school(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SCHOOL)][0]; k0 = ck.at([KISS, 0]); d0, d1 = ck.times[KISS]; m = d0 + (d1 - d0) * 0.55; a0, a1 = ck.times[SCHOOL]
    if t < k0 - 0.05:
        bg(c, (0.80, 0.92, 0.82), (0.80, 0.66, 0.50)); cam(c, z=1.03, t=t); rrect(c, 330, 710, 690, 400, 18); fillstroke(c, (0.20, 0.42, 0.34), INK, 14); text(c, "MATHS", 675, 830, 92, WHITE); text(c, "1 EGG + 1 = ?", 675, 980, 84, (0.92, 0.96, 0.80)); character(c, "girl", 330, 1800, 2.35, "point" if t > a0 + 0.4 else "deadpan", t, 1, t % 2.8 < 0.1); xray(c, 330, 1510, 96, t, "happy"); c.rectangle(520, 1500, 440, 44); fillstroke(c, (0.80, 0.58, 0.38), INK, 12); [c.rectangle(x, 1544, 34, 270) or fillstroke(c, (0.62, 0.42, 0.28), INK, 9) for x in (560, 890)]; [(rrect(c, 610 + 12 * i, 1460 - 40 * i, 220, 42, 6), fillstroke(c, (RED, BLUE, GOLD)[i], INK, 9)) for i in range(3)]; tag(c, "YOU WERE THERE", 330, 1760, ease_back((t - a0 - 0.7) / 0.3) if t > a0 + 0.7 else 0, 56, WHITE, RED, -0.03); return
    bg(c, (0.52, 0.46, 0.76), (0.38, 0.34, 0.58)); cam(c, z=1.03 + 0.05 * ease_inout((t - m) / 0.4), shake=kick(t, m, 14), t=t); c.arc(850, 800, 84, 0, 7); fillstroke(c, (1, 0.95, 0.76), INK, 9); r = random.Random(3); [(c.arc(r.uniform(20, 1060), r.uniform(660, 1200), r.uniform(3, 7), 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for _ in range(26)]
    q = ease_inout((t - k0 - 0.2) / max(0.4, m - k0 - 0.2)); character(c, "boy", 810 - 150 * q, 1800, 2.5, "deadpan", t, -1, True if t > m - 0.2 else False); character(c, "girl", 300 + 120 * q, 1800, 2.5, "deadpan", t, 1, True if t > m - 0.2 else False); xray(c, 300 + 120 * q, 1500, 110, t, "shock" if t < m else "hide"); (hearts(c, 540, 1210, t, 8, 200, 300) if t > m else None); tag(c, "EWW, MOM!", 400, 1720, ease_back((t - m - 0.25) / 0.25) if t > m + 0.25 else 0, 84, INK, WHITE, -0.04)


def s_picked(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(PICKED)][0]; d0, d1 = ck.times[PICKED]; g = d0 + (d1 - d0) * 0.58; bg(c, (1.0, 0.90, 0.62), (0.94, 0.70, 0.40)); cam(c, z=1.03, shake=kick(t, g, 16), t=t); dn = ease_inout((t - g + 0.55) / 0.45); up = ease_inout((t - g - 0.10) / 0.7); cy = 930 + 430 * (dn - up)
    rrect(c, 110, 690, 860, 1170, 40); fillstroke(c, RED, INK, 14); rrect(c, 160, 760, 760, 900, 24); fillstroke(c, (0.90, 0.97, 1.0), INK, 12); c.save(); rrect(c, 166, 766, 748, 888, 20); c.clip(); r = random.Random(8)
    for j in range(4):
        for i in range(8): egg(c, 190 + 100 * i + 40 * (j % 2), 1500 + 62 * j - 10 * (i % 2), 0.50, t, "happy", r.uniform(-0.4, 0.4))
    x = 540 + 130 * math.sin((t - t0) * 3) * (1 - clamp((t - g + 0.9) / 0.35)); c.move_to(x, 700); c.line_to(x, cy); stroke(c, INK, 22); c.move_to(x, 700); c.line_to(x, cy); stroke(c, (0.72, 0.76, 0.84), 10); op = 1 - clamp((t - g + 0.08) / 0.08); you(c, 540, 1480 if t < g else cy + 128, 0.80, t, "shock" if t < g else "happy")
    for d in (-1, 1): c.move_to(x, cy); c.line_to(x + d * (84 + 40 * op), cy + 66); c.line_to(x + d * (60 + 60 * op), cy + 168); stroke(c, INK, 30); c.move_to(x, cy); c.line_to(x + d * (84 + 40 * op), cy + 66); c.line_to(x + d * (60 + 60 * op), cy + 168); stroke(c, (0.72, 0.76, 0.84), 14)
    c.arc(x, cy, 42, 0, 7); fillstroke(c, (0.72, 0.76, 0.84), INK, 11); c.restore(); rrect(c, 220, 1700, 640, 110, 18); fillstroke(c, WHITE, INK, 10); text(c, "ONLY 400 GET PICKED", 540, 1773, 50, INK)
    if t > g + 0.45: tag(c, "LUCKY YOU", 540, 1300, ease_back((t - g - 0.45) / 0.25), 116, WHITE, (0.24, 0.62, 0.40), -0.04); confetti(c, t, 34)


def s_call(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(CALL)][0]; d0, d1 = ck.times[CALL]; m = d0 + (d1 - d0) * 0.56; bg(c, WARM, WARMF); cam(c, z=1.02, shake=kick(t, m, 12), t=t)
    for i in range(5): x = 130 + 205 * i; rrect(c, x - 78, 720 + 26 * (i % 2), 156, 176, 12); fillstroke(c, (0.72, 0.50, 0.32), INK, 10); rrect(c, x - 58, 740 + 26 * (i % 2), 116, 136, 6); fillstroke(c, (0.94, 0.96, 1.0), INK, 5); (heart(c, x, 810 + 26 * (i % 2), 0.5, RED) if i % 2 == 0 else egg(c, x, 810 + 26 * (i % 2), 0.36, t, "happy"))
    granny(c, 250, 1810, 2.7, t, "wave", 1); character(c, "girl", 560, 1810, 2.45, "wave", t, 1, t % 2.8 < 0.1); character(c, "boy", 860, 1810, 2.2, "deadpan" if t < m else "wave", t, -1, t % 3.1 < 0.1); [tag(c, lab, x, 1836, ease_back((t - t0 - 0.2 - 0.15 * i) / 0.3) if t > t0 + 0.2 + 0.15 * i else 0, 48, WHITE, col, 0) for i, (lab, x, col) in enumerate((("GRANDMA", 250, PLUM), ("MOM", 560, ROSEC), ("YOU", 860, BLUE)))]
    if t > m: hearts(c, 540, 1230, t, 10, 430, 260); tag(c, "SHE HAD YOU FIRST", 540, 1010, ease_back((t - m) / 0.28), 80, WHITE, RED, -0.03)


DRAW = [s_inside, s_preg, s_half, s_school, s_picked, s_call]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"knock": 0.4, "woodp": 0.25, "tada": 0.8, "zoomin": 0.6, "plips": 1.0, "dingr": 0.45, "skid": 0.5, "blipa": 0.2, "bellr": 0.7, "smooch": 0.18, "claw": 0.7, "win": 0.8, "warm": 1.1}
SOUNDS = _S | set(NEW)


def events(ck):
    S = lambda b: ck.scene_t[SHOTS.index(b)][0]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f; a = F(INSIDE, 0.62)
    ev = [(0.0, "knock"), (a, "woodp"), (a + 0.42, "woodp"), (a + 0.76, "tada"), (S(PREG) + 0.85, "zoomin"), (S(PREG) + 1.4, "plips"), (F(SEVEN, 0.78), "dingr"), (F(HALF, 0.55), "skid"), (F(AGE, 0.28), "blipa"), (F(AGE, 0.80), "blipa"), (S(SCHOOL) + 0.1, "bellr"), (F(KISS, 0.55), "smooch"), (F(PICKED, 0.58) - 0.5, "claw"), (F(PICKED, 0.58) + 0.45, "win"), (F(CALL, 0.56), "warm")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "knock": return 0.20 * S(420) * np.exp(-(t % 0.13) * 60) * (t < 0.39)
    if kind == "woodp": return 0.20 * S(560 + 700 * t) * np.exp(-t * 26) + 0.08 * lo(3) * np.exp(-t * 50)
    if kind == "tada": return 0.05 * sum(S(f) * (t > i * 0.08) * np.exp(-np.maximum(0, t - i * 0.08) * 5) for i, f in enumerate((784, 988, 1319)))
    if kind == "zoomin": return 0.08 * S(240 + 520 * t / d) * fade + 0.03 * lo(5) * fade
    if kind == "plips": return 0.11 * S(620 + 1500 * (t % 0.1)) * np.exp(-(t % 0.1) * 34) * fade
    if kind == "dingr": return 0.08 * (S(1319) + 0.5 * S(2637)) * np.exp(-t * 8)
    if kind == "skid": return 0.08 * (nz - lo(4)) * fade * 0.8 + 0.07 * S(900 - 700 * t / d) * fade
    if kind == "blipa": return 0.11 * S(620 + 500 * t / d) * fade
    if kind == "bellr": return 0.045 * (S(1760) + S(2217)) * (0.5 + 0.5 * np.sign(S(17))) * fade
    if kind == "smooch": return 0.13 * S(700 + 1500 * t / d) * fade
    if kind == "claw": return 0.06 * S(210 - 60 * t / d) * (0.6 + 0.4 * np.sign(S(26))) * fade
    if kind == "win": return 0.05 * sum(S(f) * (t > i * 0.1) * np.exp(-np.maximum(0, t - i * 0.1) * 5) for i, f in enumerate((523, 659, 784, 1047)))
    return 0.045 * sum(S(f) for f in (262, 330, 392, 523)) * np.minimum(1, t * 7) * np.exp(-t * 2.6)
