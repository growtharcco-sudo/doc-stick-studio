"""130 "Allergic to sperm": hand-animated Reel told as a police case. Suspect: a sperm. Culprit: a protein. Witness: a dog."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER

# beats (briefs/130_allergic_to_sperm.json)
HOOK, KIND, WRONG, NOT, PROT, PANIC, ITCH, BURN, HIVES, TIME, WEIRD, DOGS, BOTH, MIS, CHECK, HIM, HIS = range(17)
SHOTS = [HOOK, NOT, PANIC, ITCH, WEIRD, DOGS, BOTH, MIS, HIM]
WATER, DEEP, PURPLE, BROWN = (0.62, 0.84, 0.93), (0.36, 0.62, 0.80), (0.62, 0.42, 0.80), (0.72, 0.50, 0.32)


# ------------------------------------------------------------------ models
def ball(r, col, at=(0, 0, 0), sx=1.0, nu=28, nv=16):
    m = T.Mesh(); at = np.array(at, float)
    p = lambda i, j: at + r * np.array([sx * math.sin(math.pi * j / nv) * math.cos(2 * math.pi * i / nu), -math.cos(math.pi * j / nv), math.sin(math.pi * j / nv) * math.sin(2 * math.pi * i / nu)])
    for i in range(nu):
        for j in range(nv): m.add([p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1)], col, at)
    return m


HEAD = ball(1.0, (0.93, 0.96, 1.0), sx=0.86)


def _protein():
    r = random.Random(11); m = ball(0.62, PURPLE, nu=18, nv=10); g = math.pi * (3 - math.sqrt(5))
    for i in range(15):
        y = 1 - 2 * (i + 0.5) / 15; q = math.sqrt(1 - y * y); a = g * i
        m = m + ball(r.uniform(0.32, 0.44), PURPLE if i % 3 else (0.80, 0.56, 0.90), (0.66 * q * math.cos(a), 0.66 * y, 0.66 * q * math.sin(a)), nu=12, nv=8)
    return m


PROTEIN = _protein()


def swimmer(c, x, y, s, t, ang=0.0, ry=0.0, look=(0, 0), mood="ok"):
    """Sperm character; the tail trails away at angle `ang` (0 = to the left, pi/2 = hanging down)."""
    dx, dy = -math.cos(ang), math.sin(ang); pts = []
    for i in range(26):
        u = i / 25; d = s * (0.75 + 3.0 * u); w = s * 0.42 * u * math.sin(t * 11 - u * 9); pts.append((x + dx * d - dy * w, y + dy * d + dx * w))
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, ex in ((INK, 14), ((0.93, 0.96, 1.0), 0)):
        for i in range(25): c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.set_source_rgb(*col); c.set_line_width(s * (0.42 - 0.32 * i / 25) + ex); c.stroke()
    T.draw(c, HEAD, x, y, s, T.rot(0.1, ry), outline=14); k = math.sin(ry); ex = x + 0.62 * s * k; e = s / 46
    if abs(k) < 0.75: eyes(c, ex, y - 0.12 * s, t, look, s=e)
    else: c.arc(ex, y - 0.12 * s, 15 * e, 0, 7); fillstroke(c, WHITE, INK, 4); c.arc(ex + 5 * e * k, y - 0.10 * s, 6 * e, 0, 7); c.set_source_rgb(*INK); c.fill()
    my = y + 0.42 * s
    if mood == "sad": c.arc(ex, my + 0.16 * s, 0.20 * s, math.pi * 1.15, math.pi * 1.85)
    else: c.arc(ex, my - 0.12 * s, 0.24 * s, math.pi * 0.15, math.pi * 0.85)
    stroke(c, INK, 0.07 * s)


def protein(c, x, y, s, t, ry=0.0, hat=True, look=(0.6, 0), dog=False, scared=False):
    if dog:
        for d in (-1, 1): c.save(); c.translate(x + d * 0.82 * s, y - 0.62 * s); c.rotate(d * (-0.35 + 0.07 * math.sin(t * 6))); c.scale(1, 1.9); c.arc(0, 0.18 * s, 0.26 * s, 0, 7); c.restore(); fillstroke(c, BROWN, INK, 9)
    T.draw(c, PROTEIN, x, y, s, T.rot(0.15, ry), outline=14); eyes(c, x, y - 0.12 * s, t, look, s=s / 62 * (1.25 if scared else 1))
    if not scared:
        for d in (-1, 1): c.move_to(x + d * 0.10 * s, y - 0.30 * s); c.line_to(x + d * 0.52 * s, y - 0.46 * s)
        stroke(c, INK, 0.09 * s)
    if dog:
        c.arc(x, y + 0.20 * s, 0.13 * s, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(x - 0.10 * s, y + 0.42 * s); c.curve_to(x - 0.12 * s, y + 0.85 * s, x + 0.16 * s, y + 0.85 * s, x + 0.12 * s, y + 0.42 * s); c.close_path(); fillstroke(c, (0.96, 0.50, 0.56), INK, 6)
    elif scared: c.save(); c.translate(x, y + 0.42 * s); c.scale(1, 0.8); c.arc(0, 0, 0.19 * s, 0, 7); c.restore(); fillstroke(c, (0.35, 0.10, 0.15), INK, 6)
    else: c.move_to(x - 0.2 * s, y + 0.38 * s); c.curve_to(x, y + 0.50 * s, x + 0.2 * s, y + 0.40 * s, x + 0.28 * s, y + 0.26 * s); stroke(c, INK, 0.08 * s)
    if hat:
        c.save(); c.translate(x, y - 0.86 * s); c.rotate(-0.10); c.scale(s, s); c.move_to(-0.50, 0); c.line_to(-0.42, -0.48); c.curve_to(-0.2, -0.60, -0.1, -0.44, 0, -0.46); c.curve_to(0.1, -0.44, 0.2, -0.60, 0.42, -0.48); c.line_to(0.50, 0); c.close_path(); fillstroke(c, (0.25, 0.23, 0.30), INK, 0.06)
        c.rectangle(-0.49, -0.15, 0.98, 0.14); c.set_source_rgb(*RED); c.fill(); rrect(c, -0.88, -0.05, 1.76, 0.15, 0.07); fillstroke(c, (0.25, 0.23, 0.30), INK, 0.06); c.restore()


def cop(c, x, y, s, t, seed=0, look=(1, 0)):
    """Immune cell on duty: wobbly white blob, police cap, legs."""
    st = t * 14 + seed * 2
    for d in (0, math.pi): c.move_to(x, y + 0.7 * s); c.line_to(x + 0.55 * s * math.sin(st + d), y + 1.55 * s - 0.18 * s * max(0, math.cos(st + d))); stroke(c, INK, 11)
    c.move_to(x + 0.8 * s, y); c.line_to(x + 1.35 * s, y - 0.2 * s + 0.1 * s * math.sin(st)); stroke(c, INK, 11)
    for i in range(40): a = 2 * math.pi * i / 40; r = s * (1 + 0.07 * math.sin(6 * a + t * 7 + seed)); c.line_to(x + r * math.cos(a), y + r * math.sin(a))
    c.close_path(); fillstroke(c, (0.97, 0.97, 1.0), INK, 9); eyes(c, x + 0.25 * s, y - 0.05 * s, t + seed, look, s=s / 60)
    c.move_to(x - 0.1 * s, y + 0.46 * s); c.line_to(x + 0.5 * s, y + 0.40 * s); stroke(c, INK, 8)
    c.save(); c.translate(x + 0.05 * s, y - 0.74 * s); c.rotate(0.08); c.scale(s, s); c.move_to(-0.62, 0.06); c.curve_to(-0.95, -0.50, 0.85, -0.62, 0.66, 0.06); c.close_path(); fillstroke(c, (0.16, 0.28, 0.58), INK, 0.08); rrect(c, 0.1, -0.02, 0.85, 0.15, 0.07); fillstroke(c, (0.10, 0.12, 0.20), INK, 0.06); c.arc(0.12, -0.24, 0.10, 0, 7); fillstroke(c, GOLD, INK, 0.04); c.restore()


def dog(c, x, y, s, t, wag=1.0, blown=0.0, happy=True):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.25 * blown); w = math.sin(t * 16) * 0.5 * wag
    c.save(); c.translate(120, -150); c.rotate(w); c.move_to(0, 0); c.curve_to(30, -20, 50, -60, 46, -100); stroke(c, INK, 36); c.move_to(0, 0); c.curve_to(30, -20, 50, -60, 46, -100); stroke(c, BROWN, 22); c.restore()
    for lx in (-70, -35, 75, 108): rrect(c, lx - 15, -90, 30, 90, 12); fillstroke(c, BROWN, INK, 7)
    rrect(c, -100, -190, 240, 120, 56); fillstroke(c, BROWN, INK, 8); c.save(); c.translate(-105, -225 + 4 * math.sin(t * 8))
    c.arc(0, 0, 74, 0, 7); fillstroke(c, BROWN, INK, 8); c.save(); c.translate(-46, 22); c.scale(1.25, 0.85); c.arc(0, 0, 38, 0, 7); c.restore(); fillstroke(c, (0.93, 0.82, 0.68), INK, 7)
    c.arc(-86, 8, 15, 0, 7); c.set_source_rgb(*INK); c.fill(); eyes(c, -18, -26, t, (-1, 0), 0.95)
    if happy: c.move_to(-62, 48); c.curve_to(-66, 96, -30, 96, -34, 50); c.close_path(); fillstroke(c, (0.96, 0.50, 0.56), INK, 6)
    c.save(); c.translate(34, -44); c.rotate(-0.2 - 1.5 * blown + 0.08 * math.sin(t * 8)); c.move_to(-16, 0); c.curve_to(-30, 60, 0, 116, 26, 92); c.curve_to(48, 60, 36, 10, 18, -6); c.close_path(); fillstroke(c, (0.52, 0.34, 0.20), INK, 7); c.restore(); c.restore()
    c.restore()


# ------------------------------------------------------------------ shots
def flash(c, t, t0):
    if t0 <= t < t0 + 0.30: c.save(); c.identity_matrix(); c.set_source_rgba(1, 1, 1, 0.9 * (1 - (t - t0) / 0.30)); c.paint(); c.restore()


def s_hook(c, ck, lips, t):
    e, k0, w0 = ck.times[HOOK][1], ck.at([KIND, 0]), ck.at([WRONG, 0]); f1, f2 = 0.55, max(1.35, e - 0.25); hit = ck.times[WRONG][1] - 0.35
    bg(c, (0.86, 0.88, 0.90)); cam(c, z=1 + 0.05 * clamp(t / 4) + 0.12 * ease_inout((t - w0) / 0.4), y=CY - 30 * ease_inout((t - w0) / 0.4), shake=kick(t, hit, 30), t=t)
    for i in range(9): y = 640 + i * 92; c.move_to(-400, y); c.line_to(1500, y); c.set_source_rgba(0.45, 0.50, 0.56, 0.75 if i % 2 == 0 else 0.35); c.set_line_width(7 if i % 2 == 0 else 4); c.stroke()
    turn = 1.35 * ease_inout((t - f1 - 0.2) / 0.3) - 1.35 * ease_inout((t - f2 - 0.15) / 0.3); x = 640
    swimmer(c, x, 960 + 8 * math.sin(t * 3), 150, t, math.pi / 2, turn, (0, 0.2) if t < w0 else (-0.9, 0.5), "sad")
    c.save(); c.translate(x, 1345); c.rotate(-0.04 + 0.02 * math.sin(t * 2.4)); rrect(c, -215, -92, 430, 184, 14); fillstroke(c, (0.18, 0.19, 0.24), INK, 9); text(c, "SUSPECT", 0, -22, 50, (0.75, 0.78, 0.84)); text(c, "SPERM", 0, 62, 88, WHITE); c.restore()
    doc(c, 190, 1.95, "point" if t < k0 else "shrug" if t < w0 else "deadpan", t, lips); slam(c, "WRONG GUY", x - 30, 1180, 104, t, hit, r=-0.12); flash(c, t, f1); flash(c, t, f2)


def bubbles(c, t, y0, y1, seed=2, a=0.7):
    r = random.Random(seed)
    for i in range(16): q = (t * r.uniform(0.15, 0.4) + r.random()) % 1; c.arc(r.uniform(-60, 1140) + 14 * math.sin(t * 3 + i), y1 + (y0 - y1) * q, r.uniform(8, 26), 0, 7); c.set_source_rgba(1, 1, 1, a * 0.35); c.fill_preserve(); c.set_source_rgba(1, 1, 1, a); c.set_line_width(4); c.stroke()


def s_fluid(c, ck, lips, t):
    t0, p = ck.at([NOT, 0]), ck.at([PROT, 0]); bg(c, WATER, DEEP, False); q = ease_inout((t - p - 0.15) / 0.55); found = p + 0.75
    c.save(); g = cairo.LinearGradient(0, 500, 0, 1920); g.add_color_stop_rgb(0, *WATER); g.add_color_stop_rgb(1, 0.24, 0.46, 0.68); c.set_source(g); c.paint(); cam_(c, q, t, found)
    for i, (x0, y, s, v) in enumerate(((-250, 800, 62, 560), (-750, 1010, 84, 640), (-420, 1240, 56, 520), (-1300, 860, 70, 620), (-1250, 1200, 74, 600))):
        swimmer(c, x0 + v * (t - t0 + 1.15), y + 22 * math.sin(t * 4 + i), s, t + i, 0.0, 0.5, (0.8, 0), "ok")
    bubbles(c, t, 500, 1900)
    for i in range(7): x = -120 + i * 210; c.move_to(x, 1980); c.curve_to(x - 60, 1800, x + 70 + 22 * math.sin(t * 2 + i), 1720, x + 22 * math.sin(t * 2 + i), 1560 + 40 * (i % 3))
    c.set_source_rgba(0.20, 0.48, 0.46, 0.9); c.set_line_width(34); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    up = ease_back((t - p - 0.25) / 0.4); sc = t > found; protein(c, 720, 2250 - 820 * up, 165, t, 0.5 * math.sin(t * 1.4), True, (-0.9, -0.2) if not sc else (0, -0.6), scared=False)
    if t > found:                                                          # caught in the beam
        k = ease_out((t - found) / 0.12); c.save(); c.rectangle(-900, 0, 3000, 2600); c.arc_negative(720, 1410, 300, 2 * math.pi, 0); c.set_source_rgba(0.04, 0.10, 0.22, 0.62 * k); c.fill(); c.restore(); c.arc(720, 1410, 300, 0, 7); c.set_source_rgba(1, 0.96, 0.70, 0.07 * k); c.fill()
        w = ease_back((t - found - 0.12) / 0.25)
        if w > 0: c.save(); c.translate(720, 1650); c.scale(max(w, 1e-3), max(w, 1e-3)); rrect(c, -165, -50, 330, 100, 20); fillstroke(c, WHITE, INK, 8); text(c, "PROTEIN", 0, 24, 66, PURPLE); c.restore()
    c.restore()


def cam_(c, q, t, found):
    c.translate(CX + kick(t, found, 16, 0.25) * math.sin(t * 97), CY); z = 1 + 0.28 * q; c.scale(z, z); c.translate(-(CX + 130 * q), -(CY + 270 * q))


def s_panic(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(PANIC)][0]; u = t - t0; wall, fl = (0.98, 0.80, 0.76), (0.84, 0.58, 0.56); bg(c, wall, fl); cam(c, z=1.0 + 0.04 * math.sin(u * 2), r=0.012 * math.sin(t * 3), shake=4, t=t)
    for bx in (140, 940):                                                   # turning beacons
        for d in (0, math.pi): a = t * 3.2 + d; c.move_to(bx, 700); c.arc(bx, 700, 1500, a - 0.22, a + 0.22); c.close_path()
        c.set_source_rgba(*RED, 0.22); c.fill(); rrect(c, bx - 44, 690, 88, 34, 8); fillstroke(c, (0.3, 0.3, 0.35), INK, 7); c.arc(bx, 690, 40, math.pi, 0); c.close_path(); fillstroke(c, RED, INK, 7)
    for i in range(7): x = 1400 - ((t * 1500 + i * 260) % 1900); rrect(c, x, GROUND + 60 + (i % 3) * 80, 170, 16, 8); c.set_source_rgba(*INK, 0.18); c.fill()
    run_ = 90 * ease_out(u / 0.8); hop = 46 * abs(math.sin(t * 9)); px = 790 + run_ * 0.5 + 16 * math.sin(t * 5)
    for d in (0, math.pi): c.move_to(px, 1400 - hop); c.line_to(px + 70 * math.sin(t * 15 + d), 1545 - 20 * max(0, math.cos(t * 15 + d))); stroke(c, INK, 12)
    protein(c, px, 1310 - hop, 135, t, 0.6 * math.sin(t * 6), False, (-1, 0), scared=True)
    c.save(); hx, hy = px - 30 - 60 * u, 1160 - hop - 120 * abs(math.sin(u * 3)); c.translate(hx, hy); c.rotate(-0.3 - u); c.scale(110, 110); c.move_to(-0.50, 0); c.line_to(-0.42, -0.48); c.line_to(0.42, -0.48); c.line_to(0.50, 0); c.close_path(); fillstroke(c, (0.25, 0.23, 0.30), INK, 0.07); rrect(c, -0.88, -0.05, 1.76, 0.15, 0.07); fillstroke(c, (0.25, 0.23, 0.30), INK, 0.06); c.restore()
    for i, (x, s) in enumerate(((40, 88), (250, 78), (440, 98))): k = ease_out((u - 0.12 * i) / 0.6); cop(c, x - 700 * (1 - k) + 14 * math.sin(t * 4 + i), GROUND - 1.5 * s - 16 * abs(math.sin(t * 11 + i)), s, t, i)


def flame(c, x, y, s, t):
    for col, k in (((0.96, 0.42, 0.16), 1.0), ((1.0, 0.80, 0.25), 0.55)):
        f = 1 + 0.12 * math.sin(t * 17 + x); w, h = 62 * s * k, 190 * s * k * f; dx = 16 * s * math.sin(t * 13 + x)
        c.move_to(x - w, y - 0.25 * h); c.curve_to(x - w, y + 0.08 * h, x + w, y + 0.08 * h, x + w, y - 0.25 * h); c.curve_to(x + w, y - 0.55 * h, x + dx, y - 0.6 * h, x + dx, y - h); c.curve_to(x + dx - 0.3 * w, y - 0.6 * h, x - w, y - 0.55 * h, x - w, y - 0.25 * h); c.close_path(); c.set_source_rgb(*col)
        if k == 1: c.fill_preserve(); stroke(c, INK, 8)
        else: c.fill()


def s_itch(c, ck, lips, t):
    i0, b0, h0, m0 = (ck.at([b, 0]) for b in (ITCH, BURN, HIVES, TIME)); bg(c); hit = [i0 + 0.05, b0 + 0.05, h0 + 0.05]; n = sum(t >= h for h in hit)
    q = ease_inout((t - m0) / 0.35); cam(c, z=1 + 0.05 * n * (1 - q), shake=sum(kick(t, h, 16, 0.25) for h in hit), t=t); gx, s = 540 - 190 * q, 2.7
    heat = clamp((t - b0) / 0.3); jit = 7 * math.sin(t * 46) * (t < m0)
    if t > b0:
        for i, (fx, fs) in enumerate(((-250, 1.0), (-130, 0.7), (150, 0.75), (265, 1.05))): k = ease_back((t - b0 - 0.04 * i) / 0.25) * (1 - q); flame(c, gx + fx, GROUND + 14, fs * k, t) if k > 0.02 else None
    character(c, "girl", gx + jit, GROUND, s, "shocked" if t < m0 else "deadpan", t, 1, False, 0, 0.0)
    hx, hy = gx + jit, GROUND - 210 * s; c.arc(hx, hy, 26 * s, 0, 7); c.set_source_rgba(0.95, 0.35, 0.30, 0.22 * heat); c.fill()
    spots = [(-44, 22, 10), (40, 30, 12), (8, -52, 9), (-30, -48, 7), (50, -30, 8), (0, 56, 9), (-58, -14, 7), (26, 52, 7)]
    for i, (x, y, r) in enumerate(spots):
        a = (hit[0] + 0.06 * i) if i < 3 else (hit[2] + 0.04 * i); k = ease_back((t - a) / 0.2) if t > a else 0
        if k > 0: c.arc(hx + x, hy + y, r * k * (1 + 0.3 * (t > h0)), 0, 7); c.set_source_rgb(0.90, 0.28, 0.26); c.fill()
    for d in (-1, 1):                                                      # scratch marks
        if t < b0:
            for i in range(3): x = hx + d * (120 + 18 * i); y = hy - 30 + 26 * i + 14 * math.sin(t * 40 + i); c.move_to(x, y); c.line_to(x + d * 34, y - 22)
            stroke(c, RED, 9)
    if t > m0:                                                             # half an hour goes by
        k = ease_back((t - m0) / 0.35); a = math.pi * ease_inout((t - m0 - 0.15) / 0.9); c.save(); c.translate(765, 1010); c.scale(max(k, 1e-3), max(k, 1e-3)); c.arc(0, 0, 185, 0, 7); fillstroke(c, WHITE, INK, 13)
        c.move_to(0, 0); c.arc(0, 0, 160, -math.pi / 2, -math.pi / 2 + a); c.close_path(); c.set_source_rgba(*RED, 0.30); c.fill()
        for i in range(12): g = i * math.pi / 6; c.move_to(150 * math.cos(g), 150 * math.sin(g)); c.line_to((128 if i % 3 == 0 else 140) * math.cos(g), (128 if i % 3 == 0 else 140) * math.sin(g))
        stroke(c, INK, 8); c.move_to(0, 0); c.line_to(140 * math.sin(a), -140 * math.cos(a)); stroke(c, RED, 13); c.arc(0, 0, 15, 0, 7); c.set_source_rgb(*INK); c.fill(); text(c, "30 MIN", 0, 268, 84, RED, outline=14); c.restore()


def s_weird(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(WEIRD)][0]; k = ease_inout((t - t0) / 1.0); bg(c, (0.16, 0.17, 0.26), (0.12, 0.12, 0.20)); cam(c, y=CY + 10 * k, z=1 + 0.75 * k, r=-0.05 * k, t=t)
    c.move_to(CX - 60, 0); c.line_to(CX + 60, 0); c.line_to(CX + 330, GROUND + 30); c.line_to(CX - 330, GROUND + 30); c.close_path(); c.set_source_rgba(1, 0.94, 0.70, 0.30); c.fill()
    c.save(); c.translate(CX, GROUND + 14); c.scale(1, 0.18); c.arc(0, 0, 330, 0, 7); c.set_source_rgba(1, 0.94, 0.70, 0.55); c.fill(); c.restore()
    c.push_group(); doc(c, CX, 2.2, "deadpan", t, lips); p = c.pop_group()
    c.save(); c.set_source_rgba(1, 0.96, 0.82, 1)
    for dx, dy in ((-5, 0), (5, 0), (0, -5), (0, 5), (-4, -4), (4, 4), (-4, 4), (4, -4)): m = c.get_matrix(); c.translate(dx, dy); c.mask(p); c.set_matrix(m)
    c.restore(); c.set_source(p); c.paint()


def s_dogs(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(DOGS)][0]; bg(c, (0.97, 0.90, 0.80)); eq = t0 + 0.95; cam(c, z=1 + 0.015 * (t - t0), shake=kick(t, eq, 18, 0.3), t=t); ry = t * 1.5
    for i, (x, lab, col) in enumerate(((292, "HUMAN", (0.80, 0.88, 0.96)), (784, "DOG", (0.95, 0.85, 0.68)))):
        k = ease_back((t - t0 - 0.05 - 0.22 * i) / 0.35); c.save(); c.translate(x, 1010); c.scale(max(k, 1e-3), max(k, 1e-3)); c.rotate((-0.03, 0.03)[i]); rrect(c, -225, -330, 450, 610, 24); fillstroke(c, WHITE, INK, 9); rrect(c, -198, -302, 396, 440, 14); fillstroke(c, col, INK, 6)
        if k > 0.05: protein(c, 0, -60, 130, t, ry, i == 0, (0.9, 0) if i == 0 else (-0.9, 0), dog=i == 1)
        text(c, lab, 0, 236, 92, INK); c.restore()
    k = ease_back((t - eq) / 0.25)
    if k > 0: c.save(); c.translate(CX, 1010); c.scale(max(k, 1e-3), max(k, 1e-3)); c.arc(0, 0, 74, 0, 7); fillstroke(c, RED, INK, 9); text(c, "\u2248", 0, 38, 110, WHITE); c.restore()
    dog(c, 800, GROUND + 170, 1.0, t, 1.2) if t > eq else None


def s_both(c, ck, lips, t):
    t0, e = ck.times[BOTH]; s0 = t0 + (e - t0) * 0.80; bg(c); w = t - s0; build = clamp((t - t0 - 0.5) / (s0 - t0 - 0.5)); cam(c, x=CX + 30 * ease_out(w / 0.3), z=1 + 0.05 * build, shake=kick(t, s0, 42, 0.5) + 2.5 * build * (w < 0), t=t)
    out = clamp(w / 1.0) if w > 0 else 0; bx = 640 * out ** 1.4
    character(c, "boy", 930 + bx, GROUND - 160 * math.sin(math.pi * min(1, out)), 1.9, "wave" if w < 0 else "shocked", t, -1, False, 0, 0) if not out else None
    if out: c.save(); c.translate(930 + bx, GROUND - 200 * math.sin(math.pi * out)); c.rotate(1.3 * out); character(c, "boy", 0, 0, 1.9, "shocked", t, -1, False, 0, 0); c.restore()
    c.save(); c.translate(630 + bx * 0.85, GROUND - 120 * math.sin(math.pi * out)); c.rotate(0.8 * out); dog(c, 0, 0, 1.0, t, 1.2 if w < 0 else 0, clamp(out * 2), w < 0); c.restore()
    lean = -0.20 * build if w < 0 else 0.24 * math.exp(-w * 3); c.save(); c.translate(225, GROUND); c.rotate(lean); character(c, "girl", 0, 0, 2.2, "deadpan" if w < 0 else "shocked", t, 1, build > 0.55 and w < 0.35, 0, 0)
    c.arc(0, -210 * 2.2 + 14, 13 + 5 * build, 0, 7); c.set_source_rgb(0.92, 0.36, 0.34); c.fill(); c.restore()
    if 0 < w < 0.75:
        for i in range(15): a = -0.42 + 0.84 * i / 14; r0, r1 = 90 + 900 * ease_out(w / 0.5), 220 + 1050 * ease_out(w / 0.45); c.move_to(300 + r0 * math.cos(a), 1110 + r0 * math.sin(a)); c.line_to(300 + r1 * math.cos(a), 1110 + r1 * math.sin(a))
        c.set_source_rgba(0.45, 0.70, 0.85, 1 - w / 0.75); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if w > 0: k = ease_back(w / 0.2); c.save(); c.translate(610, 850); c.rotate(-0.08); c.scale(max(k, 1e-3), max(k, 1e-3)); text(c, "ACHOO!", 0, 0, 170, RED, outline=22); c.restore()


def s_mis(c, ck, lips, t):
    t0, k0 = ck.scene_t[SHOTS.index(MIS)][0], ck.at([CHECK, 0]); e = ck.times[MIS][1]; bg(c); cr = e - 0.1; tick = k0 + 0.35; cam(c, z=1 + 0.05 * ease_out((t - k0) / 0.4), shake=kick(t, cr, 16, 0.25) + kick(t, tick, 14, 0.25), t=t)
    k = ease_back((t - t0 - 0.05) / 0.4); c.save(); c.translate(680, 1130); c.rotate(0.03 + 0.4 * (1 - k)); c.translate(0, 900 * (1 - k)); rrect(c, -325, -400, 650, 830, 26); fillstroke(c, (0.62, 0.44, 0.28), INK, 10); c.rectangle(-285, -345, 570, 735); fillstroke(c, PAPER, INK, 6); rrect(c, -110, -440, 220, 86, 16); fillstroke(c, (0.75, 0.78, 0.82), INK, 8)
    text(c, "ITCHY AFTER SEX?", 0, -258, 56); c.rectangle(-240, -228, 480, 7); c.set_source_rgb(*INK); c.fill(); text(c, "INFECTION?", 0, -112, 82)
    for i, l in enumerate(("YEAST?", "AN STI?")):
        a = t0 + 1.0 + 0.55 * i
        if a < t < k0: q = ease_back((t - a) / 0.25); c.save(); c.translate(0, 20 + 115 * i); c.scale(max(q, 1e-3), max(q, 1e-3)); text(c, l, 0, 24, 66, (0.45, 0.42, 0.38)); c.restore()
    if t > cr: q = ease_out((t - cr) / 0.18); c.move_to(-255, -118); c.line_to(-255 + 510 * q, -156 + 20 * q); stroke(c, RED, 17); text(c, "NOT ALWAYS", 0, -46, 44, RED)
    if t > k0: q = ease_back((t - k0) / 0.3); c.save(); c.translate(0, 80); c.scale(max(q, 1e-3), max(q, 1e-3)); text(c, "ALLERGY?", 0, 30, 92, (0.13, 0.50, 0.28)); c.restore()
    if t > tick:
        q = ease_out((t - tick) / 0.3); c.save(); c.translate(0, 80); c.scale(1, 0.31); c.arc(0, 0, 268, -2.6, -2.6 + 6.5 * q); c.restore(); stroke(c, (0.13, 0.50, 0.28), 11)
        q = ease_back((t - tick - 0.15) / 0.3)
        if q > 0: c.save(); c.translate(0, 280); c.scale(max(q, 1e-3), max(q, 1e-3)); rrect(c, -258, -84, 516, 168, 16); fillstroke(c, RED, INK, 7); text(c, "TROUBLE BREATHING?", 0, -14, 45, WHITE); text(c, "EMERGENCY", 0, 54, 66, WHITE); c.restore()
    c.restore(); doc(c, 170, 1.95, "point", t, lips)


def s_end(c, ck, lips, t):
    t0, h0 = ck.scene_t[SHOTS.index(HIM)][0], ck.at([HIS, 0]); u = t - h0 + 0.35; hit = ck.times[HIS][1]; bg(c); cam(c, z=1 + 0.05 * ease_out((t - h0) / 0.4), shake=kick(t, hit, 30), t=t)
    character(c, "girl", 790, GROUND - 60, 2.05, "shrug" if t > h0 else "deadpan", t, -1, False, 0, 0); character(c, "boy", 330, GROUND - 60, 2.05, "shrug" if t < h0 else "wave", t, 1, False, 0, 0)
    if t < h0:                                                             # innocent
        k = ease_back((t - t0 - 0.3) / 0.35)
        if k > 0: c.save(); c.translate(330, 985 + 6 * math.sin(t * 4)); c.scale(max(k, 1e-3), max(0.32 * k, 1e-3)); c.arc(0, 0, 78, 0, 7); c.restore(); stroke(c, INK, 26); c.save(); c.translate(330, 985 + 6 * math.sin(t * 4)); c.scale(max(k, 1e-3), max(0.32 * k, 1e-3)); c.arc(0, 0, 78, 0, 7); c.restore(); stroke(c, GOLD, 14)
    if u > 0:                                                              # the arrest walks past
        x = -420 + 960 * ease_out(u / 1.1); b = 14 * abs(math.sin(t * 9)) * (u < 1.1); g = GROUND + 130; cop(c, x - 260, g - 165 - b, 100, t if u < 1.1 else 0.2, 0)
        c.move_to(x - 120, g - 190); c.line_to(x - 50, g - 175); stroke(c, INK, 11); protein(c, x + 30, g - 170 - b, 145, t, 0.4 * math.sin(t * 2), True, (0, 0.9)); cop(c, x + 320, g - 165 - b, 100, t + 0.3 if u < 1.1 else 0.2, 3, (-1, 0))
    slam(c, "GUILTY", CX, 830, 150, t, hit, r=-0.09)


DRAW = [s_hook, s_fluid, s_panic, s_itch, s_weird, s_dogs, s_both, s_mis, s_end]
CUT = {3, 4, 6}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"shutter": 0.25, "sneeze": 0.9, "alarm": 1.6, "bark": 0.42, "bubble": 0.9, "sizzle": 0.9}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); st = ck.scene_t; S = lambda b: st[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]
    ev = [(0.55, "shutter"), (max(1.35, E(HOOK) - 0.25), "shutter"), (E(WRONG) - 0.35, "thud"), (S(NOT), "bubble"), (at(PROT, 0.2), "bubble"), (at(PROT, 0.75), "ding"), (S(PANIC), "alarm")]
    ev += [(at(b, 0.05), "pop") for b in (ITCH, HIVES)] + [(at(BURN, 0.02), "sizzle")] + [(at(TIME, 0.15 + 0.15 * i), "tick") for i in range(6)]
    ev += [(S(DOGS) + 0.05, "pop"), (S(DOGS) + 0.27, "pop"), (S(DOGS) + 0.95, "bark"), (S(DOGS) + 1.3, "bark")]
    t0, e = ck.times[BOTH]; ev += [(t0 + (e - t0) * 0.80, "sneeze"), (E(MIS) - 0.1, "paper"), (at(CHECK, 0.35), "ding"), (at(HIS, -0.35), "alarm"), (E(HIS), "thud")]
    return ev + [(st[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); S = lambda f: np.sin(2 * np.pi * (f * t if np.isscalar(f) else np.cumsum(f) / sr))
    lo = lambda k: np.convolve(nz, np.ones(k) / k, "same")
    if kind == "shutter": return 0.25 * nz * (np.exp(-t * 90) + 0.8 * (t > 0.09) * np.exp(-np.maximum(0, t - 0.09) * 90))
    if kind == "sneeze": return 0.40 * lo(5) * np.minimum(1, t * 60) * np.exp(-t * 6) + 0.18 * S(520 * np.exp(-t * 3) + 120) * np.exp(-t * 7)
    if kind == "alarm": return 0.055 * S(620 + 260 * np.abs(((t * 1.6) % 1) * 2 - 1)) * np.minimum(1, (d - t) * 3)
    if kind == "bark":
        g = np.where(t < 0.2, t, t - 0.2); return 0.22 * (S(330 + 0 * t) + 0.6 * S(660) + 0.5 * lo(8)) * np.minimum(1, g * 80) * np.exp(-g * 20)
    if kind == "bubble": return 0.12 * S(380 + 420 * ((t * 7) % 1)) * fade * (((t * 7) % 1) < 0.6)
    return 0.09 * nz * fade * (0.6 + 0.4 * S(31))
