"""172 "A bomb inside your head": hand-animated Reel. A sleepy boy, a brain that forgets one switch, and a very guilty cat."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.alien import halfbrain

# beats (briefs/172_a_bomb_inside_your_head.json)
HOOK, LOOK, NAME, KINDS, BRAIN, FIVE, BLAME, END = range(8)
SHOTS = [HOOK, LOOK, NAME, KINDS, BRAIN, FIVE, BLAME, END]
NIGHT, NIGHT2, SHEET, WOOD, WOOD2, FIRE, FIRE2, CATC, GREEN, STEEL, GLOOM, ALIEN = (0.17, 0.18, 0.36), (0.12, 0.12, 0.26), (0.46, 0.58, 0.86), (0.60, 0.40, 0.28), (0.42, 0.27, 0.19), (1.0, 0.62, 0.16), (1.0, 0.86, 0.30), (0.96, 0.62, 0.28), (0.28, 0.66, 0.42), (0.80, 0.84, 0.88), (0.44, 0.46, 0.58), (0.58, 0.86, 0.46)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ props
def flash(c, k):
    if 0 < k < 1: c.rectangle(-300, -300, 1700, 2600); c.set_source_rgba(1, 1, 0.94, 1 - k); c.fill()


def bang(c, x, y, s, k, lab="BOOM!", r=-0.05, seed=2):
    """Comic explosion with a word in it. k 0..1 pops it open."""
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(r); SC(c, s * k)
    for R, col, sd in ((330, FIRE, seed), (262, FIRE2, seed + 5), (205, WHITE, seed + 9)):
        q = random.Random(sd); n = 15; c.new_path()
        for i in range(2 * n): rr = R * ((1.0 + 0.24 * q.random()) if i % 2 == 0 else 0.72); a = math.pi * i / n; c.line_to(rr * math.cos(a) * 1.28, rr * math.sin(a) * 0.86)
        c.close_path(); fillstroke(c, col, INK, 13)
    sz = 124 if len(lab) <= 5 else 100; text(c, lab, 0, sz * 0.36, sz, RED); c.restore()


def room(c, t, moon=True):
    c.save(); c.translate(810, 860); rrect(c, -170, -170, 340, 340, 18); fillstroke(c, (0.28, 0.34, 0.62), INK, 15); (c.arc(50, -40, 58, 0, 7), c.set_source_rgb(1, 0.95, 0.74), c.fill(), c.arc(76, -58, 50, 0, 7), c.set_source_rgb(0.28, 0.34, 0.62), c.fill()) if moon else None; [(c.arc(q, w, 5, 0, 7), c.set_source_rgba(1, 1, 0.9, 0.5 + 0.5 * math.sin(t * 2 + q)), c.fill()) for q, w in ((-110, -110), (-60, 40), (-120, 90), (110, 90))]; c.move_to(0, -170); c.line_to(0, 170); c.move_to(-170, 0); c.line_to(170, 0); stroke(c, INK, 12); c.restore()


def head(c, x, y, s, t, mood="sleep", r=0.0, cap=True):
    """The boy's head. mood: sleep | shock | huh."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.arc(0, 0, 100, 0, 7); fillstroke(c, WHITE, INK, 15)
    if mood == "sleep": [(c.new_sub_path(), c.arc(d * 36, -2, 20, 0.12 * math.pi, 0.88 * math.pi), stroke(c, INK, 10)) for d in (-1, 1)]; c.arc(0, 40, 13 + 5 * math.sin(t * 2), 0, 7); fillstroke(c, INK, INK, 2)
    else:
        for d in (-1, 1): c.arc(d * 38, -8, 30 if mood == "shock" else 24, 0, 7); fillstroke(c, WHITE, INK, 9); c.arc(d * 38 + (10 * math.sin(t * 5) if mood == "huh" else 0), -8, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
        (oval(c, 0, 50, 18, 24), c.set_source_rgb(*INK), c.fill()) if mood == "shock" else (c.move_to(-26, 48), c.line_to(26, 42), stroke(c, INK, 10))
    if cap: c.translate(0, -24); c.scale(0.95, 1); c.move_to(-98, -34); c.curve_to(-84, -150, 40, -190, 130, -96); c.curve_to(110, -110, 96, -70, 96, -34); c.close_path(); fillstroke(c, BLUE, INK, 13); rrect(c, -106, -56, 212, 38, 18); fillstroke(c, WHITE, INK, 11); c.arc(136, -84, 25, 0, 7); fillstroke(c, WHITE, INK, 10)
    c.restore()


def bed(c, x, y, s, t, mood="sleep", up=False):
    """Side-on bed, head on the left. (x, y) = floor centre."""
    c.save(); c.translate(x, y); c.scale(s, s); [(c.rectangle(q, -60, 30, 62), fillstroke(c, WOOD2, INK, 9)) for q in (-380, 350)]; rrect(c, -410, -340, 44, 290, 18); fillstroke(c, WOOD, INK, 12); rrect(c, 366, -230, 44, 180, 18); fillstroke(c, WOOD, INK, 12); rrect(c, -380, -150, 760, 96, 26); fillstroke(c, WHITE, INK, 12); c.save(); c.translate(-262, -176); c.rotate(-0.12); rrect(c, -110, -44, 220, 88, 40); fillstroke(c, (0.93, 0.95, 1.0), INK, 11); c.restore()
    if not up: head(c, -240, -232 + 3 * math.sin(t * 2), 0.78, t, mood, -0.16)
    else: c.move_to(-170, -170); c.line_to(-170, -330); stroke(c, INK, 20); [(c.move_to(-170, -300), c.line_to(-170 + d * 74, -262), c.line_to(-170 + d * 92, -372)) for d in (-1, 1)]; stroke(c, INK, 18); head(c, -170, -418, 0.86, t, mood)
    b = 7 * math.sin(t * 2); c.move_to(-160, -84); c.curve_to(-172, -210 - b, -60, -250 - b, 60, -226 - b); c.curve_to(200, -216, 330, -230, 380, -160); c.line_to(384, -64); c.line_to(-160, -64); c.close_path(); fillstroke(c, SHEET, INK, 13); c.move_to(-150, -170); c.curve_to(-110, -196, -80, -170, -60, -66); stroke(c, WHITE, 14); c.restore()


def cat(c, x, y, s, t, mood="sleep", face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if mood == "sleep":
        b = 4 * math.sin(t * 2.4); c.move_to(-120, 0); c.curve_to(-140, -110 - b, 110, -130 - b, 130, 0); c.close_path(); fillstroke(c, CATC, INK, 10); c.move_to(120, -10); c.curve_to(170, -10, 160, 14, 60, 2); stroke(c, INK, 28); c.move_to(120, -10); c.curve_to(170, -10, 160, 14, 60, 2); stroke(c, CATC, 14); hx, hy = -86, -48
    else:
        c.move_to(-54, 0); c.curve_to(-64, -90, -44, -150, 0, -150); c.curve_to(50, -150, 72, -80, 64, 0); c.close_path(); fillstroke(c, CATC, INK, 10); q = 26 * math.sin(t * 3)
        for col, w in ((INK, 28), (CATC, 14)): c.move_to(56, -14); c.curve_to(130, -10, 110, -90, 140 + q, -130); stroke(c, col, w)
        hx, hy = -6, -176
    c.translate(hx, hy); [(c.move_to(d * 14, -46), c.line_to(d * 46, -92), c.line_to(d * 58, -26), c.close_path(), fillstroke(c, CATC, INK, 9)) for d in (-1, 1)]; oval(c, 0, 0, 64, 54); fillstroke(c, CATC, INK, 10); [(c.move_to(q, -48), c.line_to(q, -30)) for q in (-14, 0, 14)]; stroke(c, WOOD, 7)
    for d in (-1, 1):
        if mood == "sleep": c.arc(d * 24, -6, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
        else: c.arc(d * 25, -8, 16, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 25 + 7 * math.sin(t * 1.6), -8, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.move_to(0, 16); c.curve_to(d * 4, 28, d * 18, 28, d * 20, 16); c.move_to(d * 40, 8); c.line_to(d * 82, 2); c.move_to(d * 40, 16); c.line_to(d * 80, 22); stroke(c, INK, 5)
    c.arc(0, 10, 7, 0, 7); c.set_source_rgb(*PINK); c.fill(); c.restore()


def sheep(c, x, y, s, n, t):
    c.save(); c.translate(x, y); c.scale(s, s); [(c.move_to(q, 30), c.line_to(q + 9 * math.sin(t * 14 + q), 74)) for q in (-34, -14, 16, 36)]; stroke(c, INK, 10); [(c.arc(a, b, 34, 0, 7), c.set_source_rgb(*INK), c.fill()) for a, b in ((-40, 0), (-14, -24), (20, -24), (46, 2), (18, 22), (-18, 22))]; [(c.arc(a, b, 27, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for a, b in ((-40, 0), (-14, -24), (20, -24), (46, 2), (18, 22), (-18, 22), (0, 0))]; oval(c, 74, -14, 23, 28); fillstroke(c, INK, INK, 4); c.arc(82, -20, 6, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); text(c, str(n), 0, 18, 54, INK); c.restore()


def ufo(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.arc(0, -16, 90, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.74, 0.94, 1.0), INK, 11); c.save(); c.arc(0, -16, 86, math.pi, 2 * math.pi); c.clip(); oval(c, 0, -30, 40, 48); fillstroke(c, ALIEN, INK, 8); [(c.save(), c.translate(d * 17, -40), c.rotate(d * 0.5), oval(c, 0, 0, 9, 14), c.set_source_rgb(*INK), c.fill(), c.restore()) for d in (-1, 1)]; c.restore(); oval(c, 0, 8, 210, 50); fillstroke(c, STEEL, INK, 12); [(c.arc(-140 + 70 * i, 14, 14, 0, 7), fillstroke(c, (GOLD, RED, ALIEN)[(i + int(t * 5)) % 3], INK, 5)) for i in range(5)]; c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.47); k = (t - m) / 0.35
    if t < m:
        bg(c, NIGHT, NIGHT2); cam(c, z=1.02 + 0.08 * ease_inout(t / m), t=t); room(c, t); bed(c, 540, 1800, 1.18, t, "sleep"); n = 97 + int(t / 0.72); q = (t / 0.72) % 1; c.set_dash([16, 14]); [(c.new_sub_path(), c.arc(a, b, r, 0, 7), c.set_source_rgba(1, 1, 1, 0.9), c.fill()) for a, b, r in ((330, 1320, 12), (350, 1270, 18))]; c.set_dash([]); rrect(c, 90, 930, 500, 290, 130); fillstroke(c, (0.86, 0.92, 1.0), INK, 12); c.save(); rrect(c, 90, 930, 500, 290, 130); c.clip(); c.rectangle(326, 1110, 22, 90); c.rectangle(280, 1128, 116, 16); fillstroke(c, WOOD, INK, 6); sheep(c, 80 + 520 * q, 1110 - 90 * math.sin(math.pi * q), 0.85, n, t); c.restore(); tag(c, "SO CLOSE...", 330, 790, pop(t, 0.3), 74, INK, WHITE, -0.03)
    else:
        bg(c, (0.98, 0.42, 0.20), (0.80, 0.24, 0.16)); cam(c, z=1.03 + 0.10 * math.exp(-(t - m) * 5), shake=52 * math.exp(-(t - m) * 3), t=t); [(c.save(), c.translate(540, 1150), c.rotate(i * math.pi / 9 + t * 0.25), c.move_to(0, 0), c.line_to(-90, -1500), c.line_to(90, -1500), c.close_path(), c.set_source_rgba(1, 0.86, 0.30, 0.45), c.fill(), c.restore()) for i in range(18)]
        c.save(); c.translate(540, 1690); c.scale(2.35, 2.35); c.arc(0, 0, 100, -0.04 * math.pi, 1.04 * math.pi); c.close_path(); fillstroke(c, WHITE, INK, 11); c.restore(); [(c.arc(540 + d * 90, 1760 - 16, 62, 0, 7), fillstroke(c, WHITE, INK, 18), c.arc(540 + d * 90, 1744, 17, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; oval(c, 540, 1862, 34, 38); c.set_source_rgb(*INK); c.fill()
        [(c.arc(540 + a, b, r + 14, 0, 7), c.set_source_rgb(*INK), c.fill()) for a, b, r in ((-190, 1600, 58), (-110, 1545, 66), (190, 1605, 56), (112, 1548, 64), (-46, 1602, 60), (44, 1606, 58), (0, 1530, 74))]; [(c.arc(540 + a, b, r, 0, 7), c.set_source_rgb(0.62, 0.60, 0.66), c.fill()) for a, b, r in ((-190, 1600, 58), (-110, 1545, 66), (190, 1605, 56), (112, 1548, 64), (-46, 1602, 60), (44, 1606, 58), (0, 1530, 74))]; bang(c, 540, 1120, 1.22 + 0.03 * math.sin(t * 30), ease_back(clamp((t - m) / 0.2)), "BOOM!"); q = clamp((t - m) / 0.6); c.save(); c.translate(880, 1560 - 130 * math.sin(math.pi * 0.6 * q)); c.rotate(0.5 + 0.12 * math.sin(t * 6)); c.scale(1.3, 1.3); c.move_to(-98, 0); c.curve_to(-84, -110, 40, -150, 100, -60); c.line_to(96, 0); c.close_path(); fillstroke(c, BLUE, INK, 11); rrect(c, -106, -18, 212, 36, 18); fillstroke(c, WHITE, INK, 10); c.restore(); flash(c, k)


def s_look(c, ck, lips, t):
    t0 = ck.scene_t[LOOK][0]; a, m = at(ck, LOOK, 0.42), at(ck, LOOK, 0.66); bg(c, NIGHT, NIGHT2); cam(c, z=1.03, shake=kick(t, t0 + 0.1, 24), t=t); room(c, t); bed(c, 540, 1800, 1.18, t, "shock" if t < a else "huh", True); cat(c, 830, 1512, 0.92, t)
    if t < a: speech(c, 560, 1060, "WHO'S THERE?!", pop(t, t0 + 0.25), (-150, 120), 82, RED)
    else: q = (t - a) * 3; tag(c, "NOTHING", 300, 790, pop(t, a), 88, INK, WHITE, -0.04)
    tag(c, "CAT: DIDN'T HEAR IT", 660, 1690, pop(t, m), 56, INK, GOLD, 0.02); (tag(c, "ZZZ", 960, 1330 - 14 * math.sin(t * 3), pop(t, m + 0.2), 56, INK, WHITE, 0.1) if t > m else None)


def s_name(c, ck, lips, t):
    t0 = ck.scene_t[NAME][0]; m = at(ck, NAME, 0.54); bg(c, (0.99, 0.90, 0.74), (0.86, 0.66, 0.50)); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 26) + kick(t, m + 0.3, 14), t=t)
    if t < m: bang(c, 540, 930, 1.18, pop(t, t0 + 0.1, 0.25), "HEAD!", -0.03, 4); tag(c, "EXPLODING", 540, 730, pop(t, t0 + 0.2), 116, WHITE, RED, -0.03); tag(c, "SYNDROME", 540, 1130, pop(t, t0 + 0.4), 100, INK, GOLD, 0.02); character(c, "doc", 540, 1850, 2.5, "shrug", t, 1, t % 3 < 0.1, lips.level(t)); return
    character(c, "doc", 260, 1830, 2.7, "point", t, 1, t % 3 < 0.1, lips.level(t)); head(c, 740, 1480, 1.5, t, "huh"); c.move_to(740, 1630); c.line_to(740, 1830); stroke(c, INK, 28); rrect(c, 130, 700, 820, 330, 26); fillstroke(c, PAPER, INK, 14); text(c, "HEADS ACTUALLY", 540, 790, 70, INK); text(c, "EXPLODED:", 540, 866, 70, INK); slam(c, "ZERO", 540, 956, 100, t, m + 0.3, -0.03, GREEN)


def s_kinds(c, ck, lips, t):
    t0 = ck.scene_t[KINDS][0]; T = [at(ck, KINDS, f) for f in (0.22, 0.37, 0.52, 0.76)]; bg(c, (0.24, 0.24, 0.44), (0.24, 0.24, 0.44)); cam(c, z=1.03, shake=sum(kick(t, q, 22) for q in T), t=t); Y = (880, 1240, 1600)
    for i, (y, col) in enumerate(zip(Y, ((0.99, 0.84, 0.60), (0.62, 0.70, 0.86), (0.84, 0.92, 0.80)))): rrect(c, 70, y - 165, 940, 320, 30); fillstroke(c, col, INK, 13)
    q = clamp((t - T[0]) / 0.4); rx = -26 * math.exp(-max(0, t - T[0]) * 6) if t > T[0] else 0; c.save(); c.translate(300 + rx, Y[0] + 40); c.save(); c.rotate(-0.18); rrect(c, -110, -60, 300, 104, 40); fillstroke(c, GLOOM, INK, 12); rrect(c, 160, -72, 44, 128, 14); fillstroke(c, GLOOM, INK, 11); c.restore(); c.arc(-20, 56, 56, 0, 7); fillstroke(c, WOOD, INK, 11); c.arc(-20, 56, 14, 0, 7); fillstroke(c, INK, INK, 3); c.restore(); bang(c, 740, Y[0] - 10, 0.42, pop(t, T[0], 0.2), "BANG!", -0.05, 6)
    c.save(); c.translate(320, Y[1] - 40); [(c.arc(a, b, r + 11, 0, 7), c.set_source_rgb(*INK), c.fill()) for a, b, r in ((-80, 10, 52), (0, -24, 68), (84, 6, 56), (0, 22, 50))]; [(c.arc(a, b, r, 0, 7), c.set_source_rgb(*WHITE), c.fill()) for a, b, r in ((-80, 10, 52), (0, -24, 68), (84, 6, 56), (0, 22, 50))]; c.restore()
    if t > T[1]: c.save(); c.translate(320, Y[1] + 28); SC(c, pop(t, T[1], 0.15)); c.move_to(10, 0); c.line_to(-46, 66); c.line_to(-6, 62); c.line_to(-26, 122); c.line_to(50, 44); c.line_to(12, 48); c.line_to(36, 0); c.close_path(); fillstroke(c, FIRE2, INK, 9); c.restore(); bang(c, 740, Y[1] - 10, 0.42, pop(t, T[1], 0.2), "CRACK", 0.04, 7)
    k = ease_in((t - T[2] + 0.12) / 0.12) if t > T[2] - 0.12 else 0; c.save(); c.translate(230, Y[2] - 5); c.rectangle(-10, -135, 190, 280); fillstroke(c, INK, INK, 14); w = 190 * (0.35 + 0.65 * k); c.move_to(-10, -135); c.line_to(-10 + w, -135 - 14 * (1 - k)); c.line_to(-10 + w, 145 + 10 * (1 - k)); c.line_to(-10, 145); c.close_path(); fillstroke(c, WOOD, INK, 11); c.arc(-10 + w * 0.84, 10, 11, 0, 7); fillstroke(c, GOLD, INK, 6); c.restore(); bang(c, 740, Y[2] - 10, 0.42, pop(t, T[2], 0.2), "SLAM!", -0.04, 8)
    if t > T[3]: flash(c, (t - T[3]) / 0.9 if t < T[3] + 0.9 else 1); tag(c, "+ A FLASH", 540, 1812, pop(t, T[3] + 0.15), 90, INK, FIRE2, -0.02)


def s_brain(c, ck, lips, t):
    t0 = ck.scene_t[BRAIN][0]; T = [at(ck, BRAIN, f) for f in (0.34, 0.48)]; m = at(ck, BRAIN, 0.88); dim = 0.5 * (t > T[0]) + 0.5 * (t > T[1]); g = lambda u, v: tuple(a + (b - a) * dim * (t < m) for a, b in zip(u, v)); bg(c, g((0.98, 0.84, 0.84), (0.30, 0.26, 0.40)), g((0.86, 0.62, 0.66), (0.20, 0.17, 0.30))); cam(c, z=1.03, shake=kick(t, T[0], 8) + kick(t, T[1], 8) + kick(t, m, 46), t=t); rrect(c, 90, 690, 900, 660, 30); fillstroke(c, GLOOM, INK, 15); text(c, "BEDTIME: SHUT DOWN", 540, 775, 68, WHITE)
    for i, (lab, off) in enumerate((("MOVING", T[0]), ("SEEING", T[1]), ("HEARING", 1e9))):
        x = 245 + 295 * i; on = t < off; rrect(c, x - 125, 820, 250, 480, 24); fillstroke(c, STEEL, INK, 11); c.arc(x, 895, 38, 0, 7); fillstroke(c, GREEN if on else (0.42, 0.42, 0.46), INK, 9); rrect(c, x - 26, 960, 52, 190, 26); fillstroke(c, INK, INK, 6); k = 0 if on else ease_out((t - off) / 0.15); y = 990 + 126 * k; (rrect(c, x - 62, y - 28, 124, 56, 24), fillstroke(c, RED if on else WHITE, INK, 10)); text(c, lab, x, 1225, 45, INK); text(c, "ON" if on else "OFF", x, 1278, 46, GREEN if on else (0.45, 0.45, 0.5))
    px = 245 if t < T[0] + 0.25 else 540 if t < T[1] + 0.3 else 810; px0 = 245 if px == 540 else 540 if px == 810 else 245; t1 = T[0] + 0.25 if px == 540 else T[1] + 0.3; X = px0 + (px - px0) * ease_inout((t - t1) / 0.4) if px > 245 else 245; md = "shock" if t > m else "plain"; halfbrain(c, X - 62, 1580, 1.05, -1, t, md); halfbrain(c, X + 62, 1580, 1.05, 1, t, md); c.save(); c.translate(X, 1452); c.move_to(-86, 0); c.curve_to(-70, -80, 30, -110, 104, -40); c.line_to(86, 0); c.close_path(); fillstroke(c, BLUE, INK, 10); rrect(c, -96, -16, 192, 32, 16); fillstroke(c, WHITE, INK, 9); c.arc(110, -34, 19, 0, 7); fillstroke(c, WHITE, INK, 8); c.restore(); [(c.move_to(X + d * 40, 1680), c.line_to(X + d * 46, 1800), c.line_to(X + d * 72, 1802)) for d in (-1, 1)]; stroke(c, INK, 13)
    if t < m: tag(c, "THEORY", 200, 1850 if False else 1430, pop(t, t0 + 0.2) if X > 400 else 0, 54, INK, WHITE, -0.05); [(c.arc(835 + random.Random(int(t * 24) + i).uniform(-90, 90), 1000 + random.Random(int(t * 24) + 9 * i).uniform(-90, 90), 7, 0, 7), c.set_source_rgb(*FIRE2), c.fill()) for i in range(6) if t > m - 0.7]
    else: bang(c, 690, 1060, 0.92, ease_back(clamp((t - m) / 0.2)), "BOOM!", 0.04); flash(c, (t - m) / 0.35)


def s_five(c, ck, lips, t):
    t0 = ck.scene_t[FIVE][0]; m = at(ck, FIVE, 0.46); bg(c, (0.30, 0.34, 0.58), (0.22, 0.24, 0.42)); cam(c, z=1.03, shake=kick(t, m, 30), t=t); P = ((290, 1180), (790, 1180), (290, 1480), (790, 1480), (540, 1790))
    for i, (x, y) in enumerate(P): b = i == 4 and t > m; bed(c, x, y, 0.60, t + i, "shock" if b else "sleep", b)
    tag(c, "COLLEGE STUDENTS", 540, 740, pop(t, t0 + 0.2) if t < m else 0, 76, INK, WHITE, -0.02)
    if t > m: tag(c, "NEARLY 1 IN 5", 540, 800, pop(t, m), 112, WHITE, RED, -0.03); bang(c, 760, 1610, 0.42, pop(t, m, 0.2), "BOOM!", 0.06); flash(c, (t - m) / 0.3)


def s_blame(c, ck, lips, t):
    t0 = ck.scene_t[BLAME][0]; a, m = at(ck, BLAME, 0.52), at(ck, BLAME, 0.80)
    if t < a: bg(c, (0.82, 0.94, 0.86), (0.60, 0.78, 0.66)); cam(c, z=1.03, shake=kick(t, t0 + 0.35, 12), t=t); character(c, "boy", 760, 1820, 2.8, "shrug", t, -1, t % 3 < 0.1); character(c, "doc", 270, 1820, 2.7, "point", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 190, 700, 700, 340, 26); fillstroke(c, WHITE, INK, 13); text(c, "PAIN:", 400, 820, 88, INK); text(c, "NONE", 690, 820, 96, GREEN); (text(c, "DAMAGE:", 385, 965, 70, INK), text(c, "NONE", 720, 965, 96, GREEN)) if t > at(ck, BLAME, 0.24) else None; return
    bg(c, NIGHT, (0.18, 0.26, 0.24)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 12), t=t); rnd = random.Random(4); [(c.arc(rnd.uniform(0, 1080), rnd.uniform(650, 1500), rnd.uniform(2, 5), 0, 7), c.set_source_rgba(1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 2 + i)), c.fill()) for i in range(40)]; character(c, "boy", 540, 1830, 2.5, "think", t, 1, t % 3 < 0.1); ufo(c, 330 + 24 * math.sin(t * 2), 1010 + 14 * math.sin(t * 3), 1.15, t); speech(c, 700, 790, "WASN'T US", pop(t, a + 0.25), (-230, 110), 80)
    if t > m: x = 880 + 300 * (1 - ease_out((t - m) / 0.35)); character(c, "doc", x, 1830, 2.6, "deadpan", t, -1, False); c.save(); c.translate(x, 1830 + 2.6 * 1.6 * math.sin(t * 2.2)); c.scale(2.6, 2.6); c.move_to(-24, -178); c.line_to(24, -178); c.line_to(32, -80); c.line_to(-32, -80); c.close_path(); fillstroke(c, INK, INK, 4); c.move_to(-9, -178); c.line_to(9, -178); c.line_to(0, -136); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill(); c.move_to(0, -174); c.line_to(0, -142); stroke(c, RED, 5); rrect(c, -25, -219, 22, 14, 4); rrect(c, 3, -219, 22, 14, 4); c.set_source_rgb(*INK); c.fill(); c.move_to(-26, -214); c.line_to(26, -214); stroke(c, INK, 4); c.restore(); speech(c, 760, 1095, "NOT US EITHER", pop(t, m + 0.2), (120, 80), 62)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; e = ck.times[END][1] + 0.35; r = e + 0.65; bg(c, NIGHT, NIGHT2); cam(c, z=1.03, shake=kick(t, e, 40), t=t); room(c, t); rrect(c, 90, 1130, 330, 34, 10); fillstroke(c, WOOD, INK, 11); bed(c, 560, 1810, 1.10, t, "sleep" if t < e else "shock", t > e); cat(c, 180, 1130, 0.86, t, "up"); q = clamp((t - e + 0.32) / 0.32); vx, vy = 345 + 60 * q, 1130 + 660 * q * q
    if t < e: c.save(); c.translate(vx, vy - 55); c.rotate(1.9 * q); c.move_to(-20, -60); c.line_to(20, -60); c.curve_to(14, -30, 46, -10, 34, 50); c.line_to(-34, 50); c.curve_to(-46, -10, -14, -30, -20, -60); c.close_path(); fillstroke(c, PINK, INK, 10); [(c.move_to(d * 5, -60), c.line_to(d * 26, -116), stroke(c, GREEN, 8), c.arc(d * 26, -122, 16, 0, 7), fillstroke(c, GOLD, INK, 6)) for d in (-1, 1)]; c.restore(); tag(c, "SWEET DREAMS", 330, 800, pop(t, t0 + 0.3), 66, INK, WHITE, -0.03)
    else: rr = random.Random(5); [(c.save(), c.translate(405 + rr.uniform(-130, 130), 1820 + rr.uniform(-20, 30)), c.rotate(rr.uniform(0, 6)), c.move_to(-22, 14), c.line_to(4, -24), c.line_to(24, 16), c.close_path(), fillstroke(c, PINK, INK, 7), c.restore()) for _ in range(7)]; (bang(c, 560, 850, 0.8, ease_back(clamp((t - e) / 0.18)), "CRASH", -0.04) if t < r else tag(c, "OK, THAT WAS THE CAT", 540, 740, pop(t, r), 70, WHITE, RED, -0.02))


DRAW = [s_hook, s_look, s_name, s_kinds, s_brain, s_five, s_blame, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"lullab": 2.4, "bigboom": 1.6, "gasp": 0.4, "purr": 1.6, "boomsm": 0.7, "stampz": 0.35, "cannon": 0.6, "thundr": 0.8, "doorsl": 0.45, "flashz": 0.8, "switch": 0.25, "powerd": 0.5, "fizz": 0.7, "ufoo": 1.5, "crashv": 0.9, "meow": 0.6}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35
    ev = [(0.05, "lullab"), (A(HOOK, 0.47), "bigboom"), (S(LOOK) + 0.1, "gasp"), (A(LOOK, 0.66), "purr"), (S(NAME) + 0.12, "boomsm"), (A(NAME, 0.54) + 0.3, "stampz"), (A(KINDS, 0.22), "cannon"), (A(KINDS, 0.37), "thundr"), (A(KINDS, 0.52), "doorsl"), (A(KINDS, 0.76), "flashz"), (A(BRAIN, 0.34), "switch"), (A(BRAIN, 0.34) + 0.05, "powerd"), (A(BRAIN, 0.48), "switch"), (A(BRAIN, 0.48) + 0.05, "powerd"), (A(BRAIN, 0.88) - 0.7, "fizz"), (A(BRAIN, 0.88), "bigboom"), (A(FIVE, 0.46), "boomsm"), (A(BLAME, 0.52), "ufoo"), (A(BLAME, 0.80), "stampz"), (S(END) + 0.2, "lullab"), (e, "crashv"), (e + 0.7, "meow")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    if kind == "lullab": return 0.05 * sum(S(f) * (t > i * 0.4) * np.exp(-np.maximum(0, t - i * 0.4) * 4) for i, f in enumerate((659, 523, 587, 392, 523, 440))) * end
    if kind == "bigboom": return (0.34 * S(95 * np.exp(-t * 2.2) + 32) * np.exp(-t * 3) + 0.55 * lo(22) * np.exp(-t * 4) + 0.16 * lo(3) * np.exp(-t * 14)) * end
    if kind == "gasp": return 0.10 * (nz - lo(7)) * fade * np.linspace(0.2, 1, n) * 0.7
    if kind == "purr": return 0.16 * lo(20) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.8 * t)) * fade
    if kind == "boomsm": return (0.24 * S(110 * np.exp(-t * 4) + 40) + 0.3 * lo(14)) * np.exp(-t * 7) * end
    if kind == "stampz": return 0.22 * S(105) * np.exp(-t * 20) + 0.08 * lo(5) * np.exp(-t * 36)
    if kind == "cannon": return (0.26 * S(140 * np.exp(-t * 6) + 45) + 0.24 * lo(6)) * np.exp(-t * 10) * end
    if kind == "thundr": return 0.42 * lo(30) * np.exp(-t * 4) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) * end + 0.12 * nz * np.exp(-t * 30)
    if kind == "doorsl": return 0.26 * S(88) * np.exp(-t * 17) + 0.16 * lo(4) * np.exp(-t * 32)
    if kind == "flashz": return 0.05 * (S(2093) + S(2637) + S(3136)) * np.exp(-t * 5)
    if kind == "switch": return 0.16 * lo(2) * np.exp(-t * 70) + 0.10 * S(240) * np.exp(-t * 34)
    if kind == "powerd": return 0.07 * S(520 - 440 * t / d) * fade
    if kind == "fizz": return 0.07 * nz * (rng.random(n) > 0.72) * np.linspace(0.2, 1, n)
    if kind == "ufoo": return 0.06 * S(620 + 150 * np.sin(2 * np.pi * 4 * t)) * fade
    if kind == "crashv": return 0.20 * lo(2) * np.exp(-t * 14) + 0.05 * sum(S(f) * np.exp(-t * q) for f, q in ((2350, 9), (3120, 11), (4180, 14), (1870, 8)))
    return 0.09 * (S(520 + 260 * np.sin(np.pi * t / d)) + 0.5 * S(1040 + 520 * np.sin(np.pi * t / d))) * fade
