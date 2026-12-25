"""174 "The last place he'd look": hand-animated Reel. A cough, a scary scan, and a traffic jam forty years long."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti

# beats (briefs/174_the_last_place_hed_look.json)
HOOK, COUGH, CAMERA, PULL, BIRTH, GROW, FOUND, END = range(8)
SHOTS = [HOOK, COUGH, CAMERA, PULL, BIRTH, GROW, FOUND, END]
ORANGE, ORANGE2, LUNG, LUNG2, FLESH, FLESH2, FLESH3, ROAD, XR, XR2, DENIM, WOOD, WOOD2, STEEL, GREEN, AIR = (1.0, 0.50, 0.12), (0.84, 0.36, 0.06), (0.98, 0.62, 0.66), (0.82, 0.38, 0.46), (0.92, 0.50, 0.52), (0.76, 0.32, 0.38), (0.50, 0.16, 0.24), (0.36, 0.36, 0.42), (0.10, 0.16, 0.28), (0.52, 0.78, 0.94), (0.30, 0.46, 0.74), (0.64, 0.44, 0.30), (0.44, 0.28, 0.19), (0.80, 0.84, 0.88), (0.26, 0.64, 0.42), (0.72, 0.90, 1.0)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ props
def tcone(c, x, y, s, r=0.0, mood="", col=ORANGE, t=0.0):
    """Traffic cone, (x, y) = middle of the base."""
    if s < 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -92, -24, 184, 32, 10); fillstroke(c, col, INK, 11); P = lambda h: 62 - 50 * h; c.move_to(-P(0), -24); c.line_to(-P(1), -200); c.curve_to(-8, -212, 8, -212, P(1), -200); c.line_to(P(0), -24); c.close_path(); fillstroke(c, col, INK, 11)
    for a, b in ((0.20, 0.44), (0.64, 0.82)): c.move_to(-P(a), -24 - 176 * a); c.line_to(-P(b), -24 - 176 * b); c.line_to(P(b), -24 - 176 * b); c.line_to(P(a), -24 - 176 * a); c.close_path(); fillstroke(c, WHITE, INK, 6)
    if mood:
        for d in (-1, 1): c.arc(d * 19, -92, 15, 0, 7); fillstroke(c, WHITE, INK, 5.5); c.arc(d * 19 + 3 * math.sin(t * 2), -90, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "happy": c.new_sub_path(); c.arc(0, -68, 13, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
        else: oval(c, 0, -58, 7, 9); c.set_source_rgb(*INK); c.fill()
    c.restore()


def handyman(c, x, y, s, t, mood="calm", pose="deadpan", face=1, lean=0.0):
    """The 47 year old: flat cap, stubble, dungarees, tool belt. mood: calm | cough | shock | happy | think."""
    b = 1.6 * math.sin(t * 2.2 + 1); c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); [(c.move_to(0, -82 + b), c.line_to(d * 21, 0)) for d in (-1, 1)]; stroke(c, INK, 19); [(c.move_to(0, -82 + b), c.line_to(d * 21, -3)) for d in (-1, 1)]; stroke(c, DENIM, 10); c.translate(0, b); _limbs(c, pose, t, 5.5, "boy"); c.move_to(-21, -172); c.line_to(21, -172); c.line_to(25, -78); c.line_to(-25, -78); c.close_path(); fillstroke(c, (0.96, 0.84, 0.54), INK, 4.5); c.move_to(-16, -138); c.line_to(16, -138); c.line_to(25, -78); c.line_to(-25, -78); c.close_path(); fillstroke(c, DENIM, INK, 4); [(c.move_to(d * 14, -138), c.line_to(d * 16, -172)) for d in (-1, 1)]; stroke(c, DENIM, 6); c.rectangle(-27, -90, 54, 11); fillstroke(c, WOOD2, INK, 3.5); c.rectangle(12, -90, 10, 20); fillstroke(c, STEEL, INK, 3)
    c.arc(0, -206, 29, 0, 7); fillstroke(c, WHITE, INK, 5); c.save(); c.arc(0, -206, 27, 0.02 * math.pi, 0.98 * math.pi); c.clip(); c.rectangle(-30, -200, 60, 30); c.set_source_rgba(0.45, 0.42, 0.42, 0.26); c.fill(); c.restore(); c.arc(0, -212, 30, 1.0 * math.pi, 2.0 * math.pi); c.close_path(); fillstroke(c, (0.50, 0.44, 0.38), INK, 4); c.move_to(14, -214); c.line_to(48, -210); stroke(c, INK, 11); c.move_to(14, -214); c.line_to(46, -210); stroke(c, (0.50, 0.44, 0.38), 5)
    for d in (-1, 1):
        if mood in ("cough", "happy"): c.new_sub_path(); c.arc(d * 11, -200 if mood == "cough" else -201, 6, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.4)
        else: (c.arc(d * 11, -204, 7.5, 0, 7), fillstroke(c, WHITE, INK, 2.5)) if mood == "shock" else None; c.arc(d * 11, -204, 3.4, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood in ("cough", "shock"): oval(c, 0, -188, 7, 8); c.set_source_rgb(*INK); c.fill()
    elif mood == "happy": c.new_sub_path(); c.arc(0, -194, 9, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 3.4)
    else: c.move_to(-8, -188); c.line_to(8, -188 - (3 if mood == "think" else 0)); stroke(c, INK, 3.4)
    c.restore()


def lungs(c, x, y, s, t, col=LUNG, line=INK, mood="", bre=0.03, w=13):
    """Pair of lungs with windpipe; (x, y) = centre."""
    c.save(); c.translate(x, y); c.scale(s * (1 + bre * math.sin(t * 2.6)), s * (1 + bre * math.sin(t * 2.6))); [(c.move_to(0, -300), c.line_to(0, -150), c.curve_to(0, -110, d * 40, -100, d * 86, -60), stroke(c, line, 52)) for d in (-1, 1)]; [(c.move_to(0, -296), c.line_to(0, -150), c.curve_to(0, -110, d * 40, -100, d * 86, -60), stroke(c, col, 28)) for d in (-1, 1)]; [(c.move_to(-14, q), c.line_to(14, q)) for q in range(-280, -150, 26)]; stroke(c, line, 6)
    for d in (-1, 1): c.move_to(d * 46, -120); c.curve_to(d * 70, -240, d * 170, -210, d * 210, -60); c.curve_to(d * 250, 80, d * 246, 200, d * 200, 216); c.curve_to(d * 140, 210, d * 80, 170, d * 52, 130); c.curve_to(d * 36, 60, d * 60, -20, d * 46, -120); c.close_path(); fillstroke(c, col, line, w)
    if mood:
        for d in (-1, 1): [(c.arc(d * 138 + e * 28, 10, 18, 0, 7), fillstroke(c, WHITE, INK, 6), c.arc(d * 138 + e * 28, 12, 7, 0, 7), c.set_source_rgb(*INK), c.fill()) for e in (-1, 1)]; (c.new_sub_path(), c.arc(d * 138, 40 if mood == "happy" else 72, 20, (0.1 if mood == "happy" else 1.1) * math.pi, (0.9 if mood == "happy" else 1.9) * math.pi), stroke(c, INK, 7))
    c.restore()


def tunnel(c, t, col=FLESH):
    """Looking down an airway: pink rings with a road at the bottom."""
    for i, (r, k) in enumerate(((900, 1.0), (720, 0.88), (560, 0.76), (420, 0.62), (300, 0.48), (200, 0.32))): c.save(); c.translate(540, 1180 + 10 * math.sin(t * 2 + i * 0.6)); c.scale(1, 1.12); c.new_path(); [c.line_to((r + 16 * math.sin(j * 0.9 + i)) * math.cos(j * math.pi / 24), (r + 16 * math.cos(j * 1.1 + i)) * math.sin(j * math.pi / 24)) for j in range(48)]; c.close_path(); c.restore(); c.set_source_rgb(*[q * k + 0.10 * (1 - k) for q in col]); c.fill_preserve(); c.set_source_rgba(*FLESH3, 0.55); c.set_line_width(9); c.stroke()


def aircar(c, x, y, s, t, col=AIR, mad=False, face=1):
    """A puff of air that drives."""
    c.save(); c.translate(x, y + 4 * math.sin(t * 12 + x) * mad); c.scale(s * face, s); [(c.arc(a, b, r + 9, 0, 7), c.set_source_rgb(*INK), c.fill()) for a, b, r in ((-54, -46, 38), (0, -72, 48), (52, -48, 38), (0, -34, 40))]; [(c.arc(a, b, r, 0, 7), c.set_source_rgb(*col), c.fill()) for a, b, r in ((-54, -46, 38), (0, -72, 48), (52, -48, 38), (0, -34, 40))]; [(c.arc(q, -2, 19, 0, 7), fillstroke(c, INK, INK, 3), c.arc(q, -2, 7, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for q in (-42, 42)]
    for d in (-1, 1):
        c.arc(16 + d * 17, -62, 12, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(18 + d * 17, -60, 5, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mad: c.move_to(16 + d * 7, -78); c.line_to(16 + d * 30, -86); stroke(c, INK, 6)
    c.new_sub_path(); (c.arc(16, -28, 10, 1.1 * math.pi, 1.9 * math.pi) if mad else c.arc(16, -44, 11, 0.1 * math.pi, 0.9 * math.pi)); stroke(c, INK, 5); c.restore()


def honk(c, x, y, k, s=1.0, r=0.0): tag(c, "HONK!", x, y, k, 52 * s, WHITE, RED, r)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.52); bg(c, XR, XR); cam(c, z=1.02 + 0.05 * ease_inout((t - m) / 0.3), shake=kick(t, 0.05, 12) + kick(t, m, 30), t=t); rrect(c, 70, 690, 940, 1140, 30); fillstroke(c, (0.05, 0.08, 0.16), XR2, 14); c.save(); rrect(c, 78, 698, 924, 1124, 26); c.clip()
    [(c.move_to(540, 830 + 96 * i), c.curve_to(540 + d * 200, 800 + 96 * i, 540 + d * 400, 860 + 96 * i, 540 + d * 420, 960 + 96 * i)) for d in (-1, 1) for i in range(8)]; c.set_source_rgba(0.62, 0.82, 0.96, 0.20); c.set_line_width(26); c.stroke(); lungs(c, 540, 1300, 1.62, t, (0.16, 0.28, 0.44), XR2, "", 0.02, 9); c.restore(); x, y = 762, 1440
    if t < m:
        rr = random.Random(3); c.new_path(); [c.line_to(x + (86 + 22 * rr.random() + 5 * math.sin(t * 9 + i)) * math.cos(i * math.pi / 9), y + (86 + 22 * rr.random() + 5 * math.sin(t * 9 + i)) * math.sin(i * math.pi / 9)) for i in range(18)]; c.close_path(); c.set_source_rgba(0.92, 0.96, 1, 0.88); c.fill(); R = 170 + 24 * math.sin(t * 9); c.arc(x, y, R, 0, 7); c.set_source_rgb(*RED); c.set_line_width(16); c.stroke(); [(c.move_to(x + R * math.cos(a), y + R * math.sin(a)), c.line_to(x + (R + 50) * math.cos(a), y + (R + 50) * math.sin(a))) for a in (0, 1.571, 3.142, 4.712)]; c.stroke(); tag(c, "OH NO.", 330, 830, pop(t, 0.15), 108, WHITE, RED, -0.05)
    else: burst(c, x, y, (t - m) / 0.5, 150, 380, 18, GOLD, 16); k = pop(t, m, 0.3); tcone(c, x - 20, y + 140, 1.75 * k, 0.05 * math.sin(t * 5), "happy", ORANGE, t); tag(c, "OH. HELLO.", 380, 830, pop(t, m + 0.15), 104, INK, GOLD, -0.04)


def s_cough(c, ck, lips, t):
    t0 = ck.scene_t[COUGH][0]; m = at(ck, COUGH, 0.62)
    if t < m:
        T = (t - t0) % 0.85; j = math.exp(-T * 9); bg(c, (0.94, 0.90, 0.82), (0.74, 0.64, 0.54)); cam(c, z=1.03, shake=22 * j, t=t); handyman(c, 420, 1810, 3.0, t, "cough", "think", 1, 0.16 * j); [(c.arc(620 + (60 + 330 * T) * 1, 1190 + 50 * q + 60 * T * q, 26 + 34 * T, 0, 7), c.set_source_rgba(0.72, 0.76, 0.62, 0.8 * (1 - T / 0.85)), c.fill()) for q in (-1, 0, 1)]; tag(c, "COUGH!", 780, 1010, ease_back(clamp(T / 0.14)), 92, WHITE, RED, 0.07); n = 1 + int(11 * clamp((t - t0 - 0.2) / (m - t0 - 0.5))); c.save(); c.translate(290, 860); c.rotate(-0.04); rrect(c, -190, -150, 380, 300, 22); fillstroke(c, WHITE, INK, 13); rrect(c, -190, -150, 380, 90, 22); fillstroke(c, BLUE, INK, 13); text(c, "COUGHING", 0, -86, 60, WHITE); text(c, f"MONTH {n + 1 if n > 10 else n}", 0, 56, 64, INK); c.restore(); tag(c, "AGE 47", 800, 1700, pop(t, t0 + 0.2), 70, INK, GOLD, 0.03)
    else:
        bg(c, (0.86, 0.93, 0.95), (0.62, 0.75, 0.80)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); rrect(c, 420, 700, 580, 760, 24); fillstroke(c, (0.05, 0.08, 0.16), INK, 15); lungs(c, 710, 1120, 1.02, t, (0.16, 0.28, 0.44), XR2, "", 0.02, 8); c.arc(850, 1210, 52, 0, 7); c.set_source_rgba(0.94, 0.97, 1, 0.9); c.fill(); text(c, "?", 850, 1238, 82, RED); character(c, "doc", 230, 1820, 2.7, "point" if t < m + 0.8 else "think", t, 1, t % 3 < 0.1); handyman(c, 800, 1880, 1.75, t, "shock", "deadpan", -1); tag(c, "WHAT IS THAT?", 330, 830, 0, 60)


def s_camera(c, ck, lips, t):
    t0 = ck.scene_t[CAMERA][0]; m = at(ck, CAMERA, 0.60); q = (t - t0) / (m - t0); bg(c, FLESH3, FLESH3); cam(c, z=1.03 + 0.12 * clamp(q), shake=kick(t, m, 22), t=t); tunnel(c, t); [(c.save(), c.translate(540, 1200), (lambda k: (c.scale(0.2 + 1.6 * k, 0.2 + 1.8 * k), c.arc(0, 0, 420, 0, 7), c.set_source_rgba(1, 0.8, 0.8, 0.35 * k * (1 - k) * 4), c.set_line_width(16), c.stroke()))((t * 0.9 + i / 3) % 1), c.restore()) for i in range(3)] if t < m else None
    if t > m - 0.4: k = ease_out((t - m + 0.4) / 0.5); tcone(c, 540, 1330, 0.25 + 1.45 * k, 0.12 * math.sin(t * 3), "shock" if t < m + 0.5 else "happy", ORANGE, t); c.move_to(300, 1330); c.curve_to(420, 1370, 660, 1370, 780, 1330); stroke(c, FLESH2, 34 * k)
    c.new_path(); c.rectangle(-300, -300, 1700, 2600); c.new_sub_path(); c.arc(540, 1190, 500, 0, 2 * math.pi); c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(0.07, 0.07, 0.11); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.arc(540, 1190, 500, 0, 7); stroke(c, INK, 20); c.arc(90, 700, 18, 0, 7); c.set_source_rgba(*RED, 1 if t % 0.8 < 0.5 else 0.15); c.fill(); text(c, "LUNG CAM", 245, 718, 46, WHITE)
    if t > m: tag(c, "WHY IS IT ORANGE?", 540, 1695, pop(t, m + 0.15), 84, INK, GOLD, -0.02)
    else: tag(c, "GOING DOWN...", 540, 1770, pop(t, t0 + 0.2), 78, WHITE, BLUE, 0.02)


def s_pull(c, ck, lips, t):
    t0 = ck.scene_t[PULL][0]; m = at(ck, PULL, 0.30); bg(c, (0.80, 0.94, 0.92), (0.56, 0.78, 0.76)); k = ease_out((t - m) / 0.35) if t > m else 0; cam(c, z=1.03, shake=(5 if t < m else 0) + kick(t, m, 30), t=t)
    if t > m: [(c.save(), c.translate(560, 1160), c.rotate(i * math.pi / 8 + 0.3 * t), c.move_to(0, 0), c.line_to(-70, -1300), c.line_to(70, -1300), c.close_path(), c.set_source_rgba(1, 0.92, 0.5, 0.40), c.fill(), c.restore()) for i in range(16)]
    character(c, "doc", 220, 1820, 2.7, "deadpan" if t < m else "shocked", t, 1, False); handyman(c, 870, 1820, 2.7, t, "cough" if t < m else "shock", "deadpan" if t < m else "shocked", -1); X, Y = (846 - 286 * k, 1308 - 78 * k); P = (290, 1390)
    c.move_to(*P); c.curve_to(420, 1390 - 200 * k, X - 100, Y - 120, X, Y - 250 * k); stroke(c, INK, 18); c.move_to(*P); c.curve_to(420, 1390 - 200 * k, X - 100, Y - 120, X, Y - 250 * k); stroke(c, STEEL, 8)
    if t > m: tcone(c, X, Y + 90, 1.7 * k, 0.14 * math.sin(t * 4) * math.exp(-(t - m)), "happy", ORANGE, t); burst(c, X, Y - 60, (t - m) / 0.5, 190, 420, 18, ORANGE, 16); tag(c, "ONE TRAFFIC CONE", 540, 770, pop(t, m + 0.1), 86, WHITE, RED, -0.02); d = pop(t, at(ck, PULL, 0.62)); (c.save(), c.translate(560, 1520), SC(c, d), c.move_to(-150, 0), c.line_to(150, 0), [(c.move_to(q * 150, -26), c.line_to(q * 150, 26)) for q in (-1, 1)], stroke(c, INK, 10), c.restore(), tag(c, "ABOUT 1 CM", 560, 1600, d, 60, INK, WHITE)) if d else None
    else: tag(c, "GOT IT... GOT IT...", 540, 800, pop(t, t0 + 0.1), 80, INK, WHITE, 0.02)


def s_birth(c, ck, lips, t):
    t0 = ck.scene_t[BIRTH][0]; a, m = at(ck, BIRTH, 0.20), at(ck, BIRTH, 0.62)
    if t < a: bg(c, (0.90, 0.90, 0.98), (0.70, 0.70, 0.84)); cam(c, z=1.03, t=t); handyman(c, 340, 1810, 3.0, t, "think", "think"); [(c.arc(x, y, r, 0, 7), fillstroke(c, WHITE, INK, 8)) for x, y, r in ((520, 1100, 20), (580, 1030, 32))]; c.save(); c.translate(740, 850); c.scale(1.35, 0.9); c.arc(0, 0, 170, 0, 7); c.restore(); fillstroke(c, WHITE, INK, 12); tcone(c, 740, 930, 0.85, 0, "", ORANGE); return
    bg(c, (0.99, 0.88, 0.66), (0.80, 0.58, 0.40)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 18), t=t); [(c.move_to(90 + 150 * i, 700 + 26 * (i % 2)), c.line_to(150 + 150 * i, 700 + 26 * (i % 2)), c.line_to(120 + 150 * i, 770 + 26 * (i % 2)), c.close_path(), fillstroke(c, (RED, BLUE, GREEN, PINK)[i % 4], INK, 7)) for i in range(7)]; [(c.move_to(x, 1240), c.curve_to(x + 14, 1160, x - 14, 1120, x, 1060), stroke(c, INK, 6), oval(c, x + 6 * math.sin(t * 2 + x), 980, 66, 80), fillstroke(c, col, INK, 10)) for x, col in ((130, RED), (950, BLUE))]
    character(c, "boy", 400, 1730, 2.35, "wave" if t < m else "think", t, 1, t % 3 < 0.1); c.save(); c.translate(400, 1730 - 2.35 * 240); c.rotate(0.12); c.move_to(-46, 0); c.line_to(0, -120); c.line_to(46, 0); c.close_path(); fillstroke(c, PINK, INK, 10); c.arc(0, -124, 17, 0, 7); fillstroke(c, GOLD, INK, 7); c.restore(); rrect(c, 60, 1560, 960, 50, 14); fillstroke(c, WOOD, INK, 13); [(c.rectangle(x, 1610, 40, 300), fillstroke(c, WOOD2, INK, 10)) for x in (110, 930)]
    c.save(); c.translate(800, 1556); rrect(c, -130, -130, 260, 130, 14); fillstroke(c, WHITE, INK, 11); c.rectangle(-130, -78, 260, 24); c.set_source_rgb(*PINK); c.fill(); c.rectangle(-26, -226, 20, 96); c.move_to(20, -226); c.line_to(76, -226); c.line_to(44, -132); c.set_source_rgb(*INK); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path(); c.move_to(-34, -224); c.line_to(34, -224); c.line_to(-6, -136); stroke(c, INK, 34); c.move_to(-34, -224); c.line_to(34, -224); c.line_to(-6, -136); stroke(c, GOLD, 18); f = 4 * math.sin(t * 17); oval(c, 0, -262 + f, 12, 22); fillstroke(c, ORANGE, INK, 5); c.restore()
    c.save(); c.translate(600, 1556); [(rrect(c, q, -44, 62, 34, 8), fillstroke(c, col, INK, 7), [(c.arc(q + 14 + 34 * i, -8, 9, 0, 7), c.set_source_rgb(*INK), c.fill()) for i in (0, 1)]) for q, col in ((-60, RED), (24, BLUE))]; c.restore(); q = clamp((t - m) / 0.5)
    if q < 1: tcone(c, 500 - 60 * q, 1550 - 250 * math.sin(math.pi * 0.5 * q) - 40 * q, 0.42 * (1 - 0.7 * q), 5 * q, "", ORANGE)
    else: puff(c, 440, 1255, (t - m - 0.5) / 0.6, 0.7, 7, 2); tag(c, "*GASP*", 660, 1130, pop(t, m + 0.5), 88, WHITE, RED, 0.06)
    tag(c, "7TH BIRTHDAY", 540, 880, pop(t, a + 0.15), 88, INK, WHITE, -0.02); tag(c, "40 YEARS EARLIER", 540, 1810, pop(t, m + 0.75), 76, INK, GOLD, 0.02)


def s_grow(c, ck, lips, t):
    t0 = ck.scene_t[GROW][0]; m = at(ck, GROW, 0.40); T = t - t0; g = ease_inout((t - m) / 1.3); bg(c, FLESH, FLESH); cam(c, z=1.03, shake=3 if t < m else kick(t, m, 12), t=t); [(c.move_to(-60, 700 + 120 * i), c.curve_to(300, 660 + 120 * i + 12 * math.sin(t * 2 + i), 700, 760 + 120 * i, 1140, 700 + 120 * i)) for i in range(4)]; c.set_source_rgba(*FLESH2, 0.5); c.set_line_width(20); c.stroke()
    w = 150 * g; c.move_to(-80, 1230); c.curve_to(250, 1230, 330, 1230 - w, 540, 1230 - w); c.curve_to(750, 1230 - w, 830, 1230, 1160, 1230); c.line_to(1160, 1700); c.curve_to(830, 1700, 750, 1700 + w * 0.8, 540, 1700 + w * 0.8); c.curve_to(330, 1700 + w * 0.8, 250, 1700, -80, 1700); c.close_path(); fillstroke(c, ROAD, FLESH3, 34); c.set_dash([56, 44]); c.move_to(-60, 1465); c.line_to(1140, 1465); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); c.set_dash([])
    tcone(c, 540, 1560, 1.15, 0.03 * math.sin(t * 6), "happy" if t > m else "shock", ORANGE, t)
    if t < m: [aircar(c, 330 - 205 * i, 1430 + 190 * (i % 2), 0.95, t, AIR, True) for i in range(3)]; [honk(c, x, y, pop((T * 1.6 + o) % 1, 0.0, 0.2) if T > 0.2 else 0, 1.0, r) for x, y, o, r in ((210, 1190, 0, -0.08), (420, 1090, 0.45, 0.06))]; tag(c, "40-YEAR TRAFFIC JAM?", 540, 830, pop(t, t0 + 0.2), 72, INK, GOLD, -0.02)
    else:
        for i in range(6): u = ((t - m) * 0.42 + i / 6) % 1; x = -120 + 1320 * u; up = i % 2 == 0; dy = 150 * g * math.exp(-((x - 540) / 210) ** 2); aircar(c, x, (1370 - dy) if up else (1670 + dy * 0.85), 0.72, t, AIR)
        tag(c, "DETOUR", 540, 830, pop(t, m), 110, WHITE, GREEN, -0.02); tag(c, "A YOUNG AIRWAY CAN ADAPT", 540, 1000, pop(t, m + 0.35), 56, INK, WHITE, 0.01)


def s_found(c, ck, lips, t):
    t0 = ck.scene_t[FOUND][0]; m = at(ck, FOUND, 0.40); bg(c, (0.99, 0.92, 0.78), (0.84, 0.68, 0.50)); cam(c, z=1.03, shake=kick(t, m + 0.2, 22), t=t)
    if t < m: lungs(c, 540, 1360, 1.75, t, LUNG, INK, "happy", 0.05); tag(c, "4 MONTHS LATER", 540, 780, pop(t, t0 + 0.15), 78, INK, WHITE, -0.02); tag(c, "COUGH: NEARLY GONE", 540, 1800, pop(t, t0 + 0.45), 70, WHITE, GREEN, 0.02); return
    c.save(); c.translate(400, 1190); c.rotate(-0.03); rrect(c, -290, -480, 580, 900, 14); fillstroke(c, PAPER, INK, 13); c.arc(0, -446, 15, 0, 7); fillstroke(c, RED, INK, 6); text(c, "LOST", 0, -320, 150, RED); tcone(c, 0, 10, 1.25, 0, "", ORANGE); text(c, "MY FAVORITE CONE", 0, 120, 52, INK); text(c, "LAST SEEN: BIRTHDAY", 0, 190, 45, INK); text(c, "CHECKED: SOFA, CAR,", 0, 280, 45, (0.45, 0.42, 0.40)); text(c, "GARDEN, DOG", 0, 336, 45, (0.45, 0.42, 0.40)); c.restore(); slam(c, "FOUND: LUNG", 420, 1120, 108, t, m + 0.2, -0.12, GREEN)
    handyman(c, 850, 1830, 2.5, t, "happy", "wave", -1); tcone(c, 760, 1815, 0.8, 0.04 * math.sin(t * 4), "happy", ORANGE, t); hearts_(c, 780, 1500, t)


def hearts_(c, x, y, t):
    for i in range(5): k = (t * 0.6 + i / 5) % 1; s = 0.5 + 0.4 * k; c.save(); c.translate(x + 60 * math.sin(i * 2.2 + k * 3), y - 240 * k); c.scale(s, s); c.move_to(0, 26); c.curve_to(-46, -8, -26, -40, 0, -16); c.curve_to(26, -40, 46, -8, 0, 26); c.close_path(); c.set_source_rgba(*RED, 1 - k); c.fill(); c.restore()


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a, m = at(ck, END, 0.40), at(ck, END, 0.68); e = ck.times[END][1] + 0.35; bg(c, (0.86, 0.94, 0.99), (0.66, 0.78, 0.88)); T = (t - a) % 0.8 if t > a else 9; j = math.exp(-T * 9) if a < t < e else 0; cam(c, z=1.03, shake=14 * j + kick(t, m, 12) + kick(t, e, 30), t=t); character(c, "girl", 800, 1810, 2.7, "deadpan" if t < a else "shocked" if t > e else "think", t, -1, t % 3 < 0.1); c.save(); c.translate(320, 1810); c.rotate(0.15 * j); character(c, "boy", 0, 0, 1.9, "deadpan" if t < a else "think" if t < e else "shocked", t, 1, j > 0.3); c.restore()
    [(c.save(), c.translate(x, 1790), rrect(c, -44, -44, 88, 40, 10), fillstroke(c, col, INK, 8), [(c.arc(q, -4, 11, 0, 7), c.set_source_rgb(*INK), c.fill()) for q in (-22, 22)], c.restore()) for x, col in ((130, RED), (520, GREEN))]; rrect(c, 566, 1746, 72, 46, 8); c.set_dash([12, 9]); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.set_dash([]); text(c, "?", 602, 1785, 40, RED)
    if t < a: tag(c, "ONE TOY MISSING", 540, 800, pop(t, t0 + 0.2), 82, INK, GOLD, -0.02)
    elif t < e: tag(c, "COUGH!", 400, 1230, ease_back(clamp(T / 0.12)), 72, WHITE, RED, 0.06); tag(c, "GET IT CHECKED", 540, 800, pop(t, m) if t > m else 0, 96, WHITE, GREEN, -0.02)
    else: slam(c, "BEEP BEEP!", 500, 860, 150, t, e, -0.04); [(c.new_sub_path(), c.arc(320, 1430, 80 + 60 * i + 60 * ((t * 2) % 1), -0.9, 0.5), c.set_source_rgba(*ORANGE, 0.9 - 0.25 * i), c.set_line_width(14), c.stroke()) for i in range(3)]


DRAW = [s_hook, s_cough, s_camera, s_pull, s_birth, s_grow, s_found, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"beepmon": 1.4, "tada": 1.0, "coughh": 0.45, "scan": 0.8, "divee": 1.4, "plop": 0.35, "squeez": 0.9, "popout": 0.5, "bdayt": 1.9, "gulpp": 0.45, "honks": 1.8, "drive": 1.8, "relief": 1.1, "stampf": 0.4, "beepbeep": 0.8, "dun": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(COUGH, 0.62)
    ev = [(0.05, "beepmon"), (A(HOOK, 0.52), "tada"), (m, "scan"), (m + 0.1, "dun"), (S(CAMERA) + 0.1, "divee"), (A(CAMERA, 0.60), "plop"), (S(PULL) + 0.05, "squeez"), (A(PULL, 0.30), "popout"), (A(PULL, 0.30) + 0.05, "tada"), (A(BIRTH, 0.20), "bdayt"), (A(BIRTH, 0.62) + 0.45, "gulpp"), (S(GROW) + 0.15, "honks"), (A(GROW, 0.40), "drive"), (S(FOUND) + 0.1, "relief"), (A(FOUND, 0.40) + 0.2, "stampf"), (e, "beepbeep")]
    t = S(COUGH)
    while t < m - 0.2: ev.append((t + 0.02, "coughh")); t += 0.85
    t = A(END, 0.40)
    while t < e - 0.3: ev.append((t, "coughh")); t += 0.8
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "beepmon": q = t % 0.7; return 0.08 * S(960) * (q < 0.13)
    if kind == "tada": return arp((523, 659, 784, 1047), 0.07, 0.065, 4)
    if kind == "coughh": return 0.26 * (lo(7) + 0.3 * lo(2)) * (np.exp(-t * 26) + 0.7 * (t > 0.16) * np.exp(-np.maximum(0, t - 0.16) * 24)) + 0.09 * S(190 - 120 * t) * np.exp(-t * 16)
    if kind == "scan": return 0.06 * S(300 + 900 * t / d) * fade
    if kind == "dun": return 0.12 * (S(110) + S(131) + 0.5 * S(220)) * np.exp(-t * 4) * np.minimum(1, t * 40)
    if kind == "divee": return 0.08 * S(700 - 480 * t / d + 24 * np.sin(2 * np.pi * 8 * t)) * fade + 0.05 * lo(16) * fade
    if kind == "plop": return 0.17 * S(280 + 900 * t) * np.exp(-t * 14)
    if kind == "squeez": return 0.07 * S(420 + 260 * np.sin(2 * np.pi * 5 * t) + 300 * t / d) * fade
    if kind == "popout": return 0.24 * S(260 + 1900 * t) * np.exp(-t * 17) + 0.09 * lo(4) * np.exp(-t * 30)
    if kind == "bdayt": return arp((659, 784, 659, 880, 1047, 988), 0.24, 0.05, 5)
    if kind == "gulpp": return 0.18 * S(340 - 420 * t) * np.exp(-((t - 0.1) * 11) ** 2) + 0.15 * S(190 + 260 * t) * np.exp(-((t - 0.28) * 14) ** 2)
    if kind == "honks": return 0.05 * sum(np.sign(S(f)) * 0.5 * ((t % p) > a) * ((t % p) < b) for f, p, a, b in ((392, 0.6, 0.0, 0.16), (330, 0.8, 0.3, 0.5), (494, 0.95, 0.55, 0.72))) * end
    if kind == "drive": return 0.10 * lo(22) * fade + 0.035 * S(180 + 220 * t / d) * fade
    if kind == "relief": return 0.09 * (nz - lo(9)) * fade * np.exp(-t * 1.2) * 0.6 + arp((392, 494, 587), 0.15, 0.04, 3)
    if kind == "stampf": return 0.24 * S(105) * np.exp(-t * 20) + 0.09 * lo(5) * np.exp(-t * 36)
    return 0.09 * (np.sign(S(523)) + np.sign(S(659))) * 0.4 * ((t < 0.2) | ((t > 0.32) & (t < 0.6)))
