"""173 "Five kidneys, one job": hand-animated Reel. One man, five kidneys, and the worst group project in medicine."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti

# beats (briefs/173_five_kidneys_one_job.json)
HOOK, BORN, GIFTS, WHERE, FRONT, FARMER, LIFE, END = range(8)
SHOTS = [HOOK, BORN, GIFTS, WHERE, FRONT, FARMER, LIFE, END]
KID, KID2, SICK, SICK2, STAR, STAR2, WOOD, WOOD2, STEEL, GREEN, XRAY, XRAY2, SKIN, SHIRT, FIELD = (0.88, 0.42, 0.40), (0.66, 0.24, 0.26), (0.74, 0.64, 0.62), (0.52, 0.42, 0.42), (0.98, 0.56, 0.44), (0.80, 0.32, 0.28), (0.64, 0.44, 0.30), (0.44, 0.28, 0.19), (0.82, 0.86, 0.90), (0.26, 0.64, 0.42), (0.10, 0.18, 0.32), (0.16, 0.30, 0.50), (0.99, 0.86, 0.76), (0.42, 0.62, 0.90), (0.62, 0.76, 0.40)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def _bean(c): c.move_to(18, -84); c.curve_to(-70, -96, -92, -30, -84, 14); c.curve_to(-78, 70, -30, 98, 22, 82); c.curve_to(66, 66, 62, 26, 34, 14); c.curve_to(20, 6, 20, -8, 36, -16); c.curve_to(68, -34, 62, -78, 18, -84); c.close_path()


def kidney(c, x, y, s, t, mood="happy", star=False, flip=1, r=0.0, hat="", arms="", legs=False, num=None):
    """mood: happy | sleep | sick | proud | shock. hat: shades | cap | grad. arms: up | hip | type | ''."""
    if s < 0.03: return
    old = mood in ("sleep", "sick"); col, col2 = (SICK, SICK2) if old and not star else (STAR, STAR2) if star else (KID, KID2); c.save(); c.translate(x, y + (0 if mood == "sleep" else 4 * math.sin(t * 4 + x)) * s); c.rotate(r + (0.03 * math.sin(t * 2 + x))); c.scale(s, s)
    if legs: [(c.move_to(q, 70), c.line_to(q - 2, 124), c.line_to(q + 18, 126)) for q in (-34, 6)]; stroke(c, INK, 10)
    A = {"up": ((-120, -78), (92, -92)), "hip": ((-112, 34), (84, 40)), "type": ((-60 + 10 * math.sin(t * 30), 60), (48 + 10 * math.cos(t * 30), 60)), "rest": ((-116, 40), (80, 60))}.get(arms)
    if A: c.move_to(-78, 0); c.curve_to(-120, 6, A[0][0] - 10, A[0][1] + 30, *A[0]); c.move_to(38, 0); c.curve_to(90, 6, A[1][0] + 10, A[1][1] + 30, *A[1]); stroke(c, INK, 10)
    c.save(); c.scale(flip, 1); _bean(c); fillstroke(c, col, INK, 11); c.move_to(-58, -46); c.curve_to(-70, -20, -68, 10, -60, 34); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore(); c.translate(-20 * flip, -6)
    for d in (-1, 1):
        if mood == "sleep": c.new_sub_path(); c.arc(d * 24, -10, 12, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)
        else:
            c.arc(d * 24, -12, 17 if mood == "shock" else 15, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 24 + 2, -10, 6.5, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "sick": c.save(); c.arc(d * 24, -12, 13, 0, 7); c.clip(); c.rectangle(d * 24 - 16, -30, 32, 17); c.set_source_rgb(*col); c.fill(); c.restore()
            if mood == "proud": c.move_to(d * 12, -34); c.line_to(d * 38, -40); stroke(c, INK, 7)
    if mood == "sleep": oval(c, 0, 20, 8 + 3 * math.sin(t * 2.4 + x), 9); c.set_source_rgb(*col2); c.fill()
    elif mood == "sick": c.new_sub_path(); c.arc(0, 34, 16, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 7)
    elif mood == "shock": oval(c, 0, 26, 9, 12); c.set_source_rgb(*INK); c.fill()
    else: c.new_sub_path(); c.arc(0, 8, 20, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 7)
    if hat == "shades": [(rrect(c, d * 24 - 20, -28, 40, 30, 9), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.move_to(-46, -20); c.line_to(46, -20); stroke(c, INK, 7)
    if hat == "grad": c.move_to(0, -100); c.line_to(66, -76); c.line_to(0, -54); c.line_to(-66, -76); c.close_path(); fillstroke(c, INK, INK, 6); c.move_to(52, -74); c.line_to(56, -40); stroke(c, GOLD, 7)
    if num: c.arc(56 * flip + 20 * flip, 74, 25, 0, 7); fillstroke(c, WHITE, INK, 7); text(c, str(num), 76 * flip, 87, 38, INK)
    c.restore()


def man(c, x, y, s, t, mood="calm", pose="deadpan", face=1):
    """Our man: short dark hair, glasses, moustache, blue shirt."""
    b = 1.6 * math.sin(t * 2.2 + 1); c.save(); c.translate(x, y); c.scale(s * face, s); [(c.move_to(0, -82 + b), c.line_to(d * 22, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5); c.translate(0, b); _limbs(c, pose, t, 5.5, "boy"); c.move_to(-20, -172); c.line_to(20, -172); c.line_to(25, -84); c.line_to(-25, -84); c.close_path(); fillstroke(c, SHIRT, INK, 4.5); [(c.arc(0, -156 + 18 * i, 2.6, 0, 7), c.set_source_rgb(*INK), c.fill()) for i in range(4)]; c.arc(0, -206, 29, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(0, -209, 30, 1.04 * math.pi, 1.96 * math.pi); c.curve_to(16, -226, -10, -232, -29, -213); c.close_path(); fillstroke(c, INK, INK, 3)
    for d in (-1, 1): c.arc(d * 11, -206, 9, 0, 7); stroke(c, INK, 2.8); c.arc(d * 11, -206, 4.5 if mood == "shock" else 3.2, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(0, -195); c.curve_to(d * 5, -199, d * 12, -197, d * 14, -191); c.curve_to(d * 8, -190, d * 4, -191, 0, -192); c.close_path(); c.set_source_rgb(*INK); c.fill()
    if mood == "happy": c.new_sub_path(); c.arc(0, -191, 8, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 3)
    elif mood == "sad": c.new_sub_path(); c.arc(0, -178, 7, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 3)
    elif mood == "shock": oval(c, 0, -184, 4.5, 5.5); c.set_source_rgb(*INK); c.fill()
    else: c.move_to(-6, -184); c.line_to(6, -184); stroke(c, INK, 3)
    c.restore()


def torso(c, x, y, s, col, line=INK, w=14):
    """Neck to hips outline."""
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-62, -470); c.curve_to(-62, -400, -90, -390, -210, -370); c.curve_to(-290, -350, -300, -280, -306, -190); c.line_to(-236, -170); c.curve_to(-216, -60, -200, 40, -214, 130); c.curve_to(-230, 230, -236, 280, -232, 360); c.line_to(232, 360); c.curve_to(236, 280, 230, 230, 214, 130); c.curve_to(200, 40, 216, -60, 236, -170); c.line_to(306, -190); c.curve_to(300, -280, 290, -350, 210, -370); c.curve_to(90, -390, 62, -400, 62, -470); c.close_path(); fillstroke(c, col, line, w); c.restore()


def gift(c, x, y, s, k=0.0):
    """Present box; k 0..1 opens the lid."""
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -90, -110, 180, 120, 8); fillstroke(c, PINK, INK, 11); c.rectangle(-16, -110, 32, 120); fillstroke(c, GOLD, INK, 7); c.translate(-100, -112); c.rotate(-1.1 * k); rrect(c, 0, -34, 200, 38, 8); fillstroke(c, PINK, INK, 11); c.rectangle(84, -34, 32, 38); fillstroke(c, GOLD, INK, 7); [(c.move_to(100, -36), c.curve_to(100 + d * 20, -90, 100 + d * 76, -80, 100 + d * 58, -46), c.close_path(), fillstroke(c, GOLD, INK, 8)) for d in (-1, 1)]; c.restore()


def sofa(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -330, -250, 660, 210, 46); fillstroke(c, (0.42, 0.62, 0.58), INK, 13); rrect(c, -310, -120, 620, 110, 26); fillstroke(c, (0.50, 0.70, 0.66), INK, 12); [(rrect(c, q, -170, 90, 170, 36), fillstroke(c, (0.42, 0.62, 0.58), INK, 13)) for q in (-370, 280)]; [(c.rectangle(q, -4, 30, 36), fillstroke(c, WOOD2, INK, 8)) for q in (-320, 290)]; c.restore()


# ------------------------------------------------------------------ shots
SPOT = [(-118, -60, 1, 0.62), (118, -60, -1, 0.62), (-128, 118, 1, 0.62), (128, 118, -1, 0.62), (0, 246, 1, 0.72)]


def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.56); bg(c, XRAY, XRAY); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.3), shake=kick(t, m, 26) + sum(kick(t, 0.12 + 0.22 * i, 9) for i in range(5)), t=t); [(c.move_to(0, q), c.line_to(W, q)) for q in range(640, 1920, 90)]; [(c.move_to(q, 600), c.line_to(q, 1920)) for q in range(0, 1100, 90)]; c.set_source_rgba(0.5, 0.75, 1, 0.10); c.set_line_width(4); c.stroke()
    X, Y, S = 540, 1330, 1.36; torso(c, X, Y, S, XRAY2, (0.62, 0.86, 1.0), 13); [(c.move_to(X + d * 20, Y - 380 * S + 74 * i), c.curve_to(X + d * 170, Y - 400 * S + 74 * i, X + d * 250, Y - 330 * S + 74 * i, X + d * 235, Y - 290 * S + 74 * i)) for d in (-1, 1) for i in range(4)]; c.move_to(X, Y - 390 * S); c.line_to(X, Y + 60 * S); c.set_source_rgba(0.72, 0.90, 1, 0.42); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for i, (dx, dy, f, sc) in enumerate(SPOT):
        k = pop(t, 0.10 + 0.22 * i, 0.2); st = i == 4; md = ("happy" if t < m else "sleep") if not st else ("happy" if t < m else "proud"); kidney(c, X + dx * S, Y + dy * S, sc * S * 1.34 * k * (1.14 if st and t > m else 1), t, md, st, f)
        if t > m and not st: tag(c, "ZZZ", X + dx * S + 70, Y + dy * S - 120 - 10 * math.sin(t * 3 + i), pop(t, m + 0.08 * i), 40, INK, WHITE, 0.1)
    n = min(5, max(0, 1 + int((t - 0.10) / 0.22))) if t > 0.1 else 0
    if t < m: c.save(); c.translate(885, 800); c.rotate(0.06); rrect(c, -110, -110, 220, 200, 26); fillstroke(c, RED, INK, 13); text(c, str(n), 0, 52, 170, WHITE); c.restore()
    else: tag(c, "1 WORKS", 800, 1770, pop(t, m), 84, INK, GOLD, -0.04); burst(c, X, Y + 246 * S, (t - m) / 0.5, 120, 260, 14, GOLD, 13); tag(c, "4 DON'T", 250, 800, pop(t, m + 0.3), 78, WHITE, SICK2, -0.04)


def s_born(c, ck, lips, t):
    t0 = ck.scene_t[BORN][0]; m = at(ck, BORN, 0.62); bg(c, (0.99, 0.91, 0.82), (0.88, 0.70, 0.60)); cam(c, z=1.03, shake=kick(t, m, 24), t=t); sick = t > m
    for i, x in enumerate((290, 790)): k = pop(t, t0 + 0.15 + 0.12 * i); kidney(c, x, 1330 + (60 if sick else 0), 2.5 * k, t, "happy" if not sick else "sick", False, 1 if i == 0 else -1, (0.14 if i == 0 else -0.14) if sick else 0, arms="up" if not sick else "rest", legs=True); (slam(c, "FAILED", x, 1170, 90, t, m + 0.15 * i, -0.08 + 0.16 * i) if sick else None)
    tag(c, "THE ORIGINALS", 540, 780, pop(t, t0 + 0.3), 90, INK, GOLD, -0.02)
    if sick: [(c.move_to(x + 130 + 30 * i, 1240 + 14 * math.sin(t * 6 + i)), c.curve_to(x + 120 + 30 * i, 1200, x + 145 + 30 * i, 1180, x + 130 + 30 * i, 1140)) for x in (290, 700) for i in range(2)]; c.set_source_rgba(*SICK2, 0.6); c.set_line_width(9); c.stroke()


def s_gifts(c, ck, lips, t):
    t0 = ck.scene_t[GIFTS][0]; a, b, m = at(ck, GIFTS, 0.30), at(ck, GIFTS, 0.56), at(ck, GIFTS, 0.78); bg(c, (0.88, 0.95, 0.90), (0.66, 0.80, 0.70)); cam(c, z=1.03, shake=kick(t, a, 10) + kick(t, b, 14) + kick(t, m, 12), t=t)
    if t < b:
        man(c, 800, 1820, 2.8, t, "happy", "shocked" if False else "wave", -1); c.save(); c.translate(250, 1820); c.scale(2.7, 2.7); y = 1.5 * math.sin(t * 2); [(c.move_to(d * 9, -40), c.line_to(d * 11, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5); c.translate(0, y); c.move_to(-18, -170); c.line_to(18, -170); c.line_to(36, -36); c.line_to(-36, -36); c.close_path(); fillstroke(c, (0.90, 0.44, 0.56), INK, 5); c.move_to(18, -156); c.line_to(48, -136); c.line_to(66, -122); c.move_to(-18, -156); c.line_to(-34, -120); c.line_to(-14, -104); stroke(c, INK, 5.5); c.arc(0, -238, 15, 0, 7); fillstroke(c, (0.62, 0.62, 0.66), INK, 4); c.arc(0, -202, 29, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(0, -205, 30, 1.05 * math.pi, 1.95 * math.pi); c.curve_to(10, -228, -10, -228, -29, -214); c.close_path(); fillstroke(c, (0.62, 0.62, 0.66), INK, 3.5); [(c.arc(d * 10, -202, 3.8, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.new_sub_path(); c.arc(0, -194, 9, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 3); c.restore()
        k = clamp((t - a + 0.35) / 0.3); gift(c, 500, 1480, 1.15, ease_out(k)); (kidney(c, 510, 1250 - 40 * k, 0.95 * pop(t, a - 0.2), t, "happy", arms="up", num=3) if t > a - 0.2 else None); hearts(c, 380, 1250, t, 7, 240, 300); tag(c, "FROM MOM", 330, 800, pop(t, t0 + 0.25), 90, WHITE, RED, -0.03); (tag(c, "LASTED: 1 YEAR", 640, 960, pop(t, a + 0.1), 66, INK, WHITE, 0.03) if t > a + 0.1 else None); return
    kidney(c, 280, 1490, 1.75, t, "sick", arms="rest", legs=True, num=3); D = clamp((t - m) / 0.55); kidney(c, 760, 1420, 2.1 * pop(t, b), t, "happy" if D < 1 else "sick", False, -1, arms="up" if D < 1 else "rest", legs=True, num=4); c.save(); c.translate(540, 850); rrect(c, -300, -140, 600, 270, 26); fillstroke(c, WHITE, INK, 13); rrect(c, -300, -140, 600, 90, 26); fillstroke(c, BLUE, INK, 13); text(c, "NUMBER 4 LASTED", 0, -76, 58, WHITE); n = max(1, int(round(10 * D))) if t > m else 0; text(c, f"{n} YEARS" if t > m else "...", 0, 72, 104, INK); c.restore()


def s_where(c, ck, lips, t):
    t0 = ck.scene_t[WHERE][0]; m = at(ck, WHERE, 0.44); bg(c, (1.0, 0.86, 0.84), (0.90, 0.62, 0.62)); cam(c, z=1.03, shake=kick(t, m, 20), t=t)
    if t < m: character(c, "doc", 540, 1830, 3.0, "shrug", t, 1, t % 3 < 0.1, lips.level(t)); [text(c, "?", x, 1060 + 26 * math.sin(t * 3 + x), 170, col) for x, col in ((190, RED), (890, BLUE))]; tag(c, "WHERE ARE THEY NOW?", 540, 790, pop(t, t0 + 0.15), 74, INK, WHITE, -0.02); return
    c.save(); c.translate(540, 830); rrect(c, -210, -125, 420, 250, 20); fillstroke(c, INK, INK, 14); q = int(t * 7) % 2; rrect(c, -186, -102, 372, 204, 10); c.set_source_rgb(*((0.62, 0.86, 1.0) if q else (0.72, 0.92, 0.86))); c.fill(); text(c, "GUT NEWS", 0, 20, 58, INK); c.restore(); sofa(c, 540, 1800, 1.32)
    for i, x in enumerate((230, 430, 645, 850)): kidney(c, x, 1530, 1.12 * pop(t, m + 0.07 * i), t, "sleep" if i in (0, 3) else "sick", False, 1 if i < 2 else -1, 0.1 * (1 if i < 2 else -1), hat="shades" if i == 2 else "", arms="rest", num=i + 1)
    c.save(); c.translate(540, 1590); c.move_to(-60, -40); c.line_to(60, -40); c.line_to(46, 50); c.line_to(-46, 50); c.close_path(); fillstroke(c, RED, INK, 9); [(c.arc(-36 + 24 * i, -46 - 10 * (i % 2), 19, 0, 7), fillstroke(c, FOAMY, INK, 6)) for i in range(4)]; c.restore(); tag(c, "STILL IN THERE", 540, 1130, pop(t, m + 0.35), 92, WHITE, RED, -0.03)


FOAMY = (1.0, 0.97, 0.86)


def s_front(c, ck, lips, t):
    t0 = ck.scene_t[FRONT][0]; m = at(ck, FRONT, 0.52); g = ease_inout((t - m + 0.1) / 0.4)
    if t < m:
        bg(c, (0.90, 0.95, 0.99), (0.70, 0.80, 0.90)); cam(c, z=1.03, shake=kick(t, t0 + 0.75, 16), t=t); character(c, "doc", 230, 1820, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 420, 720, 580, 820, 24); fillstroke(c, PAPER, INK, 14); text(c, "REMOVING", 710, 820, 82, INK); text(c, "OLD KIDNEYS", 710, 900, 76, INK)
        for i, (lab, col) in enumerate((("EXTRA SURGERY", RED), ("EXTRA RISK", RED), ("USUALLY: NO", GREEN))): T_ = t0 + (m - t0) * (0.18 + 0.27 * i); k = pop(t, T_); y = 1030 + 170 * i; (c.save(), c.translate(710, y), SC(c, k), rrect(c, -255, -62, 510, 124, 18), fillstroke(c, WHITE, INK, 9), text(c, lab, 0, 19, 52, col), c.restore()) if k else None
        return
    bg(c, (0.99, 0.93, 0.84), (0.99, 0.93, 0.84)); cam(c, z=1.03 + 0.06 * g, shake=kick(t, m + 0.45, 20), t=t); X, Y, S = 540, 1330, 1.36; torso(c, X, Y, S, SKIN); [kidney(c, X + d * 150, Y - 85, 0.95, t, "sleep", False, -d) for d in (-1, 1)]; tag(c, "OLD: UP AT THE BACK", X, Y - 285, pop(t, m), 50, INK, WHITE, -0.02)
    k = ease_out((t - m - 0.12) / 0.35) if t > m + 0.12 else 0; kidney(c, 1200 - 545 * k, 1000 + 575 * k, 1.35, t, "proud", True, -1, 1.2 * (1 - k)); oval(c, X, Y + 420, 80, 62); fillstroke(c, (0.98, 0.86, 0.46), INK, 11); text(c, "BLADDER", X, Y + 432, 32, INK)
    if k >= 1: c.move_to(620, 1640); c.curve_to(600, 1680, 585, 1690, 575, 1712); stroke(c, INK, 22); c.move_to(620, 1640); c.curve_to(600, 1680, 585, 1690, 575, 1712); stroke(c, (0.98, 0.86, 0.46), 9); burst(c, 655, 1575, (t - m - 0.47) / 0.4, 130, 260, 14, GOLD, 13); tag(c, "NEW: LOW, IN FRONT", 500, 1392, pop(t, m + 0.5), 54, INK, GOLD, 0.02)


def s_farmer(c, ck, lips, t):
    t0 = ck.scene_t[FARMER][0]; a, m = at(ck, FARMER, 0.42), at(ck, FARMER, 0.70); bg(c, (1.0, 0.82, 0.60), FIELD); cam(c, z=1.03 + 0.03 * ease_inout((t - t0) / 4), t=t); c.arc(780, 1500, 190, 0, 7); c.set_source_rgb(1.0, 0.66, 0.36); c.fill(); [(c.arc(780, 1500, 250 + 80 * i, 0, 7), c.set_source_rgba(1, 0.9, 0.6, 0.16), c.fill()) for i in range(3)]; c.rectangle(-60, 1500, 1200, 500); c.set_source_rgb(*FIELD); c.fill(); c.move_to(-60, 1500); c.line_to(1140, 1500); stroke(c, INK, 11)
    for i in range(26): x, y = 20 + 42 * i, 1560 + 46 * (i % 3); s = 7 * math.sin(t * 1.4 + i * 0.6); c.move_to(x, y + 60); c.curve_to(x, y + 20, x + s, y - 10, x + s, y - 40); stroke(c, (0.42, 0.56, 0.24), 8); [(oval(c, x + s + d * 9, y - 48 - 15 * j, 7, 11), fillstroke(c, (0.96, 0.80, 0.34), INK, 3)) for j in range(3) for d in (-1, 1)]
    c.rectangle(226, 1180, 40, 660); fillstroke(c, WOOD, INK, 12); c.save(); c.translate(246, 1190); c.rotate(-0.10 + 0.02 * math.sin(t * 1.5)); oval(c, 0, 20, 170, 40); fillstroke(c, (0.94, 0.80, 0.46), INK, 12); c.move_to(-88, 16); c.curve_to(-84, -110, 84, -110, 88, 16); c.close_path(); fillstroke(c, (0.94, 0.80, 0.46), INK, 12); c.rectangle(-88, -10, 176, 24); c.set_source_rgb(*RED); c.fill(); c.restore()
    if t > a: k = pop(t, a, 0.4); gift(c, 660, 1840, 1.25 * k, ease_out((t - m + 0.2) / 0.3) if t > m - 0.2 else 0) if k > 0.03 else None
    if t > m: u = ease_out((t - m) / 0.7); kidney(c, 660, 1640 - 330 * u, 0.8 + 0.8 * u, t, "happy", True, arms="up", num=5); hearts(c, 660, 1300, t, 8, 380, 340)
    tag(c, "2025", 200, 780, pop(t, t0 + 0.2), 84, WHITE, BLUE, -0.03); tag(c, "THEY SAID YES", 680, 910, pop(t, a + 0.15), 78, WHITE, RED, 0.02)


def s_life(c, ck, lips, t):
    t0 = ck.scene_t[LIFE][0]; m = at(ck, LIFE, 0.56); bg(c, (0.80, 0.93, 0.99), (0.62, 0.82, 0.62)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); [(c.save(), c.translate(400, 1380), c.rotate(i * math.pi / 8 + 0.15 * t), c.move_to(0, 0), c.line_to(-60, -1000), c.line_to(60, -1000), c.close_path(), c.set_source_rgba(1, 1, 0.8, 0.32), c.fill(), c.restore()) for i in range(16)]
    q = clamp((t - m) / 0.5); L = 60 * abs(math.sin(t * 5)) if t > m else 0; man(c, 360, 1820 - L, 3.0, t, "happy", "shocked" if t > m else "wave"); c.save(); c.translate(840, 1820); c.rotate(0.06 * q); rrect(c, -130, -520, 260, 500, 26); fillstroke(c, STEEL, INK, 14); rrect(c, -96, -480, 192, 130, 12); fillstroke(c, INK if t > m else (0.52, 0.90, 0.66), INK, 9); text(c, "OFF" if t > m else "ON", 0, -390, 74, (0.5, 0.5, 0.55) if t > m else INK); [(c.arc(-56 + 56 * i, -290, 20, 0, 7), fillstroke(c, (0.5, 0.5, 0.55) if t > m else (RED, GOLD, GREEN)[i], INK, 7)) for i in range(3)]; c.arc(0, -160, 66, 0, 7); fillstroke(c, WHITE, INK, 10); a = 0 if t > m else t * 4; c.move_to(-46 * math.cos(a), -160 - 46 * math.sin(a)); c.line_to(46 * math.cos(a), -160 + 46 * math.sin(a)); stroke(c, RED, 14); [(c.arc(d * 88, 0, 24, 0, 7), fillstroke(c, INK, INK, 5)) for d in (-1, 1)]; c.restore(); tag(c, "DIALYSIS", 840, 1250, 1, 50, INK, WHITE, 0.02)
    if t < m: c.move_to(430, 1500); c.curve_to(540, 1620, 620, 1380, 720, 1560); stroke(c, INK, 20); c.move_to(430, 1500); c.curve_to(540, 1620, 620, 1380, 720, 1560); stroke(c, RED, 9); tag(c, "NUMBER 5: HIRED", 540, 800, pop(t, t0 + 0.2), 84, INK, GOLD, -0.02)
    else: tag(c, "UNPLUGGED!", 540, 820, pop(t, m), 112, WHITE, GREEN, -0.03); confetti(c, t, 40)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.66); e = ck.times[END][1] + 0.35; bg(c, (0.96, 0.92, 0.84), (0.74, 0.60, 0.48)); cam(c, z=1.03, shake=kick(t, m, 14) + kick(t, e, 26), t=t); c.rectangle(130, 690, 820, 270); fillstroke(c, WOOD, INK, 12); c.rectangle(152, 712, 776, 226); fillstroke(c, (0.20, 0.40, 0.34), INK, 7)
    if t < e:
        text(c, "GROUP PROJECT" if t > m else "TO DO: CLEAN BLOOD", 540, 852, 84 if t > m else 66, WHITE); kidney(c, 180, 1330, 1.15, t, "sleep", False, 1, -0.3, num=1); kidney(c, 900, 1330, 1.15, t, "sleep", False, -1, 0.3, num=2); kidney(c, 170, 1700, 1.2, t, "sick", hat="shades", arms="rest", num=3); kidney(c, 915, 1700, 1.2, t, "sleep", False, -1, arms="rest", num=4); [tag(c, "ZZZ", x, y - 12 * math.sin(t * 3 + x), pop(t, t0 + 0.3) if t < m else 0, 44, INK, WHITE, 0.1) for x, y in ((290, 1190), (800, 1190))]
        kidney(c, 540, 1420, 1.95, t, "proud", True, arms="type", num=None); [(c.save(), c.translate(700 + 40 * math.sin(i * 2), 1270), c.restore()) for i in range(1)]; rrect(c, 300, 1600, 480, 44, 12); fillstroke(c, WOOD, INK, 12); [(c.rectangle(x, 1644, 28, 230), fillstroke(c, WOOD2, INK, 10)) for x in (330, 722)]; c.move_to(440, 1600); c.line_to(420, 1500); c.line_to(660, 1500); c.line_to(640, 1600); c.close_path(); fillstroke(c, STEEL, INK, 11); [(oval(c, 640 + 26 * i, 1290 + (t * 260 + 60 * i) % 130, 8, 13), c.set_source_rgb(0.40, 0.72, 0.96), c.fill()) for i in range(3)]; tag(c, "DOES EVERYTHING", 540, 1110, pop(t, m), 72, INK, GOLD, -0.02)
    else:
        text(c, "GRADE: A+", 540, 858, 130, GOLD); [kidney(c, x, 1500 - 40 * abs(math.sin(t * 7 + i)), 1.35, t, "happy", False, 1 if x < 540 else -1, hat="grad", arms="up", legs=True, num=n) for i, (x, n) in enumerate(((150, 1), (360, 2), (730, 3), (930, 4)))]; kidney(c, 545, 1730, 1.35, t, "sick", True, arms="rest", legs=True); slam(c, "WE DID IT!", 540, 1180, 130, t, e, -0.04); confetti(c, t, 40)


DRAW = [s_hook, s_born, s_gifts, s_where, s_front, s_farmer, s_life, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"blip5": 1.2, "snore": 1.0, "ding1": 0.6, "wahw": 0.9, "giftop": 0.6, "yearz": 0.7, "mystery": 1.0, "tvclick": 0.8, "tick3": 0.25, "plugin": 0.5, "warm": 3.2, "sparkup": 0.9, "poweroff": 0.7, "cheer": 1.0, "typing": 2.2, "fanfare": 1.2}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(FRONT, 0.52); t0 = S(FRONT)
    ev = [(0.10, "blip5"), (A(HOOK, 0.56), "ding1"), (A(HOOK, 0.56) + 0.3, "snore"), (S(BORN) + 0.15, "ding1"), (A(BORN, 0.62), "wahw"), (A(GIFTS, 0.30) - 0.3, "giftop"), (A(GIFTS, 0.56), "ding1"), (A(GIFTS, 0.78), "yearz"), (S(WHERE) + 0.1, "mystery"), (A(WHERE, 0.44), "tvclick"), (A(WHERE, 0.75), "snore"), (m + 0.45, "plugin"), (S(FARMER) + 0.05, "warm"), (A(FARMER, 0.70), "sparkup"), (A(LIFE, 0.56), "poweroff"), (A(LIFE, 0.56) + 0.1, "cheer"), (S(END) + 0.2, "typing"), (e, "fanfare")]
    ev += [(t0 + (m - t0) * (0.18 + 0.27 * i), "tick3") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "blip5": q = t % 0.22; return 0.13 * S(480 * 1.13 ** np.floor(t / 0.22) + 500 * q) * np.exp(-q * 24) * (t < 1.1)
    if kind == "snore": return 0.13 * lo(24) * (0.5 + 0.5 * np.sin(2 * np.pi * 27 * t)) * fade
    if kind == "ding1": return 0.09 * (S(1047) + 0.5 * S(2094)) * np.exp(-t * 7)
    if kind == "wahw": return 0.09 * S(np.where(t < 0.28, 392, np.where(t < 0.54, 349, 311)) + 7 * np.sin(2 * np.pi * 6 * t)) * np.minimum(1, t * 20) * end
    if kind == "giftop": return arp((523, 659, 784, 1047), 0.08, 0.06, 7)
    if kind == "yearz": q = t % 0.055; return 0.08 * S(500 + 500 * t / d) * np.exp(-q * 60) * end
    if kind == "mystery": return arp((330, 415, 494), 0.22, 0.06, 3)
    if kind == "tvclick": return 0.12 * lo(2) * np.exp(-t * 60) + 0.03 * (nz - lo(4)) * fade * 0.6 + 0.03 * S(620) * fade
    if kind == "tick3": return 0.12 * S(760) * np.exp(-t * 30)
    if kind == "plugin": return 0.20 * S(130) * np.exp(-t * 22) + 0.08 * (S(784) + S(1175)) * np.exp(-t * 8) * (t > 0.08)
    if kind == "warm": return 0.026 * sum(S(f + 1.5 * np.sin(2 * np.pi * 4 * t)) for f in (262, 330, 392, 523)) * np.minimum(1, t * 2) * np.minimum(1, (d - t) * 1.5)
    if kind == "sparkup": return arp((784, 988, 1175, 1568, 1976), 0.09, 0.045, 5)
    if kind == "poweroff": return 0.09 * S(620 - 540 * t / d) * fade
    if kind == "cheer": return 0.07 * lo(5) * fade * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) + arp((523, 659, 784), 0.1, 0.04, 4)
    if kind == "typing": q = t % 0.085; return 0.12 * lo(3) * np.exp(-q * 120) * np.minimum(1, (d - t) * 4)
    return arp((523, 523, 523, 698, 880, 1047), 0.11, 0.07, 4)
