"""170 "Throw it!": hand-animated Reel. Lumberjacks, a very loud doctor, and a phone that never stood a chance."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval

# beats (briefs/170_throw_it.json)
HOOK, SPRING, PIPE, STRIKE, GREEK, CAMP, GONE, END = range(8)
SHOTS = [HOOK, SPRING, PIPE, STRIKE, GREEK, CAMP, GONE, END]
PINE, PINE2, BARK, BARK2, SNOW, SKY, GRASS, STEEL, PLAID, PLAID2, JEAN, HAIR, HAIR2, NIGHT, GREEN = (0.24, 0.52, 0.38), (0.18, 0.42, 0.32), (0.56, 0.38, 0.26), (0.40, 0.26, 0.18), (0.96, 0.98, 1.0), (0.80, 0.91, 0.95), (0.60, 0.76, 0.48), (0.82, 0.86, 0.90), (0.86, 0.26, 0.24), (0.24, 0.48, 0.74), (0.30, 0.40, 0.60), (0.48, 0.28, 0.16), (0.86, 0.56, 0.22), (0.16, 0.15, 0.28), (0.26, 0.62, 0.40)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0
REST = ((-40, -92), (40, -92)); UP = ((-62, -206), (62, -206))
hop = lambda t, t0, h=170, d=0.55: h * math.sin(math.pi * clamp((t - t0) / d)) if t > t0 else 0


# ------------------------------------------------------------------ cast
def jack(c, x, y, s, t, mood="calm", hands=REST, face=1, shirt=PLAID, hair=HAIR, lift=0.0, r=0.0, legs=0.0):
    """A lumberjack: beanie, beard, plaid shirt, braces. (x, y) = feet. hands = (left, right) in local units."""
    b = 1.5 * math.sin(t * 2.3 + x); c.save(); c.translate(x, y - lift); c.rotate(r); c.scale(s * face, s)
    for d in (-1, 1):
        fx, fy = d * (17 + 26 * legs), -4 - 22 * legs; c.move_to(d * 11, -66); c.line_to(fx, fy - 6); stroke(c, INK, 22); c.move_to(d * 11, -66); c.line_to(fx, fy - 8); stroke(c, JEAN, 13); rrect(c, fx - 10 + d * 4, fy - 10, 24, 14, 6); fillstroke(c, BARK2, INK, 4)
    c.translate(0, b); c.move_to(-26, -172); c.curve_to(-40, -166, -38, -120, -30, -62); c.line_to(30, -62); c.curve_to(38, -120, 40, -166, 26, -172); c.close_path(); c.save(); c.clip_preserve(); c.set_source_rgb(*shirt); c.paint(); c.set_source_rgba(0, 0, 0, 0.22); [(c.rectangle(-44 + 20 * i, -180, 8, 130), c.fill()) for i in range(5)]; [(c.rectangle(-44, -168 + 22 * i, 90, 8), c.fill()) for i in range(5)]; c.restore(); c.move_to(-26, -172); c.curve_to(-40, -166, -38, -120, -30, -62); c.line_to(30, -62); c.curve_to(38, -120, 40, -166, 26, -172); c.close_path(); stroke(c, INK, 5)
    [(c.move_to(d * 16, -172), c.line_to(d * 18, -64)) for d in (-1, 1)]; stroke(c, INK, 6)
    for d, (hx, hy) in zip((-1, 1), hands):
        for q, lw in ((INK, 17), (shirt, 9)): c.move_to(d * 27, -156); c.curve_to(d * 46, -138, hx * 0.8 + d * 8, (hy - 150) / 2, hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 10, 0, 7); fillstroke(c, WHITE, INK, 4.5)
    c.arc(0, -206, 30, 0, 7); fillstroke(c, WHITE, INK, 5); c.move_to(-31, -202); c.curve_to(-34, -160, -14, -152, 0, -152); c.curve_to(14, -152, 34, -160, 31, -202); c.curve_to(26, -186, 14, -192, 0, -194); c.curve_to(-14, -192, -26, -186, -31, -202); c.close_path(); fillstroke(c, hair, INK, 4.5)
    if mood == "calm": c.move_to(-8, -178); c.line_to(8, -178); stroke(c, INK, 3.5)
    elif mood == "grin": c.move_to(-12, -183); c.curve_to(-7, -168, 7, -168, 12, -183); c.close_path(); fillstroke(c, WHITE, INK, 3)
    else: oval(c, 0, -176, 9, 11 + 1.5 * math.sin(t * 30)); fillstroke(c, (0.45, 0.10, 0.12), INK, 3)
    for d in (-1, 1):
        if mood in ("shock", "yell"): c.arc(d * 11, -214, 9, 0, 7); fillstroke(c, WHITE, INK, 3); c.arc(d * 11, -214, 3 if mood == "shock" else 4.5, 0, 7)
        else: c.arc(d * 11, -212, 3.8, 0, 7)
        c.set_source_rgb(*INK); c.fill()
        if mood == "grin": c.move_to(d * 4, -221); c.line_to(d * 17, -226); stroke(c, INK, 3.5)
    c.move_to(-31, -231); c.curve_to(-30, -268, 30, -268, 31, -231); c.close_path(); fillstroke(c, PLAID if shirt != PLAID else GOLD, INK, 4.5); rrect(c, -34, -241, 68, 14, 6); fillstroke(c, WHITE, INK, 4); c.arc(0, -264, 8, 0, 7); fillstroke(c, WHITE, INK, 3.5); c.restore()


def pine(c, x, y, s, sway=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(sway); c.rectangle(-20, -90, 40, 92); fillstroke(c, BARK, INK, 10)
    for i in range(3): yy, w = -70 - 105 * i, 150 - 32 * i; c.move_to(-w, yy); c.line_to(0, yy - 190); c.line_to(w, yy); c.curve_to(w * 0.5, yy - 26, w * 0.3, yy + 14, 0, yy - 8); c.curve_to(-w * 0.3, yy + 14, -w * 0.5, yy - 26, -w, yy); c.close_path(); fillstroke(c, PINE if i % 2 == 0 else PINE2, INK, 10)
    c.restore()


def forest(c, t, y=1580, xs=((40, 1.35), (230, 1.05), (860, 1.1), (1040, 1.4))): [pine(c, x, y, s, 0.012 * math.sin(t * 1.4 + x)) for x, s in xs]


def knife(c, x, y, s, r):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(0, -14); c.line_to(96, -12); c.curve_to(118, -8, 124, 4, 130, 14); c.line_to(0, 14); c.close_path(); fillstroke(c, STEEL, INK, 8); rrect(c, -72, -17, 78, 34, 12); fillstroke(c, BARK, INK, 8); c.restore()


def pipe(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for q, lw in ((INK, 24), (BARK2, 10)): c.move_to(-96, -30); c.curve_to(-50, -30, -40, 24, 10, 20); stroke(c, q, lw)
    c.move_to(-4, -40); c.line_to(62, -40); c.curve_to(62, 20, 50, 40, 28, 40); c.curve_to(8, 40, -4, 20, -4, -40); c.close_path(); fillstroke(c, BARK, INK, 10); c.restore()


def shout(c, x, y, k, face=1, n=4, L=190):
    """Sound waves out of a mouth."""
    for i in range(n):
        q = (k * 1.6 - 0.22 * i)
        if 0 < q < 1: c.new_sub_path(); a0 = 0 if face > 0 else math.pi; c.arc(x, y, 40 + L * q, a0 - 0.5, a0 + 0.5); c.set_source_rgba(*RED, 1 - q); c.set_line_width(15); c.stroke()


def cabin(c, t, window=True):
    for i in range(12): rrect(c, -60, 640 + 78 * i, 1200, 84, 40); fillstroke(c, BARK if i % 2 else (0.62, 0.43, 0.30), INK, 7)
    if window: rrect(c, 70, 760, 260, 230, 14); fillstroke(c, NIGHT, INK, 13); [(c.arc(100 + (i * 61) % 210, 780 + (t * 60 + i * 47) % 195, 5, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for i in range(12)]; c.move_to(200, 760); c.line_to(200, 990); c.move_to(70, 875); c.line_to(330, 875); stroke(c, INK, 10)
    c.rectangle(-60, 1562, 1200, 500); fillstroke(c, (0.44, 0.31, 0.24), INK, 11)


def beard(c, x, y, s, t, pose="deadpan", face=1):
    """The brain doctor: Doc Stick in a top hat."""
    character(c, "doc", x, y, s, pose, t, face, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2); c.save(); c.translate(x, y + b * s); c.scale(s, s); rrect(c, -24, -290, 48, 56, 5); fillstroke(c, INK, INK, 4); c.rectangle(-24, -250, 48, 9); c.set_source_rgb(*RED); c.fill(); rrect(c, -42, -242, 84, 12, 6); fillstroke(c, INK, INK, 4); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.60); bg(c, SKY, SNOW); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.25), shake=kick(t, 0.12, 14) + kick(t, m + 0.18, 28), t=t); forest(c, t, 1580, ((420, 0.95), (640, 1.15)))
    c.rectangle(880, 560, 190, 1330); fillstroke(c, BARK, INK, 14); [(c.move_to(905 + 40 * i, 640 + 90 * (i % 2)), c.line_to(905 + 40 * i, 1800)) for i in range(4)]; stroke(c, BARK2, 9); c.arc(960, 1340, 118, 0, 7); fillstroke(c, WHITE, INK, 10); c.arc(960, 1340, 76, 0, 7); fillstroke(c, RED, INK, 8); c.arc(960, 1340, 32, 0, 7); fillstroke(c, WHITE, INK, 7)
    k = clamp((t - m) / 0.18); L = hop(t, m, 150, 0.6); jack(c, 330, 1830, 3.0, t, "calm" if t < 0.12 else "shock", ((-44, -96), (34, -120)) if t < m else ((-60, -190), (74, -168)), lift=L, legs=clamp(L / 90)); speech(c, 420, 800, "THROW IT!", pop(t, 0.02, 0.2) if t < m + 0.05 else 0, (-300, 120), 100, RED)
    if t < m: knife(c, 432 + 4 * math.sin(t * 50), 1470, 1.25, -0.5 + 0.03 * math.sin(t * 50))
    else: x = 540 + 260 * k; w = 0.16 * math.sin(t * 60) * math.exp(-(t - m - 0.18) * 5) if k >= 1 else 9 * k; knife(c, x if k < 1 else 822, 1340, 1.25, w); burst(c, 950, 1340, (t - m - 0.18) / 0.4, 130, 300, 16, RED, 14); tag(c, "THUNK!", 540, 820, pop(t, m + 0.18, 0.2), 130, WHITE, RED, -0.05)


def s_spring(c, ck, lips, t):
    t0 = ck.scene_t[SPRING][0]; a, m = at(ck, SPRING, 0.44), at(ck, SPRING, 0.78); bg(c, SKY, SNOW); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, m, 20), t=t); forest(c, t); T1, T2 = a + 0.1, m; L = max(hop(t, T1, 200), hop(t, T2, 260)); up = L > 12; jack(c, 640, 1830, 2.8, t, "shock" if up or t > a else "calm", UP if up else REST, lift=L, legs=clamp(L / 90))
    if t < m - 0.15: character(c, "boy", 210, 1830, 2.3, "point", t, 1, t % 3 < 0.1); shout(c, 270, 1340, (t - a) / 0.8, 1); speech(c, 250, 1080, "HEY!", pop(t, a), (0, 140), 100, RED)
    else:
        q = ease_in((t - m + 0.15) / 0.15) if t < m else 1 - ease_out((t - m) / 0.4); X = 60 + 330 * q; c.save(); c.translate(X, 1500); c.rotate(-0.3 + 0.3 * q); [(c.move_to(-420, 40), c.line_to(-30, 0), stroke(c, col, lw)) for col, lw in ((INK, 62), (PLAID2, 42))]; rrect(c, -50, -70, 110, 140, 44); fillstroke(c, WHITE, INK, 10); [(c.move_to(30, -46 + 31 * i), c.line_to(100, -50 + 33 * i), stroke(c, INK, 40), c.move_to(30, -46 + 31 * i), c.line_to(100, -50 + 33 * i), stroke(c, WHITE, 24)) for i in range(4)]; c.restore(); burst(c, 510, 1480, (t - m) / 0.4, 60, 240, 12, GOLD, 14)
    if t < a: tag(c, "NO OFF SWITCH", 540, 780, pop(t, t0 + 0.25), 88, WHITE, BLUE, -0.02)
    tag(c, "BOING!", 830, 860, pop(t, T1, 0.2) if a < t < m else pop(t, T2, 0.2), 96, WHITE, RED, 0.08)


def s_pipe(c, ck, lips, t):
    t0 = ck.scene_t[PIPE][0]; a, m = at(ck, PIPE, 0.40), at(ck, PIPE, 0.74); f = clamp((t - m - 0.05) / 0.9)
    if t < a:
        bg(c, SKY, GRASS); cam(c, z=1.03, shake=kick(t, t0 + 0.3, 10), t=t); forest(c, t, 1580, ((60, 1.1), (1020, 1.1))); c.save(); c.translate(540, 760); [(c.rectangle(x, 60, 26, 780), fillstroke(c, BARK2, INK, 9)) for x in (-250, 224)]; rrect(c, -350, -100, 700, 230, 22); fillstroke(c, BARK, INK, 14); text(c, "MAINE, 1880", 0, 0, 104, WHITE); text(c, "NO SHOUTING", 0, 88, 60, GOLD); c.restore(); x = 230 + 330 * ease_out((t - t0) / 1.4); beard(c, x, 1810, 2.7, t, "deadpan"); c.save(); c.translate(x + 120, 1640); rrect(c, -80, -70, 160, 130, 20); fillstroke(c, BARK2, INK, 11); c.arc(0, -70, 30, math.pi, 2 * math.pi); stroke(c, INK, 13); text(c, "BRAINS", 0, 14, 38, GOLD); c.restore(); return
    bg(c, SKY, GRASS); cam(c, z=1.03, shake=kick(t, m, 26), t=t); forest(c, t, 1580, ((60, 1.0), (480, 0.8), (1010, 1.1))); L = hop(t, m, 150); beard(c, 230, 1810, 2.5, t, "deadpan" if t < m - 0.12 else "point"); jack(c, 560, 1830, 2.6, t, "calm" if t < m else "shock", ((-20, -120), (34, -128)) if t < m else UP, shirt=PLAID2, hair=HAIR2, lift=L, legs=clamp(L / 90))
    if t < m: pipe(c, 640, 1480, 0.9, 0.05 * math.sin(t * 5)); tag(c, "JUST HAVING A PIPE", 600, 800, pop(t, a + 0.15), 66, INK, WHITE, -0.02)
    else:
        X, Y = 640 + 620 * f, 1400 - 900 * f * (1 - f) * 1.9; pipe(c, X, Y, 1.0, 13 * f); rr = random.Random(3); [(oval(c, X - rr.uniform(20, 260) * f, Y + rr.uniform(-50, 90) * f, 8, 6), c.set_source_rgb(*BARK2), c.fill()) for _ in range(16)]; speech(c, 300, 830, "THROW IT!", pop(t, m - 0.1, 0.18), (-40, 190), 92, RED); tag(c, "BYE, PIPE", 780, 1010, pop(t, m + 0.45), 74, WHITE, BLUE, 0.05)


def s_strike(c, ck, lips, t):
    t0 = ck.scene_t[STRIKE][0]; a, m = at(ck, STRIKE, 0.36), at(ck, STRIKE, 0.72); bg(c, (0.99, 0.90, 0.72), (0.80, 0.62, 0.44)); cam(c, z=1.03 + 0.04 * (t > m), shake=kick(t, a, 12) + kick(t, m, 34), t=t); [(c.save(), c.translate(540, 1500), c.rotate(i * math.pi / 9 + 0.1 * t), c.move_to(0, 0), c.line_to(-60, -1200), c.line_to(60, -1200), c.close_path(), c.set_source_rgba(1, 1, 1, 0.22 if t > m else 0.0), c.fill(), c.restore()) for i in range(18)]
    q = ease_in((t - m + 0.12) / 0.12) if t > m - 0.12 else 0; bk = ease_out((t - m) / 0.35) if t > m else 0; g = 46 * bk; mood = "grin" if t < a else "shock"
    jack(c, 300 - g, 1830, 2.8, t, mood, ((-40, -92), (40 + 66 * q - 30 * bk, -92 - 70 * q)), 1, PLAID, HAIR, r=-0.16 * bk); jack(c, 780 + g, 1830, 2.8, t + 1, mood, ((-40, -92), (40 + 66 * q - 30 * bk, -92 - 70 * q)), -1, PLAID2, HAIR2, r=0.16 * bk)
    if t < a: tag(c, "BEST FRIENDS", 540, 800, pop(t, t0 + 0.2), 88, INK, GOLD, -0.02)
    elif t < m: speech(c, 540, 830, "STRIKE!", pop(t, a, 0.2), (0, 110), 98, RED)
    else: burst(c, 540, 1370, (t - m) / 0.5, 70, 420, 18, RED, 18); [(c.save(), c.translate(540 + 250 * math.cos(t * 3 + i * 1.257), 1130 + 60 * math.sin(t * 3 + i * 1.257)), c.rotate(t * 3), c.move_to(0, -34), [(c.line_to((34 if j % 2 == 0 else 15) * math.sin(j * math.pi / 5), -(34 if j % 2 == 0 else 15) * math.cos(j * math.pi / 5))) for j in range(1, 10)], c.close_path(), fillstroke(c, GOLD, INK, 7), c.restore()) for i in range(5)]; tag(c, "SORRY!", 270, 850, pop(t, m + 0.3), 84, WHITE, PLAID, -0.06); tag(c, "SORRY!", 800, 930, pop(t, m + 0.45), 84, WHITE, PLAID2, 0.06)


def s_greek(c, ck, lips, t):
    t0 = ck.scene_t[GREEK][0]; a, m = at(ck, GREEK, 0.30), at(ck, GREEK, 0.62); bg(c, (0.96, 0.92, 0.84), (0.80, 0.72, 0.60)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, m, 20), t=t)
    for x in (80, 1000): c.rectangle(x - 60, 900, 120, 680); fillstroke(c, WHITE, INK, 12); [(c.move_to(x - 30 + 30 * i, 910), c.line_to(x - 30 + 30 * i, 1570)) for i in range(3)]; stroke(c, (0.78, 0.78, 0.80), 7); rrect(c, x - 90, 850, 180, 56, 12); fillstroke(c, WHITE, INK, 12); rrect(c, x - 90, 1550, 180, 50, 12); fillstroke(c, WHITE, INK, 12)
    beard(c, 260, 1830, 2.6, t, "deadpan" if t < a else "point"); L = max(hop(t, a + 0.2, 90, 0.4), hop(t, m, 170)); jack(c, 780, 1830, 2.6, t, "calm" if t < a + 0.15 else "shock" if t < m else "yell", UP if L > 15 else REST, -1, PLAID2, HAIR2, lift=L, legs=clamp(L / 90)); c.save(); c.translate(370, 1560); c.rotate(-0.1); rrect(c, -90, -70, 180, 130, 10); fillstroke(c, PLAID, INK, 10); text(c, "HOMER", 0, 10, 44, GOLD); c.restore()
    speech(c, 400, 810, "MENIN AEIDE THEA!", pop(t, a, 0.2), (-130, 260), 72); shout(c, 330, 1280, (t - a) / 0.8, 1)
    if t > m: speech(c, 720, 1010, "MENIN AEIDE!", pop(t, m, 0.2), (60, 190), 82, RED); tag(c, "SPEAKS ZERO GREEK", 560, 1760, pop(t, m + 0.45), 72, INK, GOLD, -0.02)


def s_camp(c, ck, lips, t):
    t0 = ck.scene_t[CAMP][0]; a, m = at(ck, CAMP, 0.36), at(ck, CAMP, 0.76); bg(c, BARK, BARK2); cam(c, z=1.03, shake=kick(t, m, 16), t=t); cabin(c, t); c.save(); c.translate(800, 860); c.rotate(0.03); rrect(c, -200, -130, 400, 270, 16); fillstroke(c, PAPER, INK, 12); text(c, "NIGHT 94", 0, -40, 78, INK); text(c, "TV: NOT INVENTED", 0, 30, 40, RED); text(c, "WIFI: NO", 0, 96, 50, RED); c.restore(); oval(c, 540, 700, 60, 20); fillstroke(c, INK, INK, 6); c.arc(540, 740, 38, 0, 7); fillstroke(c, GOLD, INK, 9)
    if t < a: [jack(c, x, 1830, 2.1, t, "calm", ((-24, -130), (24, -130)), 1, s_, h_) for x, s_, h_ in ((210, PLAID, HAIR), (540, PLAID2, HAIR2), (870, GREEN, HAIR))]; [tag(c, "ZZZ", x, 1240 - 20 * math.sin(t * 3 + x), pop(t, t0 + 0.4 + 0.15 * i), 50, INK, WHITE, 0.1) for i, x in enumerate((210, 540, 870))]; return
    P = 0.62 if t < m else 0.36; n = int((t - a) / P); q = ((t - a) % P) / P; w = n % 3; X = (210, 540, 870)
    for i, (s_, h_) in enumerate(((PLAID, HAIR), (PLAID2, HAIR2), (GREEN, HAIR))):
        v = i == (w + 1) % 3; L = 105 * math.sin(math.pi * clamp((q - 0.15) / 0.8)) if v or t > m else 0; jack(c, X[i], 1830, 2.1, t, "shock" if v or t > m else "yell" if i == w else "grin", UP if L > 10 else ((-60, -170), (60, -170)) if i == w else REST, 1, s_, h_, lift=L, legs=clamp(L / 90))
    if t < m: tag(c, "BOO!", X[w], 1190, ease_back(q / 0.25), 80, WHITE, RED, 0.08)
    c.save(); c.translate(540, 1140); SC(c, pop(t, a + 0.2)) ; c.restore(); cnt = 7 + n * (3 if t < m else 9); tag(c, f"JUMPS TODAY: {cnt}", 540, 1062, pop(t, a + 0.15), 66, INK, GOLD, -0.02)
    if t > m: tag(c, "NOW IT'S A HABIT", 540, 1740, pop(t, m), 84, WHITE, RED, 0.02)


def s_gone(c, ck, lips, t):
    t0 = ck.scene_t[GONE][0]; m = at(ck, GONE, 0.60); g = clamp((t - t0) / (m - t0)); bg(c, (0.90 + 0.06 * g, 0.88, 0.82), GRASS); cam(c, z=1.03, shake=kick(t, m, 16), t=t); pine(c, 90, 1600, 1.3); pine(c, 1000, 1600, 1.4); k = 1 - ease_in((g - 0.45) / 0.45) if g > 0.45 else 1
    if k > 0.02: c.save(); c.translate(540, 1610); c.scale(1, k); [(rrect(c, -300, -110 - 82 * i, 600, 88, 40), fillstroke(c, BARK, INK, 9)) for i in range(5)]; rrect(c, -70, -270, 140, 250, 12); fillstroke(c, BARK2, INK, 10); c.move_to(-370, -420); c.line_to(0, -680); c.line_to(370, -420); c.close_path(); fillstroke(c, (0.50, 0.36, 0.34), INK, 13); c.restore(); rrect(c, 390, 1150 + 460 * (1 - k), 300, 80, 14); fillstroke(c, PAPER, INK, 9); text(c, "LUMBER CAMP", 540, 1207 + 460 * (1 - k), 40, INK)
    if 0.45 < g < 1: [puff(c, 300 + 160 * i, 1600, ((t * 1.8 + i * 0.27) % 1), 1.5, 8, i) for i in range(4)]
    if t > m: jack(c, 540, 1830, 2.6, t, "calm", ((-24, -130), (30, -128)), 1, PLAID, (0.84, 0.84, 0.88)); pipe(c, 620, 1500, 0.8); tag(c, "FINALLY, PEACE", 540, 830, pop(t, m), 88, WHITE, GREEN, -0.02); [(c.move_to(x, y + 8 * math.sin(t * 5 + x)), c.curve_to(x + 14, y - 26, x + 34, y - 20, x + 40, y), c.curve_to(x + 46, y - 20, x + 66, y - 26, x + 80, y + 8 * math.sin(t * 5 + x))) for x, y in ((260, 1000), (740, 980))]; stroke(c, INK, 8)
    else: tag(c, "CAMPS CLOSED", 540, 780, pop(t, t0 + 0.3), 84, INK, WHITE, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.50); e = ck.times[END][1] + 0.35; bg(c, (0.98, 0.88, 0.90), (0.80, 0.62, 0.68)); cam(c, z=1.03 + 0.06 * ease_inout((t - e) / 0.2), shake=kick(t, e, 40), t=t); L = hop(t, e, 260, 0.7); character(c, "girl", 540, 1800 - L, 3.0, "deadpan" if t < e else "shocked", t, 1, t % 3 < 0.1); q = clamp((t - e) / 0.9); px, py = (622, 1560) if t < e else (622 + 330 * q, 1560 - L - 560 * math.sin(math.pi * 0.62 * q)); c.save(); c.translate(px, py); c.rotate(0.1 + 11 * q); rrect(c, -42, -76, 84, 152, 16); fillstroke(c, INK, INK, 6); rrect(c, -32, -60, 64, 114, 6); c.set_source_rgb(0.62, 0.88, 1.0); c.fill(); c.restore()
    if t < e: tag(c, "TAG YOUR JUMPIEST FRIEND", 540, 800, pop(t, t0 + 0.3), 62, INK, GOLD, -0.02); x = -120 + 250 * ease_out((t - m) / 0.5) if t > m else -200; jack(c, x, 1830, 2.4, t, "grin", ((-30, -120), (30, -200)), 1); tag(c, "SHH...", 250, 1170, pop(t, m + 0.35), 66, INK, WHITE, 0.06)
    else: jack(c, 130, 1830, 2.4, t, "yell", UP, 1); shout(c, 200, 1340, (t - e) / 0.8, 1, 4, 320); slam(c, "THROW IT!", 540, 830, 160, t, e, -0.04)


DRAW = [s_hook, s_spring, s_pipe, s_strike, s_greek, s_camp, s_gone, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"alarmh": 0.35, "knifefly": 0.2, "thunk": 0.6, "boing": 0.6, "slapb": 0.35, "steps": 1.2, "spinfly": 0.9, "bonk": 0.6, "harp": 1.3, "owl": 1.5, "boos": 2.6, "creakf": 0.9, "birds": 1.4, "tiptoes": 0.8, "bigboo": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(HOOK, 0.60)
    ev = [(0.02, "alarmh"), (m, "knifefly"), (m + 0.18, "thunk"), (A(SPRING, 0.44) + 0.1, "boing"), (A(SPRING, 0.78), "slapb"), (A(SPRING, 0.78) + 0.05, "boing"), (S(PIPE) + 0.1, "steps"), (A(PIPE, 0.74), "slapb"), (A(PIPE, 0.74) + 0.08, "spinfly"), (A(STRIKE, 0.36), "alarmh"), (A(STRIKE, 0.72), "bonk"), (S(GREEK) + 0.05, "harp"), (A(GREEK, 0.62), "boing"), (S(CAMP) + 0.2, "owl"), (A(CAMP, 0.36), "boos"), (A(GONE, 0.25), "creakf"), (A(GONE, 0.60), "birds"), (A(END, 0.50), "tiptoes"), (e, "bigboo"), (e + 0.1, "spinfly")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "alarmh": return 0.09 * (S(740) + S(932)) * np.exp(-t * 9)
    if kind == "knifefly": return 0.12 * (nz - lo(6)) * fade * 0.6
    if kind == "thunk": return 0.24 * S(120) * np.exp(-t * 24) + 0.12 * lo(3) * np.exp(-t * 50) + 0.06 * S(330 + 18 * np.sin(2 * np.pi * 22 * t)) * np.exp(-t * 7)
    if kind == "boing": return 0.13 * S(190 + 260 * t / d + 70 * np.sin(2 * np.pi * 15 * t) * np.exp(-t * 4)) * np.exp(-t * 4)
    if kind == "slapb": return 0.20 * lo(2) * np.exp(-t * 38) + 0.12 * S(150) * np.exp(-t * 24)
    if kind == "steps": q = t % 0.28; return 0.12 * lo(7) * np.exp(-q * 34) + 0.08 * S(95) * np.exp(-q * 34)
    if kind == "spinfly": return 0.08 * S(1300 - 800 * t / d) * (0.55 + 0.45 * np.sin(2 * np.pi * 15 * t)) * fade
    if kind == "bonk": return 0.20 * S(210 - 60 * t) * np.exp(-t * 13) + 0.05 * (S(1480) + S(1865)) * np.exp(-t * 6)
    if kind == "harp": return 0.06 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 5) for i, f in enumerate((294, 349, 440, 523, 587, 698, 880)))
    if kind == "owl": return 0.08 * S(330 + 14 * np.sin(2 * np.pi * 5 * t)) * ((t < 0.28) * np.sin(np.pi * np.clip(t / 0.28, 0, 1)) + (t > 0.45) * np.sin(np.pi * np.clip((t - 0.45) / 0.8, 0, 1)))
    if kind == "boos": q = t % 0.62; return 0.10 * S(200 + 420 * q) * np.exp(-q * 7) * np.minimum(1, (d - t) * 3)
    if kind == "creakf": return 0.14 * lo(9) * fade + 0.05 * S(140 + 40 * np.sin(2 * np.pi * 4 * t)) * fade
    if kind == "birds": q = t % 0.35; return 0.05 * S(2600 + 900 * np.sin(2 * np.pi * 9 * q)) * np.exp(-q * 14) * fade
    if kind == "tiptoes": q = t % 0.2; return 0.10 * S(640 + 80 * (np.floor(t / 0.2) % 2)) * np.exp(-q * 38)
    return 0.10 * (S(466) + S(587) + 0.6 * S(698)) * np.exp(-t * 5) + 0.18 * S(80) * np.exp(-t * 9)
