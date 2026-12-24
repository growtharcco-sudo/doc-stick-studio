"""140 "She builds a hotel every month": hand-animated Reel. A period as a demolition movie. Red dust is the only 'blood' shown."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.allergy import ball, dog, flash
from films.angler import tag
from films.iceberg import speech

# beats (briefs/140_hotel_every_month.json)
BUILD, GUEST, ROOM, WAIT, NOBODY, SMASH, THATS, CRAMP, RUBBLE, MOST, TIMES, AGAIN, TIRED = range(13)
SHOTS = [BUILD, ROOM, WAIT, SMASH, CRAMP, MOST, TIMES, TIRED]
DUSK, DUSK2, ROSE, ROSE2, WALL, DWALL, STEEL = (0.99, 0.80, 0.76), (0.88, 0.52, 0.56), (0.93, 0.50, 0.56), (0.76, 0.32, 0.42), (1.0, 0.90, 0.84), (0.90, 0.62, 0.62), (0.42, 0.45, 0.55)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
NC, NR, CW, CH = 4, 6, 128, 112                                              # the hotel is NC x NR blocks
BALL = ball(1.0, STEEL, nu=30, nv=16)


def block(c, i, j, t, lit=True):
    """One room-block, drawn with its bottom left at the origin."""
    c.rectangle(0, -CH, CW, CH); fillstroke(c, WALL if (i + j) % 2 else (1.0, 0.84, 0.78), INK, 7); rrect(c, 32, -CH + 22, 64, 66, 8); fillstroke(c, (1.0, 0.88, 0.42) if lit and (i * 7 + j * 3 + int(t * 1.2)) % 6 else (0.34, 0.36, 0.50), INK, 6)
    c.move_to(64, -CH + 22); c.line_to(64, -CH + 88); stroke(c, INK, 4); c.rectangle(24, -24, 80, 11); fillstroke(c, ROSE, INK, 4)


def sign(c, x, y, s, t, k=1.0, r=0.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(r); SC(c, s * k)
    for d in (-1, 1): c.move_to(d * 130, 0); c.line_to(d * 130, 34); stroke(c, INK, 13)
    rrect(c, -218, -118, 436, 124, 16); fillstroke(c, ROSE2, INK, 11); text(c, "HOTEL WOMB", 0, -58, 58, WHITE)
    for i in range(5):
        cx = (i - 2) * 46; c.new_path(); [c.line_to(cx + (17 if m % 2 == 0 else 7.5) * math.sin(m * math.pi / 5), -26 - (17 if m % 2 == 0 else 7.5) * math.cos(m * math.pi / 5)) for m in range(10)]; c.close_path(); c.set_source_rgb(*(GOLD if (int(t * 6) + i) % 5 else WHITE)); c.fill()
    c.restore()


def hotel(c, x, y, s, t, k=1.0, lit=True):
    """(x, y) = bottom centre. k 0..1 builds it block by block, each one dropping in."""
    c.save(); c.translate(x, y); c.scale(s, s); n = NC * NR
    for j in range(NR):
        for i in range(NC):
            q = clamp((k * (n + 5) - (j * NC + i)) / 5)
            if q > 0: c.save(); c.translate((i - NC / 2) * CW, -j * CH - 420 * (1 - ease_out(q)) ** 2); block(c, i, j, t, lit); c.restore()
    if k > 0.2: rrect(c, -62, -100, 124, 100, 12); fillstroke(c, ROSE2, INK, 8); c.move_to(0, -98); c.line_to(0, 0); stroke(c, INK, 6); c.move_to(-92, -104); c.line_to(92, -104); c.line_to(74, -134); c.line_to(-74, -134); c.close_path(); fillstroke(c, GOLD, INK, 7)
    c.restore(); sign(c, x, y - NR * CH * s - 34 * s, s, t, ease_back((k - 0.92) / 0.08) if k > 0.92 else 0)


def wreck(c, x, y, s, t, u, side=1):
    """The hotel coming down, u seconds after the hit. The blow comes from the left when side = 1."""
    r = random.Random(5); c.save(); c.translate(x, y); c.scale(s, s)
    for j in range(NR - 1, -1, -1):
        for i in range(NC):
            vx, vy, w, dl = side * r.uniform(60, 520) * (0.5 + 0.16 * j) - 140 * (i < 1), r.uniform(80, 560), r.uniform(-4, 4), 0.05 * i + 0.04 * abs(j - 3); v = max(0, u - dl); x0, y0 = (i - NC / 2) * CW, -j * CH; g = 1900
            yy = y0 - vy * v + 0.5 * g * v * v; rest = r.uniform(-30, 26) - 24 * (j % 3); land = yy > rest
            if land: v2 = (vy + math.sqrt(max(0, vy * vy + 2 * g * (rest - y0)))) / g; yy = rest; v = min(v, v2)
            c.save(); c.translate(x0 + vx * v * 0.75 + CW / 2, yy - CH / 2); c.rotate(w * v); c.translate(-CW / 2, CH / 2); block(c, i, j, t, u < 0.1); c.restore()
    c.restore()


def dust(c, x, y, u, s=1.0, col=(0.86, 0.34, 0.38), seed=1):
    if not 0 < u < 1.9: return
    r = random.Random(seed)
    for i in range(26): a, d, q = r.uniform(math.pi, 2 * math.pi), r.uniform(120, 620), r.uniform(60, 150); k = ease_out(u / 1.2); c.arc(x + d * k * math.cos(a) * s, y + 0.62 * d * k * math.sin(a) * s, q * s * (0.35 + 0.8 * k), 0, 7); c.set_source_rgba(*[v * r.uniform(0.92, 1.12) for v in col], 0.80 * (1 - clamp((u - 0.4) / 1.5))); c.fill()


def hardhat(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.arc(0, 0, 37, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, GOLD, INK, 5); rrect(c, -46, -5, 96, 11, 5); fillstroke(c, GOLD, INK, 5); rrect(c, -8, -40, 16, 36, 6); fillstroke(c, (1, 0.88, 0.45), INK, 4); c.restore()


def builder(c, x, y, s, pose, t, face=1, talk=0): character(c, "girl", x, y, s, pose, t, face, t % 3.0 < 0.1, talk); hardhat(c, x, y - 224 * s, s)


def crane(c, x, y, t, hx, hy):
    for a, b in (((x, y), (x, 700)), ((x + 60, y), (x + 60, 700))): c.move_to(*a); c.line_to(*b)
    for i in range(12): c.move_to(x, y - 75 * i); c.line_to(x + 60, y - 75 * (i + 1))
    stroke(c, INK, 19)
    for a, b in (((x, y), (x, 700)), ((x + 60, y), (x + 60, 700))): c.move_to(*a); c.line_to(*b)
    for i in range(12): c.move_to(x, y - 75 * i); c.line_to(x + 60, y - 75 * (i + 1))
    stroke(c, GOLD, 9); c.move_to(x + 140, 712); c.line_to(hx - 90, 712); stroke(c, INK, 34); c.move_to(x + 140, 712); c.line_to(hx - 90, 712); stroke(c, GOLD, 18); c.move_to(hx, 720); c.line_to(hx, hy); stroke(c, INK, 7); c.arc(hx, hy + 14, 15, -1.2, 3.2); stroke(c, INK, 10)


def land(c, t):
    for i in range(4): x = (i * 380 + t * 18) % 1700 - 300; [c.arc(x + a, 770 + 90 * (i % 2) + b, r, 0, 7) or c.set_source_rgba(1, 1, 1, 0.55) or c.fill() for a, b, r in ((-52, 8, 36), (0, -10, 50), (56, 8, 38))]
    for d, col in ((0, (0.95, 0.66, 0.66)), (1, (0.92, 0.58, 0.60))):
        c.move_to(-600, GROUND + 5); [c.line_to(x, GROUND - 90 + 70 * d - 50 * math.sin(x * 0.0065 + 2 * d)) for x in range(-600, 1900, 40)]; c.line_to(1900, GROUND + 5); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 9)


# ------------------------------------------------------------------ shots
def s_build(c, ck, lips, t):
    g0 = ck.at([GUEST, 0]); e = ck.times[GUEST][1]; k = clamp(0.42 + 0.58 * t / 1.9); bg(c, DUSK, DUSK2, False); q = ease_inout((t - g0) / 0.6); cam(c, z=1.03 + 0.05 * clamp(t / 3) + 0.0 * q, shake=4 * (t < 1.9) + kick(t, 1.98, 18), t=t); land(c, t); hx = 560 + 170 * math.sin(t * 5); crane(c, 960, GROUND + 60, t, hx, 850 if t < 1.7 else 780) if t < g0 + 0.2 else None
    hotel(c, 580, 1700, 1.0, t, k); builder(c, 165, 1800, 1.85, "point" if t < g0 else "think", t)
    if t > g0: tag(c, "RESERVED FOR 1", 590, 1330, ease_back((t - g0 - 0.1) / 0.3), 78, RED, r=-0.05)


def s_room(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(ROOM)]; d0, d1 = ck.times[ROOM]; h = [d0 + (d1 - d0) * k for k in (0.02, 0.27, 0.56)]; bg(c, (1.0, 0.86, 0.82), (0.74, 0.40, 0.46), False); cam(c, z=1.02 + 0.05 * ease_inout((t - t0) / 3), shake=sum(kick(t, x + 0.2, 10, 0.2) for x in h), t=t)
    for x in range(-300, 1500, 130): c.rectangle(x, -300, 54, 300 + GROUND)
    c.set_source_rgba(1, 1, 1, 0.28); c.fill(); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8); rrect(c, 90, 720, 300, 330, 14); fillstroke(c, (0.99, 0.70, 0.62), INK, 10); c.arc(300, 820, 40, 0, 7); c.set_source_rgb(1, 0.92, 0.62); c.fill(); c.move_to(240, 724); c.line_to(240, 1046); stroke(c, INK, 7)
    k = ease_back((t - h[0]) / 0.35) if t > h[0] else 0
    if k > 0:                                                              # the bed
        c.save(); c.translate(385, 1700); c.scale(1, max(k, 0.01)); rrect(c, -330, -420, 60, 420, 18); fillstroke(c, ROSE2, INK, 10); rrect(c, -290, -170, 640, 110, 24); fillstroke(c, WHITE, INK, 10); rrect(c, -90, -205, 440, 130, 40); fillstroke(c, ROSE, INK, 10); rrect(c, -262, -248, 170, 92, 38); fillstroke(c, WHITE, INK, 9); [c.rectangle(x, -62, 26, 62) or fillstroke(c, ROSE2, INK, 8) for x in (-270, 310)]; c.move_to(100, -140); c.curve_to(68, -168, 82, -196, 100, -176); c.curve_to(118, -196, 132, -168, 100, -140); c.set_source_rgb(1, 1, 1); c.fill(); c.restore(); tag(c, "SOFT", 420, 1405, k * (t < e), 62, INK, GOLD, -0.05)
    k = ease_back((t - h[1]) / 0.35) if t > h[1] else 0
    if k > 0:                                                              # the minibar
        c.save(); c.translate(895, 1700); c.scale(1, max(k, 0.01)); rrect(c, -125, -330, 250, 330, 18); fillstroke(c, (0.90, 0.94, 0.98), INK, 11); rrect(c, -100, -304, 200, 278, 10); fillstroke(c, (0.62, 0.84, 0.96), INK, 6)
        for r_ in range(3): c.move_to(-100, -216 + 92 * r_); c.line_to(100, -216 + 92 * r_); stroke(c, INK, 6); [(rrect(c, -84 + 45 * i, -272 + 92 * r_, 32, 52, 7), fillstroke(c, (RED, GOLD, (0.45, 0.78, 0.45), ROSE)[(i + r_) % 4], INK, 5)) for i in range(4)]
        c.restore(); tag(c, "MINIBAR", 890, 1300, k, 58, INK, GOLD, 0.04)
    k = ease_out((t - h[2]) / 0.5) if t > h[2] else 0
    if k > 0:                                                              # the plumbing
        P = [(470, 700), (470, 1130), (1010, 1130), (1010, 700)]; L = 430 + 540 + 430
        for w, col in ((74, INK), (52, (0.90, 0.24, 0.30))):
            rem = L * k; c.move_to(*P[0])
            for a, b in zip(P, P[1:]): d = math.hypot(b[0] - a[0], b[1] - a[1]); f = min(1, max(0, rem / d)); c.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); rem -= d
            c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        for i in range(9): v = ((t * 0.6 + i / 9) % 1) * L * k; x, y = (470, 700 + v) if v < 430 else (470 + v - 430, 1130) if v < 970 else (1010, 1130 - (v - 970)); c.arc(x, y, 12, 0, 7); c.set_source_rgb(1, 0.75, 0.75); c.fill()
        tag(c, "BLOOD SUPPLY", 740, 960, ease_back((t - h[2] - 0.25) / 0.3) if t > h[2] + 0.25 else 0, 62, RED, r=-0.03)


def s_wait(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(WAIT)]; n0 = ck.at([NOBODY, 0]); hit = ck.times[NOBODY][1] - 0.4; u = t - t0; bg(c, (0.98, 0.84, 0.76), (0.66, 0.34, 0.40), False); cam(c, z=1.02 + 0.10 * ease_inout(u / 3.5), y=CY + 20, shake=kick(t, hit, 24), t=t); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)
    rrect(c, 640, 760, 330, 800, 16); fillstroke(c, (0.62, 0.76, 0.90), INK, 13); c.move_to(805, 766); c.line_to(805, 1556); stroke(c, INK, 11); [c.move_to(805 + d * 34, 1130) or c.line_to(805 + d * 34, 1240) for d in (-1, 1)]; stroke(c, GOLD, 13); text(c, "WELCOME", 805, 860, 60, WHITE, outline=0)
    c.save(); c.translate(290, 850); c.arc(0, 0, 112, 0, 7); fillstroke(c, WHITE, INK, 12); a = u * 8
    for i in range(12): g = i * math.pi / 6; c.move_to(84 * math.cos(g), 84 * math.sin(g)); c.line_to(98 * math.cos(g), 98 * math.sin(g))
    stroke(c, INK, 6); c.move_to(0, 0); c.line_to(80 * math.sin(a), -80 * math.cos(a)); stroke(c, INK, 9); c.move_to(0, 0); c.line_to(50 * math.sin(a / 12), -50 * math.cos(a / 12)); stroke(c, RED, 11); c.restore()
    builder(c, 290, 1640, 2.1, "think" if t < n0 else "deadpan", t); rrect(c, -40, 1430, 620, 330, 18); fillstroke(c, ROSE2, INK, 12); rrect(c, -60, 1396, 660, 56, 14); fillstroke(c, (0.99, 0.88, 0.80), INK, 10); text(c, "RECEPTION", 280, 1610, 76, WHITE); c.arc(500, 1392, 42, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, GOLD, INK, 8); c.rectangle(494, 1340, 12, 12); fillstroke(c, GOLD, INK, 5)
    if t > n0 - 0.1:                                                       # a lonely tumbleweed crosses the lobby
        q = (t - n0 + 0.1) * 420; c.save(); c.translate(1130 - q, 1700 - 70 * abs(math.sin(t * 6))); c.rotate(-t * 6)
        for i in range(8): c.rotate(0.8); c.save(); c.scale(1, 0.55); c.arc(0, 0, 72, 0, 7); c.restore(); stroke(c, (0.62, 0.45, 0.22), 8)
        c.restore()
    slam(c, "NO SHOW", 700, 1190, 112, t, hit, r=-0.08)


def s_smash(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(SMASH)]; p0 = ck.at([THATS, 0]); hit = ck.times[SMASH][0] + 0.62; u = t - hit; bg(c, DUSK, DUSK2, False); cam(c, z=1.0 + 0.04 * clamp((t - t0) / 3), shake=kick(t, hit, 60, 0.9) + kick(t, hit + 0.6, 26, 0.5), t=t); land(c, t); hx, hy = 600, 1700
    a = -1.25 + 1.62 * ease_in((t - t0 + 0.1) / (hit - t0 + 0.1)) if t < hit else 0.37 + 0.55 * math.sin(min(1.57, u * 2.4)) - 0.5 * ease_inout((u - 0.65) / 1.2); px, py, L = 150, 560, 850; bx, by = px + L * math.sin(a), py + L * math.cos(a)
    if u < 0: hotel(c, hx, hy, 0.95, t, 1.0)
    else: dust(c, hx, hy - 60, u, 1.1, seed=2); wreck(c, hx, hy, 0.95, t, u); sign(c, hx + 130 * min(u, 1.0), hy - 640 - 420 * u + 1050 * u * u if u < 1.05 else hy - 30, 0.9, t, 1, 2.2 * min(u, 1.05))
    c.move_to(px, py); c.line_to(bx, by - 60 * math.cos(a)); stroke(c, INK, 17); c.set_dash([20, 14]); c.move_to(px, py); c.line_to(bx, by - 60 * math.cos(a)); c.set_source_rgb(0.72, 0.75, 0.82); c.set_line_width(8); c.stroke(); c.set_dash([]); T.draw(c, BALL, bx, by, 112, T.rot(0.2, t * 2), outline=16)
    if u > 0: dust(c, hx, hy, u - 0.25, 1.2, seed=3)
    flash(c, t, hit); builder(c, 150, 1830, 1.7, "point" if u < 0 else "deadpan", t)
    slam(c, "= A PERIOD", 560, 1080, 140, t, ck.times[THATS][1] - 0.45, r=-0.06)


def s_cramp(c, ck, lips, t):
    t0, r0 = ck.scene_t[SHOTS.index(CRAMP)][0], ck.at([RUBBLE, 0]); u = t - t0; sq = abs(math.sin(u * 3.0)) ** 0.7; bg(c, (0.70, 0.26, 0.36), (0.56, 0.18, 0.28), False); cam(c, z=1.03, shake=7 * sq, t=t); gap = 330 - 105 * sq; r = random.Random(4)
    for i in range(22):                                                    # rubble on its way down
        q = (u * 0.32 + i / 22) % 1; x = CX + r.uniform(-1, 1) * (gap - 60); y = 720 + 1150 * q; c.save(); c.translate(x, y); c.rotate(r.uniform(-3, 3) + u * r.uniform(-1.5, 1.5)); k = r.uniform(0.55, 0.95); c.scale(k, k); c.translate(-CW / 2, CH / 2); block(c, i, i // 4, t, False); c.restore()
    for d in (-1, 1):
        X = CX + d * gap; c.move_to(CX + d * 900, 500); c.line_to(X + d * 60, 640); c.curve_to(X - d * 30, 900, X - d * 34 * sq, 1250, X, 1500); c.curve_to(X - d * 10, 1650, X - d * 70, 1800, X - d * 80, 2100); c.line_to(CX + d * 900, 2100); c.close_path(); fillstroke(c, ROSE, INK, 16)
        for i in range(4): y = 850 + 210 * i; c.move_to(X + d * 46, y); c.curve_to(X + d * 110, y + 40, X + d * 170, y + 40, X + d * 300, y + 10); stroke(c, (0.80, 0.34, 0.42), 10)
        fx, fy = X + d * 106, 1190; c.save(); c.translate(fx, fy); c.rotate(-d * 0.06 * sq)
        for e_ in (-1, 1): c.move_to(e_ * 52, -16); c.line_to(e_ * 20, 2); c.line_to(e_ * 52, 18); stroke(c, INK, 11); c.move_to(e_ * 62, -50); c.line_to(e_ * 14, -28); stroke(c, INK, 12)
        rrect(c, -44, 44, 88, 44, 12); fillstroke(c, WHITE, INK, 9); [c.move_to(-22 + 22 * i, 46) or c.line_to(-22 + 22 * i, 86) for i in range(3)]; stroke(c, INK, 5); c.restore()
        for i in range(3): q = (t * 1.5 + i / 3) % 1; c.arc(fx + d * (30 + 60 * q), fy - 110 - 60 * math.sin(math.pi * q) + 40 * q, 11, 0, 7); c.set_source_rgba(0.55, 0.80, 0.98, 1 - q); c.fill()
    slam(c, "SQUEEZE!", 540, 770, 130, t, r0 + 0.25, r=-0.05)


def s_most(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(MOST)]; u = t - t0; hit = ck.times[MOST][1] - 0.5; bg(c, (0.60, 0.86, 0.96), (0.98, 0.86, 0.60), False); cam(c, z=1.0 + 0.05 * ease_inout(u / 3), shake=kick(t, hit, 20), t=t); c.rectangle(-300, 1330, 1700, GROUND - 1330); c.set_source_rgb(0.25, 0.62, 0.84); c.fill()
    for i in range(3): c.move_to(-300, 1380 + 62 * i); [c.line_to(x, 1380 + 62 * i + 8 * math.sin(x * 0.03 + t * 3 + i)) for x in range(-300, 1400, 24)]; c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(7); c.stroke()
    c.rectangle(-300, GROUND - 20, 1700, 900); fillstroke(c, (0.98, 0.86, 0.60), INK, 8)
    c.save(); c.translate(515, 1770); c.move_to(300, -40); c.line_to(300, -760); stroke(c, INK, 22); c.move_to(300, -40); c.line_to(300, -760); stroke(c, WHITE, 11); c.arc(300, -640, 250, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, RED, INK, 11)
    for i in range(1, 5, 2): a, b = math.pi * (1 + i / 5), math.pi * (1 + (i + 1) / 5); c.move_to(300, -640); c.arc(300, -640, 245, a, b); c.close_path(); fillstroke(c, WHITE, INK, 6)
    c.restore(); dog(c, 520, 1770, 1.45, t) if False else beach_dog(c, 470, 1770, 1.5, t); q = ease_out((u - 0.2) / 1.0); k = ease_back((u - 0.1) / 0.3) if u > 0.1 else 0; c.save(); c.translate(340, 830); SC(c, k); text(c, f"{int(98 * q)}%", 0, 60, 250, INK, outline=30); c.restore()
    slam(c, "NEVER DO THIS", 430, 1010, 88, t, hit, r=-0.04)


def beach_dog(c, x, y, s, t):
    """A dog who has never had a period, on a towel."""
    c.save(); c.translate(x, y); c.scale(s, s); col, d2 = (0.86, 0.64, 0.40), (0.62, 0.42, 0.26); c.move_to(-270, 6); c.line_to(210, 6); c.line_to(240, 34); c.line_to(-240, 34); c.close_path(); fillstroke(c, ROSE, INK, 6)
    w = 0.35 * math.sin(t * 12); c.save(); c.translate(-196, -58); c.rotate(-0.5 + w); c.move_to(0, 0); c.curve_to(-30, -20, -46, -60, -36, -92); stroke(c, INK, 28); c.move_to(0, 0); c.curve_to(-30, -20, -46, -60, -36, -92); stroke(c, col, 16); c.restore()
    c.save(); c.translate(-80, -56); c.scale(2.2, 1); c.arc(0, 0, 60, 0, 7); c.restore(); fillstroke(c, col, INK, 7)
    for xx in (-170, 20): c.move_to(xx, -20); c.line_to(xx + 80, -10); stroke(c, INK, 32); c.move_to(xx, -20); c.line_to(xx + 80, -10); stroke(c, col, 20)
    hx, hy = 96, -140 + 3 * math.sin(t * 3); c.move_to(30, -80); c.line_to(hx - 10, hy + 20); stroke(c, INK, 74); c.move_to(30, -80); c.line_to(hx - 10, hy + 20); stroke(c, col, 60); c.arc(hx, hy, 62, 0, 7); fillstroke(c, col, INK, 7); c.save(); c.translate(hx + 58, hy + 18); c.scale(1.25, 0.85); c.arc(0, 0, 36, 0, 7); c.restore(); fillstroke(c, (0.96, 0.84, 0.68), INK, 7); c.arc(hx + 96, hy + 4, 13, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(hx + 60, hy + 22, 22, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 6)
    c.save(); c.translate(hx - 34, hy - 34); c.rotate(0.25 + 0.05 * math.sin(t * 4)); c.save(); c.scale(0.5, 1); c.arc(0, 46, 56, 0, 7); c.restore(); fillstroke(c, d2, INK, 7); c.restore()
    for e in (4, 46): rrect(c, hx + e - 22, hy - 30, 42, 30, 10); c.set_source_rgb(0.08, 0.08, 0.10); c.fill(); c.move_to(hx + e - 12, hy - 22); c.line_to(hx + e - 2, hy - 22); stroke(c, WHITE, 5)
    c.move_to(hx - 40, hy - 22); c.line_to(hx + 60, hy - 22); stroke(c, (0.08, 0.08, 0.10), 8); c.move_to(182, 0); c.line_to(236, 0); c.line_to(226, -70); c.line_to(192, -70); c.close_path(); fillstroke(c, (0.98, 0.62, 0.26), INK, 6); c.move_to(214, -70); c.line_to(228, -112); stroke(c, RED, 8); c.restore()


def s_times(c, ck, lips, t):
    t0, a0 = ck.scene_t[SHOTS.index(TIMES)][0], ck.at([AGAIN, 0]); u = t - t0; stop = ck.times[TIMES][1] - 0.15; P = 0.42; bg(c, DUSK, DUSK2, False); cam(c, z=1.0, shake=(9 if t < stop else 0) + kick(t, a0 + 1.0, 18), t=t); land(c, t); hx, hy, s = 560, 1720, 0.80
    if t < stop:                                                           # build, smash, build, smash
        q = (u / P) % 2; n = int(u / P / 2)
        if q < 1: hotel(c, hx, hy, s, t, ease_out(q * 1.25))
        else: wreck(c, hx, hy, s, t, (q - 1) * 0.55, 1 if n % 2 else -1); dust(c, hx, hy, (q - 1) * 0.6 + 0.02, 0.8, seed=n)
    elif t < a0 + 0.1: wreck(c, hx, hy, s, t, 2.0)
    else: hotel(c, hx, hy, s, t, clamp((t - a0 - 0.1) / 0.95))
    k = clamp(u / (stop - t0)); n = int(450 * k ** 1.3); c.save(); c.translate(CX, 800); SC(c, 1 + 0.05 * abs(math.sin(t * 26)) * (k < 1)); rrect(c, -300, -100, 600, 176, 24); fillstroke(c, (0.07, 0.07, 0.13), WHITE, 9); text(c, "HOTELS", 0, -46, 44, (0.68, 0.72, 0.86)); text(c, f"{n}", 0, 54, 112, GOLD); c.restore(); builder(c, 130, 1840, 1.6, "point" if t > a0 else "shrug", t)


def s_tired(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(TIRED)]; D = ck.times[TIRED]; h = D[0] + (D[1] - D[0]) * 0.42; hit = D[1] - 0.45; bg(c, (0.86, 0.90, 0.96), (0.72, 0.60, 0.54), False); cam(c, z=1.02 + 0.08 * ease_inout((t - h) / 0.6), y=CY + 40 * ease_inout((t - h) / 0.6), shake=kick(t, hit, 18), t=t); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)
    rrect(c, 600, 730, 330, 270, 10); fillstroke(c, WHITE, INK, 11); c.save(); c.rectangle(606, 736, 318, 258); c.clip(); c.rectangle(606, 736, 318, 258); c.set_source_rgb(*DUSK); c.fill(); hotel(c, 765, 992, 0.30, 1.0, 1.0); c.restore()
    rrect(c, 60, 1290, 700, 330, 60); fillstroke(c, (0.36, 0.60, 0.64), INK, 12); rrect(c, 20, 1400, 130, 260, 46); fillstroke(c, (0.44, 0.70, 0.73), INK, 11); rrect(c, 670, 1400, 130, 260, 46); fillstroke(c, (0.44, 0.70, 0.73), INK, 11); rrect(c, 130, 1510, 560, 130, 34); fillstroke(c, (0.44, 0.70, 0.73), INK, 11)
    hx, hy = 250, 1385 + 4 * math.sin(t * 2.2); c.move_to(hx + 20, hy + 60); c.line_to(400, 1500); c.line_to(560, 1500); c.line_to(640, 1610); stroke(c, INK, 17); c.move_to(400, 1500); c.line_to(530, 1530); c.line_to(612, 1640); stroke(c, INK, 17); c.move_to(hx + 40, hy + 70); c.line_to(300, 1540); c.line_to(420, 1490); stroke(c, INK, 15)
    c.move_to(300, 1462); c.line_to(448, 1520); c.line_to(400, 1560); c.line_to(300, 1540); c.close_path(); fillstroke(c, PINK, INK, 9); c.move_to(hx - 58, hy + 6); c.curve_to(hx - 120, hy + 30, hx - 120, hy + 90, hx - 84, hy + 116); stroke(c, INK, 19); c.arc(hx, hy, 74, 0, 7); fillstroke(c, WHITE, INK, 12); c.save(); c.translate(hx - 6, hy - 26); c.rotate(-0.35); hardhat(c, 0, 0, 1.9); c.restore()
    for d in (-6, 42): c.move_to(hx + d - 13, hy + 14); c.line_to(hx + d + 13, hy + 14); stroke(c, INK, 8)
    c.move_to(hx + 4, hy + 46); c.line_to(hx + 36, hy + 46); stroke(c, INK, 7); rrect(c, 392, 1412, 116, 100, 26); fillstroke(c, RED, INK, 9); rrect(c, 430, 1386, 40, 32, 8); fillstroke(c, (0.75, 0.16, 0.20), INK, 7)
    k = ease_inout((t - h) / 0.5); bx = 1330 - 380 * k; character(c, "boy", bx, GROUND + 90, 2.1, "point", t, -1, t % 2.7 < 0.1)
    if k > 0: c.save(); c.translate(bx - 158, GROUND + 90 - 372); c.rotate(-0.12 + 0.04 * math.sin(t * 5)); rrect(c, -52, -92, 104, 170, 10); fillstroke(c, (0.45, 0.27, 0.17), INK, 9); [rrect(c, -40 + 42 * i, -78 + 42 * j, 34, 34, 5) or fillstroke(c, (0.56, 0.35, 0.22), INK, 4) for i in range(2) for j in range(2)]; c.rectangle(-54, 6, 108, 74); fillstroke(c, GOLD, INK, 8); c.restore()
    speech(c, 480, 1180, "ZZZ", ease_back((t - t0 - 0.4) / 0.3) if t > t0 + 0.4 else 0, (-150, 120), 74, (0.35, 0.40, 0.60))


DRAW = [s_build, s_room, s_wait, s_smash, s_cramp, s_most, s_times, s_tired]
CUT = {3}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"hammer": 0.12, "deskbell": 0.9, "wind2": 1.6, "swing": 0.6, "boom": 1.7, "debris": 1.2, "grind": 0.7, "waves": 2.0, "stack": 0.09, "small": 0.35, "sigh": 0.9}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; r0, r1 = ck.times[ROOM]; hit = ck.times[SMASH][0] + 0.62; stop = E(TIMES) - 0.15; T0 = S(TIMES)
    ev = [(0.05 + 0.19 * i, "hammer") for i in range(10)] + [(1.98, "ding"), (at(GUEST, 0.12), "pop")] + [(r0 + (r1 - r0) * k + 0.05, "pop") for k in (0.02, 0.27, 0.56)] + [(S(WAIT) + 0.15, "deskbell"), (at(NOBODY, 0.1), "wind2"), (E(NOBODY) - 0.38, "thud")]
    ev += [(hit - 0.6, "swing"), (hit, "boom"), (hit + 0.45, "debris"), (E(THATS) - 0.43, "thud")] + [(S(CRAMP) + 0.15 + 1.047 * i, "grind") for i in range(4) if S(CRAMP) + 0.15 + 1.047 * i < ck.scene_t[SHOTS.index(CRAMP)][1] - 0.4] + [(S(MOST) + 0.1, "waves"), (E(MOST) - 0.48, "pop")]
    i = 0
    while T0 + 0.42 * (2 * i + 1) < stop: ev += [(T0 + 0.84 * i + 0.05, "stack"), (T0 + 0.42 * (2 * i + 1), "small")]; i += 1
    ev += [(at(AGAIN, 0.15 + 0.16 * i), "stack") for i in range(6)] + [(at(AGAIN, 1.1), "ding"), (S(TIRED) + 0.3, "sigh")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "hammer": return 0.09 * (S(820) + 0.5 * S(1730)) * np.exp(-t * 60) + 0.10 * lo(4) * np.exp(-t * 70)
    if kind == "deskbell": return 0.10 * (S(2093) + 0.5 * S(4186)) * np.exp(-t * 6)
    if kind == "wind2": return 0.22 * lo(26) * fade * (0.6 + 0.4 * S(0.9))
    if kind == "swing": return 0.22 * lo(9) * (t / d) ** 2 * np.minimum(1, (d - t) * 30)
    if kind == "boom": return 0.55 * lo(26) * np.exp(-t * 3.4) + 0.35 * S(62 - 18 * np.minimum(t, 1)) * np.exp(-t * 4.5)
    if kind == "debris": return 0.22 * lo(5) * np.exp(-((t * 13 + 0.3 * S(3)) % 1) * 6) * np.exp(-t * 2.4)
    if kind == "grind": return 0.16 * lo(12) * fade * (0.6 + 0.4 * S(23)) + 0.07 * S(85 + 25 * t) * fade
    if kind == "waves": return 0.12 * lo(7) * fade * (0.55 + 0.45 * S(0.8))
    if kind == "stack": return 0.16 * S(260) * np.exp(-t * 48) + 0.08 * lo(4) * np.exp(-t * 60)
    if kind == "small": return 0.20 * lo(12) * np.exp(-t * 11)
    return 0.05 * lo(8) * fade + 0.05 * S(330 - 150 * t / d) * fade
