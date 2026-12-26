"""183 "His tooth exploded": hand-animated Reel. A preacher, a fence, and the loudest molar in Pennsylvania."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti
from films.twowombs import page, mum

# beats (briefs/183_his_tooth_exploded.json)
HOOK, WILD, BANG, MORE, GAS, METAL, WHO, END = range(8)
SHOTS = [HOOK, WILD, BANG, MORE, GAS, METAL, WHO, END]
SKIN, COAT, ENAM, GUM, GUM2, PULP, NIGHT, GRASS, GRASS2, WOOD, WOOD2, GASC, STEEL, SKYB, SAND, FIRE = (0.99, 0.87, 0.78), (0.22, 0.22, 0.30), (0.99, 0.99, 0.97), (0.96, 0.58, 0.62), (0.80, 0.34, 0.42), (0.96, 0.44, 0.44), (0.14, 0.18, 0.36), (0.44, 0.66, 0.40), (0.24, 0.42, 0.34), (0.74, 0.54, 0.36), (0.50, 0.34, 0.23), (0.62, 0.82, 0.40), (0.80, 0.84, 0.90), (0.74, 0.89, 0.98), (0.98, 0.91, 0.76), (1.0, 0.62, 0.16)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def preacher(c, x, y, s, t, mood="ow", hands=((-42, -98), (42, -98)), swell=0.0, lean=0.0, face=1, run_=0.0, hat=True, soot=False):
    """Long black coat, white collar bands, wide hat. mood: ow | wild | gape | bliss | flat. swell 0..1 puffs the cheek; run_ = leg cycle speed."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); w = math.sin(t * run_) if run_ else 0
    for d in (-1, 1): k = 26 * w * d; c.move_to(d * 11, -56); c.line_to(d * 13 + k, -4 - abs(k) * 0.5 * (k * d < 0)); c.line_to(d * 13 + k + 16, -3 - abs(k) * 0.5 * (k * d < 0))
    stroke(c, INK, 8); c.translate(0, 1.5 * math.sin(t * 2.2)); c.move_to(-21, -172); c.line_to(21, -172); c.curve_to(32, -130, 40, -90, 42, -44); c.line_to(-42, -44); c.curve_to(-40, -90, -32, -130, -21, -172); c.close_path(); fillstroke(c, COAT, INK, 5.5); [(c.move_to(d * 2, -172), c.line_to(d * 14, -172), c.line_to(d * 15, -142), c.line_to(d * 3, -142), c.close_path(), fillstroke(c, WHITE, INK, 3.6)) for d in (-1, 1)]; [(c.arc(0, q, 3.4, 0, 7), c.set_source_rgb(*GOLD), c.fill()) for q in (-122, -100, -78)]
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 22 + hx) / 2 + d * 12, (-160 + hy) / 2 + 10
        for q, lw in ((INK, 17), (COAT, 9)): c.move_to(d * 20, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 10, 0, 7); fillstroke(c, SKIN, INK, 4.5)
    c.translate(0, -206); sk = SKIN
    if swell > 0.02: c.arc(25, 13, 11 + 15 * swell, 0, 7); fillstroke(c, (0.99, 0.62, 0.58), INK, 5); c.arc(0, 0, 33, 0, 7); fillstroke(c, sk, INK, 5.5); c.arc(23, 13, 7 + 14 * swell, 0, 7); c.set_source_rgb(0.99, 0.62, 0.58); c.fill()
    else: c.arc(0, 0, 33, 0, 7); fillstroke(c, sk, INK, 5.5)
    for d in (-1, 1):
        if mood == "bliss": c.new_sub_path(); c.arc(d * 12, -3, 6.5, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.6)
        elif mood == "ow": c.move_to(d * 18, -11); c.line_to(d * 7, -4); c.line_to(d * 18, 3); stroke(c, INK, 3.6)
        elif mood == "wild": c.arc(d * 12, -5, 10, 0, 7); fillstroke(c, WHITE, INK, 3); c.new_path(); [c.line_to(d * 12 + 0.85 * j * math.cos(j * 1.1 + t * 9), -5 + 0.85 * j * math.sin(j * 1.1 + t * 9)) for j in range(9)]; stroke(c, INK, 2.2)
        else: (c.arc(d * 12, -5, 9, 0, 7), fillstroke(c, WHITE, INK, 3)) if mood == "gape" else None; c.arc(d * 12, -4, 3.6, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood in ("wild", "gape"): oval(c, 0, 17, 10, 9 + 2 * math.sin(t * 17)); fillstroke(c, (0.45, 0.08, 0.12), INK, 3.6); c.rectangle(-7, 9, 6, 6); c.set_source_rgb(1, 1, 1); c.fill()
    elif mood == "bliss": c.new_sub_path(); c.arc(0, 9, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.6)
    elif mood == "ow": c.move_to(-12, 18); [c.line_to(-12 + 5 * i, 18 + (4 if i % 2 else -3)) for i in range(5)]; stroke(c, INK, 3.6)
    else: c.move_to(-8, 16); c.line_to(8, 16); stroke(c, INK, 3.6)
    if soot: [(c.move_to(-20 + 8 * i, -26 - 3 * (2 - abs(i - 2.5))), c.line_to(-30 + 12 * i, -56 - 5 * (i % 2))) for i in range(6)]; stroke(c, WOOD2, 6)
    if hat: oval(c, 0, -23, 52, 9); fillstroke(c, COAT, INK, 5); c.move_to(-25, -26); c.curve_to(-25, -60, 25, -60, 25, -26); c.close_path(); fillstroke(c, COAT, INK, 5); c.move_to(-25, -31); c.line_to(25, -31); stroke(c, GOLD, 5)
    c.restore()


def tooth(c, x, y, s, t, mood="happy", swell=0.0, fuse=-1.0, arms="", col=ENAM, r=0.0):
    """Molar with a face. (x, y) = centre, about 230 wide at s=1. fuse 0..1 = how much is left (-1 none). arms: "" | up | flex | hips."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * (1 + 0.16 * swell), s * (1 + 0.10 * swell))
    if fuse >= 0:
        L = 150 * fuse; c.move_to(0, -96); c.curve_to(4, -96 - L * 0.5, 40, -96 - L * 0.6, 34, -96 - L); stroke(c, INK, 17); c.move_to(0, -96); c.curve_to(4, -96 - L * 0.5, 40, -96 - L * 0.6, 34, -96 - L); stroke(c, WOOD, 8); c.save(); c.translate(34 if L > 12 else 0, -98 - L); c.rotate(t * 11); c.new_path(); [c.line_to((44 if i % 2 else 19) * math.cos(i * math.pi / 7), (44 if i % 2 else 19) * math.sin(i * math.pi / 7)) for i in range(14)]; c.close_path(); fillstroke(c, GOLD, INK, 6); c.arc(0, 0, 13, 0, 7); c.set_source_rgb(*RED); c.fill(); c.restore()
    if arms:
        for d in (-1, 1): P = {"up": ((d * 150, -20), (d * 168, -120)), "flex": ((d * 176, 4), (d * 146, -92)), "hips": ((d * 168, 30), (d * 104, 62))}[arms]; c.move_to(d * 100, -14); c.line_to(*P[0]); c.line_to(*P[1]); c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, INK, 15); (oval(c, d * 142, -14, 26, 17), fillstroke(c, col, INK, 7)) if arms == "flex" else None; c.arc(P[1][0], P[1][1], 17, 0, 7); fillstroke(c, col, INK, 8)
    c.move_to(0, -84); c.curve_to(38, -124, 118, -110, 116, -30); c.curve_to(114, 40, 88, 60, 82, 132); c.curve_to(78, 172, 46, 168, 42, 132); c.curve_to(36, 78, -36, 78, -42, 132); c.curve_to(-46, 168, -78, 172, -82, 132); c.curve_to(-88, 60, -114, 40, -116, -30); c.curve_to(-118, -110, -38, -124, 0, -84); c.close_path(); fillstroke(c, col, INK, 13); c.move_to(-84, -52); c.curve_to(-82, -78, -66, -86, -50, -86); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for d in (-1, 1):
        if mood == "sleep": c.new_sub_path(); c.arc(d * 36, -14, 15, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 8)
        else:
            c.arc(d * 36, -16, 22 if mood != "shock" else 26, 0, 7); fillstroke(c, WHITE, INK, 7); c.arc(d * 36, -14, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "mad": c.move_to(d * 10, -40); c.line_to(d * 62, -58); stroke(c, INK, 11)
        oval(c, d * 72, 16, 15, 10); c.set_source_rgba(*RED, 0.35); c.fill()
    if mood == "shock": oval(c, 0, 34, 14, 17); c.set_source_rgb(*INK); c.fill()
    elif mood == "mad": rrect(c, -28, 22, 56, 24, 8); fillstroke(c, WHITE, INK, 7); [(c.move_to(q, 24), c.line_to(q, 44)) for q in (-10, 10)]; stroke(c, INK, 5)
    else: c.new_sub_path(); c.arc(0, 14, 25, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 9)
    c.restore()


def bits(c, x, y, u, R=520, n=13, s=1.0, seed=3):
    """Flying tooth crumbs, u 0..1."""
    if not 0 < u < 1: return
    r = random.Random(seed)
    for i in range(n): a = r.uniform(0, 2 * math.pi); d = R * r.uniform(0.5, 1.0) * ease_out(u); q = r.uniform(18, 40) * s; c.save(); c.translate(x + d * math.cos(a), y + d * math.sin(a) + 520 * u * u); c.rotate(a + u * 9); c.move_to(-q, -q * 0.6); c.line_to(q * 0.4, -q); c.line_to(q, q * 0.3); c.line_to(-q * 0.3, q); c.close_path(); fillstroke(c, ENAM, INK, 8); c.restore()


def boom(c, x, y, k, s=1.0, word="BANG!"):
    if k < 0.03: return
    c.save(); c.translate(x, y); SC(c, k * s)
    for R, col in ((330, RED), (250, FIRE), (170, GOLD)): c.new_path(); [c.line_to(R * (1.0 if i % 2 else 0.64) * math.cos(i * math.pi / 12 + R), R * (1.0 if i % 2 else 0.64) * math.sin(i * math.pi / 12 + R)) for i in range(24)]; c.close_path(); fillstroke(c, col, INK, 13)
    c.rotate(-0.08); text(c, word, 0, 42, 128, WHITE, ) if 0 else None; c.restore(); tag(c, word, x, y, k, 130 * s, INK, WHITE, -0.06) if word else None


def flash(c, t, t0):
    if t0 < t < t0 + 0.22: c.rectangle(-300, -300, 1700, 2600); c.set_source_rgba(1, 1, 1, 0.75 * (1 - (t - t0) / 0.22)); c.fill()


def fence(c, x0, x1, y, h=300):
    [(rrect(c, x0 - 20, y - h * q, x1 - x0 + 40, 38, 8), fillstroke(c, WOOD, INK, 10)) for q in (0.80, 0.42)]
    for i in range(int((x1 - x0) / 120) + 1): x = x0 + 120 * i; c.move_to(x - 26, y); c.line_to(x - 26, y - h + 24); c.line_to(x, y - h - 14); c.line_to(x + 26, y - h + 24); c.line_to(x + 26, y); c.close_path(); fillstroke(c, WOOD, INK, 10)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.20), at(ck, HOOK, 0.405); f = clamp(t / m); bg(c, (0.99, 0.90, 0.74), WOOD); cam(c, z=1.02 + 0.10 * f * (t < m), shake=(kick(t, m, 60, 0.6) if t > m else 7 * f * f), t=t); S = 3.9; X, Y = 540, 1985
    if t < m: preacher(c, X, Y, S, t, "ow" if t < a else "wild", ((-42, -98), (46, -178)), 0.35 + 0.65 * f + 0.10 * math.sin(t * 16) * f); tooth(c, X + 27 * S, Y - 192 * S, 0.42 + 0.14 * f, t, "mad", 0.5 * math.sin(t * 19) * f, 1 - f); tag(c, "TICK. TICK. TICK.", 540, 760, 1 + 0.05 * (int(t * 5) % 2), 88, INK, WHITE, -0.02) if t > 0.15 else None
    else:
        u = t - m; boom(c, X, Y - 200 * S, pop(t, m, 0.18) * (1 + 0.03 * math.sin(t * 9)), 1.38, ""); preacher(c, X, Y, S, t, "gape", ((-62, -196), (62, -196)), soot=True, hat=False) if u > 0.12 else None; k = ease_out(u / 0.4); c.save(); c.translate(X, Y - 252 * S - 330 * math.sin(math.pi * clamp(u / 1.1))); c.rotate(0.25 * math.sin(u * 5)); c.scale(S, S); oval(c, 0, 3, 52, 9); fillstroke(c, COAT, INK, 5); c.move_to(-25, 0); c.curve_to(-25, -34, 25, -34, 25, 0); c.close_path(); fillstroke(c, COAT, INK, 5); c.restore() if u > 0.0 else None
        [puff(c, X + q, Y - 190 * S, clamp((u - 0.1 * i) / 1.1), 1.5) for i, q in enumerate((60, 130, 10))]; bits(c, X + 20, Y - 190 * S, u / 1.2, 560); tag(c, "BANG!", 540, 750, pop(t, m, 0.2), 150, WHITE, RED, -0.05); flash(c, t, m)


def s_wild(c, ck, lips, t):
    t0 = ck.scene_t[WILD][0]; a, m = at(ck, WILD, 0.46), at(ck, WILD, 0.76); bg(c, NIGHT, GRASS2); cam(c, z=1.03, shake=kick(t, m, 24) + (4 if t0 + 0.2 < t < m else 0), t=t); c.arc(900, 910, 76, 0, 7); fillstroke(c, (0.99, 0.95, 0.76), INK, 11); r = random.Random(6); [(c.arc(r.uniform(20, 1060), r.uniform(860, 1300), 4 + 3 * abs(math.sin(t * 2 + i)), 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for i in range(26)]
    if t < m:
        rrect(c, 60, 1180, 300, 390, 8); fillstroke(c, WOOD2, INK, 12); c.move_to(20, 1190); c.line_to(210, 1040); c.line_to(400, 1190); c.close_path(); fillstroke(c, (0.36, 0.22, 0.28), INK, 12); rrect(c, 160, 1290, 100, 110, 6); fillstroke(c, GOLD, INK, 9); u = ((t - t0) * 0.62) % 1; L = u < 0.5; x = 130 + 820 * (u * 2 if L else 2 - u * 2); preacher(c, x, 1850 - 26 * abs(math.sin(t * 13)), 2.4, t, "wild", ((-66, -210), (66, -210)), 0.9, 0.12 if L else -0.12, 1 if L else -1, 26, hat=t < a); [puff(c, x + (-1 if L else 1) * (90 + 70 * i), 1840, ((t * 2.4 + i / 3) % 1), 0.8) for i in range(3)]
        tag(c, "THE NIGHT BEFORE" if t < a else "AAAAAAAH!", 540, 780, pop(t, t0 + 0.15) if t < a else pop(t, a) * (1 + 0.05 * math.sin(t * 40)), 88 if t < a else 130, INK if t < a else WHITE, WHITE if t < a else RED, -0.02); return
    X, Y = 330, 1660; w = math.sin(t * 15); c.save(); c.translate(X, Y); c.scale(3.0, 3.0); [(c.move_to(-60, -30 + d * 6), c.line_to(-104, -52 - 10 * d * w), c.line_to(-140, -34 - 34 * d * w), c.line_to(-150, -48 - 34 * d * w)) for d in (-1, 1)]; stroke(c, INK, 9); c.move_to(-62, -64); c.curve_to(-20, -96, 50, -60, 80, 26); c.line_to(48, 58); c.curve_to(10, 20, -30, 0, -66, -6); c.close_path(); fillstroke(c, COAT, INK, 6); c.move_to(48, -20); c.line_to(100, -4); stroke(c, INK, 16); c.move_to(48, -20); c.line_to(100, -4); stroke(c, COAT, 8); c.arc(104, -3, 10, 0, 7); fillstroke(c, SKIN, INK, 4.5); c.restore()
    fence(c, 560, 1100, 1800, 360); c.move_to(420, 1880); [c.line_to(420 + 26 * i, 1880 - (50 if i % 2 else 0)) for i in range(27)]; c.line_to(1140, 1960); c.line_to(420, 1960); c.close_path(); fillstroke(c, GRASS, INK, 9); [(c.save(), c.translate(610, 1800), c.rotate(-2.4 + 0.45 * i), c.move_to(70, 0), c.line_to(130 + 24 * abs(w), 0), stroke(c, GOLD, 13), c.restore()) for i in range(4)]; speech(c, 760, 1130, "MMMFFF!", pop(t, m + 0.3), (-100, 210), 88); tag(c, "HEAD. UNDER. FENCE.", 540, 780, pop(t, m), 80, INK, GOLD, -0.02)


def s_bang(c, ck, lips, t):
    t0 = ck.scene_t[BANG][0]; b, a = at(ck, BANG, 0.36), at(ck, BANG, 0.62)
    if t < b + 0.55:
        o = t > b; g = clamp((t - t0) / (b - t0)); bg(c, GUM if not o else (1.0, 0.86, 0.50), GUM2 if not o else GUM); cam(c, z=1.03 + 0.12 * g * (not o), shake=8 * g if not o else kick(t, b, 55, 0.5), t=t); c.move_to(-60, 1590); c.curve_to(200, 1500, 360, 1640, 540, 1640); c.curve_to(720, 1640, 900, 1500, 1140, 1590); c.line_to(1140, 2100); c.line_to(-60, 2100); c.close_path(); fillstroke(c, GUM2, INK, 14); [tooth(c, x, 1510, 1.15, t + x, "shock", r=0.10 * d) for x, d in ((150, -1), (930, 1))]
        if not o: tooth(c, 540, 1480, 1.65, t, "mad", 0.8 * g + 0.3 * math.sin(t * 22) * g, 1 - g, col=tuple(u + (v - u) * 0.55 * g for u, v in zip(ENAM, RED))); tag(c, "9:00 A.M.", 540, 770, pop(t, t0 + 0.1), 118, INK, WHITE, -0.02)
        else: boom(c, 540, 1420, pop(t, b, 0.15), 1.5, "BANG!"); bits(c, 540, 1420, (t - b) / 0.9, 800, 18, 1.5); flash(c, t, b)
        return
    sl = t > a + 0.35; bg(c, SKYB if not sl else (0.30, 0.32, 0.54), (0.80, 0.68, 0.52) if not sl else (0.44, 0.36, 0.46)); cam(c, z=1.03, t=t)
    if not sl: preacher(c, 540, 1880, 3.6, t, "bliss", ((-66, -206), (66, -206))); confetti(c, t, 26, 900); tag(c, "PAIN: GONE", 540, 770, pop(t, b + 0.55), 118, WHITE, (0.26, 0.62, 0.40), -0.02); return
    rrect(c, 70, 1230, 70, 610, 14); fillstroke(c, WOOD2, INK, 12); rrect(c, 100, 1580, 900, 170, 24); fillstroke(c, WHITE, INK, 13); [(c.rectangle(x, 1750, 40, 110), fillstroke(c, WOOD2, INK, 10)) for x in (110, 940)]; rrect(c, 140, 1480, 260, 110, 44); fillstroke(c, WHITE, INK, 12); c.save(); c.translate(1010, 1530); c.rotate(-math.pi / 2); preacher(c, 0, -30 if 0 else 0, 3.1, t, "bliss", ((-30, -90), (30, -90)), hat=False); c.restore(); br = 10 * math.sin(t * 2); c.move_to(420, 1600); c.curve_to(440, 1400 - br, 960, 1400 - br, 1000, 1600); c.line_to(1000, 1700); c.line_to(420, 1700); c.close_path(); fillstroke(c, BLUE, INK, 13); [text(c, "Z", 420 + 110 * u + 40 * math.sin(u * 7), 1330 - 330 * u, 70 + 70 * u, WHITE) for u in ((t * 0.5 + i / 3) % 1 for i in range(3)) if u > 0.05]; tag(c, "SLEPT FOR A DAY", 540, 770, pop(t, a + 0.35), 92, INK, GOLD, -0.02)


def s_more(c, ck, lips, t):
    t0 = ck.scene_t[MORE][0]; m, b = at(ck, MORE, 0.52), at(ck, MORE, 0.80)
    if t < m:
        bg(c, SAND, (0.80, 0.62, 0.46)); T_ = [t0 + 0.35 + 0.55 * i for i in range(3)]; cam(c, z=1.03, shake=sum(kick(t, q, 16, 0.25) for q in T_), t=t)
        for i, (q, yr) in enumerate(zip(T_, ("1817", "1830", "1855"))): k = pop(t, q, 0.25); x = 205 + 335 * i; c.save(); c.translate(x, 1360); c.rotate((-0.05, 0.03, -0.03)[i]); SC(c, k); rrect(c, -150, -300, 300, 600, 14); fillstroke(c, PAPER, INK, 13); rrect(c, -80, -330, 160, 56, 12); fillstroke(c, STEEL, INK, 9); text(c, yr, 0, -186, 88, INK); boom_s = 0.36; [(c.new_path(), [c.line_to(R * (1.0 if j % 2 else 0.62) * math.cos(j * math.pi / 10), 60 + R * (1.0 if j % 2 else 0.62) * math.sin(j * math.pi / 10)) for j in range(20)], c.close_path(), fillstroke(c, col, INK, 8)) for R, col in ((128, RED), (90, GOLD))]; tooth(c, 0, 64, 0.42, t, "shock"); c.restore()
        tag(c, "1 DENTIST. 3 CASES.", 540, 780, pop(t, t0 + 0.12), 84, INK, WHITE, -0.02); return
    o = t > b; u = clamp((t - b) / 0.55); bg(c, (0.94, 0.90, 0.98), (0.72, 0.64, 0.78)); cam(c, z=1.03, shake=kick(t, b, 55, 0.5) if o else 4 * clamp((t - m) / (b - m)), t=t); X = 540 + 10 * ease_out(u) if o else 540; mum(c, X, 1860 - (180 * math.sin(math.pi * u) if o else 0), 3.3, t, "ouch" if not o else "shock", ((-42, -100), (34, -182)) if not o else ((-66, -200), (66, -216)), lean=-0.34 * ease_out(u) if o else 0, who="b")
    if o: boom(c, 820, 1250, pop(t, b, 0.16), 0.72, "BOOM!"); bits(c, 720, 1220, (t - b) / 1.1, 480); flash(c, t, b); tag(c, "ALMOST KNOCKED OVER", 540, 780, pop(t, b + 0.1), 76, WHITE, RED, 0.02)
    else: tag(c, "ANOTHER DENTIST:", 540, 780, pop(t, m), 90, INK, WHITE, -0.02)


def s_gas(c, ck, lips, t):
    t0 = ck.scene_t[GAS][0]; m = at(ck, GAS, 0.60)
    if t < m:
        g = clamp((t - t0) / (m - t0)); bg(c, (0.92, 0.97, 0.88), (0.72, 0.82, 0.64)); cam(c, z=1.03, shake=5 * g, t=t); c.save(); c.translate(540, 1400); s = 2.5 * (1 + 0.10 * g + 0.02 * math.sin(t * 14)); c.scale(s, s); c.move_to(0, -84); c.curve_to(38, -124, 118, -110, 116, -30); c.curve_to(114, 40, 88, 60, 82, 132); c.curve_to(78, 172, 46, 168, 42, 132); c.curve_to(36, 78, -36, 78, -42, 132); c.curve_to(-46, 168, -78, 172, -82, 132); c.curve_to(-88, 60, -114, 40, -116, -30); c.curve_to(-118, -110, -38, -124, 0, -84); c.close_path(); fillstroke(c, ENAM, INK, 8); c.move_to(0, -46); c.curve_to(30, -72, 76, -62, 74, -18); c.curve_to(72, 30, 62, 60, 62, 118); c.curve_to(56, 62, 34, 44, 0, 44); c.curve_to(-34, 44, -56, 62, -62, 118); c.curve_to(-62, 60, -72, 30, -74, -18); c.curve_to(-76, -62, -30, -72, 0, -46); c.close_path(); c.save(); c.clip_preserve(); c.set_source_rgb(*PULP); c.fill(); r = random.Random(2)
        for i in range(int(8 + 34 * g)): x, y = r.uniform(-66, 66), r.uniform(-60, 70); c.arc(x + 7 * math.sin(t * 6 + i), y + 7 * math.cos(t * 5 + i * 2), r.uniform(9, 17), 0, 7); c.set_source_rgba(*GASC, 0.92); c.fill_preserve(); stroke(c, INK, 2.4)
        c.restore(); c.move_to(0, -46); c.curve_to(30, -72, 76, -62, 74, -18); c.curve_to(72, 30, 62, 60, 62, 118); c.curve_to(56, 62, 34, 44, 0, 44); c.curve_to(-34, 44, -56, 62, -62, 118); c.curve_to(-62, 60, -72, 30, -74, -18); c.curve_to(-76, -62, -30, -72, 0, -46); c.close_path(); stroke(c, INK, 6); c.restore(); tag(c, "THEORY 1: GAS", 540, 780, pop(t, t0 + 0.12), 100, INK, GASC, -0.02); return
    bg(c, (0.99, 0.88, 0.60), (0.86, 0.60, 0.36)); cam(c, z=1.03, shake=kick(t, m, 26), t=t); [(c.save(), c.translate(540, 1420), c.rotate(i * math.pi / 8 + t * 0.35), c.move_to(0, 0), c.line_to(-90, -1500), c.line_to(90, -1500), c.close_path(), c.set_source_rgba(1, 1, 1, 0.22), c.fill(), c.restore()) for i in range(16)]; tooth(c, 540, 1450, 2.1 * pop(t, m, 0.35), t, "mad", 0.25 * math.sin(t * 5), arms="flex"); tag(c, "TOO STRONG FOR THAT", 540, 780, pop(t, m), 78, WHITE, RED, -0.02)


def s_metal(c, ck, lips, t):
    t0 = ck.scene_t[METAL][0]; a, m = at(ck, METAL, 0.42), at(ck, METAL, 0.72); bg(c, GUM, GUM2); cam(c, z=1.03, shake=kick(t, a, 14) + (3 if t > a else 0), t=t); c.move_to(-60, 1640); c.curve_to(200, 1560, 360, 1680, 540, 1680); c.curve_to(720, 1680, 900, 1560, 1140, 1640); c.line_to(1140, 2100); c.line_to(-60, 2100); c.close_path(); fillstroke(c, GUM2, INK, 14)
    for i, (x, col, sg) in enumerate(((280, GOLD, "+"), (800, STEEL, "-"))):
        k = pop(t, t0 + 0.12 + 0.15 * i); tooth(c, x, 1530, 1.55 * k, t + i, "happy" if t < a else "shock", 0.2 * math.sin(t * 20) if t > a else 0)
        if t > t0 + 0.5 + 0.2 * i: q = pop(t, t0 + 0.5 + 0.2 * i); c.save(); c.translate(x, 1385); SC(c, q); rrect(c, -92, -46, 184, 74, 26); fillstroke(c, col, INK, 11); (c.move_to(-24, -9), c.line_to(24, -9), (c.move_to(0, -33), c.line_to(0, 15)) if sg == "+" else None, stroke(c, INK, 12)); c.restore()
    if t > a:
        r = random.Random(int(t * 14))
        for j in range(2): c.move_to(372, 1360); [c.line_to(372 + 42 * q, 1350 - 150 * math.sin(math.pi * q / 8) + r.uniform(-32, 32)) for q in range(1, 8)]; c.line_to(708, 1360); c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, INK, 21); c.new_path(); r = random.Random(int(t * 14)); c.move_to(372, 1360); [c.line_to(372 + 42 * q, 1350 - 150 * math.sin(math.pi * q / 8) + r.uniform(-32, 32)) for q in range(1, 8)]; c.line_to(708, 1360); stroke(c, (0.99, 0.95, 0.36), 10); break
        c.save(); c.translate(540, 1050); SC(c, pop(t, a)); c.arc(0, 0, 160, 0, 7); c.set_source_rgba(1, 0.95, 0.4, 0.35); c.fill(); c.arc(0, -10, 80, 0.75 * math.pi, 2.25 * math.pi); c.line_to(34, 92); c.line_to(-34, 92); c.close_path(); fillstroke(c, (1, 0.93, 0.36), INK, 11); rrect(c, -36, 90, 72, 46, 8); fillstroke(c, STEEL, INK, 9); c.restore() if t < m else c.restore()
    if t > m: [(c.arc(140 + 100 * i + 14 * math.sin(t * 4 + i), 1720 - 640 * ((t * 0.55 + (i * 0.37) % 1) % 1), 44, 0, 7), c.set_source_rgba(0.86, 0.95, 1, 0.92), c.fill_preserve(), stroke(c, INK, 7), text(c, "H", 140 + 100 * i + 14 * math.sin(t * 4 + i), 1737 - 640 * ((t * 0.55 + (i * 0.37) % 1) % 1), 48, BLUE)) for i in range(9)]
    tag(c, "THEORY 2: FILLINGS" if t < a else "MOUTH BATTERY!" if t < m else "+ HYDROGEN", 540, 780, pop(t, t0 + 0.12 if t < a else a if t < m else m), 80 if t < a else 100, INK, WHITE if t < a else GOLD if t < m else SKYB, -0.02)


def s_who(c, ck, lips, t):
    t0 = ck.scene_t[WHO][0]; m = at(ck, WHO, 0.60)
    if t < m:
        bg(c, (0.90, 0.92, 0.96), (0.66, 0.68, 0.76)); cam(c, z=1.03, shake=kick(t, t0 + 0.55, 18), t=t); character(c, "doc", 270, 1870, 3.2, "think", t, 1, t % 3 < 0.1); c.save(); c.translate(745, 1370); rrect(c, -245, -330, 490, 660, 16); fillstroke(c, PAPER, INK, 14); text(c, "FILLINGS?", 0, -210, 82, INK); [(text(c, f"CASE {i + 1}", -70, -78 + 130 * i, 60, INK), text(c, "?", 150, -66 + 130 * i, 104 * max(pop(t, t0 + 0.4 + 0.3 * i), 0.02), RED) if t > t0 + 0.42 + 0.3 * i else None) for i in range(3)]; c.restore(); tag(c, "NO PROOF", 540, 780, pop(t, t0 + 0.2), 120, WHITE, RED, -0.02); return
    bg(c, (0.16, 0.18, 0.30), (0.26, 0.24, 0.36)); cam(c, z=1.03, shake=kick(t, m + 0.35, 28), t=t); c.move_to(420, 560); c.line_to(660, 560); c.line_to(900, 1800); c.line_to(180, 1800); c.close_path(); c.set_source_rgba(1, 0.95, 0.7, 0.20); c.fill(); tooth(c, 540, 1480, 1.8 * pop(t, m), t, "happy", arms="hips"); s = 1.8; c.save(); c.translate(540, 1480 - 92 * s); c.scale(s, s); c.move_to(-96, -4); c.curve_to(-90, -96, 90, -96, 96, -4); c.close_path(); fillstroke(c, (0.72, 0.54, 0.36), INK, 9); oval(c, 0, -6, 130, 15); fillstroke(c, (0.72, 0.54, 0.36), INK, 9); c.restore(); slam(c, "UNSOLVED", 540, 1740, 128, t, m + 0.35, -0.05); tag(c, "THE CASE IS...", 540, 780, pop(t, m), 98, INK, WHITE, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.40); e = ck.times[END][1] + 0.35; o = t > e
    if t < m: bg(c, (0.88, 0.96, 0.98), (0.68, 0.80, 0.86)); cam(c, z=1.03, t=t); tooth(c, 540, 1440, 2.0, t, "happy", arms="up"); [(c.save(), c.translate(*q), c.rotate(t * 2), [(c.save(), c.rotate(j * math.pi / 2), c.move_to(0, 0), c.curve_to(6, -14, 10, -34, 0, -56), c.curve_to(-10, -34, -6, -14, 0, 0), c.close_path(), fillstroke(c, WHITE, INK, 6), c.restore()) for j in range(4)], c.restore()) for q in ((190, 1130), (900, 1180), (860, 1700))]; tag(c, "PROBABLY FINE!", 540, 780, pop(t, t0 + 0.15), 98, WHITE, (0.26, 0.62, 0.40), -0.02); return
    bg(c, (0.90, 0.95, 0.88), (0.68, 0.78, 0.64)); cam(c, z=1.03, shake=kick(t, m, 12) + (kick(t, e + 0.55, 34) if t > e + 0.55 else 5 * o), t=t); character(c, "doc", 290, 1870, 3.3, "point" if not o else "shocked", t, 1, False, lips.level(t) if not o else 0, 0.9 if o else 0)
    if not o: page(c, 780, 1240, 1.25 * pop(t, m + 0.1), "DAYS", "2+", r=0.04); tag(c, "TOOTH STILL HURTS?", 540, 750, pop(t, m), 80, INK, WHITE, -0.02); tag(c, "SEE A DENTIST", 540, 1770, pop(t, m + 0.5), 98, WHITE, RED, 0.02)
    elif t < e + 0.55: tooth(c, 790, 1500, 1.35 * pop(t, e, 0.2), t, "mad", 0.3 * math.sin(t * 22), 1 - (t - e) / 0.55); tag(c, "UH OH...", 540, 780, pop(t, e), 120, INK, WHITE, -0.02)
    else: q = e + 0.55; tooth(c, 790, 1520, 1.35, t, "happy", arms="up"); c.move_to(790, 1390); c.line_to(790, 1160); stroke(c, INK, 13); rrect(c, 640, 1010, 330, 170, 12); fillstroke(c, WHITE, INK, 12); text(c, "BANG", 805, 1130, 108, RED); confetti(c, t, 38, 850); burst(c, 790, 1400, (t - q) / 0.5, 160, 420, 16, GOLD, 15); tag(c, "GOTCHA!", 540, 780, pop(t, q), 130, WHITE, RED, -0.03)


DRAW = [s_hook, s_wild, s_bang, s_more, s_gas, s_metal, s_who, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"ticks": 2.4, "fizz": 1.6, "blast": 1.3, "ringing": 1.0, "panic": 2.6, "boink": 0.6, "digs": 1.2, "fizz2": 1.4, "relief": 1.1, "snooze": 1.8, "filed": 0.35, "ouch3": 0.5, "gassy": 2.2, "flexx": 1.0, "zapb": 1.8, "bubbles4": 1.4, "clink": 0.4, "hmm3": 0.8, "stampu": 0.5, "mystery": 1.3, "sparkle": 1.2, "bell2": 0.7, "party3": 1.3}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; h, b = A(HOOK, 0.405), A(BANG, 0.36)
    ev = [(0.02, "ticks"), (max(0.1, h - 1.6), "fizz"), (h, "blast"), (h + 0.35, "ringing"), (S(WILD) + 0.15, "panic"), (A(WILD, 0.76), "boink"), (A(WILD, 0.76) + 0.3, "digs"), (max(S(BANG) + 0.05, b - 1.4), "fizz2"), (b, "blast"), (b + 0.6, "relief"), (A(BANG, 0.62) + 0.4, "snooze"), (A(MORE, 0.52) + 0.15, "ouch3"), (A(MORE, 0.80), "blast"), (S(GAS) + 0.1, "gassy"), (A(GAS, 0.60), "flexx"), (S(METAL) + 0.5, "clink"), (S(METAL) + 0.7, "clink"), (A(METAL, 0.42), "zapb"), (A(METAL, 0.72), "bubbles4"), (S(WHO) + 0.15, "hmm3"), (A(WHO, 0.60), "mystery"), (A(WHO, 0.60) + 0.35, "stampu"), (S(END) + 0.15, "sparkle"), (A(END, 0.40) + 0.1, "bell2"), (e, "ouch3"), (e + 0.55, "party3")]
    ev += [(S(MORE) + 0.35 + 0.55 * i, "filed") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "ticks": q = t % 0.2; return 0.11 * S(np.where(np.floor(t / 0.2) % 2 == 0, 1750, 1320)) * np.exp(-q * 70) * end
    if kind in ("fizz", "fizz2"): return 0.09 * (nz - lo(4)) * 0.5 * (0.3 + 0.7 * t / d) * end + 0.05 * S(300 + 700 * (t / d) ** 2) * (t / d) * end
    if kind == "blast": return np.clip(0.42 * lo(6) * np.exp(-t * 7) * 1.6 + 0.34 * S(96 * np.exp(-t * 3) + 34) * np.exp(-t * 5) + 0.22 * nz * np.exp(-t * 45), -0.6, 0.6) * end
    if kind == "ringing": return 0.028 * S(3100) * fade
    if kind == "panic": q = t % 0.16; return 0.09 * S(560 + 190 * np.sin(2 * np.pi * 3.2 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 8 * t)) * fade + 0.10 * S(140) * np.exp(-q * 34) * end
    if kind == "boink": return 0.17 * S(260 + 240 * np.abs(np.sin(2 * np.pi * 6 * t)) * np.exp(-t * 5)) * np.exp(-t * 7) * end
    if kind == "digs": q = t % 0.21; return 0.12 * lo(8) * np.exp(-q * 18) * end + 0.05 * S(210 + 40 * np.sin(2 * np.pi * 6 * t)) * fade
    if kind == "relief": return arp((523, 659, 784, 1047), 0.09, 0.06, 3.5)
    if kind == "snooze": return 0.10 * lo(10) * np.abs(np.sin(2 * np.pi * 0.55 * t)) * end + 0.05 * S(92 + 14 * np.sin(2 * np.pi * 26 * t)) * np.abs(np.sin(2 * np.pi * 0.55 * t)) * end
    if kind == "filed": return 0.20 * S(125) * np.exp(-t * 22) + 0.10 * lo(4) * np.exp(-t * 40)
    if kind == "ouch3": return 0.08 * S(700 + 260 * np.sin(2 * np.pi * 5 * t)) * fade
    if kind == "gassy": q = t % 0.12; return 0.07 * S(240 + 520 * t / d + 160 * np.sin(np.floor(t / 0.12) * 2.6)) * np.exp(-q * 22) * end + 0.05 * lo(4) * t / d * end
    if kind == "flexx": return 0.05 * sum(S(f) for f in (262, 330, 392, 523)) * np.where(t < 0.16, np.exp(-t * 6), np.where(t < 0.22, 0, np.exp(-np.maximum(0, t - 0.22) * 4))) * end
    if kind == "zapb": return 0.055 * np.sign(S(110 + 30 * np.sin(2 * np.pi * 17 * t))) * (rng.standard_normal(n // 700 + 1).repeat(700)[:n] > -0.3) * end + 0.05 * (nz - lo(3)) * 0.4 * (np.sin(2 * np.pi * 13 * t) > 0.2) * end
    if kind == "bubbles4": q = t % 0.14; return 0.10 * S(420 + 1100 * q + 200 * np.sin(np.floor(t / 0.14) * 1.9)) * np.exp(-q * 20) * end
    if kind == "clink": return 0.09 * (S(1480) + 0.6 * S(2220)) * np.exp(-t * 14) * end
    if kind == "hmm3": return 0.08 * (S(172 - 24 * t) + 0.5 * S(344 - 48 * t)) * fade
    if kind == "stampu": return 0.26 * S(98) * np.exp(-t * 17) + 0.11 * lo(4) * np.exp(-t * 32)
    if kind == "mystery": return arp((247, 294, 349, 415), 0.17, 0.07, 3)
    if kind == "sparkle": return arp((1319, 1568, 1976, 2637), 0.09, 0.035, 4)
    if kind == "bell2": return 0.09 * (S(988) + 0.5 * S(1976)) * np.exp(-t * 6) * end
    return arp((523, 659, 784, 1047, 1319), 0.07, 0.06, 4) + 0.16 * lo(4) * np.exp(-t * 26)
