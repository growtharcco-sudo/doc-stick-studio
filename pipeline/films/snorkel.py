"""166 "Breathing out of the wrong end": hand-animated Reel. Rear snorkels, fish hats and 27 very brave men."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.smoke import censor
from films.octoheart import confetti

# beats (briefs/166_breathing_out_the_wrong_end.json)
HOOK, WILD, PIG, UP, PRIZE, MEN, SAFE, NOSE = range(8)
SHOTS = [HOOK, WILD, PIG, UP, PRIZE, MEN, SAFE, NOSE]
PORK, PORK2, WATER, WATER2, SHELL, TURT, LOACH, GREEN, TILE, O2 = (1.0, 0.74, 0.78), (0.94, 0.54, 0.62), (0.56, 0.82, 0.94), (0.28, 0.56, 0.76), (0.48, 0.36, 0.24), (0.52, 0.72, 0.42), (0.86, 0.68, 0.36), (0.26, 0.62, 0.40), (0.86, 0.95, 0.95), (0.42, 0.72, 0.98)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def tube(c, pts, w=17, col=RED):
    """A snorkel through points; last point gets the open end."""
    for cl, w_ in ((INK, w + 13), (col, w)):
        c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); stroke(c, cl, w_)
    x, y = pts[3]; rrect(c, x - w * 0.95, y - 16, w * 1.9, 32, 8); fillstroke(c, GOLD, INK, 6)


def bubbles(c, x, y, t, n=5, L=150, s=1.0, col=WHITE, dy=-1):
    for i in range(n): v = (t * 0.8 + i / n) % 1; c.arc(x + 18 * math.sin(t * 3 + i * 2) * v, y + dy * L * v, (6 + 13 * v) * s, 0, 7); c.set_source_rgba(*col, 0.75 * (1 - v)); c.fill_preserve(); c.set_source_rgba(*INK, 1 - v); c.set_line_width(5); c.stroke()


def pig(c, x, y, s, t, mood="happy", face=1, snork=False, r=0.0, k=1.0):
    """Side view, facing right. (x, y) = feet."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s); b = 3 * math.sin(t * 3)
    for d in (-96, -46, 52, 100): c.rectangle(d - 17, -64, 34, 60); fillstroke(c, PORK2 if d in (-46, 100) else PORK, INK, 9); c.rectangle(d - 17, -16, 34, 14); fillstroke(c, (0.42, 0.28, 0.30), INK, 5)
    c.translate(0, b)
    if snork: tube(c, [(-158, -140), (-240, -110), (-260, -200), (-250, -330 * k)], 19)
    else: c.move_to(-150, -150); c.curve_to(-186, -166, -196, -126, -172, -128); c.curve_to(-152, -130, -164, -166, -196, -160); stroke(c, INK, 17); c.move_to(-150, -150); c.curve_to(-186, -166, -196, -126, -172, -128); c.curve_to(-152, -130, -164, -166, -196, -160); stroke(c, PORK2, 7)
    c.save(); c.translate(-10, -140); c.scale(1.5, 1); c.arc(0, 0, 102, 0, 7); c.restore(); fillstroke(c, PORK, INK, 10); hx, hy = 138, -182; c.arc(hx, hy, 78, 0, 7); fillstroke(c, PORK, INK, 10)
    for d in (-1, 1): c.move_to(hx + d * 24 - 22, hy - 62); c.line_to(hx + d * 40 + 2, hy - 118); c.line_to(hx + d * 24 + 26, hy - 60); c.close_path(); fillstroke(c, PORK2, INK, 8)
    oval(c, hx + 50, hy + 16, 40, 31); fillstroke(c, PORK2, INK, 8); [(oval(c, hx + 40 + 22 * i, hy + 15, 6, 10), c.set_source_rgb(*INK), c.fill()) for i in (0, 1)]
    for ex in (hx - 4, hx + 40):
        if mood == "happy": c.arc(ex, hy - 18, 12, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 6)
        elif mood == "dizzy": [(c.move_to(ex - 9, hy - 24 - 8 * q), c.line_to(ex + 9, hy - 24 + 8 * q)) for q in (-1, 1)]; stroke(c, INK, 6)
        else: c.arc(ex, hy - 24, 17, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(ex + (5 if mood == "side" else 0) * -1, hy - 23, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood in ("happy", "side"): c.arc(hx + 22, hy + 38, 20, 0.15 * math.pi, 0.7 * math.pi); stroke(c, INK, 6)
    c.restore()


def turtle2(c, x, y, s, t, face=1, snork=1.0):
    """Side view facing right, snorkel at the back. (x, y) = belly."""
    c.save(); c.translate(x, y); c.scale(s * face, s); w = 0.25 * math.sin(t * 3)
    for d, q in ((-90, w), (80, -w)): c.save(); c.translate(d, -10); c.rotate(q); oval(c, 0, 24, 26, 46); fillstroke(c, TURT, INK, 9); c.restore()
    if snork: tube(c, [(-140, -34), (-210, -20), (-222, -120), (-214, -300 * snork)], 17)
    c.move_to(110, -50); c.curve_to(150, -60, 160, -80, 176, -86); stroke(c, INK, 58); c.move_to(110, -50); c.curve_to(150, -60, 160, -80, 176, -86); stroke(c, TURT, 40); c.arc(196, -96, 46, 0, 7); fillstroke(c, TURT, INK, 9)
    c.move_to(-152, -8); c.curve_to(-150, -190, 140, -190, 146, -8); c.close_path(); fillstroke(c, SHELL, INK, 11); [(oval(c, q, -72 + 14 * abs(q) / 60, 27, 31), fillstroke(c, (0.62, 0.48, 0.32), INK, 6)) for q in (-70, 0, 70)]; rrect(c, -160, -22, 314, 28, 13); fillstroke(c, (0.88, 0.76, 0.52), INK, 9)
    c.arc(208, -104, 7, 0, 7) if t % 3 > 0.12 else rrect(c, 200, -106, 16, 4, 2); c.set_source_rgb(*INK); c.fill(); c.arc(206, -88, 18, 0.15 * math.pi, 0.7 * math.pi); stroke(c, INK, 6); c.restore()


def loach(c, x, y, s, t, face=1, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s); f = lambda q: 16 * math.sin(t * 6 - q * 0.02)
    P = [(-200 + 20 * i, f(-200 + 20 * i)) for i in range(20)]; c.move_to(P[0][0] - 46, P[0][1] - 42); c.line_to(*P[0]); c.line_to(P[0][0] - 46, P[0][1] + 42); c.curve_to(P[0][0] - 28, P[0][1] + 10, P[0][0] - 28, P[0][1] - 10, P[0][0] - 46, P[0][1] - 42); c.close_path(); fillstroke(c, LOACH, INK, 8)
    for col, w_ in ((INK, 76), (LOACH, 56)): c.move_to(*P[1]); [c.line_to(*p) for p in P[2:]]; stroke(c, col, w_)
    [(oval(c, *P[i], 11, 15), c.set_source_rgb(0.60, 0.42, 0.20), c.fill()) for i in range(3, 15, 2)]; hx, hy = P[-1]; [(c.move_to(hx + 34, hy + 8), c.curve_to(hx + 60, hy + 10 * q, hx + 66, hy + 26 * q, hx + 74, hy + 30 * q)) for q in (0.2, 1, 1.9)]; stroke(c, INK, 6); c.arc(hx + 4, hy - 10, 13, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(hx + 7, hy - 9, 5, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(hx + 18, hy + 4, 12, 0.1 * math.pi, 0.8 * math.pi); stroke(c, INK, 5); c.restore()


def fishhat(c, x, y, s, t, face=1):
    """(x, y) = top of a head."""
    c.save(); c.translate(x, y); c.scale(s * face, s); rrect(c, -34, -16, 68, 20, 9); fillstroke(c, LOACH, INK, 5); c.restore(); loach(c, x - 4 * s * face, y - 22 * s, 0.27 * s, t, face)


def nurse(c, x, y, s, t, pose="point", face=1):
    b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); [(c.move_to(0, -82 + b), c.line_to(d * 22, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5); c.translate(0, b); c.move_to(0, -182); c.line_to(0, -150); stroke(c, INK, 5.5); _limbs(c, pose, t, 5.5, "boy"); c.arc(0, -210, 28, 0, 7); fillstroke(c, WHITE, INK, 5.5); [(c.arc(d * 11, -208, 3.4, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.arc(0, -198, 9, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 3); c.move_to(-20, -176); c.line_to(20, -176); c.line_to(33, -60); c.line_to(-33, -60); c.close_path(); fillstroke(c, WHITE, INK, 4.5); c.move_to(0, -176); c.line_to(0, -60); stroke(c, INK, 3); [(c.arc(d * 11, -209, 9.5, 0, 7), stroke(c, INK, 3)) for d in (-1, 1)]; c.arc(0, -218, 29, 0.98 * math.pi, 2.02 * math.pi); c.curve_to(14, -232, -8, -224, -29, -218); c.close_path(); fillstroke(c, (0.22, 0.20, 0.22), INK, 4); c.restore()


_W = TILE


def drip(c, x, y, s, t, lab="O2"):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 60); c.line_to(0, 560); stroke(c, INK, 15); c.move_to(-60, 0); c.line_to(60, 0); stroke(c, INK, 12); rrect(c, -78, 6, 156, 210, 26); fillstroke(c, WHITE, INK, 11); c.save(); rrect(c, -72, 12, 144, 198, 22); c.clip(); c.rectangle(-80, 66 + 5 * math.sin(t * 4), 160, 200); c.set_source_rgb(*O2); c.fill(); bubbles(c, -20, 200, t, 4, 120, 0.8); c.restore(); text(c, lab, 0, 150, 84, WHITE, outline=0); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m, y_ = at(ck, HOOK, 0.62), at(ck, HOOK, 0.86); k = ease_back((t - m) / 0.35) if t > m else 0; bg(c, (0.82, 0.92, 0.98), (0.62, 0.78, 0.50)); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 12) + kick(t, m, 26), t=t)
    pig(c, 575, 1800, 1.88, t, "side" if t < m else "happy", 1, k > 0.02, 0, max(0.05, k)); (bubbles(c, 575 - 250 * 1.88, 1800 - 330 * 1.88 - 20, t, 5, 190, 1.7, O2) if t > m + 0.3 else None); (burst(c, 105, 1180, (t - m) / 0.4, 90, 230, 12, RED, 13))
    if t > m: tag(c, "AHHH.", 830, 1040, ease_back((t - m - 0.2) / 0.25) if t > m + 0.2 else 0, 92, WHITE, RED, 0.06)
    else: tag(c, "NOSE? OPTIONAL.", 600, 860, ease_back((t - 0.45) / 0.3) if t > 0.45 else 0, 84, INK, GOLD, -0.02)
    if t > y_: tag(c, "NOT A JOKE", 560, 830, ease_back((t - y_) / 0.25), 92, INK, WHITE, -0.03)


def s_wild(c, ck, lips, t):
    t0 = ck.scene_t[WILD][0]; m = at(ck, WILD, 0.42); wl = 1040; bg(c, (0.88, 0.94, 1.0), WATER2, False); cam(c, z=1.03, shake=kick(t, m, 12), t=t); r = random.Random(4); [(c.arc((r.uniform(0, 1080) + 26 * math.sin(t + i)), 640 + (r.uniform(0, 1) * 420 + 70 * t) % 400, 8, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for i in range(26)]
    c.rectangle(-80, wl, 1240, 1500); c.set_source_rgb(*WATER); c.fill(); c.rectangle(-80, 1640, 1240, 900); fillstroke(c, (0.62, 0.50, 0.36), INK, 10); [(rrect(c, 40 + 260 * i, wl - 22, 210, 44, 16), fillstroke(c, WHITE, INK, 9)) for i in range(4)]; c.move_to(-80, wl); c.line_to(1160, wl); stroke(c, INK, 8)
    turtle2(c, 560, 1400 + 12 * math.sin(t * 2), 1.45, t, 1, 0.98); bubbles(c, 560 - 214 * 1.45, 1400 - 300 * 1.45 - 20, t, 4, 120, 1.3, WHITE); tag(c, "ALL WINTER", 560, 830, ease_back((t - t0 - 0.35) / 0.28) if t0 + 0.35 < t else 0, 84, INK, GOLD, -0.02)
    if t > m: q = ease_out((t - m) / 0.6); loach(c, 1500 - 900 * q, 1740, 1.25, t, -1); tag(c, "THE LOACH", 560, 1600, ease_back((t - m - 0.4) / 0.25) if t > m + 0.4 else 0, 66, WHITE, RED, 0.02); bubbles(c, 900, 1720, t, 5, 150, 1.0, WHITE)


def s_pig(c, ck, lips, t):
    t0 = ck.scene_t[PIG][0]; a, m = at(ck, PIG, 0.44), at(ck, PIG, 0.86); bg(c, TILE, (0.62, 0.80, 0.80)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 22), t=t); nurse(c, 180, 1810, 2.5, t, "think" if t < a else "point"); pig(c, 720, 1800, 1.35, t, "happy" if t < m else "shock", 1)
    if t < a: speech(c, 520, 900, "WHAT ABOUT PIGS?", ease_back((t - t0 - 0.5) / 0.28) if t > t0 + 0.5 else 0, (-260, 220), 72)
    else:
        k = ease_back((t - a) / 0.3); c.save(); c.translate(430, 900); SC(c, k); drip(c, 0, 0, 1.25, t); c.restore(); tag(c, "OXYGEN LIQUID", 780, 850, k, 56, INK, WHITE, 0.02); c.move_to(430, 1170); c.curve_to(420, 1450, 380, 1660, 510, 1600); stroke(c, INK, 24); c.move_to(430, 1170); c.curve_to(420, 1450, 380, 1660, 510, 1600); stroke(c, O2, 12)
        if t > m: censor(c, 500, 1600, 0.80, ease_back((t - m) / 0.22)); tag(c, "NOT BY MOUTH", 770, 1060, ease_back((t - m) / 0.25), 68, WHITE, RED, 0.04)


def s_up(c, ck, lips, t):
    t0 = ck.scene_t[UP][0]; m = at(ck, UP, 0.62); u = clamp((t - t0 - 0.3) / max(0.5, m - t0 - 0.3)); bg(c, (0.90, 0.96, 0.88), (0.68, 0.80, 0.62)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); rrect(c, 90, 700, 900, 560, 34); fillstroke(c, (0.10, 0.16, 0.20), INK, 14); text(c, "BLOOD OXYGEN", 540, 790, 62, (0.60, 0.90, 1.0)); c.save(); c.rectangle(110, 800, 860, 440); c.clip(); c.move_to(130, 1190)
    for i in range(60): q = i / 59; (c.line_to(130 + 800 * q, 1190 - 300 * ease_inout((q - 0.15) / 0.6) - 9 * math.sin(q * 60 + t * 6))) if q <= u else None
    c.set_source_rgb(0.40, 0.96, 0.56); c.set_line_width(15); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore(); x = 130 + 800 * u; y = 1190 - 300 * ease_inout((u - 0.15) / 0.6); c.arc(x, y, 20, 0, 7); fillstroke(c, GOLD, WHITE, 6); pig(c, 350, 1800 - 60 * abs(math.sin(t * 6)) * (u > 0.4), 1.45, t, "dizzy" if u < 0.35 else "happy")
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(890, 1480); SC(c, k); c.arc(0, 0, 150, 0, 7); fillstroke(c, WHITE, INK, 14); rrect(c, -26, -196, 52, 40, 8); fillstroke(c, RED, INK, 10); text(c, "19", 0, 26, 150, RED); text(c, "MIN", 0, 90, 62, INK); c.restore()


def s_prize(c, ck, lips, t):
    t0 = ck.scene_t[PRIZE][0]; m = at(ck, PRIZE, 0.66); bg(c, (0.52, 0.22, 0.34), (0.38, 0.22, 0.20)); cam(c, z=1.03, shake=kick(t, m, 22), t=t); [(c.move_to(q, 600), c.line_to(q + 60, 600), c.line_to(q + 190 - 80 * i, 1560), c.line_to(q - 190 - 80 * i, 1560), c.close_path(), c.set_source_rgba(1, 1, 0.7, 0.16), c.fill()) for i, q in enumerate((250, 540, 830))]; c.rectangle(-60, 1560, 1200, 60); fillstroke(c, (0.78, 0.52, 0.34), INK, 12); rrect(c, 190, 700, 700, 190, 20); fillstroke(c, GOLD, INK, 13); text(c, "IG NOBEL PRIZE", 540, 790, 78, INK); text(c, "2024", 540, 866, 66, RED)
    for i, (x, s, kd) in enumerate(((230, 2.0, "girl"), (540, 2.35, "boy"), (850, 2.0, "boy"))):
        (character(c, "girl", x, 1810, s, "wave", t + i, 1, (t + i) % 3 < 0.1) if kd == "girl" else nurse(c, x, 1810, s, t + i, "wave", 1 if x < 600 else -1)); k = ease_out((t - m - 0.1 * i) / 0.28); (fishhat(c, x, 1810 - 234 * s - 620 * (1 - k), 1.7 * s / 2, t + i, 1 if x < 600 else -1) if t > m + 0.1 * i else None)
    c.save(); c.translate(640, 1420); c.move_to(-34, -80); c.line_to(34, -80); c.curve_to(34, -20, 14, -6, 8, 0); c.line_to(8, 30); c.line_to(30, 44); c.line_to(-30, 44); c.line_to(-8, 30); c.line_to(-8, 0); c.curve_to(-14, -6, -34, -20, -34, -80); c.close_path(); fillstroke(c, GOLD, INK, 9); c.restore() if True else None
    if t > m: confetti(c, t, 44); tag(c, "YES, FISH HATS", 540, 1010, ease_back((t - m - 0.35) / 0.25) if t > m + 0.35 else 0, 76, WHITE, RED, -0.03)


def s_men(c, ck, lips, t):
    t0 = ck.scene_t[MEN][0]; a, b, e = at(ck, MEN, 0.16), at(ck, MEN, 0.48), at(ck, MEN, 0.82); bg(c, TILE, (0.62, 0.80, 0.80)); cam(c, z=1.03, shake=kick(t, b, 16) + kick(t, e, 16), t=t)
    for i in range(9):
        T_ = t0 + 0.12 * i; k = ease_back((t - T_) / 0.25) if t > T_ else 0; row = i // 5; x = (120 + 210 * i) if row == 0 else (225 + 210 * (i - 5)); y = 1560 if row == 0 else 1840; (c.save(), c.translate(x, y), SC(c, k), character(c, "boy", 0, 0, 1.55 if row == 0 else 1.75, "shocked" if t > e else "deadpan", t + i, 1 if x < 540 else -1, (t + i) % 3 < 0.1), c.restore()) if k > 0 else None
    p = 1 + 0.2 * math.exp(-max(0, t - a) * 7) * (t > a); n = int(27 * ease_out((t - t0) / max(0.3, a + 0.4 - t0))); c.save(); c.translate(300, 860); c.scale(p, p); text(c, str(n), 0, 50, 250, RED, outline=26); c.restore(); text(c, "MEN", 300, 1010, 84, INK)
    if t > b: k = ease_back((t - b) / 0.28); c.save(); c.translate(640, 870); SC(c, k); rrect(c, -60, -110, 120, 230, 22); fillstroke(c, WHITE, INK, 11); rrect(c, -30, -150, 60, 44, 8); fillstroke(c, BLUE, INK, 9); c.rectangle(-52, -40, 104, 150); c.set_source_rgb(*O2); c.fill(); c.restore(); tag(c, "UP TO 1.5 L", 625, 1060, k, 46, INK, GOLD, -0.02)
    if t > e: k = ease_back((t - e) / 0.28); c.save(); c.translate(900, 870); SC(c, k); c.arc(0, 0, 112, 0, 7); fillstroke(c, WHITE, INK, 13); q = (t - e) * 5; c.move_to(0, 0); c.line_to(80 * math.sin(q), -80 * math.cos(q)); c.move_to(0, 0); c.line_to(0, -52); stroke(c, INK, 12); c.restore(); tag(c, "1 HOUR", 905, 1060, k, 52, WHITE, RED, 0.03)


def s_safe(c, ck, lips, t):
    t0 = ck.scene_t[SAFE][0]; a, m, e = at(ck, SAFE, 0.14), at(ck, SAFE, 0.52), at(ck, SAFE, 0.86); bg(c, (0.94, 0.92, 0.86), (0.76, 0.70, 0.60)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, m, 14) + kick(t, e, 14), t=t); character(c, "doc", 200, 1810, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 380, 720, 620, 860, 26); fillstroke(c, WHITE, INK, 13); text(c, "TEST RESULTS", 690, 810, 70, INK); c.move_to(420, 846); c.line_to(960, 846); stroke(c, INK, 8)
    for T_, y, l1, st, col in ((a, 970, "SAFE?", "YES", GREEN), (m, 1190, "MORE OXYGEN?", "NOT YET", RED), (e, 1410, "NEXT TEST", "SOON", BLUE)): text(c, l1, 420, y, 58, INK, "left"); (slam(c, st, 760, y + 76, 78, t, T_, -0.05, col) if t > T_ else None)


def s_nose(c, ck, lips, t):
    t0 = ck.scene_t[NOSE][0]; a, m = at(ck, NOSE, 0.30), at(ck, NOSE, 0.70); bg(c, (0.82, 0.92, 0.98), (0.62, 0.78, 0.50)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); k = 1 if t < m else 0
    if t < m:
        for d in (-1, 1): c.move_to(540 + d * 26, 850); c.curve_to(540 + d * 190, 830, 540 + d * 230, 1070, 540 + d * 200, 1250); c.curve_to(540 + d * 130, 1270, 540 + d * 50, 1240, 540 + d * 26, 1150); c.close_path(); fillstroke(c, (0.96, 0.70, 0.72), INK, 13); c.arc(540 + d * 110, 1040, 13, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.move_to(540, 700); c.line_to(540, 880); stroke(c, INK, 46); c.move_to(540, 700); c.line_to(540, 880); stroke(c, (0.96, 0.70, 0.72), 24); c.arc(540, 1130, 1, 0, 7); c.new_path(); [(c.move_to(410 + 220 * i, 1130), c.line_to(470 + 200 * i, 1120)) for i in (0, 1)]; stroke(c, INK, 8); heart(c, 540, 1050, 0.6 + 0.08 * math.sin(t * 7), RED); tag(c, "BACKUP PLAN", 540, 1345, ease_back((t - a) / 0.28) if t > a else 0, 64, WHITE, GREEN, -0.03); character(c, "girl", 190, 1810, 1.9, "wave", t); character(c, "boy", 890, 1810, 1.9, "wave", t, -1); nurse(c, 540, 1830, 1.6, t, "wave")
    else:
        c.arc(540, 1230, 380, 0, 7); fillstroke(c, WHITE, INK, 20); c.arc(540, 1200, 392, 1.02 * math.pi, 1.98 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 15); [(c.arc(540 + d * 130, 1240, 26, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; q = 1 + 0.12 * math.sin(t * 9); c.save(); c.translate(540, 1330); c.scale(q, q); c.move_to(-14, -80); c.curve_to(-20, -20, -70, 10, -56, 36); c.curve_to(-40, 54, 40, 54, 56, 36); c.curve_to(70, 10, 20, -20, 14, -80); c.close_path(); fillstroke(c, (1.0, 0.86, 0.78), INK, 11); [(oval(c, d * 24, 30, 11, 8), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.restore(); c.arc(540, 1430, 90, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 14); [bubbles(c, 540 + d * 40, 1372, t + d, 3, 120, 0.8, O2, 1) for d in (-1, 1)]; tag(c, "STILL THE BEST HOLE", 540, 760, ease_back((t - m) / 0.28), 76, WHITE, RED, -0.03); tag(c, "THIS ONE", 830, 1700, ease_back((t - m - 0.4) / 0.25) if t > m + 0.4 else 0, 74, INK, GOLD, 0.04); (c.move_to(880, 1640), c.curve_to(930, 1440, 800, 1340, 620, 1340), stroke(c, INK, 13)) if t > m + 0.4 else None


DRAW = [s_hook, s_wild, s_pig, s_up, s_prize, s_men, s_safe, s_nose]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"oink": 0.6, "sproing": 0.6, "bubl": 1.6, "swish": 0.6, "hmmq": 0.5, "gulpd": 0.8, "buzzc": 0.4, "risee": 1.4, "dingm": 0.6, "applause": 1.6, "flopf": 0.45, "countm": 1.0, "ticko": 0.9, "stmp": 0.3, "breathe": 1.4, "okd": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "oink"), (A(HOOK, 0.62), "sproing"), (A(HOOK, 0.62) + 0.35, "breathe"), (S(WILD) + 0.1, "bubl"), (A(WILD, 0.42), "swish"), (S(PIG) + 0.5, "hmmq"), (A(PIG, 0.44), "gulpd"), (A(PIG, 0.86), "buzzc"), (S(UP) + 0.3, "risee"), (A(UP, 0.62), "dingm"), (S(PRIZE) + 0.1, "applause"), (S(MEN) + 0.05, "countm"), (A(MEN, 0.48), "gulpd"), (A(MEN, 0.82), "ticko"), (A(SAFE, 0.14), "stmp"), (A(SAFE, 0.52), "stmp"), (A(SAFE, 0.86), "stmp"), (A(NOSE, 0.30), "okd"), (A(NOSE, 0.70) + 0.1, "breathe")]
    ev += [(A(PRIZE, 0.66) + 0.1 * i, "flopf") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "oink": q = t % 0.3; return 0.07 * np.sign(S(140 + 60 * np.sin(np.pi * q / 0.2))) * 0.6 * (q < 0.2) * (0.6 + 0.4 * S(38))
    if kind == "sproing": return 0.12 * S(220 + 500 * t / d + 60 * np.sin(2 * np.pi * 17 * t)) * np.exp(-t * 4)
    if kind == "bubl": q = t % 0.17; return 0.09 * S(380 + 2300 * q) * np.exp(-q * 24) * fade
    if kind == "swish": return 0.09 * lo(6) * fade * 1.8
    if kind == "hmmq": return 0.09 * S(260 + 160 * t / d) * fade
    if kind == "gulpd": q = t % 0.26; return 0.12 * S(180 + 900 * q) * np.exp(-q * 14) * fade
    if kind == "buzzc": return 0.08 * np.sign(S(150)) * 0.6 * np.minimum(1, (d - t) * 8)
    if kind == "risee": q = t % 0.18; return 0.08 * S(420 + 620 * t / d) * np.exp(-q * 16)
    if kind == "dingm": return 0.08 * (S(1319) + 0.4 * S(2637)) * np.exp(-t * 6)
    if kind == "applause": return 0.07 * (nz - lo(3)) * (rng.random(n // 260 + 1).repeat(260)[:n] > 0.4) * fade
    if kind == "flopf": return 0.12 * S(240 - 200 * t) * np.exp(-t * 14) + 0.06 * lo(5) * np.exp(-t * 22)
    if kind == "countm": return 0.08 * S(900 + 300 * t) * np.exp(-(t % 0.07) * 90) * np.minimum(1, (d - t) * 5)
    if kind == "ticko": return 0.10 * S(1600) * np.exp(-(t % 0.18) * 80)
    if kind == "stmp": return 0.20 * S(110) * np.exp(-t * 24) + 0.07 * lo(5) * np.exp(-t * 40)
    if kind == "okd": return arp((784, 1047, 1319), 0.08, 0.05, 6)
    return 0.12 * lo(9) * np.abs(np.sin(np.pi * t / (d / 2))) * 1.8
