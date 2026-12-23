"""139 "You're basically one of these": hand-animated Reel. An inflatable tube man explains pressure. Nothing anatomical is drawn."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.clarity import brain
from films.angler import tag
from films.iceberg import speech

# beats (briefs/139_tube_man.json)
HOOK, HOW, NOBONE, JUST, ORDER, WEIRD, RELAX, GATES, EXIT, UP, STRESS, SHUT, NORMAL, SEE, YELL = range(15)
SHOTS = [HOOK, NOBONE, ORDER, WEIRD, EXIT, UP, STRESS, NORMAL]
SKY, LOT, TUBE, TUBE2, HAIR, FLESH, FLESH2, CELL = (0.62, 0.85, 0.96), (0.56, 0.58, 0.63), (0.22, 0.56, 0.90), (0.15, 0.42, 0.74), (1.0, 0.82, 0.25), (0.96, 0.72, 0.68), (0.80, 0.42, 0.46), (0.90, 0.24, 0.26)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def spine(x, y, L, p, t, n=30):
    """Points of the tube from the fan up. p = air pressure: 0 a heap, 1 dancing."""
    q = clamp(p); pts = [(x, y)]; ang = [0.0]; px, py = x, y
    for i in range(1, n + 1):
        u = i / n; limp = 3.0 * (1 - q) ** 1.4 * clamp((u - 0.05 - 0.55 * q) * 3.2); a = limp + q * (0.42 * math.sin(t * 5.2 - u * 3.4) * u + 0.26 * math.sin(t * 8.7 - u * 6) * u)
        px += L / n * math.sin(a); py = min(y + 6, py - L / n * math.cos(a) * (0.35 + 0.65 * q)); pts.append((px, py)); ang.append(a)
    return pts, ang


def limb(c, pts, w, col):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for k, e in ((INK, 20), (col, 0)): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*k); c.set_line_width(w + e); c.stroke()


def tube(c, x, y, s, t, p=1.0, mood="happy", look=(0, 0)):
    """The tube man on his fan. (x, y) = ground point."""
    L = 800 * s; w = 128 * s * (0.62 + 0.38 * clamp(p)); base = y - 96 * s; pts, ang = spine(x, base, L, p, t); q = clamp(p)
    m = 19; ax, ay = pts[m]; an = ang[m]
    for d in (-1, 1):                                                      # long floppy arms
        A = [(ax, ay)]; a = an + d * (1.15 * q + 1.9 * (1 - q)) + 0.7 * q * math.sin(t * 9 + d); X, Y = ax, ay
        for i in range(12): a2 = a + q * 0.9 * math.sin(t * 11 - i * 0.55 + d * 1.3) + (1 - q) * d * 0.10 * i; X += 25 * s * math.sin(a2); Y = min(y + 2, Y - 25 * s * math.cos(a2)); A.append((X, Y))
        limb(c, A, 46 * s * (0.6 + 0.4 * q), TUBE); hx, hy = A[-1]
        for f in (-0.5, 0, 0.5): c.move_to(hx, hy); c.line_to(hx + 34 * s * math.sin(a2 + f), min(y + 2, hy - 34 * s * math.cos(a2 + f))); stroke(c, HAIR, 11 * s)
    limb(c, pts, w, TUBE)
    for i in (7, 12):                                                      # stripes
        a = ang[i]; X, Y = pts[i]; c.move_to(X - w * 0.5 * math.cos(a), Y - w * 0.5 * math.sin(a)); c.line_to(X + w * 0.5 * math.cos(a), Y + w * 0.5 * math.sin(a)); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*HAIR); c.set_line_width(24 * s); c.stroke()
    tx, ty = pts[-1]; a = ang[-1]
    for i in range(7): f = (i - 3) * 0.33 + 0.25 * q * math.sin(t * 13 + i); c.move_to(tx + 0.42 * w * math.sin(a + f), ty - 0.42 * w * math.cos(a + f)); c.line_to(tx + (0.42 * w + 70 * s) * math.sin(a + f * 1.2), min(y + 4, ty - (0.42 * w + 70 * s) * math.cos(a + f * 1.2))); stroke(c, INK, 24 * s); c.move_to(tx + 0.42 * w * math.sin(a + f), ty - 0.42 * w * math.cos(a + f)); c.line_to(tx + (0.42 * w + 66 * s) * math.sin(a + f * 1.2), min(y + 4, ty - (0.42 * w + 66 * s) * math.cos(a + f * 1.2))); stroke(c, HAIR, 13 * s)
    fx, fy = pts[-4]; fa = ang[-4]; c.save(); c.translate(fx, fy); c.rotate(fa if q > 0.5 else min(fa, 1.7)); c.scale(s, s)
    for d in (-1, 1):
        c.arc(d * 27, -12, 21, 0, 7); fillstroke(c, WHITE, INK, 6)
        if mood == "dead": c.move_to(d * 27 - 12, -12); c.line_to(d * 27 + 12, -12); stroke(c, INK, 7)
        else: c.arc(d * 27 + 7 * look[0], -12 + 7 * look[1], 9, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "happy": c.arc(0, 26, 32, 0.02 * math.pi, 0.98 * math.pi); c.close_path(); fillstroke(c, (0.45, 0.08, 0.12), INK, 6)
    elif mood == "shock": c.arc(0, 38, 15, 0, 7); fillstroke(c, (0.45, 0.08, 0.12), INK, 6)
    else: c.arc(0, 56, 22, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 7)
    c.restore(); rrect(c, x - 104 * s, y - 118 * s, 208 * s, 118 * s, 16 * s); fillstroke(c, RED, INK, 10 * s); c.arc(x, y - 60 * s, 41 * s, 0, 7); fillstroke(c, (0.20, 0.20, 0.25), INK, 7 * s)
    for i in range(3): b = t * 24 * q + i * math.pi / 3; c.move_to(x - 33 * s * math.cos(b), y - 60 * s - 33 * s * math.sin(b)); c.line_to(x + 33 * s * math.cos(b), y - 60 * s + 33 * s * math.sin(b))
    stroke(c, (0.80, 0.84, 0.90), 9 * s)


def cell(c, x, y, s, t, i=0, mood="happy", legs=True):
    """Red blood cell in a hurry."""
    if legs:
        for d in (0, math.pi): c.move_to(x, y + 0.6 * s); c.line_to(x + 0.5 * s * math.sin(t * 17 + i + d), y + 1.35 * s - 0.2 * s * max(0, math.cos(t * 17 + i + d))); stroke(c, INK, 0.17 * s)
    c.save(); c.translate(x, y); c.scale(1.12, 0.92); c.arc(0, 0, s, 0, 7); c.restore(); fillstroke(c, CELL, INK, 0.16 * s); c.save(); c.translate(x, y); c.scale(1.12, 0.85); c.arc(0, 0, 0.62 * s, 0, 7); c.restore(); c.set_source_rgb(0.80, 0.16, 0.20); c.fill()
    for d in (-1, 1): c.arc(x + d * 0.30 * s, y - 0.12 * s, 0.17 * s, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(x + d * 0.30 * s + 0.05 * s, y - 0.12 * s, 0.09 * s, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "happy": c.arc(x, y + 0.18 * s, 0.24 * s, 0.05 * math.pi, 0.95 * math.pi)
    else: c.arc(x, y + 0.46 * s, 0.20 * s, 1.15 * math.pi, 1.85 * math.pi)
    stroke(c, INK, 0.10 * s)


def guard(c, x, y, s, t, calm, d):
    """Muscle on the door. calm 0 = flexing, 1 = in a deck chair."""
    c.save(); c.translate(x, y); c.scale(s * d, s); k = ease_inout(calm); j = 3 * math.sin(t * 40) * (1 - k); dy = 70 * k
    if k > 0.4: c.move_to(-110, 0); c.line_to(70, -150); c.move_to(-60, -150); c.line_to(90, 0); stroke(c, INK, 13); c.move_to(-126, -190); c.line_to(-50, -96); c.line_to(100, -78); stroke(c, HAIR, 24)
    for e in (-1, 1): c.move_to(e * 34, -120 + dy); c.line_to(e * (40 + 60 * k * (e > 0)), 0 if k < 0.5 else -70 + 20 * e); stroke(c, INK, 20)
    c.save(); c.translate(j, -210 + dy); c.rotate(-0.22 * k); c.save(); c.scale(1.05 + 0.12 * k, 1.0 - 0.14 * k); c.arc(0, 0, 104, 0, 7); c.restore(); fillstroke(c, (0.88, 0.45, 0.45), INK, 10)
    for i in (-1, 0, 1): c.move_to(-70, 50 + 16 * i); c.curve_to(-20, 66 + 16 * i, 20, 66 + 16 * i, 70, 50 + 16 * i)
    stroke(c, (0.72, 0.30, 0.34), 6)
    for e in (-1, 1):
        if k < 0.5: c.move_to(e * 96, -8); c.line_to(e * 150, -30); c.line_to(e * 122, -100); stroke(c, INK, 30); c.move_to(e * 96, -8); c.line_to(e * 150, -30); c.line_to(e * 122, -100); stroke(c, (0.88, 0.45, 0.45), 15); c.arc(e * 134, -62, 22, 0, 7); fillstroke(c, (0.88, 0.45, 0.45), INK, 7)
        else: c.move_to(e * 92, -10); c.line_to(e * 66, -92); stroke(c, INK, 26); c.move_to(e * 92, -10); c.line_to(e * 66, -92); stroke(c, (0.88, 0.45, 0.45), 12)
        if k < 0.5: c.arc(e * 32, -28, 15, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(e * 32, -26, 6, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(e * 12, -46); c.line_to(e * 54, -62); stroke(c, INK, 9)
        else: rrect(c, e * 32 - 26, -46, 52, 34, 10); c.set_source_rgb(0.08, 0.08, 0.10); c.fill()
    if k < 0.5: c.move_to(-28, 20); c.line_to(28, 20); stroke(c, INK, 8)
    else: c.move_to(-34, -32); c.line_to(34, -32); stroke(c, (0.08, 0.08, 0.10), 8); c.arc(0, 2, 26, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 8)
    c.restore(); c.restore()


def lot(c, t):
    """The used-car lot."""
    bg(c, SKY, LOT, False)


def lot_bits(c, t):
    for i in range(3): x = (i * 520 + t * 24) % 1800 - 340; [c.arc(x + a, 760 + 70 * i + b, r, 0, 7) or c.set_source_rgba(1, 1, 1, 0.9) or c.fill() for a, b, r in ((-58, 8, 38), (0, -10, 54), (60, 8, 40))]
    c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 9)
    for i in range(17): x = -200 + 90 * i; y = 690 + 34 * math.sin(math.pi * ((i % 6) / 6)); c.move_to(x, y); c.line_to(x + 62, y); c.line_to(x + 31, y + 62 + 5 * math.sin(t * 7 + i)); c.close_path(); fillstroke(c, (RED, HAIR, WHITE, (0.35, 0.75, 0.45))[i % 4], INK, 6)
    for x in range(-700, 2100, 260): c.move_to(x, 1920); c.line_to(x + 60, GROUND + 20); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(12); c.stroke()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    h0 = ck.at([HOW, 0]); hit = ck.times[HOW][1] - 0.5; lot(c, t); cam(c, z=1.03 + 0.07 * clamp(t / 5) + 0.05 * ease_out((t - hit) / 0.2), x=CX + 10, shake=kick(t, hit, 20), t=t); lot_bits(c, t); tube(c, 640, 1760, 1.0, t, 1.0, "happy", (-0.6, 0.2)); character(c, "boy", 190, 1790, 2.0, "think" if t < h0 else "shocked", t, 1, t % 2.8 < 0.1)
    tag(c, "YOU", 215, 1200, ease_back((t + 0.25) / 0.3), 66, INK, GOLD, -0.05); c.move_to(330, 1185); c.line_to(455, 1150); stroke(c, INK, 20); c.move_to(330, 1185); c.line_to(455, 1150); stroke(c, WHITE, 9); c.move_to(425, 1132); c.line_to(458, 1149); c.line_to(434, 1178); stroke(c, WHITE, 9)


def s_none(c, ck, lips, t):
    t0, j0 = ck.scene_t[SHOTS.index(NOBONE)][0], ck.at([JUST, 0]); u = t - t0; d = ck.times[NOBONE]; h = [d[0] + (d[1] - d[0]) * k for k in (0.12, 0.55)]; lot(c, t); cam(c, z=1.04, shake=kick(t, h[0] + 0.3, 12) + kick(t, h[1] + 0.3, 12) + kick(t, j0 + 0.15, 20), t=t); lot_bits(c, t); tube(c, 290, 1770, 0.98, t, 1.0, "happy", (0.8, 0))
    for i, (lab, a) in enumerate((("BONE", h[0]), ("LIFTING MUSCLE", h[1]))):
        y = 1010 + 170 * i; k = ease_back((t - a) / 0.25) if t > a else 0; tag(c, lab, 785, y, k, 48 if i else 78)
        if t > a + 0.25: q = ease_out((t - a - 0.25) / 0.12); w = 215 if i else 150; c.move_to(785 - w, y + 22); c.line_to(785 - w + 2 * w * q, y - 24); stroke(c, RED, 17)
    if t > j0:                                                             # the gauge
        k = ease_back((t - j0) / 0.3); c.save(); c.translate(780, 1480); SC(c, k); c.arc(0, 0, 178, 0, 7); fillstroke(c, WHITE, INK, 13); c.arc(0, 0, 142, 0.80 * math.pi, 1.85 * math.pi); c.set_source_rgb(0.40, 0.76, 0.46); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke(); c.arc(0, 0, 142, 1.85 * math.pi, 2.2 * math.pi); c.set_source_rgb(*RED); c.set_line_width(26); c.stroke()
        a = 0.8 * math.pi + 1.15 * math.pi * ease_back((t - j0 - 0.1) / 0.6) + 0.05 * math.sin(t * 31); c.move_to(0, 0); c.line_to(112 * math.cos(a), 112 * math.sin(a)); stroke(c, INK, 15); c.arc(0, 0, 19, 0, 7); fillstroke(c, RED, INK, 7); text(c, "PRESSURE", 0, 100, 44, INK); c.restore()


def s_order(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(ORDER)]; hit = ck.times[ORDER][1] - 0.35; u = t - t0; bg(c, (0.24, 0.26, 0.42), (0.17, 0.18, 0.31), False); cam(c, z=1.0 + 0.08 * ease_inout(u / 2), shake=kick(t, hit, 28), t=t); on = t > hit
    rrect(c, 120, 690, 840, 330, 24); fillstroke(c, (0.08, 0.10, 0.18), INK, 13); rrect(c, 146, 716, 788, 278, 14); fillstroke(c, (0.10, 0.42, 0.26) if on else (0.12, 0.20, 0.36), INK, 6); text(c, "LAUNCH!" if on else "STAND BY", 540, 900, 134, WHITE if on else (0.55, 0.65, 0.85))
    rrect(c, -40, 1500, 1160, 460, 20); fillstroke(c, (0.48, 0.52, 0.64), INK, 13)
    for i in range(14): c.arc(90 + 72 * i, 1840 + 40 * (i % 2), 19, 0, 7); fillstroke(c, (RED, HAIR, (0.4, 0.85, 0.5), WHITE)[(i + int(t * 6)) % 4], INK, 6)
    dn = ease_in((t - hit + 0.16) / 0.16) * (1 - 0.6 * ease_out((t - hit) / 0.3)) if t > hit - 0.16 else 0; bx, by = 720, 1590
    c.save(); c.translate(bx, by + 70); c.scale(1.5, 0.5); c.arc(0, 0, 122, 0, 7); c.restore(); fillstroke(c, (0.25, 0.26, 0.34), INK, 10); yy = by + 42 * dn; c.rectangle(bx - 130, yy, 260, 64 - 42 * dn); fillstroke(c, (0.70, 0.12, 0.14), INK, 9); c.save(); c.translate(bx, yy); c.scale(1.5, 0.52); c.arc(0, 0, 87, 0, 7); c.restore(); fillstroke(c, RED, INK, 10); text(c, "GO", bx, yy + 24, 66, WHITE)
    lift = 60 * abs(math.sin(u * 5)) * (t < hit - 0.2); brain(c, 400, 1300, 200, 0.35, t, (0.7, 0.6)); x1, y1 = bx - 40, yy - 40 - 230 * (1 - clamp(dn * 1.3 + 0.0)) * (t < hit) - lift * 0.3
    c.move_to(560, 1350); c.curve_to(620, 1230, 690, 1240, x1, y1 - 10); stroke(c, INK, 22); c.arc(x1, y1, 32, 0, 7); fillstroke(c, WHITE, INK, 10); burst(c, bx, yy, (t - hit) / 0.4, 150, 330, 14, GOLD, 13)


def s_relax(c, ck, lips, t):
    t0, r0, g0 = ck.scene_t[SHOTS.index(WEIRD)][0], ck.at([RELAX, 0]), ck.at([GATES, 0]); rel = ck.times[RELAX][1] - 0.55; calm = clamp((t - rel) / 0.45); op = ease_inout((t - g0 + 0.1) / 0.5); bg(c, FLESH, FLESH2, False); cam(c, z=1.0 + 0.05 * ease_inout((t - t0) / 5) , shake=5 * (t < rel) * 0.4 + kick(t, rel, 22) + 6 * (t > g0 + 0.3), t=t)
    for i in range(6): c.save(); c.translate(120 + 190 * i, 720 + 60 * (i % 2)); c.scale(1.3, 0.8); c.arc(0, 0, 70, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, 0.16); c.fill()
    gx, gw, gy = 540, 230, 980; c.rectangle(gx - gw, gy, 2 * gw, 1560 - gy + 40); fillstroke(c, (0.42, 0.10, 0.16), INK, 14)
    if op > 0.05:                                                          # in they come, towards us
        L = sorted([((t * 0.95 + i * 0.137) % 1, i) for i in range(16)]); [cell(c, gx + (i * 97 % 300 - 150) * (0.5 + 2.6 * q * q), 1300 + 560 * q * q, 34 + 95 * q * q, t, i) for q, i in L if t - g0 > 0.1 + 0.4 * q]
    for d in (-1, 1): w = gw * (1 - 0.92 * op); x = gx + (d * gw - w if d > 0 else -gw); c.save(); c.rectangle(gx - gw, gy, 2 * gw, 1560 - gy + 40); c.clip(); c.rectangle(x, gy, w, 1560 - gy + 40); fillstroke(c, (0.60, 0.64, 0.72), INK, 11); [c.rectangle(x, gy + 90 + 170 * i, w, 26) or fillstroke(c, (0.42, 0.46, 0.55), INK, 6) for i in range(3)]; c.restore()
    rrect(c, gx - gw - 30, gy - 80, 2 * gw + 60, 100, 16); fillstroke(c, (0.42, 0.46, 0.55), INK, 11); text(c, "BLOOD ONLY", gx, gy - 8, 64, WHITE)
    for d in (-1, 1): guard(c, gx + d * 372, 1640, 1.0, t + d, calm, -d)
    if t < rel and t > r0 - 0.9: tag(c, "FLEX", 540, 850 - 60, ease_back((t - r0 + 0.9) / 0.25), 1) if False else None
    slam(c, "RELAX", 540, 780, 130, t, rel, r=-0.05, col=(0.16, 0.48, 0.30))


def s_exit(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(EXIT)]; u = t - t0; D = ck.times[EXIT]; hit = D[0] + (D[1] - D[0]) * 0.48; q = ease_inout((t - t0 - 0.3) / max(0.3, hit - t0 - 0.3)); bg(c, FLESH, FLESH2, False); cam(c, z=1.03, shake=3 + kick(t, hit, 28), t=t); r = random.Random(4); dx = 830
    c.rectangle(-300, 800, 1700, 1000); c.set_source_rgb(0.99, 0.84, 0.80); c.fill()
    for i in range(20): x = 70 + (i % 5) * 150 + 30 * (i // 5 % 2); y = 960 + 185 * (i // 5); sw = 1 + 0.35 * q; j = 5 * math.sin(t * 9 + i * 2); cell(c, x * (0.92 + 0.08 * q) + j, y + j, 54 * sw, t, i, "happy" if t < hit else "sad", False)
    gap = 290 * (1 - q) + 12; c.rectangle(dx - 30, 800, 700, 1000); fillstroke(c, FLESH2, INK, 13); c.rectangle(dx - 40, 1300 - gap / 2, 720, gap); c.set_source_rgb(0.42, 0.10, 0.16); c.fill()
    for s_ in (-1, 1): c.move_to(dx - 30, 1300 + s_ * 520); c.curve_to(dx - 140 * q - 30, 1300 + s_ * 300, dx - 60 * q - 30, 1300 + s_ * (gap / 2 + 30), dx - 26, 1300 + s_ * gap / 2); c.line_to(1500, 1300 + s_ * gap / 2); c.line_to(1500, 1300 + s_ * 520); c.close_path(); fillstroke(c, (0.88, 0.50, 0.54), INK, 12)
    c.save(); c.translate(900, 960); c.rotate(0.05 * math.sin(t * 3)); rrect(c, -125, -56, 250, 112, 14); fillstroke(c, (0.20, 0.58, 0.34) if t < hit else RED, INK, 10); text(c, "EXIT" if t < hit else "SHUT", 0, 30, 84, WHITE); c.restore()
    for y in (690, 1790): rrect(c, -300, y, 1700, 116 if y < 1000 else 400, 40); fillstroke(c, FLESH2, INK, 13)
    slam(c, "TRAPPED", 400, 1290, 138, t, D[1] - 0.45, r=-0.07)


def s_up(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(UP)]; u = t - t0; p = ease_back((u - 0.25) / 0.6) if u > 0.25 else 0; lot(c, t); cam(c, z=1.02, y=CY + 20, shake=kick(t, t0 + 0.75, 26), t=t)
    for i in range(12): a = i * math.pi / 6 + t * 0.4; c.move_to(CX, 1250); c.line_to(CX + 1800 * math.cos(a), 1250 + 1800 * math.sin(a)); c.line_to(CX + 1800 * math.cos(a + 0.26), 1250 + 1800 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.22 * p); c.fill()
    lot_bits(c, t); tube(c, 540, 1770, 1.04, t, min(1, p), "happy" if u > 0.4 else "dead"); r = random.Random(8)
    for i in range(40 if u > 0.7 else 0): x, v = r.uniform(-40, 1160), r.uniform(700, 1300); y = 560 - r.uniform(0, 600) + v * (u - 0.7); c.save(); c.translate(x + 24 * math.sin(t * 5 + i), y); c.rotate(t * 6 + i); c.rectangle(-13, -7, 26, 14); c.set_source_rgb(*(RED, HAIR, WHITE, PINK)[i % 4]); c.fill(); c.restore()


def s_stress(c, ck, lips, t):
    t0, s0 = ck.scene_t[SHOTS.index(STRESS)][0], ck.at([SHUT, 0]); hit = s0 + 0.45; u = t - t0; p = 1 - ease_in((t - hit) / 0.6); lot(c, t); k = ease_back((u - 0.35) / 0.3) if u > 0.35 else 0; cam(c, z=1.03, shake=5 * (0.35 < u < 0.9) + kick(t, hit, 24) + kick(t, hit + 0.6, 22), t=t); lot_bits(c, t); g = clamp((t - hit) / 0.5); c.set_source_rgba(0.25, 0.28, 0.42, 0.42 * g); c.paint()
    tube(c, 330, 1770, 0.99, t, p, "happy" if u < 0.55 else "shock" if t < hit + 0.45 else "sad", (0.9, 0)); puff(c, 420, 1740, (t - hit - 0.5) / 0.7, 1.7, 11, 2)
    if k > 0:                                                              # the text nobody wants
        c.save(); c.translate(800, 1190); c.rotate(0.05 + 0.05 * math.sin(t * 50) * (u < 1.0)); SC(c, k); rrect(c, -195, -330, 390, 660, 46); fillstroke(c, (0.14, 0.14, 0.18), INK, 12); rrect(c, -172, -296, 344, 592, 24); fillstroke(c, (0.96, 0.97, 1.0), INK, 5); text(c, "BOSS", 0, -228, 52, INK); c.move_to(-172, -200); c.line_to(172, -200); stroke(c, (0.8, 0.8, 0.86), 5)
        rrect(c, -152, -170, 290, 190, 30); c.set_source_rgb(0.86, 0.87, 0.90); c.fill(); text(c, "WE NEED", -8, -92, 58); text(c, "TO TALK.", -8, -22, 58); c.restore()
    slam(c, "ADRENALINE", 540, 1540 - 760, 112, t, hit - 0.05, r=-0.05)


def s_end(c, ck, lips, t):
    t0, s0, y0 = ck.scene_t[SHOTS.index(NORMAL)][0], ck.at([SEE, 0]), ck.at([YELL, 0]); u = t - t0; hit = ck.times[YELL][1] - 0.3; lot(c, t); q = ease_inout((t - y0 + 0.2) / 0.4); cam(c, z=1.03 + 0.07 * q, x=CX + 20 * q, y=CY + 40 * q, shake=6 * (t > y0) * (math.sin(t * 9) > 0), t=t); lot_bits(c, t)
    tube(c, 450, 1770, 0.95, t, 0.05 + 0.03 * math.sin(t * 3), "sad" if t < y0 else "dead", (-0.8, -0.4))
    if t < y0 + 0.1: doc(c, 175, 2.0, "deadpan" if t < s0 else "point", t, lips, y=1790); tag(c, "NORMAL", 660, 1080, ease_back((u - 0.5) / 0.25) * (t < s0), 100, (0.16, 0.48, 0.30), r=-0.04) if u > 0.5 else None; tag(c, "SEE A DOCTOR", 670, 1080, ease_back((t - s0 - 0.35) / 0.25) if t > s0 + 0.35 else 0, 76, RED, r=-0.03)
    else: character(c, "boy", 175 + 5 * math.sin(t * 40), 1790, 2.0, "shocked", t, 1, False); speech(c, 520, 1020, "HURRY UP!", ease_back((t - y0 - 0.1) / 0.2) * (1 + 0.04 * math.sin(t * 30)), (-215, 190), 104, RED)


DRAW = [s_hook, s_none, s_order, s_relax, s_exit, s_up, s_stress, s_end]
CUT = {5}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"fan": 2.4, "flap": 0.12, "button": 0.3, "gate": 0.7, "feet": 1.8, "squeeze": 0.7, "inflate": 0.8, "deflate": 1.3, "buzz": 0.6, "trumpet": 0.7}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; n0, n1 = ck.times[NOBONE]; e0, e1 = ck.times[EXIT]; hit = at(SHUT, 0.45)
    ev = [(0.0, "fan"), (n0 + (n1 - n0) * 0.12 + 0.25, "pop"), (n0 + (n1 - n0) * 0.55 + 0.25, "pop"), (at(JUST, 0.1), "ding"), (E(ORDER) - 0.35, "button"), (E(RELAX) - 0.55, "boing"), (at(GATES, -0.1), "gate"), (at(GATES, 0.3), "feet"), (S(EXIT) + 0.3, "squeeze"), (E(EXIT) - 0.42, "thud"), (S(UP) + 0.25, "inflate"), (S(UP) + 0.85, "trumpet"), (S(STRESS) + 0.35, "buzz"), (hit - 0.05, "thud"), (hit + 0.1, "deflate"), (at(SEE, 0.35), "ding")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "fan": return (0.10 * lo(12) + 0.03 * S(95)) * np.minimum(1, (d - t) * 1.5) * (0.8 + 0.2 * S(11))
    if kind == "button": return 0.25 * S(150) * np.exp(-t * 26) + 0.12 * lo(3) * np.exp(-t * 60) + 0.06 * S(880) * (t > 0.08) * np.exp(-t * 9)
    if kind == "gate": return 0.14 * lo(10) * fade + 0.08 * S(70 + 30 * t) * fade * (0.6 + 0.4 * S(19))
    if kind == "feet": return 0.16 * lo(6) * np.exp(-((t * 17) % 1) * 7) * np.minimum(1, (d - t) * 3)
    if kind == "squeeze": return 0.10 * S(420 - 260 * t / d + 25 * S(21)) * fade
    if kind == "inflate": return 0.20 * lo(5) * np.minimum(1, t * 6) * np.exp(-np.maximum(0, t - 0.5) * 9) + 0.08 * S(160 + 520 * t / d) * fade
    if kind == "deflate": return 0.13 * (S(330 - 190 * t / d + 22 * S(27))) * np.minimum(1, t * 20) * (1 - t / d) * (0.6 + 0.4 * S(33)) + 0.05 * lo(3) * (1 - t / d)
    if kind == "buzz": return 0.12 * S(155) * (((t % 0.3) < 0.2)) * (0.6 + 0.4 * S(38))
    if kind == "trumpet": f = np.where(t < 0.14, 523, np.where(t < 0.28, 659, 784)); return 0.05 * np.sign(S(f)) * np.exp(-np.maximum(0, t - 0.3) * 6)
    return 0.1 * lo(4) * fade
