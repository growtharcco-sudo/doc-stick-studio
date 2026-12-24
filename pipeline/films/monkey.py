"""161 "Nobody asked the monkey": hand-animated Reel. 1920s millionaires, one surgeon, and the most judgemental monkey in Paris."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.soy import ball
from films.hiswomb import oldhead, oldman
from films.octoheart import confetti

# beats (briefs/161_nobody_asked_the_monkey.json)
HOOK, PARIS, FLAT, FARM, CROWD, BAR, NOPE, END = range(8)
SHOTS = [HOOK, PARIS, FLAT, FARM, CROWD, BAR, NOPE, END]
FUR, FUR2, FACE, GREEN, TEAL, CREAM, WOOD, SEA, STEEL = (0.58, 0.38, 0.26), (0.44, 0.28, 0.18), (0.98, 0.84, 0.68), (0.26, 0.62, 0.40), (0.36, 0.72, 0.72), (0.98, 0.93, 0.82), (0.56, 0.36, 0.24), (0.36, 0.68, 0.86), (0.80, 0.82, 0.86)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def mhead(c, x, y, s, t, mood="judge", look=0.0, r=0.0):
    """Monkey head, (x, y) = centre. mood: judge | shock | sad | happy."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for d in (-1, 1): c.arc(d * 98, -6, 36, 0, 7); fillstroke(c, FUR, INK, 9); c.arc(d * 98, -6, 19, 0, 7); c.set_source_rgb(*FACE); c.fill()
    c.arc(0, 0, 96, 0, 7); fillstroke(c, FUR, INK, 10); c.move_to(-18, -92); c.curve_to(-26, -128, -6, -130, 0, -104); c.curve_to(10, -138, 32, -122, 20, -90); stroke(c, INK, 9)
    c.move_to(0, -40); c.curve_to(-20, -76, -84, -62, -74, -6); c.curve_to(-96, 44, -50, 78, 0, 78); c.curve_to(50, 78, 96, 44, 74, -6); c.curve_to(84, -62, 20, -76, 0, -40); c.close_path(); fillstroke(c, FACE, INK, 7); bl = t % 3.1 < 0.1
    for d in (-1, 1):
        ex, ey = d * 34, -14
        if mood == "happy" or bl: c.arc(ex, ey + 6, 16, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        else:
            R = 27 if mood == "shock" else 23; c.arc(ex, ey, R, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(ex + 10 * look, ey + (6 if mood == "sad" else 2), 7 if mood == "shock" else 11, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "judge": c.save(); c.arc(ex, ey, R - 3, 0, 7); c.clip(); c.rectangle(ex - 30, ey - 30, 60, 26); c.set_source_rgb(*FACE); c.fill(); c.restore(); c.move_to(ex - 24, ey - 4); c.line_to(ex + 24, ey - 4); stroke(c, INK, 7)
            if mood == "sad": c.move_to(ex - d * 20, ey - 36); c.line_to(ex + d * 18, ey - 26); stroke(c, INK, 7)
    [(c.arc(d * 8, 24, 4, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]
    if mood == "shock": oval(c, 0, 52, 13, 17); c.set_source_rgb(*INK); c.fill()
    elif mood == "happy": c.arc(0, 34, 26, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 7)
    elif mood == "sad": c.arc(0, 66, 18, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 6)
    else: c.move_to(-24, 50); c.line_to(24, 47); stroke(c, INK, 7)
    c.restore()


def monkey(c, x, y, s, t, mood="judge", arms="down", look=0.0, face=1, sign=None):
    """(x, y) = feet."""
    c.save(); c.translate(x, y); c.scale(s * face, s); b = 3 * math.sin(t * 2.4 + x)
    tw = 16 * math.sin(t * 3 + x); 
    for col, w_ in ((INK, 26), (FUR, 13)): c.move_to(-40, -50); c.curve_to(-130, -20, -170 + tw, -90, -130 + tw, -140); c.curve_to(-100 + tw, -176, -70 + tw, -140, -96 + tw, -124); stroke(c, col, w_)
    for d in (-1, 1): c.move_to(d * 26, -50); c.line_to(d * 34, -8); stroke(c, INK, 34); c.move_to(d * 26, -50); c.line_to(d * 34, -8); stroke(c, FUR, 19); oval(c, d * 42, -6, 24, 12); fillstroke(c, FACE, INK, 6)
    c.translate(0, b); oval(c, 0, -106, 62, 78); fillstroke(c, FUR, INK, 10); oval(c, 0, -98, 38, 52); fillstroke(c, FACE, INK, 5)
    A = {"down": (-90, -70, -84, -34), "up": (-104, -190, -118, -240 + 10 * math.sin(t * 13)), "fold": (-92, -108, -10, -112), "hold": (-86, -96, -44, -78)}[arms]
    for d in (-1, 1):
        for col, w_ in ((INK, 32), (FUR, 18)): c.move_to(d * 52, -146); c.line_to(-d * A[0], A[1]); c.line_to(-d * A[2], A[3]); stroke(c, col, w_)
        c.arc(-d * A[2], A[3], 14, 0, 7); fillstroke(c, FACE, INK, 6)
    mhead(c, 0, -244, 0.92, t, mood, look); c.restore()


def tophat(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -46, -8, 92, 14, 7); fillstroke(c, (0.20, 0.20, 0.26), INK, 4); c.rectangle(-29, -58, 58, 51); fillstroke(c, (0.20, 0.20, 0.26), INK, 4); c.rectangle(-28, -21, 56, 11); c.set_source_rgb(*RED); c.fill(); c.restore()


def rich(c, x, y, s, t, pose="deadpan", face=1, mood="open", hat=True, cane=False):
    """An elderly millionaire: moustache, monocle, top hat."""
    oldman(c, x, y, s, t, pose, face, mood); b = math.sin(t * 2.2 + 1.7) * 1.6; hy = y + (-210 + b) * s; c.arc(x + 12 * s, hy - 4 * s, 12 * s, 0, 7); stroke(c, GOLD, 3.4 * s); (tophat(c, x, hy - 27 * s, s * 1.0) if hat else None)
    if cane: c.move_to(x + face * 30 * s, y); c.line_to(x + face * 30 * s, y - 96 * s); c.arc(x + face * 20 * s, y - 96 * s, 10 * s, 0, math.pi) if False else None; stroke(c, INK, 7 * s)


def surgeon(c, x, y, s, t, pose="point", face=1):
    character(c, "boy", x, y, s, pose, t, face, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b); c.move_to(-20, -176); c.line_to(20, -176); c.line_to(32, -62); c.line_to(-32, -62); c.close_path(); fillstroke(c, WHITE, INK, 4.5); c.move_to(0, -176); c.line_to(0, -62); stroke(c, INK, 3); c.arc(0, -214, 31, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.24, 0.20, 0.20), INK, 4); c.move_to(18, -214); c.line_to(52, -212); stroke(c, INK, 9); [(c.move_to(0, -199), c.curve_to(d * 8, -206, d * 18, -202, d * 25, -212), c.curve_to(d * 21, -194, d * 8, -192, 0, -196), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(0.24, 0.20, 0.20); c.fill(); c.restore()


_wall = (1, 1, 1)


def bed(c, x, y, w):
    c.rectangle(x - w / 2, y - 60, w, 44); fillstroke(c, STEEL, INK, 11); [(c.rectangle(q, y - 16, 26, 150), fillstroke(c, STEEL, INK, 9)) for q in (x - w / 2 + 26, x + w / 2 - 52)]


def moneybag(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-22, -88); c.curve_to(-90, -40, -80, 0, 0, 0); c.curve_to(80, 0, 90, -40, 22, -88); c.close_path(); fillstroke(c, (0.88, 0.72, 0.44), INK, 9); c.move_to(-34, -118); c.line_to(34, -118); c.line_to(20, -86); c.line_to(-20, -86); c.close_path(); fillstroke(c, (0.88, 0.72, 0.44), INK, 8); text(c, "$", 0, -16, 66, GREEN); c.restore()


def monkeyball(c, x, y, s, t, mood="happy", arms="up", r=0.0):
    """The new flatmate: same shape as Lefty and Righty, but from the jungle."""
    ball(c, x, y, s, t, 1, mood, "none", arms, 0.0, 0.0, r); c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.translate(0, 3 * math.sin(t * 2.6 + 1.3))
    for d in (-1, 1): c.arc(d * 96, -160, 28, 0, 7); fillstroke(c, FUR, INK, 8); c.arc(d * 96, -160, 13, 0, 7); c.set_source_rgb(*FACE); c.fill()
    c.arc(0, -130, 98, 1.08 * math.pi, 1.92 * math.pi); c.curve_to(40, -178, -40, -178, -93, -154); c.close_path(); fillstroke(c, FUR, INK, 9); [(c.move_to(-16 + 16 * i, -222), c.line_to(-22 + 20 * i, -250), stroke(c, INK, 8)) for i in range(3)]; c.restore()


def eiffel(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); G = (0.50, 0.46, 0.50); c.move_to(-150, 0); c.curve_to(-60, -200, -30, -400, -12, -640); c.line_to(12, -640); c.curve_to(30, -400, 60, -200, 150, 0); c.line_to(84, 0); c.curve_to(60, -110, -60, -110, -84, 0); c.close_path(); fillstroke(c, G, INK, 10); [(rrect(c, -w_, -h, 2 * w_, 24, 6), fillstroke(c, G, INK, 8)) for w_, h in ((106, 190), (62, 350))]; c.move_to(0, -640); c.line_to(0, -700); stroke(c, INK, 9); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.50); bg(c, (0.86, 0.94, 0.92), (0.62, 0.78, 0.76)); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 12) + kick(t, m, 24), t=t); [c.rectangle(90 * i, 1330, 90, 230) or fillstroke(c, WHITE if i % 2 else (0.92, 0.97, 0.96), (0.70, 0.80, 0.80), 5) for i in range(-1, 13)]
    c.move_to(540, 600); c.line_to(540, 1560); stroke(c, (0.80, 0.86, 0.86), 6); bed(c, 270, 1700, 440); bed(c, 810, 1700, 440)
    c.save(); c.translate(250, 1500); c.scale(2.6, 2.6); c.move_to(-34, 58); c.curve_to(-40, 0, -20, 22, 0, 22) if False else None; c.new_path(); rrect(c, -58, 10, 116, 48, 20); fillstroke(c, TEAL, INK, 5); c.restore(); oldhead(c, 250, 1420, 3.2, t, "awake"); c.arc(250 + 34, 1410, 38, 0, 7); stroke(c, GOLD, 10); tophat(c, 250, 1336, 3.0, -0.06); moneybag(c, 425, 1642, 1.15)
    q = t > m; mhead(c, 810, 1400, 1.42, t, "shock" if q and t < m + 0.7 else "judge", -1 if t < m + 0.7 else (0 if t > m + 1.2 else -1)); rrect(c, 660, 1530, 300, 112, 46); fillstroke(c, TEAL, INK, 12); [(c.arc(810 + d * (92 - 40 * q), 1560, 26, 0, 7), fillstroke(c, FACE, INK, 9)) for d in (-1, 1)]
    if q: tag(c, "EXCUSE ME?", 745, 1100, ease_back((t - m - 0.1) / 0.25) if t > m + 0.1 else 0, 72, WHITE, RED, 0.05); burst(c, 810, 1400, (t - m) / 0.4, 190, 330, 14, RED, 13)
    tag(c, "THE MILLIONAIRE", 270, 1800, 1 if t > 0.25 else 0, 46, INK, GOLD); tag(c, "THE DONOR", 810, 1800, 1 if t > 0.45 else 0, 46, INK, WHITE); tag(c, "1920s. REAL SURGERY.", 540, 790, ease_back((t - 0.5) / 0.3) if t > 0.5 else 0, 74, INK, WHITE, -0.02)


def s_paris(c, ck, lips, t):
    t0 = ck.scene_t[PARIS][0]; m = at(ck, PARIS, 0.66); bg(c, (1.0, 0.86, 0.72), (0.78, 0.66, 0.58)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); eiffel(c, 870, 1570, 1.25); surgeon(c, 205, 1810, 2.6, t, "point", 1); c.save(); c.translate(640, 1300); c.rotate(0.02); rrect(c, -290, -330, 580, 700, 16); fillstroke(c, PAPER, INK, 13); text(c, "BEFORE" if t < m else "AFTER", 0, -240, 92, INK if t < m else RED); c.save(); c.rectangle(-280, -210, 560, 570); c.clip()
    if t < m: c.save(); c.translate(0, 340); c.rotate(0.10); rich(c, 0, 0, 2.0, t, "deadpan", 1, "sleep", False, True); c.restore(); text(c, "Z z", 165, -130, 60, INK)
    else: j = 36 * abs(math.sin(t * 7)); character(c, "boy", 0, 335 - j, 1.85, "wave", t); [(c.move_to(d * 120, 250 - 60 * i), c.line_to(d * 170, 230 - 60 * i), stroke(c, GOLD, 13)) for d in (-1, 1) for i in range(4)]
    c.restore(); c.restore(); tag(c, "PROMISED!", 640, 1720, ease_back((t - m - 0.3) / 0.25) if t > m + 0.3 else 0, 78, WHITE, RED, -0.04); (confetti(c, t, 24) if t > m else None)


def s_flat(c, ck, lips, t):
    t0 = ck.scene_t[FLAT][0]; m = at(ck, FLAT, 0.60); bg(c, (0.94, 0.84, 0.88), (0.72, 0.54, 0.46)); cam(c, z=1.03, shake=kick(t, m, 20), t=t); c.save(); rrect(c, 150, 760, 300, 210, 12); fillstroke(c, WHITE, INK, 11); text(c, "HOME", 300, 850, 70, INK); heart(c, 300, 910, 0.5, RED); c.restore(); o = ease_out((t - m) / 0.2)
    c.rectangle(730, 960, 290, 610); fillstroke(c, (0.24, 0.20, 0.26), INK, 13); q = ease_back((t - m - 0.05) / 0.35) if t > m + 0.05 else 0
    if q > 0: monkeyball(c, 960 - 150 * q, 1700 * 1.0 + 40, 1.45, t, "happy", "up")
    if o < 1: w_ = 290 * (1 - o); c.rectangle(730, 960, max(4, w_), 610); fillstroke(c, WOOD, INK, 12); c.arc(730 + w_ * 0.84, 1270, 14, 0, 7); fillstroke(c, GOLD, INK, 6)
    rrect(c, 40, 1500, 580, 250, 50); fillstroke(c, (0.36, 0.56, 0.74), INK, 13); [(ball(c, x, 1730, 1.30, t, i, "deadpan" if t < m + 0.1 else "shock", "tache" if i == 0 else "none", "down" if t < m + 0.1 else "up", 0, 1 if t > m else 0)) for i, x in enumerate((190, 460))]; rrect(c, 40, 1650, 580, 130, 40); fillstroke(c, (0.42, 0.62, 0.80), INK, 13)
    speech(c, 760, 900, "HI, ROOMIES!", ease_back((t - m - 0.35) / 0.25) if t > m + 0.35 else 0, (60, 330), 76); tag(c, "THE ORIGINALS", 320, 1836, ease_back((t - t0 - 0.25) / 0.3) if t > t0 + 0.25 else 0, 58, INK, GOLD, -0.02)


def s_farm(c, ck, lips, t):
    t0 = ck.scene_t[FARM][0]; m = at(ck, FARM, 0.64); bg(c, (0.70, 0.90, 0.98), (0.62, 0.78, 0.46)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); c.rectangle(-60, 1330, 1200, 232); c.set_source_rgb(*SEA); c.fill(); [(c.move_to(60 + 230 * i + 14 * math.sin(t * 2 + i), 1400 + 50 * (i % 2)), c.rel_curve_to(20, -18, 40, -18, 60, 0), stroke(c, WHITE, 8)) for i in range(5)]; c.arc(150, 790, 80, 0, 7); fillstroke(c, GOLD, INK, 9)
    c.rectangle(560, 980, 470, 600); fillstroke(c, (0.99, 0.88, 0.76), INK, 13); c.move_to(520, 990); c.line_to(795, 830); c.line_to(1070, 990); c.close_path(); fillstroke(c, (0.88, 0.46, 0.34), INK, 13)
    for i, (wx, wy) in enumerate(((620, 1050), (850, 1050), (620, 1290), (850, 1290))): c.rectangle(wx, wy, 130, 170); fillstroke(c, (0.30, 0.26, 0.34), INK, 10); c.save(); c.rectangle(wx + 5, wy + 5, 120, 160); c.clip(); mhead(c, wx + 65, wy + 112 - 14 * math.sin(t * 2 + i), 0.62, t + i, "judge" if t < m else "shock", -0.8); c.restore()
    monkey(c, 200, 1810, 1.45, t, "judge" if t < m else "shock", "fold" if t < m else "up", 0.8); monkey(c, 500, 1850, 1.15, t + 1, "judge", "fold", -0.6)
    c.rectangle(784, 1560, 30, 250); fillstroke(c, WOOD, INK, 9); k = ease_back((t - m) / 0.28) if t > m else 0; c.save(); c.translate(800, 1620); c.rotate(-0.03); rrect(c, -230, -90, 460, 180, 16); fillstroke(c, WHITE, INK, 12); text(c, "MONKEY", 0, -10, 78, INK); text(c, "FARM", 0, 66, 78, RED); c.restore(); tag(c, "OH NO.", 235, 1170, k, 88, WHITE, RED, -0.05)


def s_crowd(c, ck, lips, t):
    t0 = ck.scene_t[CROWD][0]; m = at(ck, CROWD, 0.40); bg(c, (0.98, 0.92, 0.80), (0.80, 0.68, 0.56)); cam(c, z=1.03, shake=kick(t, m, 20), t=t); u = t - t0
    c.rectangle(-60, 1050, 260, 520); fillstroke(c, (0.24, 0.20, 0.26), INK, 13); rrect(c, 24, 950, 290, 110, 14); fillstroke(c, TEAL, INK, 12); text(c, "CLINIC", 169, 1026, 72, WHITE)
    for i in range(6): x = 250 + 200 * i - (u * 130) % 200; (rich(c, x, 1660 + 0 * i, 1.55, t + i * 0.7, "deadpan", -1, "open") if x > 150 else None)
    for i in range(6): x = 330 + 230 * i - (u * 170) % 230; (rich(c, x, 1850, 2.1, t + i * 0.4, "deadpan", -1, "open", True, i % 2 == 0) if x > 120 else None)
    v = int(1000 * ease_out(u / max(0.3, m - t0))); p = 1 + 0.25 * math.exp(-max(0, t - m) * 7) * (t > m); c.save(); c.translate(600, 850); c.scale(p, p); text(c, f"{v:,}{'+' if t > m else ''}", 0, 60, 210, RED if t > m else INK, outline=26); c.restore(); tag(c, "MEN HAD IT DONE", 600, 1010, ease_back((t - m - 0.15) / 0.25) if t > m + 0.15 else 0, 62, INK, GOLD, -0.02)


def s_bar(c, ck, lips, t):
    t0 = ck.scene_t[BAR][0]; m = at(ck, BAR, 0.62); bg(c, (0.46, 0.24, 0.32), (0.34, 0.18, 0.24)); cam(c, z=1.03, shake=kick(t, m, 18), t=t)
    for j in range(2): c.rectangle(60, 960 + 230 * j, 960, 26); fillstroke(c, WOOD, INK, 9); [(rrect(c, 100 + 118 * i, 960 + 230 * j - 130, 56, 130, 14), fillstroke(c, ((0.50, 0.76, 0.60), (0.94, 0.74, 0.40), (0.62, 0.72, 0.92), (0.90, 0.50, 0.52))[(i + j) % 4], INK, 8), rrect(c, 116 + 118 * i, 960 + 230 * j - 172, 24, 46, 6), fillstroke(c, PAPER, INK, 7)) for i in range(8)]
    monkey(c, 830, 1720, 1.75, t, "judge" if t < m + 0.2 else "shock", "down" if t < m + 0.2 else "up", -1); rich(c, 220, 1800, 2.3, t, "wave", 1, "open"); c.rectangle(-60, 1560, 1200, 60); fillstroke(c, (0.72, 0.46, 0.30), INK, 13); c.rectangle(-60, 1620, 1200, 500); fillstroke(c, WOOD, INK, 13); [(rrect(c, 40 + 260 * i, 1670, 210, 170, 14), stroke(c, INK, 8)) for i in range(4)]
    k = ease_back((t - t0 - 0.35) / 0.35) if t > t0 + 0.35 else 0; c.save(); c.translate(530, 1560); SC(c, 1.5 * k); c.move_to(0, -10); c.line_to(0, -120); stroke(c, INK, 12); oval(c, 0, -8, 56, 13); fillstroke(c, WHITE, INK, 8); c.move_to(-92, -240); c.line_to(92, -240); c.line_to(0, -110); c.close_path(); fillstroke(c, (0.92, 0.97, 1.0), INK, 9); c.move_to(-74, -216); c.line_to(74, -216); c.line_to(0, -118); c.close_path(); c.set_source_rgb(0.99, 0.56, 0.30); c.fill(); c.arc(62, -244, 26, 0, 7); fillstroke(c, GOLD, INK, 7); c.restore()
    k = ease_back((t - m) / 0.28) if t > m else 0; c.save(); c.translate(540, 800); c.rotate(-0.02); SC(c, k); rrect(c, -400, -100, 800, 200, 24); fillstroke(c, (0.14, 0.12, 0.18), GOLD, 13); text(c, "THE MONKEY GLAND", 0, 0, 68, GOLD); text(c, "REAL COCKTAIL", 0, 68, 50, WHITE); c.restore()


def s_nope(c, ck, lips, t):
    t0 = ck.scene_t[NOPE][0]; n = at(ck, NOPE, 0.20); m = at(ck, NOPE, 0.44); p = at(ck, NOPE, 0.80); bg(c, (0.86, 0.88, 1.0), (0.66, 0.68, 0.86)); cam(c, z=1.03, shake=kick(t, n, 20) + kick(t, m, 26), t=t); u = clamp((t - m) / 0.9)
    c.rectangle(80, 930, 330, 640); fillstroke(c, (0.24, 0.20, 0.26), INK, 13); rrect(c, 60, 850, 370, 100, 14); fillstroke(c, RED, INK, 12); text(c, "THE BODY", 245, 924, 68, WHITE)
    c.save(); c.translate(380, 1800); c.scale(1.6, 1.6); w_ = 10 * math.sin(t * 3); [(c.move_to(d * 34, -40), c.line_to(d * 38, 0), stroke(c, INK, 13)) for d in (-1, 1)]; c.arc(0, -130, 104, 0, 7); fillstroke(c, WHITE, INK, 11); [(c.arc(d * 34, -150, 13, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in ()]; rrect(c, -70, -172, 140, 42, 14); fillstroke(c, (0.12, 0.12, 0.16), INK, 6); c.move_to(-30, -92); c.line_to(30, -96); stroke(c, INK, 9); c.move_to(96, -130); (c.line_to(190, -150) if t > m - 0.1 else c.line_to(130, -70)); stroke(c, INK, 15); c.move_to(-96, -130); c.line_to(-130, -70); stroke(c, INK, 15); c.restore(); tag(c, "IMMUNE SYSTEM", 380, 1845, 1, 50, WHITE, BLUE)
    if u < 1: monkeyball(c, 740 + 560 * ease_in(u), 1800 - 560 * math.sin(math.pi * 0.6 * u), 1.35, t, "deadpan" if t < m else "shock", "up" if t > m else "hips", 7 * u)
    (slam(c, "DID IT WORK? NO.", 560, 738, 80, t, n, -0.02)); (tag(c, "REJECTED", 750, 1100, ease_back((t - m - 0.1) / 0.25), 80, WHITE, RED, 0.06) if t > m + 0.1 else None)
    if t > p: k = ease_back((t - p) / 0.28); c.save(); c.translate(790, 1500); c.rotate(0.04); SC(c, k); rrect(c, -200, -170, 400, 330, 20); fillstroke(c, WHITE, INK, 12); text(c, "THE REST?", 0, -80, 62, INK); text(c, "PLACEBO", 0, 18, 68, (0.50, 0.36, 0.76)); text(c, "(PROBABLY)", 0, 100, 52, INK); c.restore()


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.40); z = ease_inout((t - m) / 2.2); bg(c, (0.99, 0.90, 0.66), (0.86, 0.70, 0.46)); cam(c, x=540, y=1060 + 60 * z, z=1.03 + 0.14 * z, t=t); [(c.move_to(540, 1300), c.line_to(540 + 1800 * math.cos(q), 1300 + 1800 * math.sin(q)), c.line_to(540 + 1800 * math.cos(q + 0.26), 1300 + 1800 * math.sin(q + 0.26)), c.close_path(), c.set_source_rgba(1, 1, 1, 0.28), c.fill()) for q in [i * math.pi / 6 + t * 0.12 for i in range(12)]]
    monkey(c, 540, 1740, 2.55, t, "judge", "hold", 0); c.save(); c.translate(540, 1580); c.rotate(-0.02); rrect(c, -330, -120, 660, 240, 14); fillstroke(c, PAPER, INK, 13); text(c, "NOBODY", 0, -14, 96, INK); text(c, "ASKED ME.", 0, 82, 96, RED); c.restore(); [(c.arc(540 + d * 330, 1580, 32, 0, 7), fillstroke(c, FACE, INK, 10)) for d in (-1, 1)]


DRAW = [s_hook, s_paris, s_flat, s_farm, s_crowd, s_bar, s_nope, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"cash": 0.6, "recs": 0.5, "jazz": 1.3, "sparkle": 0.7, "doorb": 0.7, "gaspb": 0.4, "waves": 1.4, "ohno": 0.7, "ticks": 1.1, "dingn": 0.5, "shaker": 0.8, "glassd": 0.5, "buzzr": 0.5, "bootk": 0.5, "popp": 0.2, "crk": 1.6}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "cash"), (A(HOOK, 0.50), "recs"), (S(PARIS) + 0.15, "jazz"), (A(PARIS, 0.66), "sparkle"), (A(FLAT, 0.60) - 0.25, "doorb"), (A(FLAT, 0.60) + 0.25, "gaspb"), (S(FARM) + 0.15, "waves"), (A(FARM, 0.64), "ohno"), (S(CROWD) + 0.05, "ticks"), (A(CROWD, 0.40), "dingn"), (S(BAR) + 0.2, "shaker"), (A(BAR, 0.62), "glassd"), (A(NOPE, 0.20), "buzzr"), (A(NOPE, 0.44), "bootk"), (A(NOPE, 0.80), "popp"), (A(END, 0.40) + 0.6, "crk")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "cash": return arp((1976, 2637), 0.09, 0.05, 8) + 0.05 * (nz - lo(3)) * np.exp(-t * 40)
    if kind == "recs": return 0.10 * (nz - lo(4)) * np.abs(S(7)) * fade * 0.8 + 0.06 * S(1100 - 1500 * t) * fade
    if kind == "jazz": return arp((294, 370, 440, 554, 494), 0.17, 0.045, 5)
    if kind == "sparkle": return arp((1047, 1319, 1568, 2093), 0.08, 0.04, 6)
    if kind == "doorb": return 0.16 * S(300) * np.exp(-(t % 0.18) * 45) * (t < 0.36) + 0.05 * np.sign(S(80 + 90 * t)) * (t > 0.4) * fade
    if kind == "gaspb": return 0.10 * (nz - lo(6)) * np.linspace(0.2, 1, n) * fade * 0.8
    if kind == "waves": return 0.06 * lo(14) * (0.6 + 0.4 * S(0.9)) * fade * 2
    if kind == "ohno": return 0.10 * S(np.where(t < 0.3, 392, 294)) * (np.abs(t - 0.3) > 0.03) * fade
    if kind == "ticks": return 0.08 * S(1700) * np.exp(-(t % 0.06) * 120)
    if kind == "dingn": return 0.08 * (S(1319) + 0.4 * S(2637)) * np.exp(-t * 7)
    if kind == "shaker": return 0.09 * (nz - lo(3)) * np.exp(-(t % 0.13) * 28) * fade
    if kind == "glassd": return 0.07 * (S(2349) + 0.6 * S(3520)) * np.exp(-t * 9)
    if kind == "buzzr": return 0.08 * np.sign(S(130)) * 0.6 * np.minimum(1, (d - t) * 8)
    if kind == "bootk": return 0.22 * S(120 - 100 * t) * np.exp(-t * 14) + 0.07 * S(400 + 900 * t) * (t > 0.1) * fade
    if kind == "popp": return 0.12 * S(480 + 1500 * t) * np.exp(-t * 22)
    return 0.04 * S(4300) * (np.sin(2 * np.pi * 27 * t) > 0) * ((t % 0.55) < 0.3)
