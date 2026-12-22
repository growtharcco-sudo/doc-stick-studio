"""127 "Post-nut clarity": hand-animated Reel. A brain drives through fog; a REAL/FAKE coin decides the verdict."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD

# beats (briefs/127_post_nut_clarity.json)
HOOK, FLIP, FOG, BOTH, BAD, LIFT, BUT, SAD, SURVEY, HELP, REAL, TESTED, EX = range(13)
SHOTS = [HOOK, FOG, BAD, LIFT, BUT, SURVEY, HELP, REAL, EX]
SKY, SEA = (0.70, 0.87, 0.95), (0.36, 0.62, 0.80)


# ------------------------------------------------------------------ models
DIM = np.array([1.18, 0.86, 0.98])


def _surf(a, b, lift=1.0):
    x, y, z = math.sin(b) * math.cos(a), -math.cos(b), math.sin(b) * math.sin(a); r = 1 + 0.035 * math.cos(9 * a) * math.sin(b) ** 2 + 0.03 * math.cos(8 * b)
    return np.array([x, y * (0.80 if y > 0 else 1), z]) * DIM * r * lift


def _brain():
    m = T.Mesh(); nu, nv = 44, 26
    for i in range(nu):
        for j in range(nv):
            a, a2, b, b2 = 2 * math.pi * i / nu, 2 * math.pi * (i + 1) / nu, math.pi * j / nv, math.pi * (j + 1) / nv
            m.add([_surf(a, b), _surf(a2, b), _surf(a2, b2), _surf(a, b2)], (0.98, 0.64, 0.72), (0, 0, 0))
    return m


def _folds():
    """Wiggly grooves on the brain's surface, plus the split between its two halves."""
    out = []
    for row, (b0, amp, k, n) in enumerate(((0.55, 0.13, 5, 5), (0.98, 0.17, 7, 7), (1.45, 0.17, 8, 8), (1.92, 0.15, 7, 7), (2.38, 0.12, 5, 5))):
        for i in range(n):
            a0 = 2 * math.pi * (i + 0.37 * row) / n; ln = 2 * math.pi / n * 0.74
            out.append(np.array([_surf(a0 + ln * u, b0 + amp * math.sin(u * 2 * math.pi * 1.25 + row + i), 1.004) for u in np.linspace(0, 1, 16)]))
    return out


def _coin():
    m = T.Mesh(); n = 40; d = 0.12
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; p, q = (math.cos(a), math.sin(a)), (math.cos(b), math.sin(b))
        m.add([(*p, -d), (*q, -d), (*q, d), (*p, d)], (0.86, 0.60, 0.14) if i % 2 else (0.96, 0.72, 0.22), (0, 0, 0))
        for z in (-d, d): m.add([(0, 0, z), (*p, z), (*q, z), (*q, z)], (0.98, 0.78, 0.28), (0, 0, 0))
    return m


BRAIN, FOLDS, COIN, PHONE = _brain(), _folds(), _coin(), T.box(1.0, 2.0, 0.13, (0.20, 0.20, 0.24))


def on_face(c, R, x, y, s, z, fn):
    """Run fn() drawing flat on a turned face at depth z (front z<0), if it faces the camera."""
    n = R @ np.array([0, 0, math.copysign(1.0, z)])
    if n[2] > -0.04: return
    u, v, o = R @ np.array([1.0, 0, 0]), R @ np.array([0, math.copysign(1.0, -z), 0]), R @ np.array([0, 0, z])
    c.save(); c.transform(cairo.Matrix(u[0], u[1], v[0], v[1], x + o[0] * s, y + o[1] * s)); fn(); c.restore()


def coin(c, x, y, s, R):
    T.draw(c, COIN, x, y, s, R, persp=0, outline=16, shine=False)
    for z, w, col in ((-0.12, "REAL", (0.10, 0.45, 0.25)), (0.12, "FAKE", RED)):
        def face(): c.arc(0, 0, s * 0.82, 0, 7); stroke(c, (0.80, 0.54, 0.12), 8); text(c, w, 0, s * 0.17, s * 0.50, col)
        on_face(c, R, x, y, s, z, face)


def brain(c, x, y, s, ry, t, look=(0, 0), lid=0.0, rx=0.0):
    R = T.rot(rx, ry); T.draw(c, BRAIN, x, y, s, R, outline=14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ln in FOLDS:
        q = ln @ R.T; nz = (ln / DIM ** 2) @ R.T; f = 7.0 / (7.0 + q[:, 2]); on = False
        for (px, py, _), n_, g in zip(q, nz, f):
            if n_[2] < -0.12: (c.line_to if on else c.move_to)(x + px * g * s, y + py * g * s); on = True
            else: on = False
    c.set_source_rgb(0.74, 0.30, 0.44); c.set_line_width(0.055 * s); c.stroke()
    eyes(c, x, y - 0.05 * s, t, look, s=s / 62)
    if lid:                                                              # sleepy or smitten lids
        for d in (-1, 1):
            r = 15 * s / 62; c.save(); c.translate(x + d * 17 * s / 62, y - 0.05 * s); c.rectangle(-r - 4, -r - 4, 2 * r + 8, (2 * r + 4) * lid); c.clip(); c.arc(0, 0, r + 1, 0, 7); fillstroke(c, (0.95, 0.55, 0.64), INK, 4); c.restore()


def fog(c, t, a, speed=260, y0=640, y1=1700, seed=3, col=(0.93, 0.93, 0.95), away=0.0):
    if a <= 0.01: return
    r = random.Random(seed)
    for i in range(24):
        w = r.uniform(230, 420); x = (r.uniform(0, 2000) - t * speed * r.uniform(0.6, 1.3)) % 2000 - 460 - 2200 * away * r.uniform(0.7, 1.4); y = r.uniform(y0, y1) + 20 * math.sin(t + i)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(0.55, *col, a * 0.75); g.add_color_stop_rgba(1, *col, 0)
        c.save(); c.translate(x, y); c.scale(w, w * 0.55); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()


def car(c, x, y, col, t, spin, tilt=0.0, look=(1, 0), lid=0.0, bow=False, s=1.0, bounce=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(tilt); b = bounce * 5 * math.sin(t * 23)
    brain(c, -20, -262 + b * 1.5, 112, -0.35 + 0.05 * math.sin(t * 5), t, look, lid)
    if bow:
        c.save(); c.translate(40, -368 + b * 1.5); c.rotate(0.2)
        for d in (-1, 1): c.move_to(0, 0); c.line_to(d * 44, -26); c.line_to(d * 44, 26); c.close_path(); fillstroke(c, PINK, INK, 6)
        c.arc(0, 0, 11, 0, 7); fillstroke(c, PINK, INK, 5); c.restore()
    c.move_to(118, -178 + b); c.line_to(66, -300 + b); stroke(c, INK, 14); c.move_to(118, -178 + b); c.line_to(68, -296 + b); stroke(c, (0.62, 0.82, 0.93), 6)
    c.move_to(-290, -70 + b); c.curve_to(-300, -170 + b, -250, -190 + b, -180, -188 + b); c.line_to(130, -188 + b); c.curve_to(220, -180 + b, 300, -160 + b, 306, -70 + b); c.close_path(); fillstroke(c, col, INK, 10)
    rrect(c, -304, -82 + b, 620, 34, 14); fillstroke(c, (0.82, 0.84, 0.87), INK, 8); c.arc(280, -128 + b, 21, 0, 7); fillstroke(c, (1, 0.93, 0.55), INK, 7)
    c.move_to(-60, -186 + b); c.line_to(-60, -84 + b); c.move_to(80, -186 + b); c.line_to(80, -84 + b); stroke(c, INK, 6)
    for wx in (-185, 185):
        c.save(); c.translate(wx, -52); c.arc(0, 0, 58, 0, 7); fillstroke(c, (0.2, 0.2, 0.22), INK, 6); c.arc(0, 0, 25, 0, 7); fillstroke(c, (0.8, 0.82, 0.85), INK, 5); c.rotate(spin)
        for _ in range(4): c.rotate(math.pi / 2); c.move_to(8, 0); c.line_to(23, 0)
        stroke(c, INK, 5); c.restore()
    c.restore()


def beam(c, x, y, s=1.0):
    g = cairo.LinearGradient(x, 0, x + 620 * s, 0); g.add_color_stop_rgba(0, 1, 0.93, 0.5, 0.75); g.add_color_stop_rgba(1, 1, 0.93, 0.5, 0)
    c.move_to(x, y - 16); c.line_to(x + 620 * s, y - 130 * s); c.line_to(x + 620 * s, y + 150 * s); c.line_to(x, y + 16); c.close_path(); c.set_source(g); c.fill()


def roadsign(c, x, s, lines, size=52, col=(0.98, 0.78, 0.25)):
    c.save(); c.translate(x, GROUND); c.scale(s, s); c.rectangle(-12, -330, 24, 330); fillstroke(c, (0.55, 0.57, 0.6), INK, 6)
    c.translate(0, -430); c.save(); c.rotate(math.pi / 4); rrect(c, -128, -128, 256, 256, 22); fillstroke(c, col, INK, 9); c.restore()
    for i, l in enumerate(lines): text(c, l, 0, (i - (len(lines) - 1) / 2) * size * 1.05 + size * 0.36, size)
    c.restore()


def road(c, d, wall):
    bg(c, wall, (0.42, 0.44, 0.48), True)


def lane(c, d):
    for i in range(-2, 9): x = i * 260 - d % 260 - 200; rrect(c, x, GROUND + 130, 150, 20, 8); c.set_source_rgb(0.95, 0.93, 0.86); c.fill()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    f0 = ck.at([FLIP, 0]); e = ck.scene_t[0][1]; pop = 0.55; bg(c)
    cam(c, z=1 + 0.04 * clamp(t / 3), shake=kick(t, pop, 20), t=t); clear = ease_out((t - pop) / 0.4)
    q = ease_inout((t - f0 + 0.1) / 0.3); bx, by, bs = CX, 960, 235 * (1 - 0.42 * q)
    by = 960 + 210 * q
    burst(c, bx, by, (t - pop) / 0.5, 260, 520, 18, GOLD, 14)
    brain(c, bx, by, bs * (1 + 0.10 * math.exp(-max(0, t - pop) * 6) * (t > pop)), -0.4 + 0.5 * math.sin(t * 1.3), t, (0, -0.9 * q), 0.55 * (1 - clear), 0.1)
    fog(c, t, 0.50 * (1 - clear), 120, 760, 1250, away=0.6 * clear)
    if t > f0 - 0.1:                                                       # the coin toss
        k = clamp((t - f0 + 0.1) / max(0.5, e - f0 - 0.1)); y = 1040 - 215 * (4 * min(k * 1.15, 0.5) * (1 - min(k * 1.15, 0.5))); coin(c, CX, y, 95 + 60 * ease_out(k * 3), T.rot((t - f0) * 13, 0.15))
    doc(c, 190, 1.6, "deadpan" if t < f0 else "think", t, lips)


def s_fog(c, ck, lips, t):
    t0, m = ck.at([FOG, 0]), ck.at([BOTH, 0]); d = 900 * (t - t0 + 0.2); road(c, d, (0.80, 0.82, 0.86))
    cam(c, y=CY + 40, z=0.92, r=0.012 * math.sin(t * 2.1), shake=2.5, t=t); lane(c, d)
    for i, (l, z) in enumerate(((["SLOW", "DOWN"], 58), (["BAD", "IDEA"], 66), (["NO.", "STOP."], 66), (["TURN", "BACK"], 60))): roadsign(c, 1500 + i * 950 - d, 1.0, l, z, (0.98, 0.78, 0.25) if i != 2 else (0.95, 0.42, 0.36))
    fog(c, t, 0.55, 420, 700, 1500, seed=8)
    k = ease_out((t - m + 0.05) / 0.7); w = 26 * math.sin(t * 2.6)
    if t > m - 0.1: beam(c, -420 + 640 * k + 250, GROUND - 160, 0.8); car(c, -420 + 640 * k, GROUND - 10, (0.96, 0.72, 0.30), t + 1, t * 16, 0.02 * math.sin(t * 4), (1, 0), 0.5, True, 0.86)
    x = 470 + w + 330 * k; beam(c, x + 290, GROUND + 70 - 128, 0.9); car(c, x, GROUND + 80, RED, t, t * 16, 0.02 * math.sin(t * 3), (1, 0.1), 0.5, False, 1.0)
    fog(c, t, 0.42, 700, 1150, 1750, seed=5)


def hearts(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 70); c.curve_to(-90, 10, -80, -70, -35, -70); c.curve_to(-15, -70, 0, -55, 0, -40); c.curve_to(0, -55, 15, -70, 35, -70); c.curve_to(80, -70, 90, 10, 0, 70); c.set_source_rgba(*RED, a); c.fill(); c.restore()


def phone(c, x, y, s, R, msgs, t):
    """msgs: (time, mine?, text)"""
    T.draw(c, PHONE, x, y, s, R, persp=0, outline=16)
    def screen():
        w, h = s * 0.90, s * 1.86; rrect(c, -w / 2, -h / 2, w, h, 26); fillstroke(c, (0.97, 0.97, 0.98), INK, 4); c.save(); rrect(c, -w / 2, -h / 2, w, h, 26); c.clip()
        c.rectangle(-w / 2, -h / 2, w, 104); c.set_source_rgb(0.90, 0.91, 0.93); c.fill(); text(c, "MY EX", 0, -h / 2 + 72, 46)
        yy = -h / 2 + 150
        for a, mine, m in msgs:
            if t < a: break
            k = ease_back((t - a) / 0.25); bw = text_w(c, m, 44) + 56; bx = w / 2 - 22 - bw if mine else -w / 2 + 22
            c.save(); c.translate(bx + (bw if mine else 0), yy + 44); c.scale(k, k); rrect(c, -bw if mine else 0, -44, bw, 88, 34); c.set_source_rgb(*(BLUE if mine else (0.85, 0.86, 0.88))); c.fill()
            text(c, m, -bw / 2 if mine else bw / 2, 16, 44, WHITE if mine else INK); c.restore(); yy += 112
        c.restore()
    on_face(c, R, x, y, s, -0.065, screen)


def s_bad(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(BAD)][0]; bg(c, (0.30, 0.30, 0.44), (0.24, 0.24, 0.36)); a = t0 + 0.75; b = a + 0.55
    cam(c, z=1.0 + 0.10 * ease_out((t - b) / 0.2), shake=kick(t, a, 14, 0.25) + kick(t, b, 22), t=t); q = ease_back((t - t0 - 0.05) / 0.5)
    c.arc(150, 760, 62, 0, 7); c.set_source_rgb(1, 0.95, 0.75); c.fill(); c.arc(178, 742, 54, 0, 7); c.set_source_rgb(0.30, 0.30, 0.44); c.fill()
    phone(c, 700, 1130, 390 * q, T.rot(0.06, (1 - q) * 4 + 0.22 * math.sin(t * 2), 0.06), [(a, True, "u up?"), (b, True, "miss u")], t)
    for i in range(6): k = ((t - t0) * 0.7 + i / 6) % 1; hearts(c, 250 + 70 * math.sin(i * 2 + t * 2), 1200 - 420 * k, 0.35, 1 - k)
    brain(c, 235, 1330, 150, 0.35, t, (1, -0.4), 0.45)
    fog(c, t, 0.35, 160, 1350, 1750, seed=6, col=(0.75, 0.75, 0.88))


def s_lift(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(LIFT)][0]; stop = t0 + 0.75; k = ease_out((t - t0) / 0.75); gone = ease_in((t - stop + 0.1) / 0.5) if t < stop + 0.4 else 1.0
    sky = tuple(a + (b - a) * gone for a, b in zip((0.80, 0.82, 0.86), SKY)); road(c, 0, sky); edge = 700; tee = (t > stop) * (0.05 + 0.055 * math.sin((t - stop) * 4.2))
    cam(c, y=CY + 40, z=0.92 + 0.10 * ease_inout((t - stop - 0.3) / 0.8), shake=kick(t, stop, 24), t=t)
    c.rectangle(edge, GROUND - 4, 2500, 2500); c.set_source_rgb(*sky); c.fill(); c.rectangle(edge, GROUND + 250, 2500, 2000); c.set_source_rgb(*SEA); c.fill()
    for i in range(7): x = edge + 40 + i * 90 + 18 * math.sin(t * 2 + i); c.move_to(x, GROUND + 285 + 26 * (i % 2)); c.rel_curve_to(14, -14, 30, -14, 44, 0)
    stroke(c, WHITE, 6)
    c.move_to(-900, GROUND); c.line_to(edge, GROUND)
    for i in range(8): c.line_to(edge - (34 if i % 2 == 0 else 6), GROUND + 60 + i * 60)
    c.line_to(-900, GROUND + 600); c.close_path(); fillstroke(c, (0.62, 0.47, 0.34), INK, 9); c.rectangle(-900, GROUND, 900 + edge, 46); fillstroke(c, (0.42, 0.44, 0.48), INK, 9)
    if gone > 0.05:                                                        # sun comes out
        c.save(); c.translate(870, 800); c.rotate(t * 0.6); g = ease_back(gone)
        for i in range(12): c.rotate(math.pi / 6); c.move_to(95 * g, 0); c.line_to(140 * g, 0)
        stroke(c, (0.98, 0.70, 0.15), 14); c.arc(0, 0, 72 * g, 0, 7); fillstroke(c, (1, 0.83, 0.25), INK, 8); c.restore()
    x = -500 + 1080 * k; c.save(); c.translate(edge - 40, GROUND); c.rotate(tee); c.translate(-(edge - 40), -GROUND)
    if t < stop: beam(c, x + 290, GROUND - 130, 0.9)
    car(c, x, GROUND, RED, t, min(t, stop) * 16, 0.05 * math.exp(-max(0, t - stop) * 5) * (t > stop), (0.6, 1.0) if t > stop + 0.25 else (1, 0), 0.5 * (1 - gone), bounce=1 if t < stop else 0); c.restore()
    for i in range(5):
        q = (t - stop - 0.1 * i) / 0.9
        if 0 < q < 1: c.arc(edge + 14 + 22 * i, GROUND + 20 + 620 * q * q, 11 + 3 * (i % 3), 0, 7); fillstroke(c, (0.62, 0.47, 0.34), INK, 5)
    fog(c, t, 0.75 * (1 - gone), 300, 700, 1600, seed=8, away=gone)


def cloud(c, x, y, s, t, rain=True, col=(0.55, 0.60, 0.70), bolt=0):
    if s < 0.02: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if rain:
        for i in range(9): k = (t * 1.6 + i * 0.37) % 1; c.move_to(-105 + 26 * i, 40 + 330 * k); c.rel_line_to(-6, 30)
        c.set_source_rgba(0.25, 0.50, 0.85, 0.85); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    def sh():
        for px, py, r in ((-90, 10, 52), (-35, -30, 68), (40, -26, 62), (95, 12, 48), (0, 18, 58)): c.new_sub_path(); c.arc(px, py, r, 0, 7)
    sh(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke(); sh(); c.set_source_rgb(*col); c.fill(); c.restore()


def blue_wall(q): return tuple(a + (b - a) * q for a, b in zip(BG, (0.76, 0.81, 0.88))), tuple(a + (b - a) * q for a, b in zip(FLOOR, (0.62, 0.68, 0.78)))


def s_but(c, ck, lips, t):
    t0, s0 = ck.at([BUT, 0]), ck.at([SAD, 0]); q = ease_inout((t - s0 + 0.15) / 0.5); bg(c, *blue_wall(q))
    cam(c, z=1 + 0.10 * clamp((t - t0) / 3), shake=kick(t, s0 + 0.1, 12, 0.25), t=t)
    character(c, "boy", 640, GROUND, 2.2, "wave" if t < s0 - 0.1 else "deadpan", t, -1, t % 3 < 0.1, 0, 0)
    if q < 1:                                                              # his moment of clarity: a little sun
        c.save(); c.translate(640, 830 - 300 * q); c.rotate(t * 0.8); g = ease_back((t - t0 - 0.1) / 0.4) * (1 - q)
        for i in range(12): c.rotate(math.pi / 6); c.move_to(78 * g, 0); c.line_to(116 * g, 0)
        stroke(c, (0.98, 0.70, 0.15), 12); c.arc(0, 0, 58 * g + 0.1, 0, 7); fillstroke(c, (1, 0.83, 0.25), INK, 8 * g + 0.1); c.restore()
    if q > 0: cloud(c, 640, 860 - 260 * (1 - ease_back(q)), 1.15, t, q > 0.6)
    doc(c, 210, 2.1, "point" if t < s0 else "deadpan", t, lips)


def s_survey(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(SURVEY)]; k = ease_inout((t - t0) / 1.0); bg(c, blue_wall(1)[0], blue_wall(1)[0], line=False); sx, sy = 98, 100
    order = list(range(100)); random.Random(7).shuffle(order); order.remove(54); order.insert(0, 54); lit = {n: i for i, n in enumerate(order[:41])}
    fx, fy = CX + (4 - 4.5) * sx, 800 + 5 * sy; z = 5.2 + (1 - 5.2) * k
    c.save(); c.translate(CX, CY); c.scale(z, z); c.translate(-(fx + (CX - fx) * k), -(fy - 30 + (CY - fy + 30) * k))
    for n in range(100):
        x, y = CX + (n % 10 - 4.5) * sx, 850 + (n // 10) * sy; on = n in lit and t > t0 + 0.45 + 0.028 * lit[n]
        character(c, "boy", x, y, 0.36, "deadpan", t + n, 1 if n % 2 else -1, False, 0, 0)
        if not on: c.rectangle(x - 34, y - 94, 70, 98); c.set_source_rgba(0.76, 0.81, 0.88, 0.30 * k); c.fill()
        else: cloud(c, x, y - 88, 0.24 * ease_back((t - t0 - 0.45 - 0.028 * lit[n]) / 0.25), t, False, (0.32, 0.45, 0.68))
    c.restore(); m = ease_out((t - t0 - 0.45) / 1.15)
    if m > 0: text(c, f"{int(round(41 * m))}%", CX, 715, 160, RED, outline=24)


def s_help(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HELP)][0]; bg(c, *blue_wall(1)); k = ease_out((t - t0 - 0.1) / 0.6); cam(c, z=1.02 + 0.05 * clamp((t - t0) / 2), t=t)
    character(c, "boy", 640, GROUND, 2.2, "deadpan", t, -1, t % 3 < 0.1, 0, 0); ux = 520 - 700 * (1 - k); c.save()
    c.rectangle(-400, 0, 2000, 1010 if k > 0.75 else 3000); c.clip(); cloud(c, 640, 800, 1.1, t); c.restore()
    doc(c, ux - 120, 2.2, "deadpan", t, lips)
    c.move_to(ux - 60, 1330); c.line_to(ux + 30, 1300); stroke(c, INK, 12); c.move_to(ux + 30, 1340); c.line_to(ux + 30, 960); stroke(c, INK, 11)
    c.save(); c.translate(ux + 30, 1010); c.arc(0, 0, 290, math.pi, 0)
    for i in range(5): c.curve_to(290 - 116 * i - 20, -34, 290 - 116 * i - 96, -34, 290 - 116 * (i + 1), 0)
    c.close_path(); fillstroke(c, RED, INK, 10); c.restore()
    if k > 0.75:
        for i in range(8): q = (t * 2.2 + i * 0.29) % 1; a = math.pi + math.pi * (i + 0.5) / 8; r = 300 + 46 * q; c.arc(ux + 30 + r * math.cos(a), 1010 + r * math.sin(a), 7, 0, 7); c.set_source_rgba(0.25, 0.5, 0.85, 1 - q); c.fill()


def s_real(c, ck, lips, t):
    t0, n = ck.at([REAL, 0]), ck.at([TESTED, 0]); land = n + 0.55; bg(c); r = 235; gy = GROUND - r
    cam(c, y=CY + 20, z=1 + 0.08 * ease_out((t - land) / 0.3), shake=kick(t, land, 26) + kick(t, land + 0.9, 20) , t=t)
    if t < land: k = clamp((t - t0 + 0.05) / (land - t0 + 0.05)); y = gy - 520 * 4 * k * (1 - k) * 0.55; coin(c, 640, y, r, T.rot((1 - k) * 21, math.pi / 2 * ease_in(k)))
    else: w = math.exp(-(t - land) * 1.6) * math.sin((t - land) * 15); coin(c, 640, gy, r, T.rot(0, math.pi / 2 + 0.45 * w + 0.16 * math.sin((t - land) * 3), 0.05 * w))
    puff(c, 640, GROUND, (t - land) / 0.6, 1.3)
    doc(c, 210, 2.1, "deadpan" if t < land else "shocked" if t < land + 0.9 else "shrug", t, lips)
    slam(c, "UNPROVEN", 600, 830, 120, t, land + 0.9, r=-0.08)


def s_ex(c, ck, lips, t):
    t0, e = ck.times[EX]; a = t0 + (e - t0) * 0.55; b = max(e + 0.05, a + 0.7); bg(c); q = ease_back((t - t0 + 0.05) / 0.45)
    cam(c, z=1 + 0.10 * ease_out((t - b) / 0.2), shake=kick(t, b, 24), t=t)
    phone(c, 730, 1130, 390 * q, T.rot(0.06, (1 - q) * 4 - 0.20 * math.sin(t * 2), 0.05), [(-1, True, "u up?"), (-1, True, "miss u"), (b, False, "who dis")], t)
    look = (1, -0.3) if t < b else (0, 0.9); brain(c, 236, 1280, 160, 0.3, t, look, 0.0)
    if t > b: c.save(); k = ease_out((t - b) / 0.3); c.translate(372, 1130 + 30 * k); c.move_to(0, -34); c.curve_to(26, 4, 22, 30, 0, 32); c.curve_to(-22, 30, -26, 4, 0, -34); fillstroke(c, (0.5, 0.77, 0.95), INK, 6); c.restore()


DRAW = [s_hook, s_fog, s_bad, s_lift, s_but, s_survey, s_help, s_real, s_ex]
CUT = {5, 6}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"wind": 0.9, "rain": 1.6, "coin": 0.8, "msg": 0.16, "motor": 2.2}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); st = ck.scene_t; S = lambda b: st[SHOTS.index(b)][0]
    ev = [(0.5, "poof"), (at(FLIP, -0.1), "coin"), (S(FOG), "motor"), (at(BOTH, -0.05), "motor"), (S(BAD) + 0.75, "msg"), (S(BAD) + 1.3, "msg")]
    ev += [(S(LIFT) + 0.45, "skid"), (S(LIFT) + 0.7, "wind"), (at(SAD, 0.1), "thud"), (at(SAD, 0.2), "rain"), (S(HELP), "rain")]
    ev += [(S(SURVEY) + 0.5 + 0.11 * i, "tick") for i in range(10)] + [(at(REAL), "coin"), (at(TESTED, 0.55), "clank"), (at(TESTED, 1.45), "thud")]
    t0, e = ck.times[EX]; ev += [(max(e + 0.05, t0 + (e - t0) * 0.55 + 0.7), "msg")]
    return ev + [(st[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); S = lambda f: np.sin(2 * np.pi * f * t)
    lo = lambda k: np.convolve(nz, np.ones(k) / k, "same")
    if kind == "wind": return 0.45 * lo(40) * fade * (1 + 0.4 * S(3))
    if kind == "rain": return 0.045 * lo(3) * fade ** 0.5
    if kind == "coin": return (0.10 * S(2350) + 0.08 * S(3520)) * np.exp(-t * 5) * (0.7 + 0.3 * S(24))
    if kind == "msg": return 0.22 * np.where(t < 0.07, S(1175), S(1568)) * np.minimum(1, (d - t) * 25)
    return 0.07 * (S(62) + 0.6 * S(124) + 0.3 * S(187)) * fade * (1 + 0.3 * S(17))
