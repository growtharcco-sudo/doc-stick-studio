"""169 "Her left hand quit": hand-animated Reel. A woman, a shirt, and a hand with its own opinions."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval

# beats (briefs/169_her_left_hand_quit.json)
HOOK, QUIT, CRIME, CUTB, HALF, TITLE, ANGEL, END = range(8)
SHOTS = [HOOK, QUIT, CRIME, CUTB, HALF, TITLE, ANGEL, END]
ALIEN, ALIEN2, SHIRT, SHIRT2, BRAIN, BRAIN2, WOOD, WOOD2, NIGHT, GREEN, STEEL, ROSE = (0.56, 0.84, 0.44), (0.34, 0.62, 0.30), (0.52, 0.74, 0.94), (0.34, 0.56, 0.80), (0.98, 0.64, 0.70), (0.84, 0.40, 0.50), (0.64, 0.44, 0.30), (0.46, 0.30, 0.20), (0.13, 0.12, 0.28), (0.26, 0.62, 0.40), (0.80, 0.84, 0.88), (0.98, 0.84, 0.86)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def hand(c, x, y, s, r=0.0, pose="open", mood="sly", t=0, col=ALIEN, halo=False):
    """The hand. (x, y) = palm centre, fingers up. pose: open | fist | pinch | point. mood: sly | mad | happy | none."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); w = 5 * math.sin(t * 7)
    F = {"open": [(-42, -112 + w), (-14, -132 - w), (16, -128 + w), (44, -100 - w)], "point": [(-46, -146), (-12, -60), (13, -59), (37, -52)], "pinch": [(-52, -104), (-14, -70), (14, -68), (38, -58)], "fist": [(-36, -56), (-12, -62), (13, -61), (37, -54)]}[pose]; B = [(-36, -30), (-12, -38), (13, -37), (37, -28)]
    th = {"open": (-96, -34 + w), "pinch": (-76, -84), "point": (-20, 8), "fist": (-16, 6)}[pose]
    for q, lw in ((INK, 42), (col, 24)):
        for a, b in zip(B, F): c.move_to(*a); c.line_to(*b); stroke(c, q, lw)
        if pose in ("open", "pinch"): c.move_to(-34, 18); c.line_to(*th); stroke(c, q, lw)
    rrect(c, -58, -50, 116, 112, 40); fillstroke(c, col, INK, 9); [(c.move_to(a, b), c.line_to(a + (p - a) * 0.4, b + (z - b) * 0.4), stroke(c, col, 24)) for (a, b), (p, z) in zip(B, F)]; (c.move_to(-34, 18), c.line_to(-60, 2), stroke(c, col, 24)) if pose in ("open", "pinch") else None
    if mood != "none":
        for d in (-1, 1):
            c.arc(d * 20 + 4, 2, 16, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(d * 20 + 7, 5, 6.5, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "mad": c.move_to(4 + d * 6, -12); c.line_to(4 + d * 38, -24); stroke(c, INK, 8)
            if mood == "sly": c.save(); c.arc(d * 20 + 4, 2, 14, 0, 7); c.clip(); c.rectangle(d * 20 - 16, -18, 40, 18); c.set_source_rgb(*col); c.fill(); c.restore(); c.move_to(d * 20 - 12, 0); c.line_to(d * 20 + 20, 0); stroke(c, INK, 5)
        c.move_to(-14, 34); c.curve_to(-4, 46 if mood != "mad" else 26, 14, 46 if mood != "mad" else 26, 24, 32); stroke(c, INK, 6)
    if halo: c.save(); c.translate(0, -186); c.scale(1, 0.34); c.arc(0, 0, 64, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(12); c.stroke()
    c.restore()


def arm(c, x0, y0, x1, y1, bend=0.25, w=34, col=ALIEN):
    """Stretchy sleeve from the shoulder to the wrist."""
    mx, my = (x0 + x1) / 2 - (y1 - y0) * bend, (y0 + y1) / 2 + (x1 - x0) * bend
    for q, lw in ((INK, w + 18), (col, w)): c.move_to(x0, y0); c.curve_to(mx, my, mx, my, x1, y1); stroke(c, q, lw)


def lady(c, x, y, s, t, mood="plain", rh=(-60, -110), buttons=(1, 1, 1, 1), look=0, shake=0.0):
    """The woman. rh = her own right hand (local units); the left arm is drawn by the scene from shoulder(x, y, s)."""
    b = 1.6 * math.sin(t * 2.2); c.save(); c.translate(x + shake * math.sin(t * 60), y + b); c.scale(s, s); [(c.move_to(d * 12, -62), c.line_to(d * 16, 0), c.line_to(d * 26, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5)
    c.move_to(-24, -92); c.line_to(24, -92); c.line_to(36, -42); c.line_to(-36, -42); c.close_path(); fillstroke(c, PINK, INK, 4); c.move_to(0, -190); c.line_to(0, -166); stroke(c, INK, 9)
    c.move_to(-22, -172); c.curve_to(-34, -168, -34, -150, -28, -84); c.line_to(28, -84); c.curve_to(34, -150, 34, -168, 22, -172); c.close_path(); fillstroke(c, SHIRT, INK, 4); [(c.move_to(0, -160), c.line_to(d * 20, -178), c.line_to(d * 22, -160), c.close_path(), fillstroke(c, WHITE, INK, 3)) for d in (-1, 1)]; c.move_to(0, -160); c.line_to(0, -86); stroke(c, SHIRT2, 2.5)
    for i, on in enumerate(buttons): c.arc(0, -148 + 17 * i, 4.6, 0, 7); fillstroke(c, WHITE if on else SHIRT2, INK, 2)
    for q, lw in ((INK, 11), (SHIRT, 6)): c.move_to(-26, -160); c.line_to((-26 + rh[0]) / 2 - 12, (-160 + rh[1]) / 2 + 10); c.line_to(*rh); stroke(c, q, lw)
    c.arc(rh[0], rh[1], 8, 0, 7); fillstroke(c, WHITE, INK, 4)
    sw = 4 * math.sin(t * 3); [(c.move_to(d * 24, -224), c.curve_to(d * 46, -214, d * (44 + sw), -190, d * (38 + sw), -172)) for d in (-1, 1)]; stroke(c, (0.42, 0.26, 0.18), 13); c.arc(0, -212, 29, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(0, -214, 31, 1.06 * math.pi, 1.94 * math.pi); c.curve_to(14, -236, -6, -230, -29, -223); c.close_path(); fillstroke(c, (0.42, 0.26, 0.18), INK, 4)
    for d in (-1, 1):
        if mood == "shock": c.arc(d * 11, -210, 7.5, 0, 7); fillstroke(c, WHITE, INK, 2.4); c.arc(d * 11 + look * 3, -209, 3, 0, 7)
        else: c.arc(d * 11 + look * 3, -209, 3.7, 0, 7)
        c.set_source_rgb(*INK); c.fill()
        if mood == "mad": c.move_to(d * 4, -217); c.line_to(d * 17, -222); stroke(c, INK, 3)
        if mood == "flat": c.move_to(d * 4, -216); c.line_to(d * 18, -216); stroke(c, INK, 3)
    if mood == "shock": oval(c, 0, -194, 5, 7); c.set_source_rgb(*INK); c.fill()
    elif mood == "plain": c.arc(0, -202, 9, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 3)
    else: c.move_to(-9, -196); c.line_to(9, -196 + (3 if mood == "mad" else 0)); stroke(c, INK, 3)
    c.restore()


SH = lambda x, y, s: (x + 26 * s, y - 158 * s)                                # her left shoulder (viewer's right)


def reach(c, x, y, s, hx, hy, hs, r, pose, mood, t, bend=0.25, wide=None):
    """Left arm plus hand; the wrist sits under the palm."""
    sx, sy = SH(x, y, s); wx, wy = hx - 66 * hs * math.sin(-r) * -1 * -1, hy + 60 * hs * math.cos(r); wx = hx - 60 * hs * math.sin(r); arm(c, sx, sy, wx, wy, bend, wide or 11 * s ** 0.8); hand(c, hx, hy, hs, r, pose, mood, t)


def halfbrain(c, x, y, s, side, t, mood="plain", hat=None):
    """Half a brain with a face. side -1 = left half, 1 = right half; flat edge faces the middle."""
    c.save(); c.translate(x, y + 5 * math.sin(t * 3 + side)); c.scale(s * side, s); c.move_to(-60, -110); c.curve_to(-10, -150, 60, -130, 80, -90); c.curve_to(130, -60, 120, 0, 100, 20); c.curve_to(110, 70, 50, 100, 10, 86); c.curve_to(-10, 104, -44, 104, -60, 90); c.close_path(); fillstroke(c, BRAIN, INK, 11); c.move_to(-40, -84); c.curve_to(-10, -110, 0, -60, 34, -84); c.curve_to(60, -100, 66, -60, 92, -48); c.move_to(100, -8); c.curve_to(80, -20, 74, 10, 60, 2); c.move_to(-50, 62); c.curve_to(-20, 40, 0, 76, 34, 58); stroke(c, BRAIN2, 8); c.restore()
    c.save(); c.translate(x + side * 18 * s, y - 10 * s + 5 * math.sin(t * 3 + side)); c.scale(s, s)
    for d in (-1, 1): c.arc(d * 24, -8, 18, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 24 + 3, -6, 7.5, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "sly": [(c.move_to(d * 10, -22), c.line_to(d * 44, -34), stroke(c, INK, 8)) for d in (-1, 1)]
    if mood == "shock": oval(c, 0, 32, 10, 13); c.set_source_rgb(*INK); c.fill()
    else: c.arc(0, 18, 20, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 7)
    c.restore()


def bag(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_sub_path(); c.arc(0, -180, 84, math.pi, 2 * math.pi); stroke(c, INK, 32); c.new_sub_path(); c.arc(0, -180, 84, math.pi, 2 * math.pi); stroke(c, (0.84, 0.30, 0.46), 15); c.move_to(-150, -180); c.line_to(150, -180); c.line_to(178, 0); c.line_to(-178, 0); c.close_path(); fillstroke(c, (0.84, 0.30, 0.46), INK, 12); rrect(c, -150, -196, 300, 40, 16); fillstroke(c, (0.66, 0.20, 0.34), INK, 10); rrect(c, -30, -130, 60, 50, 10); fillstroke(c, GOLD, INK, 8); c.restore()


def loot(c, i, x, y, r):
    c.save(); c.translate(x, y); c.rotate(r)
    if i == 0: rrect(c, -34, -58, 68, 116, 14); fillstroke(c, INK, INK, 6); rrect(c, -25, -44, 50, 84, 6); c.set_source_rgb(0.60, 0.86, 0.98); c.fill()
    elif i == 1: c.arc(0, -30, 26, 0, 7); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(11); c.stroke(); c.move_to(0, -4); c.line_to(0, 60); c.move_to(0, 34); c.line_to(20, 34); c.move_to(0, 56); c.line_to(20, 56); c.set_line_width(22); c.set_source_rgb(*INK); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(9); c.stroke()
    else: rrect(c, -56, -36, 112, 72, 12); fillstroke(c, GREEN, INK, 8); text(c, "$", 0, 22, 62, WHITE)
    c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.48); bg(c, (0.99, 0.90, 0.78), (0.86, 0.70, 0.58)); cam(c, z=1.02 + 0.03 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 12) + kick(t, m, 22), t=t); rrect(c, 60, 690, 960, 1300, 40); fillstroke(c, (0.80, 0.90, 0.92), INK, 14); x, y, s = 470, 2040, 4.9
    n = 4 * clamp((t - 0.1) / (m - 0.25)); st = (at(ck, HOOK, 1.0) - m) / 4.2; u = clamp((t - m) / (4 * st)) * 4 if t > m else 0
    B = [1 if (i < n and not (t > m and i < u)) else 0 for i in range(4)]; i = min(int(n), 3); lady(c, x, y, s, t, "plain" if t < m else "shock", rh=(-13, -146 + 17 * min(n, 3.2)) if t < m else (-46, -106), buttons=B, look=0 if t < m else 1)
    if t < m: reach(c, x, y, s, 860, 1640 + 10 * math.sin(t * 3), 1.15, 0.3, "open", "sly", t, -0.2, 52)
    else:
        j = min(u, 4) * 0.4; reach(c, x, y, s, x + 108 + 22 * abs(math.sin(t * 16)), y + (-134 + 17 * j) * s, 1.15, -0.55, "pinch", "sly", t, -0.55, 52)
        for k in range(4):
            q = t - m - k * st
            if q > 0: c.arc(x + 260 * q * (1 if k % 2 else -1) * 1.4, y + (-148 + 17 * k) * s - 900 * q + 1500 * q * q, 24, 0, 7); fillstroke(c, WHITE, INK, 8); 
    tag(c, "HER HAND", 215, 1720, 1 if 0.25 < t else 0, 54, INK, WHITE, -0.05); tag(c, "ALSO HER HAND", 760, 1815, 1 if t > 0.5 else 0, 54, INK, ALIEN, 0.04)
    if t > m: tag(c, "POP! POP!", 740, 790, pop(t, m + 0.1), 92, WHITE, RED, 0.06)


def s_quit(c, ck, lips, t):
    t0 = ck.scene_t[QUIT][0]; m = at(ck, QUIT, 0.42); bg(c, (0.86, 0.92, 0.98), (0.66, 0.74, 0.86)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); x, y, s = 300, 1800, 2.9; lady(c, x, y, s, t, "mad" if t < m else "shock", rh=(-50, -100), buttons=(1, 0, 1, 0), look=1); reach(c, x, y, s, 790, 1330 + 14 * math.sin(t * 3), 1.9, 0.12, "open" if t < m else "fist", "mad", t, -0.3)
    speech(c, 330, 860, "STOP THAT!", pop(t, t0 + 0.2) if t < m else 0, (-10, 210), 80); speech(c, 620, 800, "I QUIT.", pop(t, m), (110, 240), 92, RED)
    if t > m: c.save(); c.translate(800, 1660); c.rotate(-0.05); SC(c, pop(t, m + 0.35)); rrect(c, -190, -120, 380, 250, 14); fillstroke(c, PAPER, INK, 11); text(c, "NEW BOSS:", 0, -40, 58, INK); text(c, "ME", 0, 76, 110, GREEN); c.restore()


def s_crime(c, ck, lips, t):
    t0 = ck.scene_t[CRIME][0]; a, m = at(ck, CRIME, 0.30), at(ck, CRIME, 0.69)
    if t < a:
        k = ease_in((t - t0 - 0.45) / 0.3) if t > t0 + 0.45 else 0; bg(c, (0.96, 0.86, 0.72), (0.70, 0.52, 0.42)); cam(c, z=1.03, shake=kick(t, t0 + 0.75, 20), t=t); oval(c, 540, 1640, 330, 80); fillstroke(c, (0.60, 0.70, 0.80), INK, 14); oval(c, 540, 1620, 250, 48); fillstroke(c, (0.40, 0.48, 0.58), INK, 10); q = k; c.save(); c.translate(560, 1590); c.rotate(-0.5 + 0.35 * q); c.rectangle(-14, -20, 260 - 110 * q, 40); fillstroke(c, WHITE, INK, 9); c.rectangle(-14, -20, 36, 40); fillstroke(c, (0.98, 0.48, 0.20) if q < 1 else (0.4, 0.4, 0.4), INK, 9); c.restore()
        [(c.arc(560 + 30 * math.sin(t * 3 + i), 1520 - (t * 120 + 70 * i) % 420, 24 + 6 * i, 0, 7), c.set_source_rgba(0.6, 0.6, 0.6, 0.30), c.fill()) for i in range(5)]; arm(c, 1120, 700, 720, 1010 + 360 * k, 0.1, 60); hand(c, 600, 1060 + 370 * k, 2.0, 2.75, "fist", "mad", t); tag(c, "NOPE.", 300, 1040, pop(t, t0 + 0.75), 120, WHITE, RED, -0.06); tag(c, "CRIME 1", 230, 750, 1, 62, INK, GOLD, -0.03)
    elif t < m:
        bg(c, (0.90, 0.84, 0.96), (0.68, 0.60, 0.80)); cam(c, z=1.03, shake=kick(t, a, 12), t=t); T = t - a; bag(c, 420, 1780, 1.7); q = (T * 1.5) % 1; i = int(T * 1.5) % 3; up = math.sin(math.pi * q); hx, hy = 470 + 330 * ease_inout(q), 1330 - 300 * up
        arm(c, 1130, 1250, hx + 40, hy + 40, -0.2, 54); loot(c, i, hx - 40, hy + 100, 0.3 * math.sin(t * 9)) if q < 0.96 else None; hand(c, hx, hy, 1.7, 2.9 + 0.3 * q, "pinch", "sly", t); [loot(c, k, 760 + 105 * k, 1740 - 10 * k, 0.4 * k - 0.3) for k in range(min(3, int(T * 1.5)))]; tag(c, "CRIME 2", 230, 750, 1, 62, INK, GOLD, -0.03); tag(c, "SHOPPING!", 690, 900, pop(t, a + 0.4), 92, WHITE, GREEN, 0.04)
    else:
        h = m + 0.62; k = ease_in((t - m - 0.3) / 0.32) if t > m + 0.3 else 0; bk = ease_out((t - h) / 0.4) if t > h else 0; bg(c, (1.0, 0.88, 0.60), (0.90, 0.68, 0.40)); cam(c, z=1.03 + 0.04 * (t > h), shake=kick(t, h, 34), t=t); x, y, s = 430, 2180, 5.0; c.save(); c.translate(x, y); c.rotate(-0.10 * bk); c.translate(-x, -y); lady(c, x, y, s, t, "flat" if t < h else "shock", rh=(-46, -106), buttons=(1, 0, 1, 1), look=1 if t < h else -1); c.restore(); hx, hy = 960 - 330 * k + 160 * bk, 1090 + 20 * k; sx, sy = SH(x, y, s); A = -0.10 * bk; dx, dy = sx - 16 - x, sy - y; arm(c, x + dx * math.cos(A) - dy * math.sin(A), y + dx * math.sin(A) + dy * math.cos(A), hx + 60, hy + 110, -0.6, 54); hand(c, hx, hy, 1.9, -0.25 - 0.4 * k + 0.4 * bk, "open", "mad", t)
        burst(c, 590, 1120, (t - h) / 0.45, 120, 400, 16, RED, 18); tag(c, "SMACK!", 420, 775, pop(t, h, 0.16), 150, WHITE, RED, -0.06); tag(c, "CRIME 3", 230, 750, 1 if t < h else 0, 62, INK, GOLD, -0.03)


def s_cutb(c, ck, lips, t):
    t0 = ck.scene_t[CUTB][0]; m = at(ck, CUTB, 0.60); g = clamp((t - m) / 0.7); bg(c, (0.76, 0.90, 0.98), (0.52, 0.76, 0.92)); cam(c, z=1.03, shake=kick(t, m, 24), t=t); [(c.arc(q + 30 * math.sin(t * 0.6 + q), yy, r, 0, 7), c.set_source_rgba(1, 1, 1, 0.75), c.fill()) for q, yy, r in ((160, 1000, 50), (220, 980, 62), (850, 940, 56), (920, 960, 44))]
    for d in (-1, 1): X = 540 + d * 380; c.move_to(X - d * 190, 1450); c.line_to(X + d * 260, 1450); c.line_to(X + d * 260, 2000); c.line_to(X - d * 110, 2000); c.close_path(); fillstroke(c, (0.62, 0.50, 0.42), INK, 14); c.move_to(X - d * 190, 1450); c.line_to(X + d * 260, 1450); stroke(c, GREEN, 26)
    P = [350 + 38 * i for i in range(11)]
    for i, px in enumerate(P):
        d = -1 if i < 5 else 1; sag = 46 * math.sin(math.pi * i / 10); f = g * g
        if i == 5 and g > 0: continue
        n = (i if d < 0 else 10 - i); X = px + (d * f * n * 30 if g else 0); Y = 1462 + sag + f * n * 62; c.save(); c.translate(X, Y); c.rotate(d * -1.25 * f); c.rectangle(-15, -9, 30, 18); fillstroke(c, WOOD, INK, 7); c.restore()
        if g == 0 and i < 10: c.move_to(px, 1370 + sag); c.line_to(px + 38, 1370 + 46 * math.sin(math.pi * (i + 1) / 10)); c.move_to(px, 1370 + sag); c.line_to(px, 1462 + sag); stroke(c, WOOD2, 8)
    if t < m: [(oval(c, 360 + (t * 170 + 120 * i) % 360, 1428 + 40 * math.sin(math.pi * ((t * 170 + 120 * i) % 360) / 360), 17, 13), fillstroke(c, GOLD, INK, 5)) for i in range(3)]
    halfbrain(c, 200, 1300, 1.35, -1, t, "plain" if t < m else "shock"); halfbrain(c, 880, 1300, 1.35, 1, t, "plain" if t < m else "shock"); tag(c, "LEFT HALF", 215, 1600, 1, 50, INK, WHITE, -0.02); tag(c, "RIGHT HALF", 862, 1600, 1, 50, INK, WHITE, 0.02)
    k = ease_out((t - m + 0.6) / 0.5) if t > m - 0.6 else 0; o = 0.42 * (1 - clamp((t - m + 0.08) / 0.1)) + 0.04
    if k and g < 1: c.save(); c.translate(540, 900 + 300 * k - 120 * g); SC(c, 1 - ease_in((g - 0.6) / 0.4) if g > 0.6 else 1); [(c.save(), c.scale(d, 1), c.rotate(o), c.move_to(-12, -30), c.line_to(12, -30), c.line_to(4, 230), c.close_path(), fillstroke(c, STEEL, INK, 9), c.arc(16, -84, 46, 0, 7), c.set_source_rgb(*INK), c.set_line_width(30), c.stroke_preserve(), c.set_source_rgb(*RED), c.set_line_width(14), c.stroke(), c.restore()) for d in (-1, 1)]; c.arc(0, 0, 11, 0, 7); fillstroke(c, GOLD, INK, 5); c.restore()
    tag(c, "TO STOP HER SEIZURES", 540, 740, pop(t, t0 + 0.3), 62, WHITE, BLUE, -0.02) if t < m + 0.1 else tag(c, "SNIP!", 540, 760, pop(t, m), 130, WHITE, RED, 0.04)


def s_half(c, ck, lips, t):
    t0 = ck.scene_t[HALF][0]; m = at(ck, HALF, 0.50); bg(c, (0.96, 0.92, 0.84), (0.96, 0.92, 0.84)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); c.rectangle(-60, 1290, 1200, 700); c.set_source_rgb(0.86, 0.80, 0.94); c.fill(); c.move_to(-60, 1290); c.line_to(1140, 1290); stroke(c, INK, 18)
    halfbrain(c, 230, 1050, 1.25, 1, t, "sly"); rrect(c, 90, 1200, 420, 90, 18); fillstroke(c, WOOD, INK, 11); a = 0.45 * math.sin(t * 6); c.save(); c.translate(440, 1204); c.rotate(a); c.rectangle(-8, -96, 16, 96); fillstroke(c, STEEL, INK, 7); c.arc(0, -100, 27, 0, 7); fillstroke(c, RED, INK, 8); c.restore(); hand(c, 850, 1080, 1.75, a * 0.8, "open", "sly", t); [(c.arc(560 + 55 * i, 1080 - 10 * math.sin(t * 8 + i), 9, 0, 7), c.set_source_rgb(*ALIEN2), c.fill()) for i in range(3)]; tag(c, "RIGHT HALF: DRIVING", 540, 740, 1, 68, INK, ALIEN, -0.02)
    halfbrain(c, 300, 1640, 1.2, -1, t, "plain" if t < m else "shock"); rrect(c, 90, 1780, 420, 90, 18); fillstroke(c, WOOD, INK, 11); r = 0.12 * math.sin(t * 40) * (t > m); c.save(); c.translate(790, 1770); c.rotate(r); c.move_to(-130, 60); c.curve_to(-120, -40, 120, -40, 130, 60); c.close_path(); fillstroke(c, RED, INK, 12); [(c.arc(-36 + 36 * i, -4 + 27 * j, 9, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for i in range(3) for j in range(3)]; c.move_to(-128, -52); c.curve_to(-80, -88, 80, -88, 128, -52); stroke(c, INK, 56); c.move_to(-128, -52); c.curve_to(-80, -88, 80, -88, 128, -52); stroke(c, RED, 34); c.restore(); tag(c, "LEFT HALF: NO CLUE", 540, 1385, pop(t, t0 + 0.4), 64, INK, WHITE, 0.02)
    if t > m: speech(c, 740, 1540, "HELLO??", pop(t, m), (-240, 90), 74)


def s_title(c, ck, lips, t):
    t0 = ck.scene_t[TITLE][0]; m = at(ck, TITLE, 0.66); bg(c, NIGHT, (0.20, 0.30, 0.24)); cam(c, z=1.02 + 0.04 * ease_inout((t - t0) / 3), shake=kick(t, t0 + 0.3, 14) + kick(t, m, 22), t=t); rnd = random.Random(4); [(c.arc(rnd.uniform(0, 1080), rnd.uniform(0, 1500), rnd.uniform(2, 6), 0, 7), c.set_source_rgba(1, 1, 0.85, 0.4 + 0.5 * abs(math.sin(t * 2 + i))), c.fill()) for i in range(60)]
    ux, uy = 540 + 30 * math.sin(t * 1.6), 800 + 12 * math.sin(t * 3); c.move_to(ux - 120, uy + 30); c.line_to(ux + 120, uy + 30); c.line_to(840, 1580); c.line_to(240, 1580); c.close_path(); c.set_source_rgba(0.76, 1.0, 0.56, 0.30 + 0.08 * math.sin(t * 20)); c.fill(); c.arc(ux, uy - 20, 92, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.70, 0.92, 1.0), INK, 11); oval(c, ux, uy, 260, 58); fillstroke(c, STEEL, INK, 13); [(c.arc(ux - 170 + 85 * i, uy + 8, 17, 0, 7), fillstroke(c, (GOLD, RED, ALIEN)[(i + int(t * 6)) % 3], INK, 6)) for i in range(5)]
    hand(c, 540, 1200 + 26 * math.sin(t * 2.4), 2.0, 0.12 * math.sin(t * 2), "open", "happy", t); k = pop(t, t0 + 0.3, 0.3); c.save(); c.translate(540, 1560); SC(c, k); rrect(c, -430, -130, 860, 300, 26); fillstroke(c, INK, ALIEN, 12); text(c, "ALIEN HAND", 0, 0, 128, ALIEN); text(c, "SYNDROME", 0, 118, 108, WHITE); c.restore()
    if t > m: slam(c, "REAL. AND VERY RARE.", 540, 1810, 72, t, m, -0.03)


def s_angel(c, ck, lips, t):
    t0 = ck.scene_t[ANGEL][0]; a, m = at(ck, ANGEL, 0.62), at(ck, ANGEL, 0.82); bg(c, (0.99, 0.95, 0.82), (0.92, 0.82, 0.62)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 14), t=t); x, y, s = 250, 1800, 2.7
    c.save(); c.translate(760, 1230); [(c.save(), c.rotate(i * math.pi / 8 + t * 0.2), c.move_to(0, 0), c.line_to(-44, -520), c.line_to(44, -520), c.close_path(), c.set_source_rgba(1, 0.84, 0.36, 0.28), c.fill(), c.restore()) for i in range(16)]; c.restore(); hy = 1240 + 18 * math.sin(t * 2.6); fl = 0.22 * math.sin(t * 9)
    for d in (-1, 1): c.save(); c.translate(760 + d * 100, hy + 20); c.scale(d, 1); c.rotate(-0.25 + fl); c.move_to(0, 30); c.curve_to(40, -120, 170, -150, 210, -110); c.curve_to(200, -60, 180, -50, 160, -44); c.curve_to(160, -10, 130, 4, 112, 4); c.curve_to(100, 40, 40, 60, 0, 30); c.close_path(); fillstroke(c, WHITE, INK, 11); c.restore()
    lady(c, x, y, s, t, "flat", rh=(-50, -100), look=1); reach(c, x, y, s, 760, hy, 1.8, 0.05, "open", "happy", t, -0.3); c.save(); c.translate(760, hy); c.scale(1.8, 1.8); c.save(); c.translate(0, -196); c.scale(1, 0.32); c.arc(0, 0, 62, 0, 7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(10); c.stroke(); c.restore()
    tag(c, "HER THEORY, NOT SCIENCE", 540, 740, pop(t, t0 + 0.3), 56, INK, WHITE, -0.02)
    for T_, yy, lab in ((a, 1590, "NO SMOKING"), (m, 1730, "NO SWEARING")): tag(c, lab, 715, yy, pop(t, T_), 76, WHITE, RED, 0.02 if yy < 1650 else -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.50); e = ck.times[END][1] + 0.35; bg(c, (0.24, 0.24, 0.44), (0.18, 0.17, 0.32)); cam(c, z=1.03 + 0.05 * ease_inout((t - e) / 0.3), shake=kick(t, m, 12) + kick(t, e, 24), t=t); c.arc(170, 800, 66, 0, 7); c.set_source_rgb(1, 0.95, 0.72); c.fill(); c.arc(200, 780, 58, 0, 7); c.set_source_rgb(0.24, 0.24, 0.44); c.fill()
    c.save(); c.translate(280, 1800); c.scale(2.8, 2.8); oval(c, 0, -120, 62, 130); c.set_source_rgba(1, 1, 1, 0.12); c.fill(); c.restore(); oval(c, 280, 1240, 160, 160); c.set_source_rgba(0.96, 0.96, 1, 0.16); c.fill(); rrect(c, 90, 1030, 380, 800, 60); c.set_source_rgb(0.40, 0.42, 0.66); c.fill(); character(c, "boy", 280, 1800, 2.8, "deadpan" if t < m else "shrug" if t < e else "shocked", t, 1, t % 3 < 0.1)
    c.save(); c.translate(770, 1240); c.rotate(0.04); rrect(c, -220, -430, 440, 860, 60); fillstroke(c, INK, INK, 12); rrect(c, -192, -396, 384, 792, 36); c.set_source_rgb(*WHITE); c.fill(); rrect(c, -192, -396, 384, 110, 36); c.set_source_rgb(*ROSE); c.fill(); text(c, "MY EX", 0, -318, 64, INK); text(c, "2:14 AM", 0, -230, 40, (0.55, 0.55, 0.62)); msg = "i miss u"; n = int(clamp((t - t0 - 0.4) / (at(ck, END, 0.9) - t0 - 0.4)) * len(msg)); done = t > e
    if done: k = pop(t, e, 0.2); c.save(); c.translate(20, -110); SC(c, k); rrect(c, -160, -60, 320, 120, 44); fillstroke(c, BLUE, INK, 8); text(c, msg, 0, 22, 64, WHITE); c.restore(); text(c, "Seen", 120, -4, 40, (0.45, 0.45, 0.52))
    rrect(c, -176, 270, 268, 92, 40); fillstroke(c, (0.94, 0.94, 0.97), INK, 7); text(c, "" if done else msg[:n] + ("|" if t % 0.5 < 0.25 else ""), -42, 334, 52, INK); c.arc(142, 316, 42, 0, 7); fillstroke(c, BLUE, INK, 7); c.move_to(126, 296); c.line_to(162, 316); c.line_to(126, 336); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
    q = ease_in((t - e + 0.2) / 0.2) if t > e - 0.2 else 0; hand(c, 800 + 40 * math.sin(t * 14) * (q == 0) + 110 * q, 1760 - 50 * q + 16 * abs(math.sin(t * 14)) * (q == 0), 1.1, -0.1, "point", "none", t, WHITE)
    if t > e: slam(c, "SENT.", 330, 860, 150, t, e, -0.06)
    elif t > m: tag(c, "THAT'S ALL YOU.", 285, 950, pop(t, m), 46, INK, GOLD, -0.03)


DRAW = [s_hook, s_quit, s_crime, s_cutb, s_half, s_title, s_angel, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"btn": 0.16, "popbtn": 0.22, "stamp9": 0.4, "sizz": 0.6, "zipbag": 0.5, "smack": 0.45, "snip": 0.3, "falls": 0.9, "ringg": 1.3, "servo": 1.4, "theremin": 2.6, "bigb": 0.6, "choirr": 1.8, "nono": 0.4, "typek": 1.6, "sentt": 0.7}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; m = A(HOOK, 0.48); st = (A(HOOK, 1.0) - m) / 4.2; e = ck.times[END][1] + 0.35; n0 = m - 0.25
    ev = [(0.1 + n0 * i / 4, "btn") for i in range(4)] + [(m + i * st, "popbtn") for i in range(4)]
    ev += [(A(QUIT, 0.42), "stamp9"), (S(CRIME) + 0.72, "sizz"), (A(CRIME, 0.30), "zipbag"), (A(CRIME, 0.30) + 0.67, "zipbag"), (A(CRIME, 0.69) + 0.6, "smack"), (A(CUTB, 0.60), "snip"), (A(CUTB, 0.60) + 0.1, "falls"), (S(HALF) + 0.1, "servo"), (A(HALF, 0.50), "ringg"), (S(TITLE) + 0.05, "theremin"), (A(TITLE, 0.66), "bigb"), (S(ANGEL) + 0.1, "choirr"), (A(ANGEL, 0.62), "nono"), (A(ANGEL, 0.82), "nono"), (S(END) + 0.4, "typek"), (e, "sentt")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "btn": return 0.13 * S(880) * np.exp(-t * 45)
    if kind == "popbtn": return 0.17 * S(420 + 3600 * t) * np.exp(-t * 24)
    if kind == "stamp9": return 0.22 * S(105) * np.exp(-t * 20) + 0.08 * lo(5) * np.exp(-t * 36)
    if kind == "sizz": return 0.09 * (nz - lo(4)) * np.exp(-t * 7) * 0.6
    if kind == "zipbag": return 0.07 * (nz - lo(5)) * (0.5 + 0.5 * np.sign(S(60 + 60 * t / d))) * fade * 0.7
    if kind == "smack": return 0.24 * lo(2) * np.exp(-t * 32) + 0.16 * S(170) * np.exp(-t * 20)
    if kind == "snip": return 0.12 * (S(3100) + 0.6 * S(4700)) * (np.exp(-t * 50) + (t > 0.1) * np.exp(-np.maximum(0, t - 0.1) * 45))
    if kind == "falls": return 0.11 * S(900 - 700 * t / d) * fade
    if kind == "ringg": return 0.06 * (S(1350) + S(1700)) * (0.5 + 0.5 * np.sign(S(22))) * ((t % 0.65) < 0.42)
    if kind == "servo": return 0.05 * S(220 + 90 * np.sin(2 * np.pi * 1 * t)) * fade + 0.02 * lo(10) * fade
    if kind == "theremin": return 0.075 * S(520 + 170 * np.sin(2 * np.pi * 0.55 * t) + 14 * np.sin(2 * np.pi * 6.5 * t)) * np.minimum(1, t * 5) * np.minimum(1, (d - t) * 2)
    if kind == "bigb": return 0.24 * S(75 - 25 * t / d) * np.exp(-t * 6) + 0.06 * lo(12) * np.exp(-t * 12)
    if kind == "choirr": return 0.024 * sum(S(f + 3 * np.sin(2 * np.pi * 5 * t)) for f in (523, 659, 784, 1047)) * fade
    if kind == "nono": return 0.10 * S(np.where(t < 0.18, 520, 390)) * np.minimum(1, (d - t) * 9) * ((t % 0.2) < 0.15)
    if kind == "typek": q = t % 0.19; return 0.13 * lo(3) * np.exp(-q * 110)
    return 0.12 * S(500 + 900 * t / d) * np.exp(-t * 5)
