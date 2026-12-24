"""144 "Sex in space": hand-animated Reel. A space race nobody talks about: humans vs geckos vs flies vs fish. Nothing is shown, only hugs."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import astronaut, stars, earth, speech, SPACE
from films.angler import tag

# beats (briefs/144_sex_in_space.json)
ASK, NOBODY, PUSH, SUIT, EIGHT, GECKO, DEAD, FLY, FISH, BABIES, SCORE = range(11)
SHOTS = [ASK, PUSH, SUIT, GECKO, FLY, FISH, SCORE]
HULL, HULL2, PANEL, ICE, LEAF, TANK, SILVER, BRONZE = (0.90, 0.92, 0.96), (0.74, 0.78, 0.86), (0.24, 0.42, 0.78), (0.72, 0.90, 1.0), (0.42, 0.76, 0.40), (0.52, 0.84, 0.94), (0.80, 0.83, 0.88), (0.80, 0.54, 0.34)
NIGHT = (0.42, 0.45, 0.74)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


def oval(c, x, y, rx, ry, r=0.0): c.save(); c.translate(x, y); c.rotate(r); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore()


def heart(c, x, y, s, col=RED, a=1.0):
    if s < 0.02: return
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 70); c.curve_to(-90, 10, -80, -70, -35, -70); c.curve_to(-15, -70, 0, -55, 0, -40); c.curve_to(0, -55, 15, -70, 35, -70); c.curve_to(80, -70, 90, 10, 0, 70); c.close_path(); c.set_source_rgba(*col, a); c.fill(); c.restore()


def hearts(c, x, y, t, n=6, spread=170, rise=260):
    for i in range(n): v = (t * 0.45 + i / n) % 1; heart(c, x + spread * math.sin(i * 2.4 + t * 0.7), y - rise * v, 0.42 * math.sin(math.pi * v))


def float_(c, kind, x, y, s, t, pose, r=0.0, face=1, lips=None):
    """A character drifting in zero g: (x, y) is the middle of the body, r the tumble."""
    c.save(); c.translate(x, y + 10 * math.sin(t * 1.7 + (kind == "girl"))); c.rotate(r); astronaut(c, 0, 130 * s, s, t, pose, lips, kind, face); c.restore()


def cabin(c, t, wall=(0.80, 0.85, 0.92)):
    """Inside the station: padded walls, a window on Earth, handles."""
    bg(c, wall, wall, False)


def panels(c):
    for y in (-200, 700, 1160, 1620, 2080): c.move_to(-500, y); c.line_to(1600, y)
    for x in (-160, 200, 880, 1240): c.move_to(x, -300); c.line_to(x, 2300)
    c.set_source_rgba(0.45, 0.52, 0.64, 0.45); c.set_line_width(7); c.stroke()
    for y in (740, 1580): rrect(c, 330, y, 420, 34, 17); fillstroke(c, GOLD, INK, 7)


# ------------------------------------------------------------------ cast
def gecko(c, x, y, s, t, seed=0, r=0.0, face=1, frozen=0.0, rose=False):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s); w = 0 if frozen else math.sin(t * 6 + seed * 1.7)
    c.move_to(-70, 6); c.curve_to(-150, 20 + 24 * w, -170, -60, -210 - 6 * w, -40 - 30 * w)
    for lw, col in ((40, INK), (24, LEAF)): c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.stroke_preserve()
    c.new_path()
    for i, (lx, ly) in enumerate(((-52, 1), (46, 1), (-40, -1), (56, -1))):
        ex, ey = lx - 14 + 10 * w * (1 if i % 2 else -1), ly * 82
        for lw, col in ((24, INK), (11, LEAF)): c.move_to(lx, ly * 24); c.line_to(ex, ey); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.stroke()
        for a in (-0.7, 0, 0.7): c.arc(ex + 19 * math.sin(a), ey + ly * 15 * math.cos(a), 9, 0, 7); fillstroke(c, LEAF, INK, 5)
    oval(c, 0, 0, 92, 43); fillstroke(c, LEAF, INK, 9)
    for q in (-56, -18, 22): oval(c, q, -12, 12, 9); c.set_source_rgb(0.92, 0.38, 0.28); c.fill()
    oval(c, 112, -14, 58, 46); fillstroke(c, LEAF, INK, 9); c.arc(126, -34, 25, 0, 7); fillstroke(c, WHITE, INK, 7)
    if frozen: [(c.move_to(116, -34 + 9 * d), c.line_to(136, -34 - 9 * d)) for d in (-1, 1)]; stroke(c, INK, 6)
    else: c.arc(133, -34, 11, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.move_to(110, 10); c.curve_to(126, 20 if not frozen else 2, 146, 14 if not frozen else 0, 158, -4 if not frozen else 14); stroke(c, INK, 6)
    c.move_to(66, 26); c.line_to(48, 8); c.line_to(48, 46); c.close_path(); c.move_to(66, 26); c.line_to(86, 8); c.line_to(86, 46); c.close_path(); fillstroke(c, RED, INK, 6)
    if rose: c.move_to(166, -2); c.line_to(214, -28); stroke(c, (0.20, 0.50, 0.24), 8); c.arc(222, -34, 17, 0, 7); fillstroke(c, RED, INK, 6)
    if frozen: rrect(c, -232, -116, 440, 232, 22); c.set_source_rgba(*ICE, 0.62 * frozen); c.fill_preserve(); c.set_source_rgba(*INK, frozen); c.set_line_width(9); c.stroke(); [(c.move_to(q, -88), c.line_to(q - 40, -30)) for q in (-170, -140, 160)]; c.set_source_rgba(1, 1, 1, 0.95 * frozen); c.set_line_width(11); c.stroke()
    c.restore()


def fly(c, x, y, s, t, seed=0, face=1, pram=False, baby=False):
    c.save(); c.translate(x + 9 * math.sin(t * 5 + seed), y + 9 * math.cos(t * 6 + seed * 2)); c.scale(s * face, s); q = 0.35 + 0.65 * abs(math.sin(t * 38 + seed))
    for r in (-0.5, -0.05): c.save(); c.translate(-14, -40); c.rotate(r - 0.5); c.scale(1, q); oval(c, -62, 0, 66, 30); c.restore(); c.set_source_rgba(0.86, 0.95, 1, 0.85); c.fill_preserve(); stroke(c, INK, 6)
    for lx in (-30, 0, 30): c.move_to(lx, 30); c.line_to(lx + 8, 64); c.line_to(lx + 24, 70)
    stroke(c, INK, 7); oval(c, -14, 0, 72, 42, 0.12); fillstroke(c, (0.88, 0.66, 0.34), INK, 8)
    for q2 in (-50, -26, 0): c.move_to(q2, -32 + abs(q2 + 26) * 0.2); c.line_to(q2 - 4, 32)
    stroke(c, (0.50, 0.32, 0.16), 7); c.arc(66, -8, 40, 0, 7); fillstroke(c, (0.88, 0.66, 0.34), INK, 8)
    for ex in (52, 88): c.arc(ex, -22, 21, 0, 7); fillstroke(c, (0.90, 0.22, 0.18), INK, 6); c.arc(ex + 5, -28, 6, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    c.arc(70, 6, 15, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 6)
    if baby: c.arc(70, 20, 13, 0, 7); fillstroke(c, PINK, INK, 5)
    c.restore()


def fish(c, x, y, s, t, seed=0, face=1, r=0.0, col=GOLD, lash=False, helmet=False):
    c.save(); c.translate(x, y + 7 * math.sin(t * 2.6 + seed)); c.rotate(r + 0.05 * math.sin(t * 4 + seed)); c.scale(s * face, s); w = 16 * math.sin(t * 13 + seed)
    c.move_to(-70, 0); c.line_to(-132, -46 + w); c.curve_to(-112, -10 + w * 0.5, -112, 10 + w * 0.5, -132, 46 + w); c.close_path(); fillstroke(c, col, INK, 8)
    c.move_to(-34, -36); c.curve_to(-20, -74, 14, -70, 24, -38); c.close_path(); fillstroke(c, col, INK, 8); oval(c, 0, 0, 88, 45); fillstroke(c, col, INK, 9); c.move_to(-18, 8); c.curve_to(-48, 14 + w * 0.4, -44, 34, -14, 24); stroke(c, INK, 6)
    c.arc(46, -10, 20, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(52, -9, 10, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(64, 12, 10, 0.1 * math.pi, 0.95 * math.pi); stroke(c, INK, 5)
    if lash: [(c.move_to(44 + a, -30), c.line_to(44 + 1.7 * a, -46)) for a in (-10, 0, 10)]; stroke(c, INK, 5)
    if helmet: c.arc(34, 0, 78, 0, 7); c.set_source_rgba(0.80, 0.93, 1, 0.28); c.fill_preserve(); stroke(c, INK, 8); c.arc(34, 0, 62, -2.6, -1.9); stroke(c, WHITE, 9)
    c.restore()


def station(c, x, y, s, t, vacant=0.0):
    c.save(); c.translate(x, y + 8 * math.sin(t * 1.3)); c.rotate(-0.05 + 0.012 * math.sin(t)); c.scale(s, s)
    for d in (-1, 1):
        c.move_to(d * 270, 0); c.line_to(d * 470, 0); stroke(c, INK, 30); c.move_to(d * 270, 0); c.line_to(d * 470, 0); stroke(c, HULL2, 14)
        for yy in (-250, 40): rrect(c, d * 400 - 74, yy, 148, 210, 8); fillstroke(c, PANEL, INK, 10); [(c.move_to(d * 400 - 74, yy + 70 * i), c.line_to(d * 400 + 74, yy + 70 * i)) for i in (1, 2)]; c.move_to(d * 400, yy); c.line_to(d * 400, yy + 210); stroke(c, (0.60, 0.76, 1.0), 5)
    rrect(c, -280, -170, 560, 340, 80); fillstroke(c, HULL, INK, 13); [(c.move_to(q, -166), c.line_to(q, 166)) for q in (-196, 196)]; stroke(c, HULL2, 10); rrect(c, -60, -236, 120, 72, 14); fillstroke(c, HULL2, INK, 10)
    c.save(); c.translate(0, -22); c.scale(1.62, 1.55); c.move_to(0, 70); c.curve_to(-90, 10, -80, -70, -35, -70); c.curve_to(-15, -70, 0, -55, 0, -40); c.curve_to(0, -55, 15, -70, 35, -70); c.curve_to(80, -70, 90, 10, 0, 70); c.close_path(); c.restore()
    c.set_source_rgb(*((1.0, 0.52, 0.60) if vacant < 0.5 else (0.16, 0.17, 0.28))); c.fill_preserve(); path = c.copy_path(); stroke(c, INK, 11)
    c.save(); c.append_path(path); c.clip(); o = ease_inout(vacant)                 # curtains
    for d in (-1, 1): rrect(c, (-150 if d < 0 else 0) + d * 140 * o, -150, 150, 270, 4); fillstroke(c, RED, INK, 5); [(c.move_to(d * (30 + 34 * i) + d * 140 * o, -150), c.line_to(d * (30 + 34 * i) + d * 140 * o, 130)) for i in range(3)]; stroke(c, (0.62, 0.12, 0.12), 6)
    c.restore(); c.append_path(path); stroke(c, INK, 11); c.restore()


# ------------------------------------------------------------------ shots
def s_ask(c, ck, lips, t):
    n0 = ck.at([NOBODY, 0]); hit = ck.times[NOBODY][1] - 0.42; bg(c, NIGHT, NIGHT, False); cam(c, z=1.03 + 0.07 * clamp(t / 3), shake=kick(t, 0.05, 12) + kick(t, hit, 26), t=t); stars(c, t); earth(c, 180, 1960, 520, t)
    v = ease_inout((t - n0 + 0.05) / 0.35); station(c, 540, 930, 0.92, t, v); (hearts(c, 540, 850, t, 7, 200, 190) if v < 0.5 else None)
    if v >= 0.9: text(c, "...", 540, 910, 90, WHITE)
    float_(c, "doc", 700, 1440, 1.55, t, "think" if t < n0 else "shrug", -0.10 + 0.05 * math.sin(t * 1.4), -1, lips); c.move_to(780, 1600); c.curve_to(980, 1700, 1000, 1300, 820, 1080); stroke(c, INK, 17); c.move_to(780, 1600); c.curve_to(980, 1700, 1000, 1300, 820, 1080); stroke(c, WHITE, 8)
    tag(c, "DO NOT DISTURB" if v < 0.5 else "EMPTY", 540, 1165, 1 + 0.25 * math.sin(math.pi * v), 58, INK, GOLD if v < 0.5 else WHITE, 0.03 * math.sin(t * 3))
    slam(c, "NOBODY", 350, 1390, 118, t, hit, r=-0.07)


def s_push(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(PUSH)]; d0, d1 = ck.times[PUSH]; pu = d0 + (d1 - d0) * 0.52; bang = pu + 0.38; u = clamp((t - pu) / 0.38); v = max(0, t - bang); a = ease_inout((t - t0) / max(0.4, pu - t0)); cabin(c, t); cam(c, z=1.03 + 0.05 * a, shake=kick(t, pu, 14) + kick(t, bang, 34), t=t); panels(c)
    c.arc(540, 1000, 215, 0, 7); fillstroke(c, SPACE, INK, 14); c.save(); c.arc(540, 1000, 208, 0, 7); c.clip(); earth(c, 610, 1150, 190, t); c.restore(); c.arc(540, 1000, 215, 0, 7); stroke(c, HULL2, 8)
    for d, kind in ((-1, "boy"), (1, "girl")):
        x = 540 + d * (300 - 185 * a); y = 1330; r = d * 0.10
        if t > pu: x = 540 + d * (115 + 215 * ease_in(u) - 110 * (1 - math.exp(-v * 1.6))); y = 1330 - d * 190 * u - d * 40 * v; r = d * (0.10 + 1.6 * u + 1.9 * v)
        float_(c, kind, x, y, 1.75, t, "wave" if t < pu else "shocked", r, -d); (burst(c, 540 + d * 430, 1330 - d * 190, (t - bang) / 0.4, 40, 170, 11, GOLD, 12) if t > bang else None)
    (hearts(c, 540, 1120, t, 5, 110, 170) if t < pu else None); (burst(c, 540, 1330, (t - pu) / 0.3, 50, 210, 12, WHITE, 12) if t > pu else None); slam(c, "BONK!", 540, 1000, 130, t, bang + 0.02, r=-0.08)


def suit2(c, x, y, s, t, k, r=0.0):
    """The velcro suit for two. k = how far apart the halves are, 1 = open, 0 = stuck."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for d, kind in ((-1, "boy"), (1, "girl")):
        c.save(); c.translate(d * (62 + 190 * k), 0); c.rotate(d * 0.30 * k); astronaut(c, 0, 190, 1.5, t, "shocked" if k > 0.05 else "wave", None, kind, -d if k > 0.05 else d); col = BLUE if d < 0 else PINK
        for q in (-24, 26): rrect(c, q - 24, 116, 48, 100, 20); fillstroke(c, col, INK, 8)
        rrect(c, -72, -72, 144, 210, 50); fillstroke(c, col, INK, 10); c.move_to(d * 70, -30); c.curve_to(d * 128, 0, d * 124, 60, d * 96, 90); stroke(c, INK, 42); c.move_to(d * 70, -30); c.curve_to(d * 128, 0, d * 124, 60, d * 96, 90); stroke(c, col, 24)
        rrect(c, -d * 72 - 15, -48, 30, 164, 8); fillstroke(c, GOLD, INK, 6); [(c.move_to(-d * 72 - 8, -34 + 22 * i), c.line_to(-d * 72 + 8, -28 + 22 * i)) for i in range(7)]; stroke(c, (0.55, 0.36, 0.10), 5); c.restore()
    c.restore()


def s_suit(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SUIT)][0]; g0, g1 = ck.at([EIGHT, 0]), ck.times[EIGHT][1]; hug = g1 - 0.45; cabin(c, t, (0.90, 0.84, 0.92)); cam(c, z=1.03 + 0.06 * (t > hug) * ease_out((t - hug) / 0.3), shake=kick(t, hug, 30), t=t); panels(c); u = (t - g0) / max(0.4, hug - g0); n = int(clamp(u) * 7.99) + 1 if t > g0 else 0
    if t < g0: k = 0.55 + 0.45 * math.cos((t - t0) * 2.2)
    elif t < hug: ph = (clamp(u) * 8) % 1; k = 0.10 + 1.1 * abs(ph - 0.5) * 2
    else: k = 0
    wob = 0.22 * math.sin(n * 2.4) * (g0 < t < hug); suit2(c, 540, 1300, 1.42, t, k, wob)
    if t < g0: tag(c, "VELCRO", 540, 850, ease_back((t - t0 - 0.9) / 0.3) if t > t0 + 0.9 else 0, 78, INK, GOLD, -0.04)
    else:
        c.save(); c.translate(540, 850); rrect(c, -270, -120, 540, 220, 26); fillstroke(c, WHITE, INK, 11); text(c, "ATTEMPT", 0, -44, 62, INK); text(c, f"{min(n, 8)}", 0, 82, 130, RED if t < hug else (0.20, 0.62, 0.30)); c.restore()
        if t < hug and k > 0.8: tag(c, "RRRIP", 250 + 560 * (n % 2), 1720, 1, 56, RED, WHITE, 0.12 * (-1) ** n)
    if t > hug: hearts(c, 540, 1130, t, 8, 300, 220); tag(c, "FINALLY, A HUG", 540, 1690, ease_back((t - hug) / 0.25), 66, INK, GOLD, -0.03)


def s_gecko(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(GECKO)][0]; d0 = ck.at([DEAD, 0]); fz = clamp((t - d0) / 0.22); hit = ck.times[DEAD][1] - 0.45; w = [(0.98, 0.80, 0.80)[i] * (1 - fz) + (0.62, 0.76, 0.88)[i] * fz for i in range(3)]; cabin(c, t, w); cam(c, z=1.03, shake=kick(t, d0, 24) + kick(t, hit, 28), t=t); panels(c)
    P = [(300, 830, 0.9, 1), (790, 900, 0.86, -1), (270, 1180, 0.88, 1), (800, 1270, 0.92, -1), (520, 1540, 1.0, 1)]
    if fz < 0.5: c.arc(540, 1080, 62, 0, 7); fillstroke(c, SILVER, INK, 9); c.save(); c.arc(540, 1080, 58, 0, 7); c.clip(); [(c.move_to(470, 1022 + 24 * i), c.line_to(610, 1022 + 24 * i), c.move_to(482 + 24 * i, 1010), c.line_to(482 + 24 * i, 1150)) for i in range(6)]; c.set_source_rgba(0.4, 0.45, 0.55, 0.9); c.set_line_width(5); c.stroke(); c.restore(); c.move_to(540, 1018); c.line_to(540, 640); stroke(c, INK, 6)
    for i, (x, y, s, f) in enumerate(P): k = ease_back((t - t0 - 0.16 * i - 0.1) / 0.3) if t > t0 + 0.16 * i + 0.1 else 0; k > 0.02 and gecko(c, x + 14 * math.sin(t * 1.1 + i), y + 14 * math.cos(t * 1.3 + i), s * k, t if fz < 0.5 else d0, i, (0.12 * math.sin(t * 1.6 + i) if fz < 0.5 else 0.25 * math.sin(i * 2.1) + 0.12 * (t - d0)), f, fz, i in (0, 4) and fz < 0.5)
    if fz < 0.5: hearts(c, 540, 1450, t, 8, 380, 520)
    else:
        r = random.Random(3)
        for i in range(34): x, y = r.uniform(0, 1080), (r.uniform(640, 1900) + 60 * t) % 1300 + 640; c.arc(x + 12 * math.sin(t * 2 + i), y, r.uniform(4, 9), 0, 7); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        slam(c, "0 FOR 5", 540, 1080, 140, t, hit, r=-0.07)


def s_fly(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(FLY)][0]; d0, d1 = ck.times[FLY]; b = d0 + (d1 - d0) * 0.58; cabin(c, t, (0.98, 0.92, 0.72)); cam(c, z=1.03 + 0.05 * ease_inout((t - b) / 0.4), shake=kick(t, b, 16), t=t); panels(c)
    fly(c, 330, 1060, 1.75, t, 0, 1); fly(c, 760, 1060, 1.75, t, 2, -1); hearts(c, 540, 1000, t, 5, 60, 200)
    if t > b:
        r = random.Random(5)
        for i in range(16): k = ease_back((t - b - 0.05 * i) / 0.25) if t > b + 0.05 * i else 0; k > 0.02 and fly(c, 140 + (i % 4) * 265 + r.uniform(-30, 30), 1300 + (i // 4) * 125 + r.uniform(-20, 20), 0.60 * k, t, i * 1.3, 1 if i % 2 else -1, baby=True)
        tag(c, "BABIES!", 540, 780, ease_back((t - b) / 0.25), 96, RED, WHITE, -0.05)


def s_fish(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(FISH)][0]; b0, b1 = ck.times[BABIES]; h = b0 + (b1 - b0) * 0.42; bg(c, NIGHT, NIGHT, False); cam(c, z=1.03 + 0.05 * ease_inout((t - b0) / 0.5), shake=kick(t, h, 12), t=t); stars(c, t); earth(c, 940, 700, 95, t)
    c.save(); c.translate(540, 1240 + 10 * math.sin(t * 1.2)); c.rotate(0.02 * math.sin(t * 0.9)); rrect(c, -440, -380, 880, 760, 60); fillstroke(c, HULL2, INK, 13); rrect(c, -392, -332, 784, 664, 40); fillstroke(c, TANK, INK, 10); c.save(); rrect(c, -392, -332, 784, 664, 40); c.clip(); r = random.Random(9)
    for i in range(18): c.arc(r.uniform(-380, 380) + 14 * math.sin(t + i), r.uniform(-320, 320) + 14 * math.cos(t * 1.2 + i), r.uniform(8, 24), 0, 7); c.set_source_rgba(1, 1, 1, 0.65); c.set_line_width(5); c.stroke()
    m = ease_inout((t - b0) / 0.4)
    for i, (x, y, f, l, ro) in enumerate(((-215, -120, 1, False, 0.0), (20, -120, -1, True, 0.0), (0, 150, 1, False, 0.5), (230, 120, -1, True, -0.4))): fish(c, x * (1 + 0.12 * m), y * (1 - 0.0 * m) - 90 * m * (i < 2) + 70 * m * (i > 1), 1.05 - 0.22 * m, t, i, f, ro * math.sin(t * 0.8 + i), GOLD if not l else (1.0, 0.70, 0.62), l)
    for i in range(3): v = (t * 0.5 + i / 3) % 1; heart(c, -100 + 30 * math.sin(t + i * 2), -150 - 120 * v, 0.40 * math.sin(math.pi * v)); heart(c, 125 + 30 * math.sin(t + i), 100 - 120 * v, 0.40 * math.sin(math.pi * v))
    if t > b0:                                                             # eggs, then eight fry
        for i in range(8):
            x, y = -262 + 175 * (i % 4), -34 + 96 * (i // 4); k = ease_back((t - b0 - 0.03 * i) / 0.2); hh = h + 0.09 * i
            if t < hh: c.arc(x, y + 5 * math.sin(t * 5 + i), max(1, 30 * k), 0, 7); fillstroke(c, (1, 0.96, 0.80), INK, 7); c.arc(x + 6, y + 5 * math.sin(t * 5 + i), 7 * clamp(k), 0, 7); c.set_source_rgb(*INK); c.fill()
            else: fish(c, x, y, 0.52 * ease_back((t - hh) / 0.25) + 0.001, t, i * 1.7, 1 if i % 3 else -1, 0.2 * math.sin(t * 2 + i))
    c.restore(); c.move_to(-340, -280); c.line_to(-250, -280); c.move_to(-352, -262); c.line_to(-352, -190); stroke(c, WHITE, 15); c.restore()
    tag(c, "SPACE SHUTTLE, 1994", 430, 800, ease_back((t - t0 - 0.5) / 0.3) if t > t0 + 0.5 else 0, 56, INK, GOLD, -0.03); tag(c, "8 BORN IN ORBIT", 540, 1700, ease_back((t - h - 0.6) / 0.3) if t > h + 0.6 else 0, 74, RED, WHITE, 0.03)


def s_score(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SCORE)][0]; d0, d1 = ck.times[SCORE]; f1, hz = d0 + (d1 - d0) * 0.45, d1 - 0.35; bg(c, NIGHT, NIGHT, False); cam(c, z=1.03, shake=kick(t, f1, 16) + kick(t, hz, 24), t=t); stars(c, t); c.arc(540, 3050, 1500, 0, 7); fillstroke(c, (0.74, 0.74, 0.79), INK, 12)
    c.save(); c.translate(540, 800); rrect(c, -400, -140, 800, 280, 24); fillstroke(c, (0.14, 0.15, 0.24), WHITE, 9); text(c, "FISH", -200, -44, 74, GOLD); text(c, "HUMANS", 200, -44, 74, WHITE); c.move_to(0, -110); c.line_to(0, 110); stroke(c, (0.4, 0.42, 0.55), 6)
    for x, a, n, col in ((-200, f1, "1", GOLD), (200, hz, "0", RED)): p = 1 + 0.6 * math.exp(-max(0, t - a) * 8) * (t > a); c.save(); c.translate(x, 46); c.scale(p, p); text(c, n if t > a else "-", 0, 56, 150, col); c.restore()
    c.restore()
    for x, y, w, col, lab in ((90, 1570, 300, SILVER, "2"), (390, 1430, 300, GOLD, "1")): rrect(c, x, y, w, 520, 10); fillstroke(c, col, INK, 12); text(c, lab, x + w / 2, y + 170, 150, INK)
    fish(c, 540, 1300 - 20 * abs(math.sin(t * 6)), 1.35, t, 0, 1, 0, GOLD, helmet=True); c.move_to(500, 1360); c.line_to(530, 1425); c.line_to(560, 1360); stroke(c, RED, 13); c.arc(530, 1436, 34, 0, 7); fillstroke(c, GOLD, INK, 8); fly(c, 235, 1470, 1.15, t, 0, 1)
    astronaut(c, 800, 1790, 1.45, t, "shrug", None, "boy", 1); astronaut(c, 960, 1800, 1.45, t, "deadpan", None, "girl", -1); r = random.Random(4)
    for i in range(40): x, y = r.uniform(0, 1080), 640 + (r.uniform(0, 900) + 260 * (t - t0)) % 900; c.save(); c.translate(x, y); c.rotate(t * 4 + i); c.rectangle(-9, -5, 18, 10); c.restore(); c.set_source_rgba(*(RED, GOLD, BLUE, PINK)[i % 4], 0.9 * (t > f1)); c.fill()
    tag(c, "DID NOT START", 825, 1390, ease_back((t - hz) / 0.25) if t > hz else 0, 42, RED, WHITE, 0.04)


DRAW = [s_ask, s_push, s_suit, s_gecko, s_fly, s_fish, s_score]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"hum": 1.2, "curtain": 0.4, "pushw": 0.3, "bonk": 0.4, "rip": 0.2, "yay": 0.8, "freeze": 0.7, "buzz": 0.7, "bloop": 0.16, "stampr": 0.3, "fan": 1.0, "womp": 0.6}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f; hug = E(EIGHT) - 0.45; g = at(EIGHT)
    ev = [(0.0, "hum"), (at(NOBODY, -0.05), "curtain"), (E(NOBODY) - 0.40, "stampr"), (F(PUSH, 0.52), "pushw"), (F(PUSH, 0.52) + 0.38, "bonk"), (hug, "yay"), (at(DEAD), "freeze"), (E(DEAD) - 0.43, "stampr"), (S(FLY) + 0.2, "buzz"), (F(FLY, 0.58), "pop"), (F(SCORE, 0.45), "fan"), (E(SCORE) - 0.33, "womp")]
    ev += [(g + (hug - g) * (i + 1) / 8, "rip") for i in range(0, 7, 2)] + [(F(BABIES, 0.42) + 0.09 * i, "bloop") for i in range(8)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "hum": return 0.05 * (S(110) + 0.6 * S(165) + 0.4 * S(880 + 8 * S(5))) * fade
    if kind == "curtain": return 0.10 * lo(3) * fade
    if kind == "pushw": return 0.10 * S(260 + 900 * t / d) * fade
    if kind == "bonk": return 0.30 * S(150 - 120 * t) * np.exp(-t * 14) + 0.14 * S(620) * np.exp(-t * 18)
    if kind == "rip": return 0.13 * (nz - lo(3)) * np.minimum(1, t * 60) * np.exp(-t * 9)
    if kind == "yay": return 0.07 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 6) for i, f in enumerate((784, 988, 1175, 1568)))
    if kind == "freeze": return 0.07 * (S(2600 - 1200 * t) + S(3400 - 1500 * t)) * np.exp(-t * 6) + 0.06 * (nz - lo(3)) * np.exp(-t * 11)
    if kind == "buzz": return 0.05 * np.sign(S(205 + 22 * S(7))) * fade
    if kind == "bloop": return 0.12 * S(420 + 900 * t / d) * fade
    if kind == "stampr": return 0.28 * S(110) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 40)
    if kind == "fan": return 0.06 * sum(S(f) * (t > i * 0.12) * np.exp(-np.maximum(0, t - i * 0.12) * 4) for i, f in enumerate((523, 659, 784, 1047)))
    return 0.12 * S(230 - 110 * t / d + 6 * S(6)) * fade
