"""151 "Grandma's pregnancy test was a frog": hand-animated Reel. A very professional frog, an unlucky rabbit, and wheat in ancient Egypt."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti, granny

# beats (briefs/151_grandmas_frog_test.json)
FROG, MAIL, WAIT, EGGS, REUSE, HORMONE, RABBIT, EGYPT, SEVENTY, STICK, THANK = range(11)
SHOTS = [FROG, MAIL, WAIT, EGGS, HORMONE, RABBIT, EGYPT, STICK]
FR, FR2, BELLY, PEE, GLASS, SEPIA, SEPIAF, SAND, SAND2 = (0.50, 0.76, 0.38), (0.36, 0.60, 0.28), (0.92, 0.95, 0.74), (0.99, 0.84, 0.28), (0.82, 0.94, 0.98), (0.96, 0.88, 0.74), (0.80, 0.66, 0.50), (0.98, 0.86, 0.58), (0.90, 0.72, 0.42)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def frog(c, x, y, s, t, mood="deadpan", arms="down", gear=None, look=0.0, seed=0, plaster=False, face=1):
    """Front-facing frog. (x, y) = floor centre. arms: down | up | hips | point. gear: tie | medal | steth."""
    c.save(); c.translate(x, y); c.scale(s * face, s); b = 2.5 * math.sin(t * 2.6 + seed); th = 7 * abs(math.sin(t * 2.6 + seed))
    for d in (-1, 1):
        c.move_to(d * 58, -52); c.curve_to(d * 142, -92, d * 152, -14, d * 92, -10); c.line_to(d * 44, -14); c.close_path(); fillstroke(c, FR, INK, 9)
        for q in (-24, 0, 24): c.move_to(d * 84, -10); c.line_to(d * 84 + q + d * 22, 6)
        stroke(c, INK, 9)
    c.save(); c.translate(0, b); c.move_to(-62, -20); c.curve_to(-98, -90, -84, -160, 0, -164); c.curve_to(84, -160, 98, -90, 62, -20); c.curve_to(30, -4, -30, -4, -62, -20); c.close_path(); fillstroke(c, FR, INK, 10); oval(c, 0, -70, 52, 56 + th * 0.5); c.set_source_rgb(*BELLY); c.fill()
    A = {"down": [(-86, -76, -62, -22), (86, -76, 62, -22)], "up": [(-104, -150, -116, -214 - 8 * math.sin(t * 12)), (104, -150, 116, -214 + 8 * math.sin(t * 12))], "hips": [(-112, -96, -60, -62), (112, -96, 60, -62)], "point": [(-86, -76, -62, -22), (110, -128, 156, -152)]}[arms]
    for i, (ax, ay, ex, ey) in enumerate(A):
        d = -1 if i == 0 else 1
        for lw, col in ((30, INK), (15, FR)): c.move_to(d * 66, -116); c.line_to(ax, ay); c.line_to(ex, ey); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(lw); c.set_source_rgb(*col); c.stroke()
        for q in (-0.7, 0, 0.7): c.arc(ex + 18 * math.sin(q), ey + (-16 if arms == "up" else 14) * math.cos(q), 8, 0, 7); fillstroke(c, FR, INK, 4.5)
    oval(c, 0, -196, 106, 66); fillstroke(c, FR, INK, 10); bl = (t + seed) % 3.1 < 0.1
    for d in (-1, 1):
        c.arc(d * 58, -252, 36, 0, 7); fillstroke(c, FR, INK, 9)
        if bl or mood == "bliss": c.arc(d * 58, -250, 17, (1.1 if mood == "bliss" else 0.1) * math.pi, (1.9 if mood == "bliss" else 0.9) * math.pi); stroke(c, INK, 7)
        else:
            c.arc(d * 58, -254, 25, 0, 7); fillstroke(c, WHITE, INK, 6); r_ = 9 if mood == "shock" else 13; c.arc(d * 58 + 8 * look, -253, r_, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "deadpan": c.rectangle(d * 58 - 27, -283, 54, 22); c.set_source_rgb(*FR); c.fill(); c.move_to(d * 58 - 25, -261); c.line_to(d * 58 + 25, -261); stroke(c, INK, 7)
        oval(c, d * 76, -186, 17, 11); c.set_source_rgba(*PINK, 0.6); c.fill()
    [(c.arc(d * 9, -212, 3.5, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]
    if mood in ("bliss", "happy"): c.move_to(-56, -186); c.curve_to(-30, -152, 30, -152, 56, -186); stroke(c, INK, 8)
    elif mood == "shock": oval(c, 0, -174, 14, 18); c.set_source_rgb(*INK); c.fill()
    else: c.move_to(-52, -178); c.curve_to(-20, -172, 20, -172, 52, -178); stroke(c, INK, 8)
    if gear == "tie": c.move_to(0, -130); c.line_to(-34, -150); c.line_to(-34, -112); c.close_path(); c.move_to(0, -130); c.line_to(34, -150); c.line_to(34, -112); c.close_path(); fillstroke(c, RED, INK, 7); c.arc(0, -131, 9, 0, 7); fillstroke(c, RED, INK, 5)
    if gear == "medal": c.move_to(-46, -138); c.line_to(0, -76); c.line_to(46, -138); stroke(c, RED, 15); c.arc(0, -66, 29, 0, 7); fillstroke(c, GOLD, INK, 8); text(c, "1", 0, -50, 42, INK)
    if gear == "steth": c.move_to(-52, -140); c.curve_to(-44, -76, 44, -76, 52, -140); stroke(c, INK, 11); c.move_to(0, -92); c.line_to(0, -62); stroke(c, INK, 9); c.arc(0, -52, 16, 0, 7); fillstroke(c, (0.80, 0.84, 0.90), INK, 7); c.arc(0, -258, 25, 0, 7); fillstroke(c, (0.80, 0.84, 0.90), INK, 7); c.arc(0, -258, 7, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    if plaster: c.save(); c.translate(-108, -56); c.rotate(-0.7); rrect(c, -30, -11, 60, 22, 10); fillstroke(c, (0.98, 0.86, 0.66), INK, 5); c.restore()
    c.restore()


def eggs(c, x, y, k, n=26, r=110, seed=3, t=0):
    q = random.Random(seed)
    for i in range(int(n * clamp(k))): a, d = q.uniform(0, 7), r * math.sqrt(q.random()); X, Y = x + 1.5 * d * math.cos(a), y + 0.42 * d * math.sin(a) + 3 * math.sin(t * 3 + i); c.arc(X, Y, 19, 0, 7); c.set_source_rgba(1, 1, 1, 0.75); c.fill_preserve(); stroke(c, INK, 4); c.arc(X, Y, 8, 0, 7); c.set_source_rgb(*INK); c.fill()


def aquarium(c, x, y, w, h, t, back=True):
    """(x, y) = bottom centre. Draw once with back=True, then the animal, then back=False."""
    if back: c.rectangle(x - w / 2, y - h, w, h); c.set_source_rgb(*GLASS); c.fill(); return
    c.rectangle(x - w / 2, y - h * 0.42, w, h * 0.42); c.set_source_rgba(0.42, 0.74, 0.90, 0.45); c.fill(); c.move_to(x - w / 2, y - h * 0.42); [c.line_to(x - w / 2 + w * i / 20, y - h * 0.42 + 5 * math.sin(i * 1.1 + t * 4)) for i in range(21)]; stroke(c, WHITE, 7); c.move_to(x - w / 2, y - h); c.line_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + w / 2, y - h); stroke(c, INK, 13); c.move_to(x - w / 2 + 34, y - h + 50); c.line_to(x - w / 2 + 34, y - h * 0.55); stroke(c, WHITE, 13)


def jar(c, x, y, s, r=0.0, fill=0.7):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -48, -120, 96, 120, 18); fillstroke(c, WHITE, INK, 9); c.save(); rrect(c, -43, -115, 86, 110, 14); c.clip(); c.rectangle(-50, -120 * fill, 100, 130); c.set_source_rgb(*PEE); c.fill(); c.restore(); rrect(c, -48, -120, 96, 120, 18); stroke(c, INK, 9); rrect(c, -56, -146, 112, 32, 9); fillstroke(c, BLUE, INK, 8); c.restore()


def rabbit(c, x, y, s, t, mood="deadpan", ghost=0.0):
    c.push_group(); c.save(); c.translate(x, y); c.scale(s, s); col = (0.96, 0.93, 0.92)
    if ghost > 0: [(c.move_to(d * 50, -100), c.curve_to(d * 120, -170 - 20 * math.sin(t * 9), d * 170, -120, d * 150, -70), c.curve_to(d * 120, -84, d * 90, -66, d * 54, -66), c.close_path()) for d in (-1, 1)]; fillstroke(c, WHITE, INK, 8)
    for d in (-1, 1): c.save(); c.translate(d * 32, -236); c.rotate(d * (0.12 + 0.05 * math.sin(t * 3 + d))); oval(c, 0, -62, 24, 74); fillstroke(c, col, INK, 9); oval(c, 0, -56, 10, 48); c.set_source_rgb(*PINK); c.fill(); c.restore()
    oval(c, 0, -66, 66, 70); fillstroke(c, col, INK, 9); [(oval(c, d * 36, -8, 30, 15), fillstroke(c, col, INK, 8)) for d in (-1, 1)]; oval(c, 0, -184, 78, 66); fillstroke(c, col, INK, 9)
    for d in (-1, 1):
        if mood == "shock": c.arc(d * 30, -194, 19, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 30, -194, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif mood == "deadpan": c.arc(d * 30, -192, 10, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(d * 30 - 18, -208); c.line_to(d * 30 + 18, -208); stroke(c, INK, 7)
        [(c.move_to(d * 44, -164 + 9 * q), c.line_to(d * 98, -170 + 16 * q)) for q in (0, 1)]; stroke(c, INK, 4)
    c.move_to(-9, -172); c.line_to(9, -172); c.line_to(0, -162); c.close_path(); fillstroke(c, PINK, INK, 5); c.move_to(0, -160); c.line_to(0, -148); c.move_to(-14, -146); c.line_to(14, -146); stroke(c, INK, 6)
    if ghost > 0: oval(c, 0, -330, 62, 17); stroke(c, INK, 22); oval(c, 0, -330, 62, 17); stroke(c, GOLD, 12)
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(1 - 0.35 * ghost)


def stick(c, x, y, s, r, lines):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -56, -250, 112, 420, 46); fillstroke(c, WHITE, INK, 11); rrect(c, -30, 160, 60, 110, 16); fillstroke(c, (0.90, 0.92, 0.96), INK, 9); rrect(c, -32, -170, 64, 170, 18); fillstroke(c, (0.88, 0.95, 1.0), INK, 8)
    for i in range(2): (c.move_to(-22, -124 + 74 * i), c.line_to(22, -124 + 74 * i), stroke(c, PINK, 15)) if lines > i else None
    c.restore()


# ------------------------------------------------------------------ shots
def s_frog(c, ck, lips, t):
    d0, d1 = ck.times[FROG]; m = d1 - 0.42; bg(c, SEPIA, SEPIAF); cam(c, z=1.02 + 0.04 * clamp(t / 3) + 0.03 * (t > m), shake=kick(t, 0.03, 12) + kick(t, m, 24), t=t)
    for i in range(11): x = -160 + 130 * i; [(c.arc(x + 65 * (j % 2), 700 + 110 * j, 13, 0, 7), c.set_source_rgba(0.80, 0.66, 0.50, 0.45), c.fill()) for j in range(8)]
    rrect(c, 60, 705, 340, 140, 22); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "1955", 230, 812, 118, GOLD); granny(c, 215, 1800, 2.25, t, "shocked" if t > m else "deadpan", 1)
    rrect(c, 420, 1600, 600, 70, 16); fillstroke(c, (0.66, 0.44, 0.28), INK, 12); [c.rectangle(x, 1670, 38, 190) or fillstroke(c, (0.50, 0.32, 0.20), INK, 9) for x in (470, 930)]; hop = 60 * abs(math.sin(min(t, 0.5) * 6.3)) if t < 0.5 else 0
    frog(c, 715, 1600 - hop, 1.95, t, "deadpan" if t < m else "happy", "hips" if t < m else "up", "steth"); tag(c, "PREGNANCY TEST", 700, 925, ease_back((t - 0.9) / 0.3) if t > 0.9 else 0, 58, INK, GOLD, 0.03)


def s_mail(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(MAIL)]; u = t - t0; q = ease_inout((u - 0.35) / 1.1); bg(c, (0.76, 0.90, 0.98), (0.60, 0.78, 0.56)); cam(c, z=1.03, shake=2, t=t)
    for i in range(3): x = (i * 470 - 240 * u) % 1700 - 300; [c.arc(x + a, 740 + 60 * (i % 2) + b, r, 0, 7) or c.set_source_rgba(1, 1, 1, 0.9) or c.fill() for a, b, r in ((-52, 8, 34), (0, -8, 48), (54, 8, 36))]
    X = 1420 - 780 * q; rrect(c, X - 190, 990, 640, 570, 16); fillstroke(c, (0.66, 0.82, 0.62), INK, 13); rrect(c, X - 150, 1030, 470, 110, 12); fillstroke(c, WHITE, INK, 10); text(c, "FROG LAB", X + 85, 1112, 82, INK); c.rectangle(X - 20, 1330, 170, 230); fillstroke(c, (0.36, 0.26, 0.20), INK, 11); frog(c, X + 65, 1552, 0.62, t, "happy", "up", "steth")
    vx = 330 - 40 * math.sin(math.pi * q); vy = 1690 - 5 * abs(math.sin(t * 18)); rrect(c, vx - 270, vy - 300, 380, 260, 20); fillstroke(c, RED, INK, 13); c.move_to(vx + 110, vy - 250); c.line_to(vx + 200, vy - 250); c.line_to(vx + 260, vy - 140); c.line_to(vx + 260, vy - 40); c.line_to(vx + 110, vy - 40); c.close_path(); fillstroke(c, RED, INK, 13); c.move_to(vx + 134, vy - 226); c.line_to(vx + 188, vy - 226); c.line_to(vx + 226, vy - 146); c.line_to(vx + 134, vy - 146); c.close_path(); fillstroke(c, GLASS, INK, 8); text(c, "MAIL", vx - 80, vy - 66, 76, WHITE)
    for wx in (-180, 160): c.arc(vx + wx, vy - 20, 58, 0, 7); fillstroke(c, (0.24, 0.24, 0.28), INK, 9); c.arc(vx + wx, vy - 20, 24, 0, 7); fillstroke(c, (0.8, 0.82, 0.86), INK, 7)
    jx = vx - 80; jar(c, jx, vy - 305 - 22 * abs(math.sin(t * 9)), 1.5, 0.06 * math.sin(t * 9), 0.66 + 0.05 * math.sin(t * 12)); tag(c, "GRANDMA'S PEE", 330, 1085, (ease_back((u - 0.3) / 0.3) if u > 0.3 else 0) * (1 - clamp((q - 0.25) / 0.2)), 56, INK, WHITE, -0.04)


def s_wait(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(WAIT)][0]; d0, d1 = ck.times[WAIT]; m = d0 + (d1 - d0) * 0.52; inj = t0 + 0.75; n = ease_inout((t - m) / 0.5); M = lambda a, b: tuple(p + (q - p) * n for p, q in zip(a, b)); bg(c, M((0.86, 0.95, 0.90), (0.34, 0.36, 0.60)), M((0.64, 0.80, 0.72), (0.24, 0.25, 0.44))); cam(c, z=1.03, shake=kick(t, inj, 12), t=t)
    rrect(c, 640, 690, 340, 300, 20); fillstroke(c, M((0.70, 0.88, 1.0), (0.10, 0.12, 0.30)), INK, 13); c.save(); rrect(c, 646, 696, 328, 288, 16); c.clip(); c.arc(810, 850 + 330 * n, 66, 0, 7); fillstroke(c, GOLD, INK, 8); c.arc(810, 1150 - 310 * n, 62, 0, 7); fillstroke(c, (1, 0.96, 0.80), INK, 8); [(c.arc(680 + 70 * i, 730 + 90 * ((i * 2) % 3), 5, 0, 7), c.set_source_rgba(1, 1, 1, n), c.fill()) for i in range(5)]; c.restore(); c.move_to(810, 690); c.line_to(810, 990); c.move_to(640, 840); c.line_to(980, 840); stroke(c, INK, 9)
    c.save(); c.translate(260, 850); c.arc(0, 0, 130, 0, 7); fillstroke(c, WHITE, INK, 13); a = (t - t0) * 1.2 + max(0, t - m) * 9; c.move_to(0, 0); c.line_to(88 * math.sin(a), -88 * math.cos(a)); c.move_to(0, 0); c.line_to(56 * math.sin(a / 12 + 2), -56 * math.cos(a / 12 + 2)); stroke(c, INK, 13); c.restore()
    aquarium(c, 540, 1800, 720, 620, t); frog(c, 540, 1770, 1.65, t, "deadpan" if t < inj else "shock" if t < inj + 0.6 else "deadpan", "down", None, 0.5 * math.sin(t * 1.3) if t > m else 0, 0, t > inj + 0.3); aquarium(c, 540, 1800, 720, 620, t, False)
    if t < inj + 0.7: q = ease_out((t - t0 - 0.2) / 0.45) - ease_in((t - inj - 0.25) / 0.4); c.save(); c.translate(40 + 210 * q, 1450 + 180 * q); c.rotate(0.62); p = clamp((t - inj + 0.1) / 0.25); c.move_to(30, 0); c.line_to(130, 0); stroke(c, INK, 8); rrect(c, -190, -40, 220, 80, 14); fillstroke(c, WHITE, INK, 10); c.rectangle(-180 + 150 * p, -32, 200 - 150 * p, 64); c.set_source_rgb(*PEE); c.fill(); rrect(c, -190, -40, 220, 80, 14); stroke(c, INK, 10); c.move_to(-190 + 140 * p, 0); c.line_to(-300 + 140 * p, 0); stroke(c, INK, 14); c.move_to(-300 + 140 * p, -40); c.line_to(-300 + 140 * p, 40); stroke(c, INK, 16); c.restore()


def s_eggs(c, ck, lips, t):
    d0, d1 = ck.times[EGGS]; m = d0 + (d1 - d0) * 0.42; r0 = ck.at([REUSE, 0]); nx = ck.times[REUSE][1] - 0.5; bg(c, (1.0, 0.94, 0.74), (0.90, 0.76, 0.52)); cam(c, z=1.03, shake=kick(t, m, 24) + kick(t, nx, 12), t=t); w = ease_inout((t - r0 + 0.1) / 0.3); confetti(c, t) if m < t < r0 else None
    aquarium(c, 540, 1800, 760, 640, t)
    if t < r0: eggs(c, 540, 1748, (t - d0 + 0.3) / 0.8, 46, 190, 3, t); frog(c, 540, 1760 - 26 * abs(math.sin(t * 8)) * (t > m), 1.7, t, "deadpan" if t < m else "bliss", "down" if t < m else "up", None, 0, 0, True)
    else: frog(c, 540, 1770, 1.7, t, "deadpan", "hips" if t < nx else "point", None, 0, 0, True)
    aquarium(c, 540, 1800, 760, 640, t, False)
    if t < r0: tag(c, "IT'S A BABY!", 540, 850, ease_back((t - m) / 0.25) if t > m else 0, 128, WHITE, RED, -0.04); tag(c, "EGGS", 830, 1480, ease_back((t - d0 - 0.2) / 0.25) if d0 + 0.2 < t else 0, 64, INK, WHITE, 0.06)
    else: tag(c, "NO EGGS", 540, 790, w, 104, INK, WHITE, 0.03); speech(c, 760, 1020, "NEXT!", ease_back((t - nx) / 0.25) if t > nx else 0, (-90, 190), 92)


def s_hormone(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HORMONE)][0]; d0, d1 = ck.times[HORMONE]; m = d0 + (d1 - d0) * 0.66; bg(c, (0.92, 0.86, 0.98), (0.74, 0.64, 0.84)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); character(c, "girl", 210, 1800, 2.6, "wave", t, 1, t % 2.8 < 0.1); heart(c, 210, 1530, 0.24, RED); frog(c, 820, 1790, 1.55, t, "deadpan" if t < m else "shock" if t < m + 0.5 else "bliss", "down" if t < m else "up")
    for i in range(6):
        v = ((t - t0) * 0.55 + i / 6) % 1; x = 260 + 480 * v; y = 1330 - 230 * math.sin(math.pi * v) + 10 * math.sin(t * 6 + i); k = min(1, 6 * v, 6 * (1 - v))
        if k < 0.05: continue
        c.save(); c.translate(x, y); SC(c, 0.86 * k); [(c.move_to(d * 14, 36), c.line_to(d * (18 + 8 * math.sin(t * 14 + i)), 66)) for d in (-1, 1)]; stroke(c, INK, 7); c.arc(0, 0, 46, 0, 7); fillstroke(c, GOLD, INK, 8); text(c, "hCG", 0, 13, 36, INK); c.restore()
    tag(c, "hCG", 540, 770, ease_back((t - t0 - 0.9) / 0.3) if t > t0 + 0.9 else 0, 120, INK, GOLD, -0.03); tag(c, "WORKS ON FROGS", 540, 950, ease_back((t - m) / 0.25) if t > m else 0, 72, WHITE, (0.36, 0.60, 0.28), 0.02)


def s_rabbit(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(RABBIT)][0]; d0, d1 = ck.times[RABBIT]; m = d0 + (d1 - d0) * 0.52; g = d1 - 0.55; bg(c, (0.80, 0.88, 0.96), (0.60, 0.74, 0.58)); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, g, 16), t=t); up = ease_inout((t - g) / 1.0)
    for i, x in enumerate((150, 930)): c.save(); c.translate(x, 1600 + 90 * i); rrect(c, -84, -210, 168, 220, 78); fillstroke(c, (0.74, 0.76, 0.82), INK, 11); text(c, "R.I.P.", 0, -112, 48, INK); text(c, "BUNNY", 0, -58, 38, INK); c.restore()
    rabbit(c, 540, 1770 - 190 * up, 2.05, t, "deadpan" if t < m else "shock", clamp((t - g) / 0.3)); tag(c, "TEST BEFORE FROGS", 540, 800, ease_back((t - t0 - 0.3) / 0.3) if t0 + 0.3 < t < m else 0, 72, INK, WHITE, -0.02); tag(c, "EVERY TIME", 540, 800, ease_back((t - g) / 0.25) if t > g else 0, 104, WHITE, RED, 0.03); speech(c, 800, 1010, "WHAT?", ease_back((t - m - 0.05) / 0.2) if m + 0.05 < t < g else 0, (-110, 170), 80)


def s_egypt(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(EGYPT)][0]; d0, d1 = ck.times[EGYPT]; gr = d0 + (d1 - d0) * 0.62; s0, s1 = ck.times[SEVENTY]; hit = s0 + (s1 - s0) * 0.72; g = ease_back((t - gr) / 0.9) if t > gr else 0; bg(c, (1.0, 0.92, 0.72), SAND); cam(c, z=1.03 + 0.03 * ease_inout((t - s0) / 0.4), shake=kick(t, hit, 24), t=t); c.arc(880, 780, 84, 0, 7); fillstroke(c, (1.0, 0.66, 0.30), INK, 10)
    for x, h in ((190, 520), (560, 700), (980, 440)): c.move_to(x - h * 0.75, GROUND); c.line_to(x, GROUND - h); c.line_to(x + h * 0.75, GROUND); c.close_path(); fillstroke(c, SAND2, INK, 11); c.move_to(x, GROUND - h); c.line_to(x + h * 0.75, GROUND); c.line_to(x + h * 0.22, GROUND); c.close_path(); c.set_source_rgba(0.60, 0.42, 0.20, 0.28); c.fill()
    character(c, "girl", 200, 1800, 2.35, "point" if t < s0 else "wave", t, 1, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(200, 1800); c.scale(2.35, 2.35); c.translate(0, b); c.move_to(-29, -219); c.line_to(29, -219); stroke(c, INK, 11); c.move_to(-28, -219); c.line_to(28, -219); stroke(c, GOLD, 6); c.arc(0, -226, 7, 0, 7); fillstroke(c, BLUE, INK, 3); c.restore()
    for i, (x, lab, col) in enumerate(((580, "WHEAT", (0.94, 0.74, 0.30)), (880, "BARLEY", (0.86, 0.80, 0.40)))):
        for j in range(5):
            bx, h = x - 72 + 36 * j, max(0, g) * (270 + 40 * ((j * 2 + i) % 3)); sw = 12 * math.sin(t * 2.4 + j)
            if h > 8: c.move_to(bx, 1590); c.curve_to(bx, 1590 - h * 0.5, bx + sw, 1590 - h * 0.8, bx + sw, 1590 - h); stroke(c, INK, 15); c.move_to(bx, 1590); c.curve_to(bx, 1590 - h * 0.5, bx + sw, 1590 - h * 0.8, bx + sw, 1590 - h); stroke(c, (0.46, 0.70, 0.32), 7); [(oval(c, bx + sw + d * 11, 1590 - h - 14 * q, 9, 14, d * 0.5), fillstroke(c, col, INK, 4)) for q in range(4) for d in (-1, 1)]
        c.move_to(x - 120, 1580); c.line_to(x + 120, 1580); c.line_to(x + 92, 1800); c.line_to(x - 92, 1800); c.close_path(); fillstroke(c, (0.80, 0.48, 0.32), INK, 12); text(c, lab, x, 1712, 50, WHITE)
        if d0 + 0.7 < t < gr + 0.2: [(lambda v: (oval(c, x - 50 + 34 * j, 1300 + 270 * v, 8, 15), fillstroke(c, PEE, INK, 4)))((t * 2.2 + j * 0.27) % 1) for j in range(4)]; jar(c, x + 60, 1300, 0.95, -2.1, 0.5)
    if t > s0: k = ease_back((t - s0 - 0.1) / 0.3) if t > s0 + 0.1 else 0; c.save(); c.translate(540, 900); c.rotate(-0.02); SC(c, k); rrect(c, -390, -170, 780, 340, 26); fillstroke(c, WHITE, INK, 12); text(c, "TESTED IN 1963", 0, -84, 70, INK); p = 1 + 0.6 * math.exp(-max(0, t - hit) * 9) * (t > hit); c.scale(p, p); text(c, "ABOUT 70%" if t > hit else "...", 0, 84, 108, (0.20, 0.64, 0.32)); c.restore()
    else: tag(c, "ANCIENT EGYPT", 440, 790, ease_back((t - t0 - 0.3) / 0.3) if t > t0 + 0.3 else 0, 78, INK, GOLD, -0.03)


def s_stick(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(STICK)][0]; d0, d1 = ck.times[STICK]; h0, h1 = ck.times[THANK]; m = h0 + (h1 - h0) * 0.45; q = ease_inout((t - h0 + 0.1) / 0.4); bg(c, (0.80, 0.92, 1.0), (0.64, 0.80, 0.90)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); n = (t > d0 + (d1 - d0) * 0.35) + (t > d0 + (d1 - d0) * 0.70)
    if q > 0.02:
        for i in range(12): a = i * math.pi / 6 + t * 0.3; c.move_to(700, 1290); c.line_to(700 + 620 * math.cos(a), 1290 + 620 * math.sin(a)); c.line_to(700 + 620 * math.cos(a + 0.26), 1290 + 620 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 0.95, 0.70, 0.50 * q); c.fill()
    stick(c, 540 - 330 * q, 1230 - 90 * q, 2.0 - 0.95 * q, 0.10 - 0.25 * q, n); [(c.save(), c.translate(x, y), c.arc(0, 0, 46, 0, 7), fillstroke(c, GOLD, INK, 8), text(c, "hCG", 0, 13, 36, INK), c.restore()) for x, y in ((240 + 10 * math.sin(t * 3), 1000), (850, 1180 + 10 * math.sin(t * 3)), (260, 1480))] if q < 0.05 else None
    if q > 0.02:
        rrect(c, 480, 1640 + 500 * (1 - q), 440, 260, 14); fillstroke(c, GOLD, INK, 13); text(c, "THE FROG", 700, 1750 + 500 * (1 - q), 76, INK); frog(c, 700, 1640 + 500 * (1 - q), 1.85, t, "deadpan" if t < m else "bliss", "hips" if t < m else "up", "medal"); character(c, "girl", 210, 1850, 1.75, "wave", t, 1, t % 2.8 < 0.1); confetti(c, t) if t > m else None; tag(c, "THANK YOU", 560, 800, ease_back((t - m) / 0.25) if t > m else 0, 104, WHITE, RED, -0.03)


DRAW = [s_frog, s_mail, s_wait, s_eggs, s_hormone, s_rabbit, s_egypt, s_stick]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"ribbit": 0.45, "van": 1.4, "poke": 0.2, "clockt": 1.0, "plopeg": 0.6, "fan": 0.9, "sadb": 0.6, "zing": 0.4, "harp": 0.9, "growu": 0.8, "stampr": 0.3, "linep": 0.18}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "ribbit"), (E(FROG) + 0.02, "ribbit"), (S(MAIL) + 0.25, "van"), (S(WAIT) + 0.75, "poke"), (F(WAIT, 0.55), "clockt"), (S(EGGS) + 0.15, "plopeg"), (F(EGGS, 0.42), "fan"), (E(REUSE) - 0.45, "ribbit"), (F(HORMONE, 0.66), "zing"), (F(RABBIT, 0.52), "pop"), (E(RABBIT) - 0.50, "harp"), (F(EGYPT, 0.62), "growu"), (F(SEVENTY, 0.72), "stampr"), (F(STICK, 0.35), "linep"), (F(STICK, 0.70), "linep"), (F(THANK, 0.45), "fan"), (E(THANK) + 0.15, "ribbit")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "ribbit": g = ((t < 0.16) * np.sin(np.pi * np.clip(t / 0.16, 0, 1)) + (t > 0.2) * np.sin(np.pi * np.clip((t - 0.2) / 0.24, 0, 1))); return 0.085 * np.sign(S(np.where(t < 0.18, 170, 230) + 200 * t)) * (0.5 + 0.5 * np.sign(S(42))) * g * 0.7
    if kind == "van": return 0.05 * S(78 + 10 * S(9)) * fade + 0.03 * lo(5) * fade
    if kind == "poke": return 0.14 * S(900 - 2200 * t) * np.exp(-t * 18)
    if kind == "clockt": return 0.13 * S(1700) * np.exp(-(t % 0.14) * 70) * fade
    if kind == "plopeg": return 0.08 * S(420 + 900 * (t % 0.1) * 6) * np.exp(-(t % 0.1) * 28) * fade
    if kind == "fan": return 0.045 * sum(S(f) * (t > i * 0.11) * np.exp(-np.maximum(0, t - i * 0.11) * 4) for i, f in enumerate((523, 659, 784, 1047)))
    if kind == "zing": return 0.09 * S(700 + 1500 * t / d) * fade
    if kind == "harp": return 0.05 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 4) for i, f in enumerate((523, 587, 659, 784, 880, 1047)))
    if kind == "growu": return 0.08 * S(240 + 620 * t / d) * fade
    if kind == "stampr": return 0.20 * S(110) * np.exp(-t * 24) + 0.11 * lo(4) * np.exp(-t * 40)
    if kind == "linep": return 0.12 * S(880 + 400 * t / d) * fade
    return 0.08 * S(300 - 120 * t / d) * fade
