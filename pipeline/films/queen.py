"""158 "The queen who was pregnant with nobody": hand-animated Reel. A Tudor court throws the biggest baby shower in history, for no baby."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.clarity import brain
from films.space import oval, heart, hearts
from films.octoheart import confetti

# beats (briefs/158_pregnant_with_nobody.json)
HOOK, GREW, LETTER, BELLS, WAIT, BRAIN, REAL, RARE, DOG = range(9)
SHOTS = [HOOK, GREW, LETTER, BELLS, WAIT, BRAIN, REAL, RARE, DOG]
WINE, WINED, STONE, STONEF, HAIR, GREEN, DARK = (0.66, 0.16, 0.28), (0.48, 0.10, 0.22), (0.88, 0.84, 0.78), (0.70, 0.62, 0.54), (0.72, 0.38, 0.20), (0.24, 0.62, 0.40), (0.20, 0.16, 0.24)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def crown(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-26, 0); c.line_to(-32, -30); c.line_to(-15, -14); c.line_to(0, -38); c.line_to(15, -14); c.line_to(32, -30); c.line_to(26, 0); c.close_path(); fillstroke(c, GOLD, INK, 4.5)
    for q, h, col in ((-32, -32, RED), (0, -40, BLUE), (32, -32, RED)): c.arc(q, h, 5, 0, 7); fillstroke(c, col, INK, 2.5)
    c.restore()


def queen(c, x, y, s, t, b=0.0, mood="happy", arms="hold", window=0.0, inside=None, r=0.0):
    """(x, y) = hem. b: belly 0..1. window: 0..1 opens a round porthole on the belly, inside(R) draws in it."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); bob = 1.6 * math.sin(t * 2.2)
    c.move_to(-24, -176 + bob); c.curve_to(-30, -120, -84, -50, -92, 0); c.line_to(92, 0); c.curve_to(84, -50, 30, -120, 24, -176 + bob); c.close_path(); fillstroke(c, WINE, INK, 5.5); c.move_to(-16, -60); c.line_to(-34, 0); c.line_to(34, 0); c.line_to(16, -60); c.close_path(); fillstroke(c, (0.96, 0.86, 0.62), INK, 4)
    [(c.arc(-80 + 20 * i, -4, 11, math.pi, 2 * math.pi), c.close_path(), fillstroke(c, WHITE, INK, 3)) for i in range(9)]
    if arms == "up": [(c.move_to(d * 20, -160 + bob), c.line_to(d * 58, -188 + 5 * math.sin(t * 11 + d)), stroke(c, INK, 22), c.move_to(d * 20, -160 + bob), c.line_to(d * 58, -188 + 5 * math.sin(t * 11 + d)), stroke(c, WINED, 13), c.arc(d * 62, -194 + 5 * math.sin(t * 11 + d), 8, 0, 7), fillstroke(c, WHITE, INK, 4)) for d in (-1, 1)]
    R = 22 + 40 * b
    if b > 0.02: c.arc(0, -98 + bob, R, 0, 7); fillstroke(c, (0.76, 0.22, 0.34), INK, 5.5)
    if window > 0.02: c.save(); c.translate(0, -98 + bob); c.arc(0, 0, (R - 9) * window, 0, 7); fillstroke(c, DARK, INK, 4.5); c.arc(0, 0, max(1, (R - 11) * window), 0, 7); c.clip(); (inside(R) if inside else None); c.restore()
    if arms == "hold":
        for d in (-1, 1): hx, hy = d * (R * 0.80), -98 + R * 0.35 + bob; c.move_to(d * 20, -160 + bob); c.curve_to(d * (R + 26), -146, d * (R + 24), -104, hx, hy); stroke(c, INK, 21); c.move_to(d * 20, -160 + bob); c.curve_to(d * (R + 26), -146, d * (R + 24), -104, hx, hy); stroke(c, WINED, 12); c.arc(hx, hy, 8, 0, 7); fillstroke(c, WHITE, INK, 4)
    c.save(); c.translate(0, bob); [(c.arc(-24 + 12 * i, -177 + 3 * math.cos(i * 1.6), 9, 0, 7), fillstroke(c, WHITE, INK, 3.5)) for i in range(5)]; c.arc(0, -212, 30, 0, 7); fillstroke(c, WHITE, INK, 5.5)
    c.move_to(-30, -206); c.curve_to(-34, -252, 34, -252, 30, -206); c.curve_to(22, -228, 6, -232, 0, -236); c.curve_to(-6, -232, -22, -228, -30, -206); c.close_path(); fillstroke(c, HAIR, INK, 4.5); crown(c, 0, -236, 0.92); [(c.arc(d * 29, -196, 5, 0, 7), fillstroke(c, GOLD, INK, 2.5)) for d in (-1, 1)]
    bl = t % 2.9 < 0.1
    for d in (-1, 1):
        if mood == "shock": c.arc(d * 11, -211, 8, 0, 7); fillstroke(c, WHITE, INK, 2.8); c.arc(d * 11, -210, 3, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif bl or mood == "bliss": c.arc(d * 11, -207, 6, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3)
        else: c.arc(d * 11, -210, 3.8, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "sad": c.move_to(d * 6, -222); c.line_to(d * 17, -218); stroke(c, INK, 3)
        oval(c, d * 19, -200, 5, 3.4); c.set_source_rgba(*PINK, 0.7); c.fill()
    if mood == "shock": c.arc(0, -194, 5, 0, 7); c.set_source_rgb(*INK); c.fill()
    elif mood == "sad": c.arc(0, -188, 8, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 3)
    elif mood == "flat": c.move_to(-9, -195); c.line_to(9, -195); stroke(c, INK, 3)
    else: c.arc(0, -202, 9, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 3)
    c.restore(); c.restore()


def hall(c, t, wall=STONE, floor=STONEF):
    bg(c, wall, floor)


def drapes(c):
    for x in (110, 970): rrect(c, x - 74, 700, 148, 560, 8); fillstroke(c, WINE, INK, 10); c.move_to(x - 74, 1260); c.line_to(x, 1200); c.line_to(x + 74, 1260); c.line_to(x + 74, 1300); c.line_to(x, 1244); c.line_to(x - 74, 1300); c.close_path(); fillstroke(c, GOLD, INK, 8); crown(c, x, 960, 1.6)


def cobweb(c, R):
    for i in range(6): a = i * math.pi / 5 * 0.5; c.move_to(-R, -R); c.line_to(-R + 1.7 * R * math.cos(a), -R + 1.7 * R * math.sin(a))
    stroke(c, (0.80, 0.80, 0.88), 1.6); [(c.arc(-R, -R, R * (0.5 + 0.3 * j), 0, math.pi / 2), stroke(c, (0.80, 0.80, 0.88), 1.6)) for j in range(4)]


def cradle(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); W1 = (0.62, 0.40, 0.24); c.arc(0, -150, 160, 0.20 * math.pi, 0.80 * math.pi); stroke(c, INK, 30); c.arc(0, -150, 160, 0.20 * math.pi, 0.80 * math.pi); stroke(c, W1, 14); c.move_to(-150, -150); c.line_to(150, -150); c.line_to(120, -20); c.line_to(-120, -20); c.close_path(); fillstroke(c, W1, INK, 9); c.move_to(-150, -150); c.curve_to(-160, -290, -40, -290, -30, -150); c.close_path(); fillstroke(c, WINE, INK, 9); rrect(c, -34, -176, 176, 40, 18); fillstroke(c, WHITE, INK, 7); crown(c, 30, -60, 1.2); c.restore()


def church(c, x, y, s, t, ring=True):
    c.save(); c.translate(x, y); c.scale(s, s); G = (0.80, 0.78, 0.80); c.rectangle(-60, -300, 420, 300); fillstroke(c, G, INK, 10); c.move_to(-80, -300); c.line_to(150, -430); c.line_to(380, -300); c.close_path(); fillstroke(c, (0.52, 0.40, 0.44), INK, 10)
    c.rectangle(-190, -560, 210, 560); fillstroke(c, G, INK, 10); c.move_to(-210, -560); c.line_to(-85, -720); c.line_to(40, -560); c.close_path(); fillstroke(c, (0.52, 0.40, 0.44), INK, 10); rrect(c, -155, -520, 140, 190, 60); fillstroke(c, DARK, INK, 8); a = 0.55 * math.sin(t * 9) * ring; c.save(); c.translate(-85, -510); c.rotate(a); c.arc(6 * math.sin(t * 9), 128, 14, 0, 7); fillstroke(c, INK, INK, 4); c.move_to(-46, 120); c.curve_to(-30, 90, -34, 20, 0, 16); c.curve_to(34, 20, 30, 90, 46, 120); c.close_path(); fillstroke(c, GOLD, INK, 8); c.restore()
    rrect(c, 100, -150, 100, 150, 46); fillstroke(c, (0.50, 0.32, 0.20), INK, 9); [(rrect(c, q, -260, 56, 80, 26), fillstroke(c, (0.98, 0.86, 0.50), INK, 7)) for q in (20, 230)]; c.restore()


def ruff(c, kind, x, y, s, pose, t, face=1):
    """A courtier: boy or girl with a Tudor ruff."""
    character(c, kind, x, y, s, pose, t, face, (t + x) % 3 < 0.1); b = (1.6 * math.sin(t * 2.2 + 1.7)); [(c.arc(x + (-22 + 11 * i) * s, y + (-177 + b + 2 * math.cos(i * 1.6)) * s, 8 * s, 0, 7), fillstroke(c, WHITE, INK, 3.2 * s)) for i in range(5)]


def shoe(c, x, y, s, r=0.0, bonnet=True):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-80, 0); c.line_to(-80, -74); c.curve_to(-50, -60, -30, -70, -20, -78); c.curve_to(10, -40, 84, -46, 92, 0); c.close_path(); fillstroke(c, BLUE, INK, 8); rrect(c, -88, -6, 186, 24, 11); fillstroke(c, WHITE, INK, 7); [(c.move_to(-14 + 20 * i, -62 + 9 * i), c.line_to(4 + 20 * i, -78 + 9 * i), stroke(c, WHITE, 7)) for i in range(3)]
    if bonnet: c.move_to(-94, -58); c.curve_to(-110, -130, -10, -130, -14, -66); c.close_path(); fillstroke(c, PINK, INK, 7); [(c.arc(-86 + 18 * i, -62, 10, 0, 7), fillstroke(c, WHITE, INK, 4)) for i in range(5)]
    c.restore()


def mumdog(c, x, y, s, t, mood="proud"):
    c.save(); c.translate(x, y); c.scale(s, s); col, d2 = (0.86, 0.64, 0.40), (0.62, 0.42, 0.26); w = 0.35 * math.sin(t * 12); c.save(); c.translate(-196, -58); c.rotate(-0.5 + w); c.move_to(0, 0); c.curve_to(-30, -20, -46, -60, -36, -92); stroke(c, INK, 28); c.move_to(0, 0); c.curve_to(-30, -20, -46, -60, -36, -92); stroke(c, col, 16); c.restore()
    c.save(); c.translate(-80, -56); c.scale(2.2, 1); c.arc(0, 0, 60, 0, 7); c.restore(); fillstroke(c, col, INK, 7); hx, hy = 70, -150 + 3 * math.sin(t * 3); c.move_to(10, -80); c.line_to(hx - 10, hy + 20); stroke(c, INK, 74); c.move_to(10, -80); c.line_to(hx - 10, hy + 20); stroke(c, col, 60); c.arc(hx, hy, 62, 0, 7); fillstroke(c, col, INK, 7); c.save(); c.translate(hx + 58, hy + 18); c.scale(1.25, 0.85); c.arc(0, 0, 36, 0, 7); c.restore(); fillstroke(c, (0.96, 0.84, 0.68), INK, 7); c.arc(hx + 96, hy + 4, 13, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(hx + 60, hy + 22, 22, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 6)
    for e in (4, 40): (c.arc(hx + e, hy - 14, 11, 1.1 * math.pi, 1.9 * math.pi), stroke(c, INK, 6)) if mood == "proud" else (c.arc(hx + e, hy - 16, 7, 0, 7), c.set_source_rgb(*INK), c.fill())
    c.save(); c.translate(hx - 34, hy - 34); c.rotate(0.25 + 0.05 * math.sin(t * 4)); c.save(); c.scale(0.5, 1); c.arc(0, 46, 56, 0, 7); c.restore(); fillstroke(c, d2, INK, 7); c.restore(); crown(c, hx + 6, hy - 58, 1.35, -0.08); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.66); z = ease_inout((t - m + 0.12) / 0.32); hall(c, t); cam(c, z=1.02 + 0.03 * clamp(t / 3) + 0.05 * z, shake=kick(t, 0.03, 12) + kick(t, m, 26), t=t); drapes(c)
    def inside(R):                                                         # one lonely moth
        cobweb(c, R); f = 0.55 + 0.45 * abs(math.sin(t * 16)); M = (0.92, 0.84, 0.66); c.save(); c.translate(8 + 16 * math.sin(t * 2.2), 12 - 7 * math.sin(t * 5)); c.rotate(0.15 * math.sin(t * 3)); c.scale(1.25, 1.25)
        for d in (-1, 1): c.move_to(0, -3); c.line_to(d * 21 * f, -16); c.line_to(d * 17 * f, 3); c.close_path(); fillstroke(c, M, INK, 1.8); c.move_to(0, 0); c.line_to(d * 14 * f, 4); c.line_to(d * 9 * f, 15); c.close_path(); fillstroke(c, M, INK, 1.8); c.move_to(0, -8); c.curve_to(d * 2, -14, d * 5, -17, d * 8, -18); stroke(c, M, 1.5)
        oval(c, 0, 1, 3.4, 10); fillstroke(c, (0.62, 0.48, 0.32), INK, 1.6); c.restore()
    queen(c, 540, 1830, 4.0, t, 1.0, "happy" if t < m else "shock", "hold", ease_back((t - m) / 0.3) if t > m else 0, inside)
    if t < m:
        n = min(11, 1 + int(11 * clamp((t - 0.05) / (m - 0.35)))); p = 1 + 0.16 * math.exp(-((t * 11 / (m - 0.3)) % 1) * 4) * (n < 11); c.save(); c.translate(240, 1240); c.rotate(-0.06); c.scale(p, p); rrect(c, -150, -140, 300, 270, 22); fillstroke(c, WHITE, INK, 12); rrect(c, -150, -140, 300, 84, 22); fillstroke(c, RED, INK, 12); text(c, "MONTH", 0, -76, 62, WHITE); text(c, str(n), 0, 92, 160, INK); c.restore()
    else: burst(c, 540, 1440, (t - m) / 0.4, 260, 440, 16, GOLD, 15); tag(c, "NOBODY HOME", 540, 1700, ease_back((t - m - 0.3) / 0.28) if t > m + 0.3 else 0, 92, WHITE, RED, -0.03)


def s_grew(c, ck, lips, t):
    t0 = ck.scene_t[GREW][0]; b1, b2 = at(ck, GREW, 0.52), at(ck, GREW, 0.76); hall(c, t); cam(c, z=1.03, shake=kick(t, b1, 10) + kick(t, b2, 16) + kick(t, b2 + 0.4, 12), t=t); drapes(c); g = 0.12 + 0.88 * ease_inout((t - b1 + 0.1) / 0.6); kk = max(math.exp(-(t - b2) * 7) if t > b2 else 0, math.exp(-(t - b2 - 0.4) * 7) if t > b2 + 0.4 else 0)
    queen(c, 690, 1820, 3.2, t, g + 0.10 * kk, "bliss" if t < b2 else "shock" if t < b2 + 0.25 else "happy"); [burst(c, 690 + 130 * q, 1500, (t - T_) / 0.35, 190, 300, 9, RED, 13) for q, T_ in ((1, b2), (-1, b2 + 0.4))]; tag(c, "KICK!", 880, 1300, ease_back((t - b2) / 0.2) if t > b2 else 0, 78, WHITE, RED, 0.08)
    c.save(); c.translate(250, 1130); c.rotate(-0.03); rrect(c, -200, -250, 400, 500, 14); fillstroke(c, PAPER, INK, 11); text(c, "ROYAL CHECKUP", 0, -178, 44, INK)
    for i, (lab, T_) in enumerate((("SICKNESS", t0 + 0.9), ("BELLY", b1 + 0.3), ("KICKS", b2 + 0.3))):
        y = -80 + 110 * i; text(c, lab, -30, y + 18, 48, INK); rrect(c, 110, y - 30, 58, 58, 8); fillstroke(c, WHITE, INK, 7)
        if t > T_: k = ease_back((t - T_) / 0.2); c.save(); c.translate(139, y); SC(c, k); c.move_to(-20, 0); c.line_to(-4, 18); c.line_to(28, -30); stroke(c, GREEN, 15); c.restore()
    c.restore(); ruff(c, "boy", 190, 1820, 1.75, "point", t, 1); tag(c, "TRUE STORY", 540, 740, ease_back((t - t0 - 0.15) / 0.3) if t > t0 + 0.15 else 0, 70, INK, GOLD, -0.02)


def s_letter(c, ck, lips, t):
    t0 = ck.scene_t[LETTER][0]; d = at(ck, LETTER, 0.70); u = t - t0; bg(c, (0.56, 0.36, 0.24), (0.46, 0.28, 0.18), False); cam(c, z=1.03 + 0.05 * ease_inout((t - d) / 0.4), shake=kick(t, d, 14), t=t)
    for i in range(3): c.save(); c.translate(540 + 14 * i, 1270 - 12 * i); c.rotate(0.05 - 0.04 * i); rrect(c, -390, -540, 780, 1080, 16); fillstroke(c, PAPER if i == 2 else (0.92, 0.86, 0.72), INK, 11); (c.restore() if i < 2 else None)
    text(c, "FROM: THE QUEEN", 0, -430, 52, INK); crown(c, 0, -290, 2.6); p = clamp((u - 0.5) / 1.1); c.save(); c.rectangle(-380, -240, 760 * p, 300); c.clip(); text(c, "IT'S A", 0, -110, 110, INK); text(c, "PRINCE!", 0, 30, 150, RED); c.restore(); text(c, "BORN ON:", -170, 210, 62, INK)
    k = ease_back((t - d) / 0.25) if t > d else 0; c.save(); c.translate(150, 190); c.scale(1 + 0.12 * math.sin(t * 9) * (t > d), 1 + 0.12 * math.sin(t * 9) * (t > d)); rrect(c, -170, -62, 340, 124, 14); c.set_dash([24, 16]); c.set_source_rgb(*(RED if t > d else INK)); c.set_line_width(9); c.stroke(); c.set_dash([]); text(c, "???", 0, 34, 96, RED) if k > 0.5 else None; c.restore()
    c.arc(-240, 410, 78, 0, 7); fillstroke(c, RED, INK, 9); crown(c, -240, 432, 1.3); c.restore()
    qx, qy = (200 + 700 * p, 1230 + 26 * math.sin(t * 34)) if p < 1 else (760 + 20 * math.sin(t * 3), 1500); c.save(); c.translate(qx, qy); c.rotate(0.45); c.move_to(0, 0); c.line_to(0, -120); stroke(c, INK, 12); c.move_to(0, -90); c.curve_to(-70, -190, -50, -330, 20, -400); c.curve_to(70, -300, 60, -190, 0, -90); c.close_path(); fillstroke(c, WHITE, INK, 9); c.move_to(0, -90); c.line_to(14, -350); stroke(c, INK, 6); c.restore()
    tag(c, "ONE STILL EXISTS", 540, 1770, ease_back((t - d - 0.35) / 0.25) if t > d + 0.35 else 0, 72, INK, GOLD, -0.02)


def s_bells(c, ck, lips, t):
    t0 = ck.scene_t[BELLS][0]; m = at(ck, BELLS, 0.46); bg(c, (0.70, 0.88, 0.98), (0.62, 0.78, 0.46)); cam(c, z=1.03, shake=(5 if t > m else 0) + kick(t, m, 16), t=t); church(c, 350, 1580, 1.12, t, t > m - 0.1); w = max(0, t - m)
    for i in range(3): R = 60 + 220 * ((w * 1.4 + i / 3) % 1); t > m and (c.arc(255, 1100, R + 60, -0.9, 0.5), c.set_source_rgba(*INK, 0.5 * (1 - (R - 60) / 220)), c.set_line_width(10), c.stroke())
    J = lambda q: 34 * abs(math.sin(t * 8 + q)) * (t > m)
    ruff(c, "girl", 150, 1830 - J(0), 1.9, "wave" if t > m else "deadpan", t, 1); ruff(c, "boy", 390, 1840 - J(1), 1.9, "shocked" if t > m else "point", t, 1); ruff(c, "girl", 690, 1830 - J(2.2), 1.9, "wave", t, -1); ruff(c, "boy", 930, 1840 - J(3.1), 1.9, "wave" if t > m else "deadpan", t, -1)
    if t < m: speech(c, 640, 1250, "IT'S A BOY!", ease_back((t - t0 - 0.35) / 0.25) if t > t0 + 0.35 else 0, (40, 190), 82)
    else: confetti(c, t, 70); k = ease_back((t - m) / 0.3); c.save(); c.translate(700, 1010); c.rotate(0.03 * math.sin(t * 5)); SC(c, k); c.rectangle(-300, -78, 600, 156); fillstroke(c, BLUE, INK, 11); text(c, "HELLO PRINCE", 0, 30, 82, WHITE); c.restore()


def s_wait(c, ck, lips, t):
    t0 = ck.scene_t[WAIT][0]; ms = [at(ck, WAIT, f) for f in (0.34, 0.58, 0.82)]; n = sum(t > m for m in ms); hall(c, t, *(((0.86, 0.80, 0.74), (0.66, 0.58, 0.50)) if n < 2 else ((0.70, 0.68, 0.74), (0.50, 0.46, 0.52)))); cam(c, z=1.03, shake=sum(kick(t, m, 15) for m in ms), t=t); drapes(c); queen(c, 290, 1820, 3.0, t, 1.0 if n < 3 else 0.55, ("happy", "flat", "flat", "sad")[n]); r = 0.10 * math.sin(t * 2.6); cradle(c, 780, 1830, 1.35, r); c.save(); c.translate(780, 1830); c.rotate(r); c.scale(1.35, 1.35)
    if n >= 2: c.translate(60, -230); c.save(); c.rectangle(-40, -40, 150, 110); c.clip(); [(c.move_to(-40, 56), c.line_to(-40 + 150 * math.cos(a), 56 - 150 * math.sin(a))) for a in (0.1, 0.5, 0.9, 1.3)]; stroke(c, WHITE, 3); [(c.arc(-40, 56, q, 1.5 * math.pi, 2 * math.pi), stroke(c, WHITE, 3)) for q in (36, 66, 96)]; c.restore()
    c.restore(); tag(c, "EMPTY", 800, 1700, 1, 58, INK, WHITE, r)
    p = 1 + 0.18 * (math.exp(-(t - ms[n - 1]) * 8) if n else 0); c.save(); c.translate(715, 910); c.scale(p, p); rrect(c, -270, -240, 540, 450, 26); fillstroke(c, WHITE, INK, 13); rrect(c, -270, -240, 540, 120, 26); fillstroke(c, RED, INK, 13); [(c.arc(q, -240, 16, 0, 7), fillstroke(c, (0.8, 0.8, 0.85), INK, 8)) for q in (-150, 150)]; text(c, "1555", 0, -150, 80, WHITE); text(c, ("APRIL", "MAY", "JUNE", "JULY")[n], 0, 74, 146, INK); c.restore()
    if n: k = ease_back((t - ms[n - 1] - 0.05) / 0.2); c.save(); c.translate(715, 960); SC(c, k); c.move_to(-190, -80); c.line_to(190, 90); c.move_to(190, -80); c.line_to(-190, 90); c.set_source_rgba(*RED, 0.85); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()


def s_brain(c, ck, lips, t):
    t0 = ck.scene_t[BRAIN][0]; m = at(ck, BRAIN, 0.60); q = ease_inout((t - m) / 0.35); bg(c, (0.90, 0.86, 1.0), (0.70, 0.64, 0.86)); cam(c, z=1.03, shake=kick(t, m + 0.2, 14) + kick(t, m + 0.6, 12) + kick(t, m + 1.0, 12), t=t)
    brain(c, 300, 1180 + 10 * math.sin(t * 4), 215, 0.30 * math.sin(t * 1.6), t, (0.7 if t > m else 0, 0.6 if t > m else 0)); speech(c, 420, 830, "WE'RE PREGNANT!", ease_back((t - at(ck, BRAIN, 0.42)) / 0.25) if t > at(ck, BRAIN, 0.42) else 0, (-100, 130), 66); tag(c, "PHANTOM PREGNANCY", 540, 1800, ease_back((t - t0 - 0.8) / 0.3) if t > t0 + 0.8 else 0, 68, WHITE, RED, -0.02)
    b = clamp((t - m - 0.2) / 0.3); queen(c, 800, 1700, 2.7, t, 0.05 + 0.95 * ease_back(b) if b > 0 else 0.05, "flat" if t < m + 0.2 else "shock" if t < m + 0.7 else "bliss", "hold")
    rrect(c, 80, 1500, 450, 190, 20); fillstroke(c, (0.36, 0.40, 0.52), INK, 12)
    for i, lab in enumerate(("BELLY", "MILK", "SICK")): T_ = m + 0.2 + 0.4 * i; k = ease_back((t - T_) / 0.18) if t > T_ else 0; x = 155 + 150 * i; a = -0.5 + 1.0 * k; c.move_to(x, 1530); c.line_to(x + 90 * math.sin(a), 1530 - 90 * math.cos(a)); stroke(c, INK, 20); c.arc(x + 90 * math.sin(a), 1530 - 90 * math.cos(a), 24, 0, 7); fillstroke(c, RED if k < 0.5 else (0.40, 0.86, 0.48), INK, 8); text(c, lab, x, 1640, 44, WHITE)
    if t > m: v = (t * 2) % 1; [(c.arc(530 + 230 * ((v + j / 4) % 1), 1300 + 120 * ((v + j / 4) % 1) - 60 * math.sin(math.pi * ((v + j / 4) % 1)), 11, 0, 7), fillstroke(c, GOLD, INK, 5)) for j in range(4)]


def s_real(c, ck, lips, t):
    fs = [at(ck, REAL, f) for f in (0.13, 0.40, 0.66, 0.88)]; bg(c, (0.99, 0.90, 0.78), (0.90, 0.74, 0.58)); cam(c, z=1.03, shake=sum(kick(t, f, 16) for f in fs), t=t)
    for i, (lab, x, y) in enumerate((("BELLY", 300, 950), ("NO PERIODS", 780, 950), ("MILK", 300, 1460), ("BABY", 780, 1460))):
        c.save(); c.translate(x, y); c.rotate((-0.02, 0.02, 0.02, -0.02)[i]); rrect(c, -215, -235, 430, 470, 26); fillstroke(c, WHITE, INK, 12); text(c, lab, 0, 195, 60, INK)
        if i == 0: c.arc(0, -40, 105, 0, 7); fillstroke(c, (0.76, 0.22, 0.34), INK, 10); c.arc(20, -20, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif i == 1: rrect(c, -120, -150, 240, 230, 18); fillstroke(c, (0.96, 0.96, 1), INK, 9); rrect(c, -120, -150, 240, 56, 18); fillstroke(c, PINK, INK, 9); [(c.arc(-78 + 52 * (j % 4), -56 + 46 * (j // 4), 11, 0, 7), c.set_source_rgb(0.80, 0.80, 0.86), c.fill()) for j in range(12)]
        elif i == 2: rrect(c, -62, -110, 124, 200, 26); fillstroke(c, (0.90, 0.96, 1), INK, 10); c.rectangle(-56, -20, 112, 100); c.set_source_rgb(1, 1, 1); c.fill(); rrect(c, -62, -110, 124, 200, 26); stroke(c, INK, 10); rrect(c, -48, -150, 96, 44, 10); fillstroke(c, PINK, INK, 9); c.arc(0, -160, 24, math.pi, 0); c.close_path(); fillstroke(c, (0.96, 0.80, 0.62), INK, 8)
        else: c.set_dash([20, 16]); c.arc(0, -40, 100, 0, 7); c.set_source_rgb(0.6, 0.6, 0.68); c.set_line_width(9); c.stroke(); c.set_dash([]); text(c, "?", 0, 20, 170, (0.6, 0.6, 0.68))
        c.restore(); slam(c, "REAL" if i < 3 else "NOPE", x, y - 20, 96, t, fs[i], -0.16, GREEN if i < 3 else RED)


def s_rare(c, ck, lips, t):
    t0 = ck.scene_t[RARE][0]; m = at(ck, RARE, 0.55); bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); character(c, "doc", 220, 1810, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); k = ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0
    c.save(); c.translate(700, 1010); c.rotate(0.02); rrect(c, -310, -290, 620, 560, 34); fillstroke(c, (0.24, 0.28, 0.36), INK, 13); rrect(c, -276, -256, 552, 440, 18); fillstroke(c, (0.08, 0.10, 0.14), INK, 7); c.rectangle(-270, -250, 540, 428); c.clip(); c.move_to(0, -330); c.line_to(-250, 170); c.curve_to(-120, 230, 120, 230, 250, 170); c.close_path(); c.set_source_rgb(0.30, 0.34, 0.40); c.fill(); r = random.Random(int(t * 9)); [(c.arc(r.uniform(-200, 200), r.uniform(-120, 180), r.uniform(3, 9), 0, 7), c.set_source_rgba(0.75, 0.80, 0.86, 0.35), c.fill()) for _ in range(70)]; oval(c, 0, 40, 130, 84); c.set_source_rgb(0.05, 0.06, 0.09); c.fill(); text(c, "EMPTY", 0, 60, 74, (0.55, 0.95, 0.65)) if t > m and (t * 3) % 1 < 0.75 else None; c.restore()
    if t > m: k = ease_back((t - m) / 0.25); c.save(); c.translate(720, 1520); c.rotate(-0.12); SC(c, k); rrect(c, -270, -60, 540, 120, 56); fillstroke(c, WHITE, INK, 11); rrect(c, -40, -34, 190, 68, 16); fillstroke(c, (0.88, 0.94, 1), INK, 7); c.move_to(20, -22); c.line_to(20, 22); stroke(c, RED, 11); rrect(c, 180, -60, 90, 120, 50); fillstroke(c, PINK, INK, 11); c.restore(); tag(c, "NOT PREGNANT", 720, 1690, ease_back((t - m - 0.3) / 0.25) if t > m + 0.3 else 0, 68, WHITE, RED, 0.02)


def s_dog(c, ck, lips, t):
    t0 = ck.scene_t[DOG][0]; m = at(ck, DOG, 0.66); bg(c, (1.0, 0.90, 0.78), (0.90, 0.70, 0.54)); cam(c, z=1.03 + 0.06 * ease_inout((t - m) / 0.4), shake=kick(t, m, 14), t=t); c.save(); c.translate(540, 1660); c.scale(1, 0.30); c.arc(0, 0, 470, 0, 7); c.restore(); fillstroke(c, WINED, INK, 12); c.save(); c.translate(540, 1640); c.scale(1, 0.26); c.arc(0, 0, 410, 0, 7); c.restore(); fillstroke(c, (0.96, 0.80, 0.70), INK, 9)
    mumdog(c, 545, 1660, 1.55, t, "look" if t < m else "proud"); k = ease_back((t - m) / 0.3) if t > m else 0
    if k > 0.02: shoe(c, 745, 1745 + 30 * (1 - clamp(k)), 1.15 * k, 0.05 * math.sin(t * 5)); hearts(c, 620, 1330, t, 9, 330, 260); tag(c, "IT'S A SHOE!", 540, 860, k, 104, WHITE, BLUE, -0.04); confetti(c, t, 34)
    else: tag(c, "DOGS GET IT TOO", 540, 860, ease_back((t - t0 - 0.25) / 0.3) if t > t0 + 0.25 else 0, 88, INK, GOLD, -0.03)


DRAW = [s_hook, s_grew, s_letter, s_bells, s_wait, s_brain, s_real, s_rare, s_dog]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"tickq": 1.6, "creak": 0.55, "tickm": 0.25, "kickq": 0.3, "scrib": 1.1, "huh": 0.4, "bells": 2.2, "xx": 0.3, "sad": 0.9, "leverq": 0.2, "stampq": 0.3, "scan": 0.6, "squeak": 0.4, "fanfare": 0.9}
SOUNDS = _S | set(NEW)


def events(ck):
    S = lambda b: ck.scene_t[b][0]; A = lambda b, f: at(ck, b, f); m = A(BRAIN, 0.60)
    ev = [(0.05, "tickq"), (A(HOOK, 0.66), "creak"), (S(GREW) + 0.9, "tickm"), (A(GREW, 0.52) + 0.3, "tickm"), (A(GREW, 0.76), "kickq"), (A(GREW, 0.76) + 0.4, "kickq"), (S(LETTER) + 0.5, "scrib"), (A(LETTER, 0.70), "huh"), (A(BELLS, 0.46), "bells"), (A(REAL, 0.88), "sad"), (A(RARE, 0.55), "scan"), (A(DOG, 0.66), "fanfare"), (A(DOG, 0.66) + 0.9, "squeak")]
    ev += [(A(WAIT, f), "xx") for f in (0.34, 0.58, 0.82)] + [(m + 0.2 + 0.4 * i, "leverq") for i in range(3)] + [(A(REAL, f), "stampq") for f in (0.13, 0.40, 0.66)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "tickq": return 0.09 * S(1500) * np.exp(-(t % 0.16) * 90)
    if kind == "creak": return 0.08 * np.sign(S(70 + 90 * t / d)) * fade * 0.5 + 0.07 * S(300 + 500 * t / d) * fade
    if kind == "tickm": return 0.10 * S(900 + 1600 * t) * np.exp(-t * 18)
    if kind == "kickq": return 0.24 * S(150 - 250 * t) * np.exp(-t * 18)
    if kind == "scrib": return 0.07 * (nz - lo(5)) * (0.5 + 0.5 * S(9)) * fade
    if kind == "huh": return 0.11 * S(420 + 420 * t / d) * fade
    if kind == "bells": return 0.030 * sum(S(f * h) * a * np.exp(-((t + p) % 0.55) * 4.5) for f, p in ((523, 0), (659, 0.27)) for h, a in ((1, 1), (2.4, 0.5), (3.1, 0.3))) * np.minimum(1, (d - t) * 3)
    if kind == "xx": return 0.09 * np.sign(S(150)) * 0.6 * np.exp(-t * 9)
    if kind == "sad": return 0.10 * S(330 - 130 * t / d + 6 * np.sin(2 * np.pi * 6 * t)) * fade
    if kind == "leverq": return 0.16 * S(240) * np.exp(-t * 40) + 0.09 * lo(3) * np.exp(-t * 55)
    if kind == "stampq": return 0.20 * S(110) * np.exp(-t * 26) + 0.07 * lo(5) * np.exp(-t * 40)
    if kind == "scan": return 0.07 * S(780) * (t % 0.2 < 0.09) * np.exp(-t * 2)
    if kind == "squeak": return 0.09 * S(1300 + 500 * np.sin(2 * np.pi * 5 * t)) * fade
    return 0.05 * sum(S(f) * (t > i * 0.12) * np.exp(-np.maximum(0, t - i * 0.12) * 4) for i, f in enumerate((523, 523, 659, 784)))
