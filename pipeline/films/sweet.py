"""186 "He tasted it": hand-animated Reel. A brave doctor, a golden flask, and the ants who knew first."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.sniff import adult

# beats (briefs/186_he_tasted_it.json)
HOOK, CLUE, ANTS, WHY, WHEEL, BOIL, STRIP, END = range(8)
SHOTS = [HOOK, CLUE, ANTS, WHY, WHEEL, BOIL, STRIP, END]
PEE, PEE2, GLASS, ROBE, ROBE2, SAFF, SKIN, SKIN2, WIGC, WOOD, WOOD2, STONE, KID, KID2, SAND, STEEL, CREAM, GREEN, BLOOD, NIGHT = (0.99, 0.84, 0.28), (0.88, 0.66, 0.14), (0.88, 0.96, 1.0), (0.34, 0.26, 0.44), (0.26, 0.44, 0.52), (0.98, 0.58, 0.18), (0.99, 0.87, 0.78), (0.72, 0.49, 0.33), (0.52, 0.34, 0.22), (0.74, 0.52, 0.35), (0.50, 0.33, 0.22), (0.78, 0.76, 0.74), (0.78, 0.30, 0.34), (0.60, 0.18, 0.24), (0.99, 0.90, 0.72), (0.80, 0.84, 0.90), (0.99, 0.96, 0.88), (0.30, 0.66, 0.38), (0.90, 0.34, 0.36), (0.16, 0.18, 0.32)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def healer(c, x, y, s, t, who="wig", mood="happy", hands=((-44, -98), (44, -98)), lean=0.0, face=1):
    """Doctors through time. who: wig (1600s, long curls) | guru (ancient India, shawl, top bun, beard) | cap (medieval) | dob (1700s, white wig).
    mood: happy | wow | think | flat | yum."""
    if s < 0.03: return
    skin = SKIN2 if who == "guru" else SKIN; rb = {"wig": ROBE, "guru": CREAM, "cap": (0.62, 0.20, 0.24), "dob": ROBE2}[who]; c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); [(c.move_to(d * 12, -44), c.line_to(d * 14, -3), c.line_to(d * 28, -2)) for d in (-1, 1)]; stroke(c, INK, 8); c.translate(0, 1.5 * math.sin(t * 2.2 + x))
    c.move_to(-22, -172); c.line_to(22, -172); c.curve_to(34, -130, 40, -84, 44, -34); c.line_to(-44, -34); c.curve_to(-40, -84, -34, -130, -22, -172); c.close_path(); fillstroke(c, rb, INK, 5.5)
    if who == "guru": c.move_to(-24, -170); c.line_to(6, -172); c.line_to(40, -74); c.line_to(38, -44); c.line_to(16, -44); c.close_path(); fillstroke(c, SAFF, INK, 5)
    else: c.move_to(-14, -172); c.line_to(0, -128); c.line_to(14, -172); c.close_path(); fillstroke(c, WHITE, INK, 4); c.move_to(0, -128); c.line_to(0, -36); stroke(c, INK, 4)
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 22 + hx) / 2 + d * 11, (-160 + hy) / 2 + 10; ar = skin if who == "guru" else rb
        for q, lw in ((INK, 17), (ar, 9)): c.move_to(d * 21, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 10, 0, 7); fillstroke(c, skin, INK, 4.5)
    c.translate(0, -206)
    if who == "wig": [(c.arc(d * (34 + 3 * math.sin(j * 1.7)), -14 + 16 * j, 13.5, 0, 7), fillstroke(c, WIGC, INK, 4)) for d in (-1, 1) for j in range(6)]
    if who == "dob": [(c.arc(d * 33, -2 + 15 * j, 10, 0, 7), fillstroke(c, WHITE, INK, 4)) for d in (-1, 1) for j in range(2)]
    c.arc(0, 0, 32, 0, 7); fillstroke(c, skin, INK, 5.5)
    if who == "wig": c.arc(0, -4, 34, 1.02 * math.pi, 1.98 * math.pi); c.curve_to(20, -30, 6, -26, 0, -16); c.curve_to(-6, -26, -20, -30, -34, -6); c.close_path(); fillstroke(c, WIGC, INK, 4.5)
    elif who == "dob": c.arc(0, -4, 34, 1.02 * math.pi, 1.98 * math.pi); c.curve_to(14, -20, -14, -20, -34, -6); c.close_path(); fillstroke(c, WHITE, INK, 4.5)
    elif who == "guru": c.arc(0, -42, 14, 0, 7); fillstroke(c, INK, INK, 4); c.arc(0, -2, 33, 1.04 * math.pi, 1.96 * math.pi); c.curve_to(12, -20, -12, -20, -32, -6); c.close_path(); fillstroke(c, (0.16, 0.12, 0.12), INK, 4); c.move_to(-29, 10); c.curve_to(-24, 62, 24, 62, 29, 10); c.curve_to(16, 20, -16, 20, -29, 10); c.close_path(); fillstroke(c, (0.90, 0.90, 0.92), INK, 4)
    else: c.move_to(-36, -10); c.curve_to(-40, -50, 40, -50, 36, -10); c.close_path(); fillstroke(c, (0.62, 0.20, 0.24), INK, 4.5); rrect(c, -39, -17, 78, 12, 6); fillstroke(c, GOLD, INK, 3.6)
    for d in (-1, 1):
        if mood in ("happy", "yum"): c.new_sub_path(); c.arc(d * 12, 0, 6, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.6)
        elif mood == "wow": c.new_path(); [c.line_to(d * 12 + (11 if j % 2 == 0 else 4.5) * math.cos(j * math.pi / 5 - math.pi / 2), -3 + (11 if j % 2 == 0 else 4.5) * math.sin(j * math.pi / 5 - math.pi / 2)) for j in range(10)]; c.close_path(); fillstroke(c, GOLD, INK, 2.8)
        else: c.arc(d * 12, -2, 3.8, 0, 7); c.set_source_rgb(*INK); c.fill(); (c.move_to(d * 6, -14 if d > 0 else -18), c.line_to(d * 19, -16 if d > 0 else -15), stroke(c, INK, 3.6)) if mood == "think" else None
    my = 14 if who != "guru" else 22
    if mood in ("happy", "wow"): c.new_sub_path(); c.arc(0, my - 6, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.6)
    elif mood == "yum": c.new_sub_path(); c.arc(0, my - 6, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.6); oval(c, 9, my + 5, 6, 7); fillstroke(c, PINK, INK, 3)
    else: c.move_to(-7, my); c.line_to(7, my); stroke(c, INK, 3.6)
    c.restore()


def flask(c, x, y, s, t, fill=0.7, col=PEE, r=0.0, face=False, bub=True):
    """Matula: round-bottomed urine flask. (x, y) = centre of the bulb."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    def P(): c.move_to(-40, -196); c.line_to(-34, -92); c.curve_to(-112, -62, -118, 84, 0, 96); c.curve_to(118, 84, 112, -62, 34, -92); c.line_to(40, -196); c.close_path()
    P(); c.set_source_rgba(*GLASS, 0.92); c.fill(); c.save(); P(); c.clip(); c.rotate(-r); L = 100 - 200 * fill; c.move_to(-260, 320); c.line_to(-260, L); [c.line_to(-260 + 52 * i, L + 7 * math.sin(t * 5 + i * 1.2)) for i in range(11)]; c.line_to(260, 320); c.close_path(); c.set_source_rgb(*col); c.fill()
    [(c.arc(50 * math.sin(i * 2.3), 80 - (150 * fill) * ((t * 0.5 + i / 6) % 1), 6 + i % 3 * 2, 0, 7), c.set_source_rgba(1, 1, 1, 0.6), c.fill()) for i in range(6)] if bub else None; c.restore(); P(); stroke(c, INK, 11); rrect(c, -52, -212, 104, 24, 11); fillstroke(c, GLASS, INK, 9); c.arc(-44, -6, 48, 0.85 * math.pi, 1.25 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if face: [(c.arc(d * 28, 8, 8, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.new_sub_path(); c.arc(0, 18, 15, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)
    c.restore()


def ant(c, x, y, s, t, i=0, face=1, hat=False, steth=False, happy=True):
    if s < 0.03: return
    c.save(); c.translate(x, y - 5 * abs(math.sin(t * 9 + i)) * s); c.scale(s * face, s); A = (0.30, 0.16, 0.14)
    for j, q in enumerate((-26, 0, 26)): w = 13 * math.sin(t * 15 + j * 2 + i); c.move_to(q, 0); c.line_to(q + w * 0.6 - 9, 30); c.line_to(q + w, 58)
    c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, INK, 9); oval(c, -70, -10, 46, 34, -0.2); fillstroke(c, A, INK, 9); oval(c, 0, -4, 34, 25); fillstroke(c, A, INK, 9); c.move_to(66, -52); c.curve_to(72, -84, 94, -92, 106, -82); c.move_to(50, -54); c.curve_to(48, -88, 64, -104, 80, -102); stroke(c, INK, 8); c.arc(56, -24, 38, 0, 7); fillstroke(c, A, INK, 9)
    for q in (46, 74): c.arc(q, -30, 11, 0, 7); fillstroke(c, WHITE, INK, 4); c.arc(q + 2, -29, 5, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.new_sub_path(); c.arc(60, -14, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, WHITE, 5)
    if hat: c.move_to(28, -56); c.line_to(52, -118); c.line_to(80, -60); c.close_path(); fillstroke(c, (RED, BLUE, GOLD)[i % 3], INK, 7)
    if steth: c.arc(54, -58, 15, 0, 7); fillstroke(c, STEEL, INK, 7); c.move_to(24, 6); c.curve_to(20, 44, 58, 50, 62, 22); stroke(c, BLUE, 8); c.arc(62, 20, 10, 0, 7); fillstroke(c, STEEL, INK, 5)
    c.restore()


def cube(c, x, y, s, r=0.0, face=False):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -34, -34, 68, 68, 11); fillstroke(c, WHITE, INK, 8); c.move_to(-18, -20); c.line_to(4, -20); c.set_source_rgb(0.80, 0.86, 0.94); c.set_line_width(6); c.stroke(); c.restore()


def kidney(c, x, y, s, t, face=1, mood="ok", arm=0.0):
    """Kidney bouncer: shades, arms, no nonsense. (x, y) = centre."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.scale(s * face, s)
    for d, (hx, hy) in ((1, (150, -60 - 90 * arm)), (-1, (118, 70 - 50 * arm))):
        for q, lw in ((INK, 30), (KID, 16)): c.move_to(50, -20 if d > 0 else 50); c.line_to(104, 0 if d > 0 else 86); c.line_to(hx, hy); c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, q, lw)
        c.arc(hx, hy, 19, 0, 7); fillstroke(c, KID, INK, 8)
    c.move_to(30, -140); c.curve_to(-110, -170, -150, -20, -110, 80); c.curve_to(-80, 170, 60, 180, 78, 90); c.curve_to(86, 40, 26, 30, 28, -10); c.curve_to(30, -40, 92, -60, 86, -100); c.curve_to(80, -130, 56, -138, 30, -140); c.close_path(); fillstroke(c, KID, INK, 13); c.save(); c.translate(-26, -36); c.scale(face, 1)
    if mood == "ok": [(rrect(c, d * 32 - 26, -18, 52, 32, 10), fillstroke(c, INK, INK, 4)) for d in (-1, 1)]; c.move_to(-10, -8); c.line_to(10, -8); stroke(c, INK, 7); c.move_to(-16, 44); c.line_to(18, 40); stroke(c, INK, 8)
    else: [(c.arc(d * 28, -4, 21, 0, 7), fillstroke(c, WHITE, INK, 6), c.arc(d * 28, -3, 7, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; oval(c, 0, 48, 16, 20); fillstroke(c, (0.4, 0.06, 0.1), INK, 6)
    c.restore(); c.restore()


SHADES = [(0.99, 0.98, 0.90), (0.99, 0.96, 0.72), (0.99, 0.92, 0.50), (0.99, 0.86, 0.30), (0.98, 0.76, 0.20), (0.95, 0.62, 0.16), (0.88, 0.46, 0.16), (0.76, 0.30, 0.16), (0.62, 0.18, 0.16), (0.44, 0.14, 0.18), (0.32, 0.20, 0.16), (0.20, 0.16, 0.16), (0.24, 0.34, 0.22), (0.40, 0.56, 0.26), (0.62, 0.74, 0.34), (0.60, 0.72, 0.80), (0.80, 0.86, 0.90), (0.90, 0.90, 0.84), (0.96, 0.92, 0.78), (0.99, 0.94, 0.64)]


def wheel(c, x, y, R, rot):
    c.save(); c.translate(x, y); c.arc(0, 0, R + 26, 0, 7); fillstroke(c, PAPER, INK, 15); n = len(SHADES)
    for i, col in enumerate(SHADES): a = rot + i * 2 * math.pi / n; c.move_to(0, 0); c.arc(0, 0, R, a, a + 2 * math.pi / n); c.close_path(); fillstroke(c, col, INK, 6)
    c.arc(0, 0, R * 0.42, 0, 7); fillstroke(c, PAPER, INK, 12); c.restore()


# ------------------------------------------------------------------ shots
def study(c, t): bg(c, (0.96, 0.88, 0.72), WOOD2); [(rrect(c, x, 900, 250, 40, 6), fillstroke(c, WOOD, INK, 10), [(rrect(c, x + 14 + 38 * j, 900 - h, 32, h, 4), fillstroke(c, (RED, BLUE, GREEN, GOLD, ROBE)[(j + k) % 5], INK, 6)) for j, h in enumerate((110, 92, 120, 100, 84, 112))]) for k, x in enumerate((50, 780))]


def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.26), at(ck, HOOK, 0.62); study(c, t); cam(c, z=1.02 + 0.06 * clamp((t - 0.3) / 2) * (t < m), shake=kick(t, m, 26), t=t); study(c, t); s = 3.9; X, Y = 380, 1930; u = ease_inout((t - 0.35) / 0.6); sip = t > a and t < m; adult(c, 880, 1880, 2.5, t, "tee", "shock", ((-56, -212), (56, -212)) if t > a else ((-44, -98), (44, -98)), 3)
    hy = -110 - 72 * u + (3 * math.sin(t * 16) if sip else 0); hx = 78 - 22 * u
    if t < m: healer(c, X, Y, s, t, "wig", "flat" if t < a else "yum", ((-44, -98), (hx, hy))); flask(c, X + (hx + 16) * s, Y + (hy - 6) * s, 1.02, t, 0.75 - 0.3 * clamp((t - a) / max(m - a, 0.1)), r=-1.0 * u * clamp((t - 0.5) / 0.6)); tag(c, "WAIT, IS THAT..." if t < a else "SLUUURP.", 540, 780, pop(t, 0.15 if t < a else a), 92 if t < a else 130, INK, WHITE if t < a else PEE, -0.02)
    else: healer(c, X, Y, s, t, "wig", "wow", ((-60, -212), (78, -128))); flask(c, X + 92 * s, Y - 134 * s, 1.02, t, 0.42); burst(c, X, Y - 210 * s, (t - m) / 0.5, 190, 430, 18, GOLD, 15); tag(c, "MMM! SWEET!", 540, 770, pop(t, m), 124, WHITE, RED, -0.03)


def s_clue(c, ck, lips, t):
    t0 = ck.scene_t[CLUE][0]; a, m = at(ck, CLUE, 0.40), at(ck, CLUE, 0.80); study(c, t); cam(c, z=1.03, shake=kick(t, m, 34), t=t); study(c, t); healer(c, 270, 1880, 3.2, t, "wig", "think" if t < a else "happy", ((-44, -98), (40, -186)) if t < a else ((-44, -98), (72, -176))); c.save(); c.translate(750, 1390); c.rotate(0.03); SC(c, pop(t, t0 + 0.2)); rrect(c, -255, -350, 510, 720, 18); fillstroke(c, PAPER, INK, 14); text(c, "PATIENT NOTES", 0, -260, 58, INK); c.move_to(-210, -226); c.line_to(210, -226); stroke(c, INK, 7)
    for i, (lab, f) in enumerate((("COLOR: GOLD", 0.12), ("SMELL: ...", 0.26), ("TASTE: SWEET", 0.42))): T_ = at(ck, CLUE, f); text(c, lab, 0, -130 + 104 * i, 58, RED if i == 2 else INK) if t > T_ else None
    c.restore(); slam(c, "DIABETES", 745, 1610, 104, t, m, -0.08); tag(c, "OXFORD DOCTOR, 1674" if t < a else "A CLUE!", 540, 770, pop(t, t0 + 0.12 if t < a else a), 76 if t < a else 124, INK, WHITE if t < a else GOLD, -0.02)


def s_ants(c, ck, lips, t):
    t0 = ck.scene_t[ANTS][0]; a, m = at(ck, ANTS, 0.44), at(ck, ANTS, 0.70); bg(c, (1.0, 0.87, 0.62), (0.88, 0.66, 0.42)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); c.arc(880, 930, 84, 0, 7); fillstroke(c, SAFF, INK, 12); [(c.move_to(x - 70, GROUND), c.line_to(x - 70, 1180), c.curve_to(x - 70, 1080, x + 70, 1080, x + 70, 1180), c.line_to(x + 70, GROUND), c.close_path(), fillstroke(c, (0.94, 0.74, 0.50), INK, 11)) for x in (110, 300)]
    healer(c, 250, 1880, 3.1, t, "guru", "happy", ((-44, -98), (76, -160)))
    def pot(x, y, s, col): c.save(); c.translate(x, y); SC(c, s); c.move_to(-60, -150); c.curve_to(-150, -110, -140, 10, -60, 10); c.line_to(60, 10); c.curve_to(140, 10, 150, -110, 60, -150); c.close_path(); fillstroke(c, (0.76, 0.42, 0.26), INK, 12); oval(c, 0, -152, 74, 20); fillstroke(c, col, INK, 11); c.restore()
    pot(740, 1800, 1.35 * pop(t, t0 + 0.2), PEE)
    if t > m - 0.1:
        for i in range(8): u = clamp((t - m - 0.10 * i) / 0.8); ox = (560, 640, 720, 800, 880, 960, 660, 820)[i]; oy = (1880, 1850, 1885, 1850, 1885, 1850, 1560, 1560)[i]; sd = 1 if i % 2 else -1; ant(c, ox + sd * 700 * (1 - ease_out(u)), oy, 0.72, t, i, -sd, hat=u >= 1 and i % 2 == 0) if u > 0 else None
    if t > m: tag(c, "5 STARS", 540, 770, pop(t, m), 118, WHITE, RED, -0.02); [text(c, "\u2605", 560 + 90 * i, 1330, 90 * max(pop(t, m + 0.4 + 0.08 * i), 0.02), GOLD) if 0 else (c.new_path(), [c.line_to(560 + 90 * i + (38 if j % 2 == 0 else 16) * pop(t, m + 0.4 + 0.08 * i) * math.cos(j * math.pi / 5 - math.pi / 2), 1330 + (38 if j % 2 == 0 else 16) * pop(t, m + 0.4 + 0.08 * i) * math.sin(j * math.pi / 5 - math.pi / 2)) for j in range(10)], c.close_path(), fillstroke(c, GOLD, INK, 7)) for i in range(5) if t > m + 0.45 + 0.08 * i]
    elif t > a: tag(c, "\"HONEY URINE\"", 540, 770, pop(t, a), 104, INK, PEE, -0.02)
    else: tag(c, "ANCIENT INDIA", 540, 770, pop(t, t0 + 0.12), 104, INK, WHITE, -0.02)


def s_why(c, ck, lips, t):
    t0 = ck.scene_t[WHY][0]; m = at(ck, WHY, 0.58); o = t > m; bg(c, (1.0, 0.88, 0.86), (0.96, 0.72, 0.70)); cam(c, z=1.03, shake=(kick(t, m, 20) + 6) if o else 0, t=t); c.rectangle(-60, 930, 1200, 250); fillstroke(c, BLOOD, INK, 14); [(oval(c, (x + t * 210) % 1300 - 100, 985 + 60 * (i % 3), 40, 27), c.set_source_rgb(0.74, 0.16, 0.20), c.fill()) for i, x in enumerate(range(0, 1300, 150))]
    rrect(c, 250, 1690, 580, 170, 30); fillstroke(c, (0.99, 0.95, 0.80), INK, 14); g = clamp((t - m) / 2.2) if o else 0; c.save(); rrect(c, 256, 1696, 568, 158, 26); c.clip(); c.rectangle(250, 1850 - 120, 580, 200); c.set_source_rgb(*PEE); c.fill(); c.restore(); text(c, "PEE", 540, 1816, 76, INK)
    n = 5 if not o else 14
    for i in range(n):
        u = (t * (0.75 if not o else 1.0) + i / n) % 1; x0 = 540 + 90 * math.sin(i * 2.4)
        if not o: y = 1180 + 230 * math.sin(math.pi * u); cube(c, x0 + 20 * math.sin(t * 5 + i), y, 0.78, t * 3 + i)
        else: cube(c, x0 + 70 * math.sin(i * 1.7), 1180 + 560 * u * u + 30 * u, 0.86, t * 4 + i)
    ar = 0.5 + 0.5 * math.sin(t * 9.4); kidney(c, 210, 1440, 1.18 * pop(t, t0 + 0.12), t, 1, "ok" if not o else "panic", ar if not o else 1.0); kidney(c, 870, 1440, 1.18 * pop(t, t0 + 0.2), t, -1, "ok" if not o else "panic", 1 - ar if not o else 1.0)
    if o: [cube(c, 290 + 64 * i, 1680 - 40 * (i % 2) * g, 0.80 * clamp(g * 9 - i), 0.3 * i) for i in range(9)]
    tag(c, "SUGAR STAYS IN" if not o else "TOO MUCH SUGAR!", 540, 770, pop(t, t0 + 0.15 if not o else m), 92, INK if not o else WHITE, WHITE if not o else RED, -0.02)


def s_wheel(c, ck, lips, t):
    t0 = ck.scene_t[WHEEL][0]; a, m = at(ck, WHEEL, 0.40), at(ck, WHEEL, 0.72); bg(c, (0.86, 0.90, 0.80), STONE); cam(c, z=1.03, shake=kick(t, m, 18), t=t); v = clamp((t - t0) / max(m - t0, 0.1)); rot = 16 * ease_out(v); R = 330; wheel(c, 640, 1360, R * max(pop(t, t0 + 0.05), 0.05), rot); c.save(); c.translate(640, 1360); c.rotate(-math.pi / 2); c.move_to(R + 60, -34); c.line_to(R - 24, 0); c.line_to(R + 60, 34); c.close_path(); fillstroke(c, RED, INK, 12); c.restore(); text(c, "PEE" if t < m else "???", 640, 1392, 92, INK); healer(c, 200, 1890, 2.8, t, "cap", "think" if t < m else "flat", ((-44, -98), (62, -186)) if t < m else ((-66, -170), (66, -170)))
    if t < a: tag(c, "THE PEE WHEEL", 540, 770, pop(t, t0 + 0.12), 100, INK, PEE, -0.02)
    elif t < m: tag(c, "20+ SHADES OF PEE", 540, 770, pop(t, a), 86, INK, WHITE, -0.02)
    else: tag(c, "LOTS OF GUESSING", 540, 770, pop(t, m), 92, WHITE, RED, -0.02); speech(c, 330, 985, "UHH... HUMORS?", pop(t, m + 0.3), (-110, 190), 58)


def s_boil(c, ck, lips, t):
    t0 = ck.scene_t[BOIL][0]; m = at(ck, BOIL, 0.66); o = t > m; bg(c, (0.94, 0.90, 0.82), WOOD); cam(c, z=1.03, shake=kick(t, m, 30) + (3 if not o else 0), t=t); g = clamp((t - t0 - 0.2) / max(m - t0 - 0.2, 0.2)); healer(c, 230, 1880, 3.0, t, "dob", "think" if not o else "wow", ((-44, -98), (60, -150)) if not o else ((-60, -210), (64, -210)))
    [(c.move_to(x, 1880), c.line_to(x + d * 40, 1640)) for x, d in ((560, 1), (960, -1))]; stroke(c, INK, 21)
    for i in range(5 if not o else 0): x = 640 + 60 * i; h = 110 + 34 * math.sin(t * 13 + i * 2); c.move_to(x - 34, 1850); c.curve_to(x - 44, 1800, x - 6, 1790, x, 1850 - h); c.curve_to(x + 8, 1790, x + 44, 1800, x + 34, 1850); c.close_path(); fillstroke(c, SAFF, INK, 9); oval(c, x, 1836, 14, 24); c.set_source_rgb(*GOLD); c.fill()
    [(c.arc(760 + 150 * math.sin(i * 2.1 + t) * (0.5 + u), 1450 - 420 * u, 40 + 44 * u, 0, 7), c.set_source_rgba(1, 1, 1, 0.75 * (1 - u)), c.fill()) for i, u in enumerate((t * 0.7 + j / 8) % 1 for j in range(8))] if not o else None
    c.save(); c.translate(760, 1560); c.move_to(-200, -90); c.curve_to(-190, 110, 190, 110, 200, -90); c.close_path(); fillstroke(c, STEEL, INK, 14); c.save(); c.move_to(-196, -90); c.curve_to(-186, 104, 186, 104, 196, -90); c.close_path(); c.clip(); L = -70 + 110 * g; c.rectangle(-220, L, 440, 300); c.set_source_rgb(*PEE) if not o else c.set_source_rgba(0, 0, 0, 0); c.fill(); c.restore(); c.move_to(-200, -90); c.curve_to(-190, 110, 190, 110, 200, -90); c.close_path(); stroke(c, INK, 14); c.restore()
    if o: k = pop(t, m, 0.35); c.save(); c.translate(760, 1476); SC(c, k); c.move_to(-170, 0); c.curve_to(-90, -40, -60, -170, 0, -180); c.curve_to(60, -170, 90, -40, 170, 0); c.close_path(); fillstroke(c, WHITE, INK, 13); r = random.Random(3); [(c.rectangle(r.uniform(-90, 80), r.uniform(-90, -14), 12, 12), c.set_source_rgb(0.78, 0.84, 0.92), c.fill()) for _ in range(16)]; c.restore(); [(c.save(), c.translate(760, 1390), c.rotate(-math.pi / 2 + (i - 3) * 0.42), c.move_to(160, 0), c.line_to(225 + 14 * math.sin(t * 9), 0), stroke(c, GOLD, 16), c.restore()) for i in range(7)]
    tag(c, "BOILED PEE, 1776" if not o else "SUGAR!", 540, 770, pop(t, t0 + 0.12 if not o else m), 88 if not o else 140, INK if not o else WHITE, WHITE if not o else RED, -0.02)


def s_strip(c, ck, lips, t):
    t0 = ck.scene_t[STRIP][0]; m = at(ck, STRIP, 0.52); bg(c, (0.86, 0.95, 0.98), (0.66, 0.80, 0.88)); cam(c, z=1.03, shake=kick(t, m, 16), t=t)
    if t < m:
        d = ease_inout((t - t0 - 0.2) / 0.5); q = clamp((t - t0 - 0.8) / 0.6); c.save(); c.translate(540, 1240 + 170 * d); rrect(c, -58, -260, 116, 560, 20); fillstroke(c, WHITE, INK, 13); [(rrect(c, -36, 90 + 66 * i, 72, 52, 8), fillstroke(c, tuple(u + (v - u) * q for u, v in zip((0.96, 0.92, 0.60), ((0.36, 0.70, 0.42), (0.28, 0.52, 0.66), (0.62, 0.40, 0.26))[i])), INK, 7)) for i in range(3)]; [(c.arc(e * 22, -150, 8, 0, 7), c.set_source_rgb(*INK), c.fill()) for e in (-1, 1)]; c.new_sub_path(); c.arc(0, -138, 16, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7); c.restore(); c.move_to(330, 1500); c.line_to(370, 1840); c.line_to(710, 1840); c.line_to(750, 1500); c.close_path(); c.set_source_rgba(*PEE, 0.42); c.fill_preserve(); stroke(c, INK, 15); rrect(c, 310, 1470, 460, 50, 20); fillstroke(c, GLASS, INK, 13); tag(c, "I'LL TASTE IT.", 540, 770, pop(t, t0 + 0.15), 108, INK, WHITE, -0.02); return
    for i, (x, w) in enumerate(((190, "wig"), (540, "dob"), (890, "cap"))): j = 70 * abs(math.sin(t * 6 + i)); healer(c, x, 1870 - j, 2.5, t, w, "happy", ((-60, -214), (60, -214)))
    confetti(c, t, 34, 900); tag(c, "THANK YOU!!!", 540, 770, pop(t, m), 126, WHITE, RED, -0.03)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.36); b = at(ck, END, 0.78); e = ck.times[END][1] + 0.35; o = t > e; bg(c, (0.90, 0.95, 0.88), (0.68, 0.78, 0.64)); cam(c, z=1.03, shake=kick(t, m, 12) + kick(t, e, 24), t=t); character(c, "doc", 260, 1870, 3.1, "shocked" if o else "point", t, 1, False, 0 if o else lips.level(t), 0.8 if o else 0)
    if not o:
        for i, (lab, T_) in enumerate((("ALWAYS THIRSTY", t0 + 0.35), ("ALWAYS PEEING", at(ck, END, 0.22)), ("VERY TIRED", at(ck, END, 0.34)))):
            k = pop(t, T_)
            if k > 0.03: y = 1130 + 190 * i; c.save(); c.translate(745, y); SC(c, k); rrect(c, -270, -74, 540, 148, 24); fillstroke(c, WHITE, INK, 12); c.arc(-206, 0, 40, 0, 7); fillstroke(c, (BLUE, PEE, ROBE)[i], INK, 9); text(c, lab, 46, 16, 43, INK); c.restore()
        tag(c, "SOUND FAMILIAR?" if t < m + 0.1 else "GET CHECKED" if t < b else "NOT BY ANTS", 540, 770, pop(t, t0 + 0.12 if t < m + 0.1 else m + 0.1 if t < b else b), 92 if t < m + 0.1 else 118, INK if t < m + 0.1 else WHITE, WHITE if t < m + 0.1 else RED, -0.02)
    else: ant(c, 750 + 500 * (1 - ease_out((t - e) / 0.35)), 1790, 2.5, t, 0, -1, steth=True); speech(c, 700, 1290, "NEXT PATIENT!", pop(t, e + 0.3), (-20, 200), 78); tag(c, "DR. ANT", 540, 780, pop(t, e + 0.15), 130, INK, GOLD, -0.03)


DRAW = [s_hook, s_clue, s_ants, s_why, s_wheel, s_boil, s_strip, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"hmm7": 0.7, "slurp": 1.3, "wow7": 1.2, "scratchy": 1.0, "ding7": 0.6, "stampd7": 0.5, "sitar": 2.0, "antmarch": 1.8, "stars": 0.8, "bounce7": 1.8, "spill": 2.0, "wheelsp": 2.4, "womp7": 1.0, "boil": 2.6, "sugar7": 1.2, "plip": 0.6, "scan7": 0.8, "cheer7": 1.8, "pops3": 0.3, "drant": 0.9}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35
    ev = [(0.15, "hmm7"), (A(HOOK, 0.26), "slurp"), (A(HOOK, 0.62), "wow7"), (S(CLUE) + 0.3, "scratchy"), (A(CLUE, 0.42), "ding7"), (A(CLUE, 0.80), "stampd7"), (S(ANTS) + 0.05, "sitar"), (A(ANTS, 0.70), "antmarch"), (A(ANTS, 0.70) + 0.45, "stars"), (S(WHY) + 0.15, "bounce7"), (A(WHY, 0.58), "spill"), (S(WHEEL) + 0.05, "wheelsp"), (A(WHEEL, 0.72), "womp7"), (S(BOIL) + 0.1, "boil"), (A(BOIL, 0.66), "sugar7"), (S(STRIP) + 0.55, "plip"), (S(STRIP) + 0.95, "scan7"), (A(STRIP, 0.52), "cheer7"), (S(END) + 0.35, "pops3"), (A(END, 0.22), "pops3"), (A(END, 0.34), "pops3"), (A(END, 0.36) + 0.1, "ding7"), (e + 0.1, "drant")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "hmm7": return 0.09 * (S(180 + 26 * t) + 0.5 * S(360 + 52 * t)) * fade
    if kind == "slurp": return 0.14 * lo(3) * fade * (0.45 + 0.55 * (np.sin(2 * np.pi * (24 + 16 * t) * t) > 0)) + 0.06 * S(300 + 620 * t / d + 60 * np.sin(2 * np.pi * 21 * t)) * fade
    if kind == "wow7": return arp((784, 988, 1175, 1568), 0.07, 0.06, 3.4) + 0.12 * S(320 + 700 * np.minimum(t, 0.1) / 0.1) * np.exp(-t * 13)
    if kind == "scratchy": return 0.10 * (nz - lo(6)) * 0.6 * np.abs(np.sin(2 * np.pi * 5.5 * t)) * end
    if kind == "ding7": return 0.10 * (S(1047) + 0.5 * S(2094)) * np.exp(-t * 8) * end
    if kind == "stampd7": return 0.26 * S(100) * np.exp(-t * 17) + 0.11 * lo(4) * np.exp(-t * 32)
    if kind == "sitar":
        F = (294, 311, 370, 392, 440, 392, 370, 294); return sum(0.05 * (S(f) + 0.6 * S(2 * f + 1.5) + 0.45 * S(3 * f + 3) + 0.3 * S(5 * f)) * (t > i * 0.22) * np.exp(-np.maximum(0, t - i * 0.22) * 4.5) for i, f in enumerate(F)) * end + 0.022 * (S(147) + S(220)) * fade
    if kind == "antmarch": q = t % 0.09; return 0.09 * S(np.where(np.floor(t / 0.09) % 2 == 0, 1150, 900)) * np.exp(-q * 60) * end + 0.05 * S(196 * np.where((t % 0.72) < 0.36, 1, 1.335)) * np.exp(-(t % 0.36) * 8) * end
    if kind == "stars": return arp((1047, 1175, 1319, 1568, 2093), 0.08, 0.05, 6)
    if kind == "bounce7": q = t % 0.27; return 0.12 * S(260 + 900 * q) * np.exp(-q * 15) * end
    if kind == "spill": q = t % 0.055; return 0.09 * S(900 + 500 * np.sin(np.floor(t / 0.055) * 2.9)) * np.exp(-q * 60) * end + 0.05 * S(720 - 300 * t / d) * (np.sin(2 * np.pi * 5 * t) > 0) * end
    if kind == "wheelsp": ph = np.cumsum(26 * np.exp(-t * 1.25) + 1.2) / sr; q = ph % 1; return 0.17 * S(1250) * np.exp(-q * 13) * end + 0.05 * lo(3) * np.exp(-q * 13) * end
    if kind == "womp7": return 0.08 * sum(S(f) * (t > a) * np.exp(-np.maximum(0, t - a) * 5) for f, a in ((262, 0), (247, 0.2), (220, 0.4))) * end
    if kind == "boil": q = t % 0.10; return 0.08 * S(230 + 170 * np.sin(np.floor(t / 0.10) * 2.4) + 900 * q) * np.exp(-q * 22) * end + 0.035 * lo(3) * fade
    if kind == "sugar7": return arp((1319, 1568, 1976, 2637), 0.07, 0.045, 4) + 0.055 * sum(S(f) for f in (392, 523, 659)) * np.exp(-t * 3) * end
    if kind == "plip": return 0.18 * S(480 + 900 * t) * np.exp(-t * 12)
    if kind == "scan7": return arp((880, 1109, 1319), 0.16, 0.08, 8)
    if kind == "cheer7": return arp((523, 659, 784, 1047, 1319), 0.09, 0.055, 3) + 0.06 * lo(5) * fade * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))
    if kind == "pops3": return 0.18 * S(360 + 900 * t) * np.exp(-t * 16)
    return arp((392, 523, 392, 659), 0.12, 0.08, 6) + 0.04 * S(1500 + 300 * np.sin(2 * np.pi * 12 * t)) * np.exp(-t * 5)
