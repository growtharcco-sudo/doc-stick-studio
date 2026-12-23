"""136 "200 million entered": hand-animated Reel. The sperm's journey as a survival video game with a live player counter."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD
from films.allergy import swimmer, ball, flash

# beats (briefs/136_200_million_race.json)
HOOK, ONLY, L1, LEAK, L2, STUCK, BOSS, FEW, FORK, WRONG, REACH, ONE, WIN, HALF, BED, SNOOZE = range(16)
SHOTS = [HOOK, L1, L2, BOSS, FORK, REACH, WIN, BED]
NIGHT, NIGHT2, FLESH, FLESH2, ACID, SLIME, CREAM = (0.13, 0.12, 0.30), (0.22, 0.18, 0.44), (0.95, 0.66, 0.66), (0.82, 0.44, 0.50), (0.62, 0.88, 0.25), (0.90, 0.88, 0.62), (0.93, 0.96, 1.0)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


def mini(c, x, y, s, t, ang=0.0, col=CREAM, dead=False, a=1.0):
    """A cheap rival. ang = direction the tail trails to (0 = left)."""
    c.save(); c.translate(x, y); c.rotate(-ang); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, k in ((0.62 * s + 7, INK), (0.40 * s, col)):
        c.move_to(-0.6 * s, 0)
        for i in range(1, 8): u = i / 7; c.line_to(-s * (0.6 + 2.6 * u), 0.5 * s * u * math.sin(t * 13 - u * 7) * (not dead))
        c.set_source_rgba(*k, a); c.set_line_width(w * 0.6); c.stroke()
    c.save(); c.scale(1.15, 0.95); c.arc(0, 0, s, 0, 7); c.restore(); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(max(3.5, s * 0.16)); c.stroke(); c.rotate(ang)
    for d in (-1, 1):
        if dead: [(c.move_to(d * 0.36 * s - 0.16 * s, -0.16 * s * q), c.line_to(d * 0.36 * s + 0.16 * s, 0.16 * s * q)) for q in (-1, 1)]; c.set_source_rgba(*INK, a); c.set_line_width(0.13 * s); c.stroke()
        else: c.arc(d * 0.36 * s, -0.08 * s, 0.15 * s, 0, 7); c.set_source_rgba(*INK, a); c.fill()
    c.restore()


def hero(c, x, y, s, t, ang=0.0, ry=0.5, look=(0.7, 0), mood="ok", tag=True):
    swimmer(c, x, y, s, t, ang, ry, look, mood)
    c.save(); c.translate(x, y - 0.50 * s); c.rotate(-0.06); rrect(c, -0.80 * s, -0.15 * s, 1.60 * s, 0.30 * s, 0.10 * s); fillstroke(c, RED, INK, 0.07 * s)
    for d in (0, 1): c.move_to(-0.78 * s, 0); c.curve_to(-1.1 * s, -0.1 * s, -1.2 * s, (0.1 + 0.25 * d) * s, -1.55 * s, (0.05 + 0.32 * d + 0.10 * math.sin(t * 12 + d)) * s); stroke(c, INK, 0.20 * s); c.move_to(-0.78 * s, 0); c.curve_to(-1.1 * s, -0.1 * s, -1.2 * s, (0.1 + 0.25 * d) * s, -1.55 * s, (0.05 + 0.32 * d + 0.10 * math.sin(t * 12 + d)) * s); stroke(c, RED, 0.11 * s)
    c.restore()
    if tag:
        b = 8 * abs(math.sin(t * 6)); ty = y - 1.35 * s - b; c.move_to(x - 24, ty - 4); c.line_to(x + 24, ty - 4); c.line_to(x, ty + 26); c.close_path(); fillstroke(c, GOLD, INK, 7); text(c, "YOU", x, ty - 20, 58, GOLD); font_o(c, "YOU", x, ty - 20, 58, GOLD)


def font_o(c, s, x, y, size, col, ink=INK, w=14):
    e_ = text_w(c, s, size); c.save(); ext = c.text_extents(s); c.move_to(x - ext.width / 2 - ext.x_bearing, y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*ink); c.set_line_width(w); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.restore()


def hud(c, t, a, b, t0, t1, level=None, bump=0.0):
    """Player counter, fixed to the screen. Runs from a to b (log scale) between t0 and t1."""
    k = ease_inout((t - t0) / max(0.05, t1 - t0)); n = a if k <= 0 else b if k >= 1 else int(math.exp(math.log(a) + (math.log(b) - math.log(a)) * k)); run_ = 0 < k < 1
    c.save(); c.identity_matrix(); c.translate(CX, 712); SC(c, 1 + 0.05 * run_ * abs(math.sin(t * 30))); rrect(c, -350, -58, 700, 116, 18); fillstroke(c, (0.07, 0.07, 0.13), WHITE, 7)
    text(c, "PLAYERS", -248, -8, 34, (0.65, 0.70, 0.85)); text(c, "LEFT", -248, 32, 34, (0.65, 0.70, 0.85)); sz = 84 if n < 10_000_000 else 72 if n < 100_000_000 else 66; text(c, f"{n:,}", 88, sz * 0.36, sz, RED if run_ else GOLD); c.restore()
    if level:
        u = t - t0_of(level[1]); q = ease_back(u / 0.25) * (1 - ease_in((u - 0.95) / 0.2))
        if 0 < u < 1.15: c.save(); c.identity_matrix(); c.translate(CX, 880); c.rotate(-0.03); SC(c, q); w = text_w(c, level[0], 118) + 90; rrect(c, -w / 2, -78, w, 156, 16); fillstroke(c, GOLD, INK, 11); text(c, level[0], 0, 42, 118, INK); c.restore()


def t0_of(v): return v


def tunnel(c, t, wall, inner, speed=300, y0=800, y1=1800, seed=0.0):
    """Side-scrolling body tunnel: soft lumpy walls top and bottom."""
    c.set_source_rgb(*inner); c.rectangle(-300, 0, 1700, 2100); c.fill()
    for up, base, amp in ((True, y0, 46), (False, y1, 52)):
        pts = [(x, base + amp * math.sin((x + t * speed) * 0.0105 + seed) + 0.45 * amp * math.sin((x + t * speed) * 0.023 + 2 * seed)) for x in range(-300, 1420, 24)]
        c.move_to(-300, -300 if up else 2300); [c.line_to(*p) for p in pts]; c.line_to(1420, -300 if up else 2300); c.close_path(); fillstroke(c, wall, INK, 11)


# ------------------------------------------------------------------ shots
_r = random.Random(7); CROWD = sorted([(_r.uniform(-40, 1120), _r.uniform(1010, 1900), _r.uniform(0, 6)) for _ in range(150)], key=lambda p: p[1])


def s_hook(c, ck, lips, t):
    o = ck.at([ONLY, 0]) - 0.05; k = clamp((t - o) / 0.5); bg(c, NIGHT, NIGHT2, False); cam(c, z=1.0 + 0.06 * clamp(t / o) + 0.12 * ease_inout(k), y=CY + 90 * ease_inout(k), shake=5 * (t < o) + kick(t, o, 28), t=t)
    for i in range(8): a = -math.pi / 2 + (i - 3.5) * 0.24 + 0.04 * math.sin(t * 2 + i); c.move_to(CX, 1900); c.line_to(CX + 2300 * math.cos(a - 0.05), 1900 + 2300 * math.sin(a - 0.05)); c.line_to(CX + 2300 * math.cos(a + 0.05), 1900 + 2300 * math.sin(a + 0.05)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.07); c.fill()
    for i, (x, y, p) in enumerate(CROWD):
        s = 17 + 27 * (y - 1010) / 890; d = clamp((t - o - 0.004 * (i % 60)) / 0.45)
        if abs(x - CX) < 150 and abs(y - 1420) < 170: continue
        if d < 1: mini(c, x + 7 * math.sin(t * 9 + p), y - 14 * abs(math.sin(t * 7 + p)) - 190 * ease_in(d), s, t + p, math.pi / 2, CREAM if d == 0 else (0.62, 0.64, 0.74), d > 0, 1 - d)
    if t > o: g = cairo.RadialGradient(CX, 1420, 40, CX, 1420, 430); g.add_color_stop_rgba(0, 1, 0.92, 0.55, 0.55); g.add_color_stop_rgba(1, 1, 0.92, 0.55, 0); c.set_source(g); c.paint()
    hero(c, CX, 1420 - 10 * abs(math.sin(t * 7)), 118, t, math.pi / 2, 0.0, (0, -0.1) if t < o else (0.7 * math.sin(t * 5), 0), "ok", True); hud(c, t, 200_000_000, 1, o, o + 0.7)


def s_acid(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(L1)]; lk = ck.at([LEAK, 0]); u = t - t0; push = ease_inout((t - lk - 1.75) / 1.0); bg(c, FLESH, FLESH2, False); cam(c, z=1.03, shake=3 + kick(t, lk, 16), t=t); tunnel(c, t, FLESH2, (0.98, 0.80, 0.76), 340)
    c.move_to(-300, 2200)
    for x in range(-300, 1420, 24): c.line_to(x, 1590 + 20 * math.sin(x * 0.014 + t * 5) + 9 * math.sin(x * 0.04 - t * 7))
    c.line_to(1420, 2200); c.close_path(); fillstroke(c, ACID, INK, 10)
    for i in range(14): q = (t * 0.8 + i * 0.173) % 1; c.arc((i * 97 - t * 340) % 1300 - 100, 1720 - 130 * q, 6 + 18 * q, 0, 7); c.set_source_rgba(0.90, 1, 0.60, 0.8 * (1 - q)); c.set_line_width(5); c.stroke()
    for i in range(9):                                                      # acid rain
        q = (t * 1.1 + i * 0.29) % 1; x = (i * 151 + 60 - t * 90) % 1200 - 50; y = 830 + 780 * q * q; c.move_to(x, y - 40); c.curve_to(x + 26, y, x + 18, y + 24, x, y + 24); c.curve_to(x - 18, y + 24, x - 26, y, x, y - 40); c.close_path(); fillstroke(c, ACID, INK, 6)
    r = random.Random(3)
    for i in range(44):
        x0, y0, die, p = r.uniform(-120, 1120), r.uniform(930, 1530), r.uniform(0.3, 3.2) if i < 26 else 99, r.uniform(0, 6); d = clamp((u - die) / 0.55); x = x0 + 36 * math.sin(t * 2 + p) - 1300 * push * (0.6 + 0.6 * (i % 3) / 2)
        if d >= 1: continue
        mini(c, x, y0 + 26 * math.sin(t * 4 + p) + 300 * ease_in(d), 27 * (1 - 0.6 * d), t + p, 0, tuple(a + (b - a) * min(1, d * 2) for a, b in zip(CREAM, ACID)), d > 0, 1 - 0.7 * d)
        if d > 0: puff(c, x, y0 + 40, d, 0.6, 5, i)
    if push > 0:
        for i in range(8): q = (t * 1.7 + i * 0.21) % 1; c.move_to(1200 - 1500 * q, 960 + 78 * i); c.line_to(1370 - 1500 * q, 960 + 78 * i); c.set_source_rgba(1, 1, 1, 0.75 * math.sin(math.pi * push)); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    hero(c, 560 - 110 * math.sin(math.pi * push), 1250 + 90 * math.sin(t * 3.1), 98, t * (1 + 0.5 * push), 0.0, 0.5, (0.7, -0.4), "sad" if push > 0.05 else "ok"); hud(c, t, 200_000_000, 2_000_000, t0 + 0.5, e - 0.5, ("LEVEL 1", t0 + 0.1))


def s_mucus(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(L2)]; s0 = ck.at([STUCK, 0]); u = t - t0; q = ease_inout((t - s0 + 0.15) / 0.7); bg(c, FLESH, FLESH2, False); cam(c, z=1.02 + 0.03 * u / 4, shake=kick(t, s0 + 0.2, 18), t=t); tunnel(c, 1.7, (0.86, 0.50, 0.58), (0.99, 0.86, 0.80), 100, 830, 1770, 1.0)
    for i in range(11):                                                     # slime curtain
        x = 90 + 96 * i; sw = 20 * math.sin(t * 1.7 + i); c.move_to(x, 790); c.curve_to(x + 50 + sw, 1050, x - 60 + sw, 1350, x + 14 * (i % 3), 1840); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(0.60, 0.58, 0.30, 0.9); c.set_line_width(50 + 14 * (i % 3)); c.stroke_preserve(); c.set_source_rgba(*SLIME, 1); c.set_line_width(36 + 14 * (i % 3)); c.stroke()
        for j in range(3): y = 930 + 250 * j + 70 * (i % 2); c.move_to(x - 50, y); c.curve_to(x - 10, y + 40, x + 40, y + 46, x + 110, y - 10 + 8 * math.sin(t * 2 + i)); c.set_source_rgba(*SLIME, 0.9); c.set_line_width(18); c.stroke()
    r = random.Random(12)
    for i in range(17):
        x, y, p = r.uniform(40, 1040), r.uniform(930, 1680), r.uniform(0, 6); j = 6 * math.sin(t * 24 + p)
        if abs(y - 1290) < 120 and i % 2 == 0: y += 230
        mini(c, x + j, y, 31, t * 1.4 + p, 0.5 * math.sin(p), (0.96, 0.95, 0.80), t > s0 + 0.25 + 0.05 * i and i % 2 == 0); c.arc(x + j - 8, y + 12, 44, 0, 7); c.set_source_rgba(*SLIME, 0.42); c.fill()
    x = 200 + 170 * ease_inout(u / 1.6) + 560 * q; sq = 1 + 0.32 * math.sin(math.pi * q) + 0.07 * math.sin(t * 20) * (q < 0.05); c.save(); c.translate(x, 1290); c.scale(sq, 1 / sq); hero(c, 0, 0, 104, t * 1.5, 0, 0.5, (0.8, 0), "sad" if q < 0.5 else "ok", q < 0.05 or q > 0.95); c.restore()
    if 0.05 < q < 0.98:
        for i in range(5): c.move_to(x - 90, 1220 + 34 * i); c.curve_to(x - 190, 1230 + 30 * i, x - 260 * q, 1190 + 44 * i, 370, 1180 + 55 * i); stroke(c, SLIME, 12)
    hud(c, t, 2_000_000, 1_000_000, s0, s0 + 0.9, ("LEVEL 2", t0 + 0.1))


def boss(c, x, y, s, t, bite):
    for i in range(70): a = 2 * math.pi * i / 70; r = s * (1 + 0.06 * math.sin(7 * a + t * 6) + 0.03 * math.sin(3 * a - t * 4)); c.line_to(x + r * math.cos(a), y + r * math.sin(a))
    c.close_path(); fillstroke(c, (0.96, 0.96, 1.0), INK, 14)
    for a, b, q in ((-0.45, 0.62, 0.17), (0.42, 0.66, 0.20), (0.0, 0.78, 0.13)): c.arc(x + a * s, y + b * s, q * s, 0, 7); c.set_source_rgba(0.62, 0.50, 0.85, 0.55); c.fill()
    for d in (-1, 1):
        c.arc(x + d * 0.34 * s, y - 0.30 * s, 0.19 * s, 0, 7); fillstroke(c, WHITE, INK, 9); c.arc(x + d * 0.34 * s - 0.05 * s, y - 0.25 * s, 0.08 * s, 0, 7); c.set_source_rgb(*RED); c.fill(); c.move_to(x + d * 0.10 * s, y - 0.38 * s); c.line_to(x + d * 0.60 * s, y - 0.64 * s); stroke(c, INK, 22)
    h = s * (0.12 + 0.30 * bite); my = y + 0.20 * s; c.save(); c.translate(x, my); c.scale(0.52 * s, h); c.arc(0, 0, 1, 0, 7); c.restore(); fillstroke(c, (0.30, 0.06, 0.12), INK, 11)
    for i in range(5):
        tx = x + (i - 2) * 0.17 * s; dy = h * math.sqrt(max(0, 1 - ((i - 2) * 0.17 / 0.52) ** 2))
        for d in (-1, 1): c.move_to(tx - 0.075 * s, my + d * dy); c.line_to(tx + 0.075 * s, my + d * dy); c.line_to(tx, my + d * (dy - 0.13 * s)); c.close_path(); fillstroke(c, WHITE, INK, 5)


def s_boss(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(BOSS)]; f0 = ck.at([FEW, 0]); u = t - t0; bg(c, (0.45, 0.10, 0.18), (0.30, 0.06, 0.12), False); bite = abs(math.sin(u * 6.2)); cam(c, z=1.02, shake=5 + kick(t, t0 + 0.35, 26), t=t); tunnel(c, t, (0.55, 0.14, 0.24), (0.78, 0.26, 0.32), 200, 830, 1810, 2.0)
    for i in range(10): a = i * math.pi / 5 + t * 0.5; c.move_to(720, 1270); c.line_to(720 + 1500 * math.cos(a), 1270 + 1500 * math.sin(a)); c.line_to(720 + 1500 * math.cos(a + 0.22), 1270 + 1500 * math.sin(a + 0.22)); c.close_path(); c.set_source_rgba(1, 0.75, 0.35, 0.10); c.fill()
    out = ease_in((t - e + 0.5) / 0.4); k = ease_back((u - 0.1) / 0.45); bx, by = 750 + 700 * (1 - k), 1290 + 22 * math.sin(t * 3); boss(c, bx, by, 292, t, bite)
    for i in range(16):                                                    # rivals get eaten
        q = (u * 0.75 + i * 0.137) % 1; y = 1000 + (i * 173) % 620; x = -120 + (bx - 20 + 120) * q; y = y + (by + 60 - y) * ease_in(q)
        if q < 0.93: mini(c, x, y, 29 * (1 - 0.35 * ease_in(q)), t + i, 0, CREAM, False)
    q = (u * 1.55) % 1; hero(c, 250 + 60 * math.sin(t * 2.2) + 1000 * out, 1290 + 250 * math.sin(u * 2.7) - 260 * out, 92, t * 1.4, 0, 0.5, (0.8, 0), "sad" if t < f0 else "ok")
    c.save(); c.translate(CX, 1735); rrect(c, -330, -44, 660, 88, 14); fillstroke(c, (0.07, 0.07, 0.13), WHITE, 6); text(c, "WHITE BLOOD CELL", 0, 17, 50, WHITE); c.restore(); hud(c, t, 1_000_000, 10_000, f0 - 0.2, e - 0.6, ("BOSS FIGHT", t0 + 0.1))


def s_fork(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(FORK)]; w0 = ck.at([WRONG, 0]); u = t - t0; go = ease_inout((t - w0 + 0.5) / 0.8); bg(c, (0.86, 0.50, 0.56), (0.86, 0.50, 0.56), False); cam(c, x=CX, z=1.0, shake=kick(t, w0 + 0.45, 16), t=t)
    def path(d): c.move_to(CX, 2100); c.line_to(CX, 1700); c.curve_to(CX, 1480, CX + d * 260, 1520, CX + d * 285, 1290); c.line_to(CX + d * 285, 1130)
    for w, col in ((262, INK), (238, (0.99, 0.82, 0.78))):
        for d in (-1, 1): path(d); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    for d in (-1, 1): c.arc(CX + d * 285, 1090, 190, 0, 7); fillstroke(c, (0.99, 0.82, 0.78), INK, 12)
    for d in (-1, 1): c.rectangle(CX + d * 285 - 113, 1180, 226, 130)
    c.set_source_rgb(0.99, 0.82, 0.78); c.fill(); lx, rx = CX - 285, CX + 285; rv = ease_back((t - w0 - 0.1) / 0.35) if t > w0 + 0.1 else 0
    if rv > 0:
        tw = (u * 0.5) % 1; bx = lx - 130 + 260 * tw; c.save(); c.translate(bx, 1150 - 26 * abs(math.sin(u * 7))); c.rotate(u * 5)     # tumbleweed
        for i in range(7): c.rotate(0.9); c.save(); c.scale(1, 0.55); c.arc(0, 0, 44, 0, 7); c.restore(); stroke(c, (0.62, 0.45, 0.22), 6)
        c.restore(); c.save(); c.translate(lx, 1030); c.rotate(-0.06); SC(c, rv); rrect(c, -128, -46, 256, 92, 12); fillstroke(c, WHITE, INK, 8); text(c, "EMPTY", 0, 24, 66, RED); c.restore(); T.draw(c, EGG, rx, 1080 + 6 * math.sin(t * 3), 100 * max(rv, 1e-3), T.rot(0.1, t * 0.7), outline=13); eyes(c, rx, 1066, t, (0, 0.8), 1.2 * max(rv, 1e-3))
    else:
        for x in (lx, rx): text(c, "?", x, 1150 + 8 * math.sin(t * 6 + x), 200, RED)
    r = random.Random(9)
    for i in range(14):
        d = -1 if i % 2 else 1; p = clamp(go * 1.3 - 0.022 * i); hx, hy = CX + r.uniform(-80, 80), 1690 + r.uniform(-40, 180)
        if p <= 0: mini(c, hx, hy + 60 * (1 - ease_out(u / 0.5)) + 8 * math.sin(t * 6 + i), 24, t + i, math.pi / 2); continue
        tx, ty = CX + d * 285 + r.uniform(-90, 90), 1190 + r.uniform(-20, 170); x = hx + (tx - hx) * ease_inout(p); y = hy + (ty - hy) * p; mini(c, x, y, 24, t + i, math.pi / 2 - d * 0.7 * math.sin(math.pi * p), CREAM, d < 0 and rv > 0.9 and i % 4 == 1)
    p = go; x = CX + 285 * ease_inout(p); hero(c, x, 1620 - 320 * p, 76, t, math.pi / 2 - 0.7 * math.sin(math.pi * p), 0.7 * math.sin(u * 6) * (p < 0.05), (0, -0.8), "ok"); hud(c, t, 10_000, 5_000, w0, w0 + 0.7, ("LEFT OR RIGHT?", t0 + 0.05) if False else ("LEVEL 4", t0 + 0.1))


EGG = ball(1.0, (0.99, 0.84, 0.55), nu=36, nv=20)


def s_egg(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(REACH)]; o = ck.at([ONE, 0]); hit = ck.times[ONE][1] - 0.35; u = t - t0; bg(c, NIGHT, NIGHT2, False); z = 1 + 0.10 * ease_inout((t - o) / 0.5); cam(c, z=z, y=CY + 60, shake=4 + kick(t, hit, 34), t=t); ex, ey = CX, 1290
    g = cairo.RadialGradient(ex, ey, 150, ex, ey, 820); g.add_color_stop_rgba(0, 1, 0.80, 0.40, 0.75); g.add_color_stop_rgba(1, 1, 0.6, 0.3, 0); c.set_source(g); c.paint(); closed = t > hit
    r = random.Random(5); mv = []
    for i in range(34):
        a = 2 * math.pi * i / 34 + 0.15 * math.sin(i); d0 = r.uniform(900, 1300); d = d0 + (322 + 26 * (i % 3) - d0) * ease_out(u / (0.9 + 0.25 * (i % 3)))
        if closed: d += 520 * ease_out((t - hit) / 0.6)
        if abs(math.atan2(math.sin(a - math.pi), math.cos(a - math.pi))) < 0.20: continue
        mini(c, ex + d * math.cos(a), ey + d * math.sin(a), 25, t + i, math.pi - a if False else -(a + math.pi), CREAM if not closed else (0.65, 0.67, 0.78), closed)
    en = ease_in((t - hit + 0.45) / 0.45); hx = 130 + 45 * math.sin(t * 5) * (en <= 0) + (ex - 250 - 130) * en
    if not closed: hero(c, hx - 0, ey, 84, t * 1.6, 0, 0.6, (0.9, 0), "ok", en <= 0)
    pul = 1 + 0.02 * math.sin(t * 4) + 0.08 * math.exp(-max(0, t - hit) * 6) * (closed); T.draw(c, EGG, ex, ey, 262 * pul, T.rot(0.15, t * 0.5), outline=18); eyes(c, ex, ey - 40, t, (-0.9, 0) if not closed else (0, 0), 3.4)
    c.arc(ex, ey + 62, 46, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 12)
    if closed: R = 262 + 80 * ease_out((t - hit) / 0.25); c.arc(ex, ey, R, 0, 7); c.set_source_rgba(0.45, 0.85, 1.0, 0.20); c.fill_preserve(); c.set_source_rgba(0.60, 0.92, 1.0, 0.95); c.set_line_width(16); c.stroke(); burst(c, ex, ey, (t - hit) / 0.5, 330, 640, 18, GOLD, 15); slam(c, "LOCKED", ex, 1590, 110, t, hit + 0.12, -0.05)
    flash(c, t, hit); hud(c, t, 200, 1, o, hit, ("FINAL LEVEL", t0 + 0.1))


def s_win(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(WIN)]; h0 = ck.at([HALF, 0]); u = t - t0; bg(c, (0.98, 0.82, 0.36), (0.90, 0.66, 0.22), False); cam(c, z=1 + 0.04 * u / 3, shake=kick(t, t0 + 0.2, 22) + kick(t, h0 + 0.2, 14), t=t)
    for i in range(12): a = i * math.pi / 6 + t * 0.4; c.move_to(CX, 1250); c.line_to(CX + 1800 * math.cos(a), 1250 + 1800 * math.sin(a)); c.line_to(CX + 1800 * math.cos(a + 0.26), 1250 + 1800 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.24); c.fill()
    r = random.Random(8)
    for i in range(50): x, v = r.uniform(-40, 1160), r.uniform(500, 1000); y = 560 - r.uniform(0, 900) + v * u; c.save(); c.translate(x + 24 * math.sin(t * 5 + i), y); c.rotate(t * 6 + i); c.rectangle(-13, -7, 26, 14); c.set_source_rgb(*(RED, BLUE, WHITE, PINK)[i % 4]); c.fill(); c.restore()
    q = ease_inout((t - h0 + 0.1) / 0.4); k = ease_back((u - 0.02) / 0.35); by = 1775; c.save(); c.translate(CX, by); SC(c, k); character(c, "boy", 0, 0, 2.6, "shocked" if t < h0 else "think", t, 1, False); c.restore()
    if t < h0 - 0.08: slam(c, "WINNER", CX, 830, 150, t, t0 + 0.2, -0.06)
    if q > 0:
        c.save(); c.translate(250, 860); SC(c, ease_back((t - h0) / 0.3)); swimmer(c, 40, 0, 78, t, 0, 0.4, (0.6, 0.4)); c.restore(); p = ease_back((t - h0 - 0.75) / 0.3) if t > h0 + 0.75 else 0
        text(c, "HALF", 250, 1010, 62, INK, outline=12)
        if p > 0: text(c, "+", CX, 895, 130 * max(p, 0.05), INK); T.draw(c, EGG, 810, 860, 105 * max(p, 1e-3), T.rot(0.1, t * 0.6), outline=13); eyes(c, 810, 846, t, (-0.5, 0.4), 1.4 * max(p, 1e-3)); text(c, "HALF", 810, 1010, 62, INK, outline=12)


def s_bed(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(BED)]; s0 = ck.at([SNOOZE, 0]); hit = ck.times[SNOOZE][1] - 0.45; u = t - t0; bg(c, (0.70, 0.78, 0.90), (0.62, 0.52, 0.46), False); ring = t < hit and t > s0 - 0.15; cam(c, z=1.0 + 0.10 * ease_inout((t - s0 + 0.2) / 0.5), x=CX + 20 * ease_inout((t - s0) / 0.5), y=CY + 60, shake=6 * ring + kick(t, hit, 26), t=t)
    rrect(c, 90, 760, 300, 330, 10); fillstroke(c, (0.99, 0.90, 0.62), WHITE, 22); rrect(c, 78, 748, 324, 354, 10); stroke(c, INK, 8); c.move_to(240, 760); c.line_to(240, 1090); c.move_to(90, 925); c.line_to(390, 925); stroke(c, WHITE, 14)
    rrect(c, 560, 1010, 430, 30, 8); fillstroke(c, (0.60, 0.40, 0.26), INK, 8); c.save(); c.translate(690, 1010)       # trophy on the shelf
    for d in (-1, 1): c.arc(d * 62, -170, 34, 0, 7); stroke(c, INK, 24); c.arc(d * 62, -170, 34, 0, 7); stroke(c, GOLD, 11)
    c.move_to(-66, -222); c.line_to(66, -222); c.curve_to(62, -110, 24, -96, 16, -84); c.line_to(16, -50); c.line_to(-16, -50); c.line_to(-16, -84); c.curve_to(-24, -96, -62, -110, -66, -222); c.close_path(); fillstroke(c, GOLD, INK, 9); rrect(c, -58, -52, 116, 50, 6); fillstroke(c, (0.35, 0.24, 0.16), INK, 7); text(c, "1ST", 0, -150, 48, INK); c.restore()
    rrect(c, 778, 900, 196, 84, 8); fillstroke(c, WHITE, INK, 7); text(c, "OUT OF", 876, 934, 28); text(c, "200,000,000", 876, 966, 25, RED)
    rrect(c, 60, 1330, 40, 390, 12); fillstroke(c, (0.60, 0.40, 0.26), INK, 9); rrect(c, 80, 1540, 680, 130, 16); fillstroke(c, (0.60, 0.40, 0.26), INK, 9); rrect(c, 96, 1470, 650, 100, 34); fillstroke(c, WHITE, INK, 8)
    rrect(c, 108, 1390, 220, 100, 40); fillstroke(c, (0.94, 0.95, 1.0), INK, 8); hx, hy = 262, 1392 - 3 * math.sin(t * 2); c.arc(hx, hy, 66, 0, 7); fillstroke(c, WHITE, INK, 11); c.save(); c.translate(hx, hy); c.rotate(-0.5); c.arc(0, -8, 69, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 8); c.restore()
    for d in (0, 44): c.move_to(hx - 8 + d, hy + 14); c.line_to(hx + 16 + d, hy + 14) if not ring else c.line_to(hx + 14 + d, hy + 4); 
    stroke(c, INK, 7); c.move_to(hx + 4, hy + 40); c.line_to(hx + 34, hy + (40 if not ring else 32)); stroke(c, INK, 7)
    br = 8 * math.sin(t * 2.4); c.move_to(290, 1590); c.curve_to(300, 1420 - br, 380, 1390 - br, 500, 1400 - br); c.curve_to(640, 1408 - br, 760, 1420, 772, 1600); c.close_path(); fillstroke(c, (0.45, 0.62, 0.86), INK, 10)
    for i in range(3): q = (t * 0.6 + i / 3) % 1; (not ring) and font_o(c, "z", 340 + 70 * q, 1290 - 150 * q, 54 + 36 * q, WHITE, INK, 10)
    rrect(c, 830, 1480, 190, 230, 12); fillstroke(c, (0.60, 0.40, 0.26), INK, 9); ax, ay = 925, 1392; j = 0.12 * math.sin(t * 70) * ring; fl = ease_out((t - hit) / 0.12) if t > hit else 0
    c.save(); c.translate(ax, ay + 40 * fl); c.scale(1 + 0.12 * fl, 1 - 0.35 * fl); c.rotate(j)
    for d in (-1, 1): c.arc(d * 48, -72, 32, 0, 7); fillstroke(c, GOLD, INK, 7); c.move_to(d * 44, 56); c.line_to(d * 62, 86); stroke(c, INK, 14)
    c.arc(0, 0, 78, 0, 7); fillstroke(c, RED, INK, 9); c.arc(0, 0, 56, 0, 7); fillstroke(c, WHITE, INK, 6); c.move_to(0, 0); c.line_to(0, -38); c.move_to(0, 0); c.line_to(26, 12); stroke(c, INK, 8); c.restore()
    if ring:
        for d in (-1, 1): [c.arc(ax + d * (100 + 0 * i), ay - 40, 24 + 26 * i, (-0.7 if d > 0 else math.pi - 0.7), (0.7 if d > 0 else math.pi + 0.7)) or stroke(c, RED, 8) for i in range(2)]
    if t > hit - 0.30:                                                    # the hand of a champion
        q = ease_in((t - hit + 0.30) / 0.30); x1, y1 = ax - 6, ay - 300 + 236 * q + 40 * fl; c.move_to(560, 1440); c.curve_to(620, 1200, 800, 1120, x1, y1 - 20); stroke(c, INK, 15); c.arc(x1, y1, 28, 0, 7); fillstroke(c, WHITE, INK, 9)
    burst(c, ax, ay, (t - hit) / 0.35, 100, 210, 12, GOLD, 11); slam(c, "SNOOZE", 400, 1225, 104, t, hit + 0.1, -0.07)


DRAW = [s_hook, s_acid, s_mucus, s_boss, s_fork, s_egg, s_win, s_bed]
CUT = {6}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound: 8-bit
NEW = {"start": 0.6, "level": 0.45, "gameover": 0.6, "hit8": 0.18, "blips": 1.2, "acid": 1.4, "squelch": 0.5, "roar": 0.8, "chomp": 0.12, "win": 1.0, "ringer": 1.2, "zoom": 0.35}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; hit = E(ONE) - 0.35; sn = E(SNOOZE) - 0.45
    ev = [(0.0, "start"), (at(ONLY, -0.05), "gameover")] + [(S(b) + 0.1, "level") for b in (L1, L2, FORK, REACH)] + [(S(L1) + 0.5, "acid"), (at(LEAK, 1.8), "zoom"), (at(STUCK, 0.1), "squelch"), (S(BOSS) + 0.1, "roar")]
    ev += [(S(BOSS) + 0.75 + 0.507 * i, "chomp") for i in range(6) if S(BOSS) + 0.75 + 0.507 * i < ck.scene_t[SHOTS.index(BOSS)][1] - 0.3] + [(at(FEW, 0.1), "blips"), (at(WRONG, 0.1), "hit8"), (at(ONE, 0.0), "zoom"), (hit, "hit8"), (hit + 0.1, "ding"), (S(WIN) + 0.05, "win"), (at(HALF, 0.05), "pop"), (at(HALF, 0.75), "pop")]
    return ev + [(at(SNOOZE, -0.15), "ringer"), (sn, "thud")] + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); ph = lambda f: np.cumsum(np.broadcast_to(f, n)) / sr; sq = lambda f: np.sign(np.sin(2 * np.pi * ph(f))); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same")
    def notes(fs, step, v=0.07): i = np.minimum((t / step).astype(int), len(fs) - 1); return v * np.convolve(sq(np.array(fs, float)[i]), np.ones(3) / 3, "same") * np.exp(-(t - i * step) * 9)
    if kind == "start": return notes([392, 392, 392, 784], 0.13)
    if kind == "level": return notes([523, 659, 784], 0.09)
    if kind == "gameover": return notes([494, 392, 330, 247], 0.12)
    if kind == "win": return notes([523, 659, 784, 1047, 784, 1047], 0.12)
    if kind == "hit8": return 0.10 * sq(420 - 1700 * t) * np.exp(-t * 16) + 0.10 * lo(4) * np.exp(-t * 20)
    if kind == "blips": return 0.045 * sq(900 - 500 * t / d) * ((t * 20) % 1 < 0.35) * np.minimum(1, (d - t) * 6)
    if kind == "acid": return 0.07 * (nz - lo(4)) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t)) * fade
    if kind == "squelch": return 0.16 * np.sin(2 * np.pi * ph(180 + 120 * np.sin(2 * np.pi * 7 * t))) * fade * (0.6 + 0.4 * lo(20))
    if kind == "roar": return 0.20 * np.sin(2 * np.pi * ph(95 - 35 * t / d)) * (0.6 + 0.4 * sq(27)) * fade + 0.12 * lo(18) * fade
    if kind == "chomp": return 0.16 * lo(5) * np.exp(-t * 38) + 0.10 * np.sin(2 * np.pi * 140 * t) * np.exp(-t * 30)
    if kind == "ringer": return 0.06 * (np.sin(2 * np.pi * 1900 * t) + np.sin(2 * np.pi * 2350 * t)) * (0.5 + 0.5 * sq(22)) * np.minimum(1, (d - t) * 8)
    return 0.10 * np.sin(2 * np.pi * ph(200 + 900 * t / d)) * fade
