"""176 "Gone fishing in a stomach": hand-animated Reel. A man with a window, a doctor with a rod, and a very bad restaurant review."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti

# beats (briefs/176_fishing_in_his_stomach.json)
HOOK, SHOT, WINDOW, FOOD, TASTE, ACID, LEAVE, END = range(8)
SHOTS = [HOOK, SHOT, WINDOW, FOOD, TASTE, ACID, LEAVE, END]
TOQUE, SHIRT, SASH, PANT, SKIN, GUT, GUT2, GUT3, ACIDC, ACID2, BEEF, BEEF2, CRUST, CRUMB, CAB, CAB2, WOOD, WOOD2, STEEL, GREEN, LAKE, PINE = (0.24, 0.50, 0.38), (0.86, 0.40, 0.32), (0.94, 0.70, 0.22), (0.46, 0.38, 0.32), (0.99, 0.86, 0.76), (0.96, 0.58, 0.60), (0.84, 0.40, 0.46), (0.60, 0.22, 0.30), (0.78, 0.92, 0.36), (0.56, 0.76, 0.22), (0.76, 0.28, 0.26), (0.98, 0.90, 0.84), (0.76, 0.48, 0.24), (0.98, 0.86, 0.62), (0.62, 0.82, 0.46), (0.38, 0.62, 0.32), (0.66, 0.46, 0.30), (0.44, 0.28, 0.19), (0.82, 0.86, 0.90), (0.26, 0.64, 0.42), (0.56, 0.80, 0.94), (0.26, 0.52, 0.38)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def voya(c, x, y, s, t, mood="calm", hands=((-40, -92), (40, -92)), face=1, shut=0.0, sign="", old=False, legs=True, hole=True):
    """The canoe man: red knit hat, moustache, gold sash, round window in the side. shut 0..1 draws the curtains. Window centre = (8, -118) local."""
    if s < 0.03: return
    b = 1.5 * math.sin(t * 2.2 + 1); hair = (0.86, 0.86, 0.88) if old else (0.32, 0.20, 0.14); c.save(); c.translate(x, y + b); c.scale(s * face, s)
    if legs: [(c.move_to(d * 14, -70), c.line_to(d * 17, -8 - b / s), stroke(c, INK, 23), c.move_to(d * 14, -70), c.line_to(d * 17, -10 - b / s), stroke(c, PANT, 13), rrect(c, d * 17 - 11 + d * 4, -13 - b / s, 26, 14, 6), fillstroke(c, WOOD2, INK, 4)) for d in (-1, 1)]
    c.move_to(-30, -174); c.curve_to(-52, -160, -48, -100, -38, -60); c.line_to(38, -60); c.curve_to(48, -100, 52, -160, 30, -174); c.close_path(); fillstroke(c, SHIRT, INK, 5); c.move_to(-40, -72); c.line_to(40, -72); stroke(c, INK, 20); c.move_to(-39, -72); c.line_to(39, -72); stroke(c, SASH, 11);
    if hole:
        c.save(); c.translate(8, -118); c.arc(0, 0, 27, 0, 7); fillstroke(c, GUT3, INK, 5); c.save(); c.arc(0, 0, 25, 0, 7); c.clip(); c.rectangle(-30, 8 + 1.5 * math.sin(t * 3), 60, 30); c.set_source_rgb(*ACIDC); c.fill(); [(c.arc(-14 + 13 * i, 14 - (t * 14 + 7 * i) % 12, 2.6, 0, 7), c.set_source_rgb(*WHITE), c.fill()) for i in range(3)]
        if shut > 0: [(c.rectangle(-30 if d < 0 else 28 - 28 * shut, -30, 30 * shut, 60), fillstroke(c, (0.36, 0.52, 0.80), INK, 3), [(c.move_to(d * (26 - 9 * j * shut), -28), c.line_to(d * (26 - 9 * j * shut), 28)) for j in range(3)], stroke(c, (0.22, 0.34, 0.58), 2.5)) for d in (-1, 1)]
        c.restore(); c.arc(0, 0, 27, 0, 7); stroke(c, INK, 9); c.arc(0, 0, 27, 0, 7); stroke(c, SASH, 4)
        if sign: w = text_w(c, sign, 7.6) + 8; rrect(c, -w / 2, 21, w, 14, 3); fillstroke(c, WHITE, INK, 2.5); text(c, sign, 0, 31, 7.6, RED)
        c.restore()
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 38 + hx) / 2 + d * 12, (-160 + hy) / 2 + 8
        for q, lw in ((INK, 17), (SHIRT, 9)): c.move_to(d * 36, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 9.5, 0, 7); fillstroke(c, SKIN, INK, 4.5)
    c.arc(0, -206, 30, 0, 7); fillstroke(c, SKIN, INK, 5); [(c.move_to(d * 28, -214), c.line_to(d * 32, -196)) for d in (-1, 1)]; stroke(c, hair, 8)
    for d in (-1, 1):
        if mood == "happy": c.new_sub_path(); c.arc(d * 11, -204, 6, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.4)
        elif mood == "shock": c.arc(d * 11, -206, 8, 0, 7); fillstroke(c, WHITE, INK, 2.8); c.arc(d * 11, -205, 3, 0, 7); c.set_source_rgb(*INK); c.fill()
        else:
            c.arc(d * 11, -205, 3.7, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood in ("mad", "flat"): c.move_to(d * 4, -213 + (3 if mood == "mad" else 0)); c.line_to(d * 18, -213 - (4 if mood == "mad" else 0)); stroke(c, INK, 3.6)
        c.move_to(0, -196); c.curve_to(d * 7, -201, d * 17, -199, d * 24, -190); c.curve_to(d * 14, -187, d * 6, -188, 0, -191); c.close_path(); fillstroke(c, hair, INK, 1.6)
    if mood == "happy": c.new_sub_path(); c.arc(0, -188, 8, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 3.2)
    elif mood == "shock": oval(c, 0, -182, 5, 5.5); c.set_source_rgb(*INK); c.fill()
    else: c.move_to(-7, -182); c.line_to(7, -182); stroke(c, INK, 3.2)
    c.move_to(-31, -224); c.curve_to(-32, -262, 32, -262, 31, -224); c.close_path(); fillstroke(c, TOQUE, INK, 4.5); rrect(c, -34, -233, 68, 14, 6); fillstroke(c, (0.17, 0.38, 0.29), INK, 4); c.restore()


WIN = lambda x, y, s, f=1: (x + 8 * s * f, y - 118 * s)


def armydoc(c, x, y, s, t, pose="deadpan", face=1, lv=0):
    """Doc Stick as the fort surgeon: tall blue army cap."""
    character(c, "doc", x, y, s, pose, t, face, t % 3 < 0.1, lv); b = 1.6 * math.sin(t * 2.2); c.save(); c.translate(x, y + b * s); c.scale(s, s); c.move_to(-26, -234); c.line_to(-22, -282); c.line_to(22, -282); c.line_to(26, -234); c.close_path(); fillstroke(c, (0.20, 0.28, 0.52), INK, 4); c.move_to(-28, -234); c.line_to(face * 40, -230); stroke(c, INK, 8); c.arc(0, -260, 8, 0, 7); fillstroke(c, GOLD, INK, 3); c.restore()


def food(c, kind, x, y, s, r=0.0, left=1.0, face="", t=0.0):
    """beef | bread | cabbage | chicken. left 1..0 = how much is still there (melts with a green edge)."""
    if s < 0.02 or left <= 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * (0.45 + 0.55 * left), s * (0.45 + 0.55 * left))
    if left < 0.98: q = random.Random(4); [(c.arc(70 * math.cos(i * 0.9) * (0.8 + 0.4 * q.random()), 58 * math.sin(i * 0.9) + 14, 9 + 9 * q.random(), 0, 7), fillstroke(c, ACIDC, INK, 5)) for i in range(7)]
    if kind == "beef": c.move_to(-76, -10); c.curve_to(-80, -66, -10, -74, 40, -58); c.curve_to(92, -44, 90, 26, 50, 46); c.curve_to(0, 66, -66, 54, -76, -10); c.close_path(); fillstroke(c, BEEF, INK, 11); oval(c, 34, -14, 24, 17); fillstroke(c, BEEF2, INK, 7); c.move_to(-50, -18); c.curve_to(-30, -40, -10, -30, 0, -44); stroke(c, BEEF2, 8)
    elif kind == "bread": c.move_to(-60, 50); c.line_to(-60, -14); c.curve_to(-94, -66, -22, -74, 0, -60); c.curve_to(22, -74, 94, -66, 60, -14); c.line_to(60, 50); c.close_path(); fillstroke(c, CRUMB, INK, 22); c.move_to(-60, 50); c.line_to(-60, -14); c.curve_to(-94, -66, -22, -74, 0, -60); c.curve_to(22, -74, 94, -66, 60, -14); c.line_to(60, 50); c.close_path(); stroke(c, CRUST, 9)
    elif kind == "cabbage": c.arc(0, 0, 66, 0, 7); fillstroke(c, CAB, INK, 11); [(c.move_to(0, 60), c.curve_to(a, 20, a * 1.2, -20, a * 0.8, -48)) for a in (-52, -22, 22, 52)]; c.move_to(0, 60); c.line_to(0, -56); stroke(c, CAB2, 7)
    else: c.move_to(30, 10); c.line_to(92, 50); stroke(c, INK, 30); c.move_to(30, 10); c.line_to(90, 48); stroke(c, WHITE, 14); [(c.arc(94 + a, 50 + b, 14, 0, 7), fillstroke(c, WHITE, INK, 6)) for a, b in ((4, -12), (-6, 12))]; c.move_to(48, 26); c.curve_to(-10, 60, -90, 30, -80, -24); c.curve_to(-70, -76, 20, -76, 52, -10); c.close_path(); fillstroke(c, (0.86, 0.56, 0.28), INK, 11)
    if face: [(c.arc(d * 20 - 8, -6, 13, 0, 7), fillstroke(c, WHITE, INK, 5), c.arc(d * 20 - 7, -4, 5.5, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; oval(c, -8, 24, 7, 9); c.set_source_rgb(*INK); c.fill()
    c.restore()


def rod(c, x0, y0, x1, y1, lx, ly):
    """Fishing rod from the hand to the tip, then the string down to (lx, ly)."""
    for col, w in ((INK, 20), (WOOD, 9)): c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * 0.4, y0 + (y1 - y0) * 0.6, x0 + (x1 - x0) * 0.8, y1 - 10, x1, y1); stroke(c, col, w)
    c.arc(x0, y0, 21, 0, 7); fillstroke(c, STEEL, INK, 8); c.move_to(x1, y1); c.curve_to(x1, (y1 + ly) / 2 + 40, lx, (y1 + ly) / 2 + 20, lx, ly); stroke(c, INK, 5)


def pond(c, t, y=1330):
    """Inside the stomach: pink walls, an acid pool."""
    bg(c, GUT, GUT); [(c.move_to(-60, 660 + 130 * i), c.curve_to(260, 600 + 130 * i + 16 * math.sin(t * 1.8 + i), 420, 760 + 130 * i, 700, 680 + 130 * i), c.curve_to(860, 640 + 130 * i, 980, 740 + 130 * i, 1140, 680 + 130 * i)) for i in range(5)]; c.set_source_rgba(*GUT2, 0.55); c.set_line_width(26); c.stroke()
    c.move_to(-100, 2100); [c.line_to(x, y + 14 * math.sin(x * 0.012 + t * 3)) for x in range(-100, 1200, 20)]; c.line_to(1200, 2100); c.close_path(); fillstroke(c, ACIDC, INK, 14); [(c.arc((97 * i) % 1080, 1900 - (t * 130 + 83 * i) % (1880 - y), 10 + 5 * (i % 3), 0, 7), c.set_source_rgba(1, 1, 1, 0.65), c.fill()) for i in range(15)]


def pines(c, xs, y=1560):
    for x, s in xs: c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-16, -60, 32, 62); fillstroke(c, WOOD, INK, 9); [(c.move_to(-120 + 26 * i, -50 - 84 * i), c.line_to(0, -210 - 84 * i), c.line_to(120 - 26 * i, -50 - 84 * i), c.close_path(), fillstroke(c, PINE, INK, 9)) for i in range(3)]; c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.50); bg(c, (0.99, 0.91, 0.76), (0.82, 0.64, 0.46)); X, Y, S = 380, 1880, 3.75; wx, wy = WIN(X, Y, S); cam(c, z=1.02 + 0.03 * ease_inout((t - m) / 0.3), shake=kick(t, 0.05, 14) + kick(t, m, 18), t=t)
    voya(c, X, Y, S, t, "calm" if t < m else "shock", ((-50, -84), (52, -88))); 
    if t < m: z = pop(t, 0.12); [(c.save(), c.translate(wx, wy), c.rotate(a + t * 0.6), c.move_to(150 * z, 0), c.line_to(196 * z, 0), stroke(c, RED, 14), c.restore()) for a in [i * math.pi / 5 for i in range(10)]]; tag(c, "THAT'S A HOLE", 800, 1030, z, 62, WHITE, RED, 0.04)
    else:
        k = ease_out((t - m) / 0.3); T = max(0, t - m - 0.35); up = 0.5 - 0.5 * math.cos(min(T * 2.6, 9 * math.pi)); armydoc(c, 890 + 400 * (1 - k), 1820, 2.6, t, "point", -1); fy = wy + 20 - 250 * up; rod(c, 800 + 400 * (1 - k), 1400, 590 + 400 * (1 - k), 960, wx + 46 * up, fy); food(c, "beef", wx + 46 * up, fy + 46, 0.62, 0.2 * math.sin(t * 6), 0.7 if T > 1.2 else 1); tag(c, "GONE FISHING", 560, 765, pop(t, m + 0.15), 100, INK, GOLD, -0.03)


def s_shot(c, ck, lips, t):
    t0 = ck.scene_t[SHOT][0]; a, m = at(ck, SHOT, 0.42), at(ck, SHOT, 0.62); bg(c, (0.80, 0.92, 0.97), (0.66, 0.78, 0.54)); cam(c, z=1.03, shake=kick(t, a - 0.35, 30) + kick(t, m, 12), t=t); pines(c, ((80, 1.2), (990, 1.3))); c.save(); c.translate(540, 1560); rrect(c, -250, -330, 500, 330, 10); fillstroke(c, WOOD, INK, 13); [(c.move_to(-250, -330 + 55 * i), c.line_to(250, -330 + 55 * i)) for i in range(1, 6)]; stroke(c, WOOD2, 6); c.move_to(-300, -320); c.line_to(0, -470); c.line_to(300, -320); c.close_path(); fillstroke(c, WOOD2, INK, 13); rrect(c, -170, -300, 340, 74, 10); fillstroke(c, PAPER, INK, 8); text(c, "TRADING POST", 0, -248, 46, INK); c.restore()
    if t < a - 0.35: voya(c, 400, 1840, 2.9, t, "calm", hole=False); c.save(); c.translate(800, 1840); c.rotate(-0.22); rrect(c, -14, -420, 28, 300, 8); fillstroke(c, STEEL, INK, 9); c.move_to(-20, -140); c.line_to(20, -140); c.line_to(44, 0); c.line_to(-30, 0); c.close_path(); fillstroke(c, WOOD, INK, 10); c.restore(); tag(c, "1822", 540, 790, pop(t, t0 + 0.15), 130, INK, GOLD, -0.03)
    elif t < m: [puff(c, 540, 1500, (t - a + 0.35) / 1.3, 3.0, 12, i) for i in range(2)]; slam(c, "OOPS.", 540, 900, 190, t, a - 0.35, -0.05)
    else: voya(c, 540, 1860, 3.5, t, "happy" if t < at(ck, SHOT, 0.80) else "flat", ((-62, -196), (62, -196)) if t < at(ck, SHOT, 0.80) else ((-50, -84), (52, -88)), sign="OPEN 24 HOURS" if t > at(ck, SHOT, 0.80) else ""); tag(c, "STILL ALIVE!", 540, 780, pop(t, m), 104, WHITE, GREEN, -0.02) if t < at(ck, SHOT, 0.80) else tag(c, "STILL OPEN!", 540, 780, pop(t, at(ck, SHOT, 0.80)), 108, WHITE, RED, 0.02)


def s_window(c, ck, lips, t):
    t0 = ck.scene_t[WINDOW][0]; m = at(ck, WINDOW, 0.40); pond(c, t, 1480); cam(c, z=1.03, shake=kick(t, m, 12), t=t); pond(c, t, 1480); c.arc(540, 930, 250, 0, 7); fillstroke(c, (0.99, 0.94, 0.80), INK, 20); c.save(); c.arc(540, 930, 240, 0, 7); c.clip()
    if t < m: q = 26 * math.sin(t * 2.4); c.arc(540, 930, 205, 0, 7); fillstroke(c, WHITE, INK, 14); c.arc(540 + q, 940, 92, 0, 7); fillstroke(c, (0.42, 0.62, 0.86), INK, 11); c.arc(540 + q, 940, 44, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(518 + q, 916, 17, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); lid = 1 if (t - t0) % 1.7 > 1.55 else 0; (c.rectangle(280, 680, 520, 500), c.set_source_rgb(*SKIN), c.fill()) if lid else None
    else: armydoc(c, 540, 1560, 2.9, t, "deadpan", 1)
    c.restore(); c.arc(540, 930, 250, 0, 7); stroke(c, INK, 26); c.arc(540, 930, 250, 0, 7); stroke(c, SASH, 11)
    if t < m: speech(c, 560, 1330, "HELLO IN THERE!", pop(t, t0 + 0.35), (-10, -120), 78, INK)
    else: k = ease_inout((t - m - 0.1) / 1.0); Y = 1060 + 330 * k; c.move_to(540, 1130); c.line_to(540, Y + 260); stroke(c, INK, 6); sw = 14 * math.sin(t * 3); [food(c, kd, 540 + sw * (0.4 + 0.3 * i), Y + 125 * i, 0.72, 0.1 * math.sin(t * 3 + i), 1, "shock", t) for i, kd in enumerate(("beef", "bread", "cabbage")) if Y + 125 * i > 1130]; tag(c, "GOING DOWN!", 250, 1330, pop(t, m + 0.5), 56, WHITE, BLUE, -0.05)


def s_food(c, ck, lips, t):
    t0 = ck.scene_t[FOOD][0]; T = [at(ck, FOOD, f) for f in (0.02, 0.12, 0.23)]; a, m = at(ck, FOOD, 0.40), at(ck, FOOD, 0.66); k = clamp((t - a) / 0.7); up = ease_back(clamp((t - m) / 0.35)) if t > m else 0; pond(c, t, 1290); cam(c, z=1.03, shake=sum(kick(t, q, 9) for q in T) + kick(t, m, 20), t=t); pond(c, t, 1290)
    L = (0.75, 0.30, 0.42) if t > a else (1, 1, 1); L = tuple(1 - (1 - v) * k for v in L)
    for i, (kd, x) in enumerate((("beef", 220), ("bread", 540), ("cabbage", 860))):
        d = ease_out((t - T[i]) / 0.25) if t > T[i] else 0; y = 1430 * d - 230 * up; c.move_to(x, 560); c.line_to(x, y - 30); stroke(c, INK, 6) if d else c.new_path(); d and food(c, kd, x, y, 1.35, 0.08 * math.sin(t * 3 + i), L[i], "shock", t)
    if a < t < m: c.save(); c.translate(540, 860); c.arc(0, 0, 150, 0, 7); fillstroke(c, WHITE, INK, 16); [(c.move_to(122 * math.cos(q), 122 * math.sin(q)), c.line_to(136 * math.cos(q), 136 * math.sin(q))) for q in [i * math.pi / 6 for i in range(12)]]; stroke(c, INK, 7); an = 2 * math.pi * ease_inout((t - a) / (m - a)); c.move_to(0, 0); c.line_to(104 * math.sin(an), -104 * math.cos(an)); stroke(c, RED, 12); c.move_to(0, 0); c.line_to(62 * math.sin(an / 12), -62 * math.cos(an / 12)); stroke(c, INK, 15); c.restore(); tag(c, "1 HOUR", 800, 870, 1, 66, INK, GOLD, 0.04)
    if t > m: [tag(c, lab, x, 1500, pop(t, m + 0.12 * i), 42, WHITE, col, 0.02) for i, (lab, x, col) in enumerate((("MOSTLY OK", 210, RED), ("HALF GONE", 545, GREEN), ("HALF GONE", 875, GREEN)))]; tag(c, "LET'S SEE...", 540, 780, pop(t, m), 96, INK, WHITE, -0.02)


def s_taste(c, ck, lips, t):
    t0 = ck.scene_t[TASTE][0]; m = at(ck, TASTE, 0.40); bg(c, (0.99, 0.90, 0.80), (0.82, 0.62, 0.52)); cam(c, z=1.03 + 0.05 * ease_inout((t - t0) / 1.2), shake=kick(t, m, 16), t=t); armydoc(c, 330, 1850, 2.8, t, "deadpan" if t < m else "think", 1, 2 if t0 + 0.75 < t < m and math.sin(t * 22) > 0 else 0); q = ease_inout((t - t0 - 0.2) / 0.6); X, Y = 760 - 300 * q, 1010 + 270 * q; c.move_to(X, 560); c.line_to(X, Y - 60); stroke(c, INK, 6); food(c, "chicken", X, Y, 1.05, 0.15 * math.sin(t * 3), 0.55 if t < t0 + 0.9 else 0.35, "", t); voya(c, 850, 1830, 2.5, t, "shock", ((-46, -190), (46, -190)))
    if t < m: tag(c, "OH NO. HE DIDN'T.", 540, 790, pop(t, t0 + 0.35), 88, WHITE, RED, -0.02)
    else:
        c.save(); c.translate(540, 850); SC(c, pop(t, m)); c.rotate(-0.02); rrect(c, -420, -160, 840, 330, 26); fillstroke(c, WHITE, INK, 14); text(c, "BLAND AND SWEET", 0, -58, 74, INK)
        for i in range(5):
            on = i < 3 and t > m + 0.25 + 0.14 * i; c.save(); c.translate(-240 + 120 * i, 50); c.new_path(); [c.line_to((48 if j % 2 == 0 else 21) * math.sin(j * math.pi / 5), -(48 if j % 2 == 0 else 21) * math.cos(j * math.pi / 5)) for j in range(10)]; c.close_path(); fillstroke(c, GOLD if on else (0.88, 0.88, 0.88), INK, 8); c.restore()
        text(c, "REVIEW BY: HIS OWN DOCTOR", 0, 142, 40, (0.45, 0.42, 0.42)); c.restore()


def s_acid(c, ck, lips, t):
    t0 = ck.scene_t[ACID][0]; a, m = at(ck, ACID, 0.34), at(ck, ACID, 0.66)
    if t < m:
        bg(c, (0.90, 0.92, 0.98), (0.70, 0.72, 0.86)); cam(c, z=1.03, shake=(4 if t < a + 0.6 else 0) + kick(t, a + 0.7, 22), t=t); r = t * 1.6 if t < a + 0.7 else (a + 0.7) * 1.6
        for x, y, R, d, n in ((400, 1230, 200, 1, 12), (720, 1420, 150, -1, 9)): c.save(); c.translate(x, y); c.rotate(r * d * 200 / R); c.new_path(); [(c.line_to((R + 34) * math.cos(q - 0.10), (R + 34) * math.sin(q - 0.10)), c.line_to((R + 34) * math.cos(q + 0.10), (R + 34) * math.sin(q + 0.10)), c.line_to(R * math.cos(q + 0.2), R * math.sin(q + 0.2)), c.line_to(R * math.cos(q + 2 * math.pi / n - 0.2), R * math.sin(q + 2 * math.pi / n - 0.2))) for q in [i * 2 * math.pi / n for i in range(n)]]; c.close_path(); fillstroke(c, STEEL, INK, 13); c.arc(0, 0, R * 0.32, 0, 7); fillstroke(c, WHITE, INK, 11); c.restore()
        food(c, "bread", 560, 950, 0.95, 0.2 * math.sin(t * 5), 1, "shock", t); tag(c, "OLD IDEA: A FOOD MILL", 540, 770, pop(t, t0 + 0.4), 70, INK, WHITE, -0.02); (slam(c, "NOT ENOUGH", 540, 1300, 130, t, a + 0.7, -0.10) if t > a + 0.7 else None); return
    k = clamp((t - m - 0.1) / 1.3); pond(c, t, 1240); cam(c, z=1.03, shake=kick(t, m, 18) + 3, t=t); pond(c, t, 1240); food(c, "beef", 540, 1270 + 60 * k, 2.6, 0.06 * math.sin(t * 8), 1 - 0.75 * k, "shock", t); [(c.arc(540 + 210 * math.sin(i * 2.4), 1250 - (t * 260 + 60 * i) % 300, 13 + 7 * (i % 3), 0, 7), c.set_source_rgba(*ACID2, 0.7), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(5), c.stroke()) for i in range(9)]; tag(c, "ACID!", 540, 800, pop(t, m), 150, INK, ACIDC, -0.04); tag(c, "BYE, STEAK", 540, 1720, pop(t, m + 0.6), 84, INK, WHITE, 0.02)


def s_leave(c, ck, lips, t):
    t0 = ck.scene_t[LEAVE][0]; m = at(ck, LEAVE, 0.52); bg(c, (0.84, 0.94, 0.98), LAKE); q = clamp((t - m) / 2.2)
    if t < m: bg(c, (0.99, 0.90, 0.80), (0.80, 0.62, 0.50)); cam(c, z=1.03, shake=kick(t, t0 + 0.25, 12), t=t); n = int(238 * ease_out((t - t0 - 0.1) / 1.1)); voya(c, 540, 1870, 3.6, t, "mad", ((-46, -92), (46, -92))); wx, wy = WIN(540, 1870, 3.6); [(c.move_to(1160, 1080 + 70 * i), c.curve_to(960, 1180 + 60 * i, 800, 1420 + 20 * i, wx + 30, wy + 9 * i), stroke(c, INK, 6)) for i in range(-1, 3)]; c.save(); c.translate(240, 860); c.rotate(-0.04); rrect(c, -190, -150, 380, 300, 24); fillstroke(c, WHITE, INK, 13); text(c, "TEST NO.", 0, -62, 66, INK); text(c, str(n), 0, 88, 150, RED); c.restore(); tag(c, "ENOUGH.", 830, 900, pop(t, t0 + 1.1), 84, WHITE, RED, 0.05); return
    cam(c, z=1.03, shake=kick(t, m, 12), t=t); pines(c, ((90, 0.9), (300, 0.7), (980, 1.0), (800, 0.7)), 1300); c.rectangle(-60, 1290, 1200, 800); c.set_source_rgb(*LAKE); c.fill(); c.move_to(-60, 1292); c.line_to(1140, 1292); stroke(c, INK, 10); [(c.move_to(60 + 230 * i + 40 * math.sin(t + i), 1400 + 110 * (i % 4)), c.line_to(150 + 230 * i + 40 * math.sin(t + i), 1400 + 110 * (i % 4))) for i in range(5)]; stroke(c, WHITE, 12)
    x = 560 + 260 * q; y = 1560 + 9 * math.sin(t * 3); p = math.sin(t * 5); voya(c, x, y + 110, 2.0, t, "happy", ((-10, -130 - 14 * p), (58, -96 - 14 * p)), legs=False, shut=1); c.move_to(x - 40, y - 200 - 40 * p); c.line_to(x + 150, y + 160); stroke(c, INK, 20); c.move_to(x - 40, y - 200 - 40 * p); c.line_to(x + 150, y + 160); stroke(c, WOOD, 9); c.move_to(x - 290, y - 70); c.curve_to(x - 230, y + 80, x + 230, y + 80, x + 290, y - 70); c.curve_to(x + 220, y - 10, x - 220, y - 10, x - 290, y - 70); c.close_path(); fillstroke(c, WOOD, INK, 13); c.rectangle(-60, 1850, 400, 40); fillstroke(c, WOOD, INK, 11); [(c.rectangle(q, 1890, 30, 120), fillstroke(c, WOOD2, INK, 9)) for q in (40, 260)]; armydoc(c, 170, 1852, 2.1, t, "shocked", 1); speech(c, 330, 1130, "COME BACK!", pop(t, m + 0.15), (-140, 210), 70); speech(c, 700, 840, "NO.", pop(t, m + 0.6), (90 * q, 330), 120, RED)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.45); e = ck.times[END][1] + 0.35; bg(c, (0.99, 0.88, 0.72), (0.62, 0.44, 0.34)); cam(c, z=1.03, shake=kick(t, m, 14) + kick(t, e + 0.35, 26), t=t); rk = 0.05 * math.sin(t * 2.2) if t < e else 0; c.save(); c.translate(560, 1830); c.rotate(rk); [(c.rectangle(d * 170 - 16, -420 if d < 0 else -300, 32, 400 if d < 0 else 290), fillstroke(c, WOOD, INK, 10)) for d in (-1, 1)]; rrect(c, -190, -640, 60, 560, 18); fillstroke(c, WOOD, INK, 12); rrect(c, -190, -220, 390, 50, 14); fillstroke(c, WOOD, INK, 12); c.new_sub_path(); c.arc(0, -560, 580, 0.36 * math.pi, 0.64 * math.pi); stroke(c, INK, 34); c.new_sub_path(); c.arc(0, -560, 580, 0.36 * math.pi, 0.64 * math.pi); stroke(c, WOOD, 16); shut = 1 if t > e + 0.35 else 0; voya(c, 20, -10, 3.1, t, "happy" if t < e else "mad" if t < e + 0.35 else "happy", ((-44, -96), (58, -100)), 1, shut, "", True); c.restore()
    if t < e:
        n = int(27 * ease_out((t - m) / 0.8)) if t > m else 0; (tag(c, "THE DOCTOR: 1853", 540, 760, pop(t, t0 + 0.2), 70, WHITE, (0.45, 0.45, 0.52), -0.02), tag(c, "HIM: 1880", 540, 890, pop(t, t0 + 0.7), 84, INK, GOLD, 0.02)) if t < m else (slam(c, f"+{n} YEARS", 540, 820, 150, t, m, -0.03, GREEN))
    else:
        u = ease_out((t - e) / 0.3); wx, wy = WIN(580, 1820, 3.1)
        if t < e + 0.35: c.move_to(wx, 500); c.line_to(wx, 500 + (wy - 640) * u); stroke(c, INK, 6); food(c, "beef", wx, 500 + (wy - 600) * u, 0.7, 0.2 * math.sin(t * 8)); tag(c, "PSST. PLEASE?", 300, 900, pop(t, e), 64, INK, WHITE, -0.04)
        else: slam(c, "CLOSED.", 540, 840, 180, t, e + 0.35, -0.04)


DRAW = [s_hook, s_shot, s_window, s_food, s_taste, s_acid, s_leave, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"alertp": 0.5, "castl": 0.8, "bangp": 0.7, "tadah": 0.8, "creako": 0.7, "echoh": 1.0, "lowerr": 1.1, "ploop": 0.4, "tickf": 0.8, "reelup": 0.6, "chew": 0.7, "starp": 0.22, "grindg": 1.6, "crackg": 0.5, "sizza": 1.9, "countup": 1.2, "paddle": 1.8, "rocking": 1.6, "winb": 1.0, "curtain": 0.4, "slamd": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(TASTE, 0.40)
    ev = [(0.12, "alertp"), (A(HOOK, 0.50), "castl"), (A(HOOK, 0.50) + 0.5, "ploop"), (A(SHOT, 0.42) - 0.35, "bangp"), (A(SHOT, 0.62), "tadah"), (A(SHOT, 0.80), "creako"), (S(WINDOW) + 0.35, "echoh"), (A(WINDOW, 0.40) + 0.1, "lowerr"), (A(WINDOW, 0.40) + 1.0, "ploop"), (A(FOOD, 0.40), "tickf"), (A(FOOD, 0.66), "reelup"), (S(TASTE) + 0.7, "chew"), (S(ACID) + 0.1, "grindg"), (A(ACID, 0.34) + 0.7, "crackg"), (A(ACID, 0.66), "sizza"), (S(LEAVE) + 0.1, "countup"), (A(LEAVE, 0.52), "paddle"), (S(END) + 0.1, "rocking"), (A(END, 0.45), "winb"), (e, "lowerr"), (e + 0.35, "slamd"), (e + 0.33, "curtain")]
    ev += [(A(FOOD, f) + 0.2, "ploop") for f in (0.02, 0.12, 0.23)] + [(m + 0.25 + 0.14 * i, "starp") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "alertp": return arp((880, 1175), 0.12, 0.09, 8)
    if kind == "castl": q = (t * 26) % 1; return 0.08 * lo(2) * np.exp(-q * 7) * fade + 0.06 * S(1500 - 1000 * t / d) * fade
    if kind == "bangp": return (0.26 * S(120 * np.exp(-t * 5) + 40) + 0.34 * lo(9)) * np.exp(-t * 9) * end
    if kind == "tadah": return arp((523, 659, 784), 0.09, 0.07, 4)
    if kind == "creako": return 0.06 * S(260 + 120 * t / d + 50 * np.sign(np.sin(2 * np.pi * 17 * t))) * fade
    if kind == "echoh": return 0.08 * sum((0.55 ** i) * S(f) * (t > i * 0.22) * np.exp(-np.maximum(0, t - i * 0.22) * 9) for i, f in enumerate((440, 440, 440, 440)))
    if kind == "lowerr": q = (t * 14) % 1; return 0.07 * S(900 - 420 * t / d) * np.exp(-q * 5) * end
    if kind == "ploop": return 0.17 * S(260 + 1100 * t) * np.exp(-t * 13)
    if kind == "tickf": q = t % 0.1; return 0.12 * lo(2) * np.exp(-q * 110) * end
    if kind == "reelup": q = (t * 24) % 1; return 0.09 * lo(2) * np.exp(-q * 6) * fade + 0.07 * S(400 + 900 * t / d) * fade
    if kind == "chew": q = t % 0.19; return 0.18 * lo(8) * np.exp(-q * 24) * end
    if kind == "starp": return 0.12 * S(1319) * np.exp(-t * 16)
    if kind == "grindg": return (0.10 * lo(18) + 0.05 * np.sign(S(48)) * 0.6) * (0.6 + 0.4 * np.sin(2 * np.pi * 6 * t)) * fade
    if kind == "crackg": return 0.18 * lo(2) * np.exp(-t * 22) + 0.16 * S(170 - 90 * t) * np.exp(-t * 13)
    if kind == "sizza": return 0.07 * (nz - lo(4)) * 0.6 * fade + 0.05 * S(320 + 200 * np.sin(2 * np.pi * 7 * t)) * fade
    if kind == "countup": q = (t * 17) % 1; return 0.08 * S(500 + 600 * t / d) * np.exp(-q * 5) * end
    if kind == "paddle": q = t % 0.62; return 0.17 * lo(12) * np.sin(np.pi * np.clip(q / 0.36, 0, 1)) * end
    if kind == "rocking": q = t % 0.72; return 0.07 * S(210 + 90 * q) * np.sin(np.pi * np.clip(q / 0.4, 0, 1)) * end
    if kind == "winb": return arp((523, 659, 784, 1047), 0.10, 0.07, 4)
    if kind == "curtain": return 0.12 * (nz - lo(6)) * fade * 0.7
    return 0.26 * S(88) * np.exp(-t * 16) + 0.13 * lo(4) * np.exp(-t * 32)
