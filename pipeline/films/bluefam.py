"""175 "The blue family": hand-animated Reel. Blue skin, brown blood, and a doctor with a very strange idea."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti

# beats (briefs/175_the_blue_family.json)
HOOK, HILLS, OLD, BLOOD, GENE, IDEA, PINKB, END = range(8)
SHOTS = [HOOK, HILLS, OLD, BLOOD, GENE, IDEA, PINKB, END]
SKINB, SKINP, DYE, DYE2, HILL1, HILL2, HILL3, SKY, WOOD, WOOD2, BROWN, BROWN2, REDC, REDC2, GREEN, STEEL, VEIN, VEIN2 = (0.46, 0.62, 0.92), (0.99, 0.84, 0.74), (0.14, 0.26, 0.86), (0.08, 0.16, 0.60), (0.46, 0.68, 0.48), (0.36, 0.58, 0.42), (0.27, 0.48, 0.37), (0.98, 0.90, 0.74), (0.64, 0.44, 0.30), (0.44, 0.28, 0.19), (0.46, 0.26, 0.17), (0.30, 0.16, 0.11), (0.92, 0.26, 0.26), (0.68, 0.14, 0.18), (0.26, 0.64, 0.42), (0.82, 0.86, 0.90), (0.98, 0.74, 0.70), (0.86, 0.48, 0.48)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0
mix = lambda a, b, k: tuple(u + (v - u) * clamp(k) for u, v in zip(a, b))


# ------------------------------------------------------------------ cast
def folk(c, x, y, s, t, skin=SKINB, kind="man", mood="calm", hands=None, col=None, hair=(0.40, 0.25, 0.16), lift=0.0, old=False):
    """kind: man | woman | boy | girl. (x, y) = feet. hands = ((lx, ly), (rx, ry)) local. mood: calm | happy | shock | shy | sleep."""
    if s < 0.03: return
    kid = kind in ("boy", "girl"); s = s * (0.72 if kid else 1); fem = kind in ("woman", "girl"); b = 1.5 * math.sin(t * 2.2 + x); col = col or ((0.90, 0.50, 0.42) if fem else (0.94, 0.80, 0.50)); hands = hands or ((-36, -96), (36, -96)); hair = (0.86, 0.86, 0.88) if old else hair
    c.save(); c.translate(x, y - lift); c.scale(s, s); [(c.move_to(d * 9, -66), c.line_to(d * 12, -3), c.line_to(d * 23, -2)) for d in (-1, 1)]; stroke(c, INK, 6); c.translate(0, b)
    if fem: c.move_to(-17, -170); c.line_to(17, -170); c.line_to(38, -48); c.line_to(-38, -48); c.close_path(); fillstroke(c, col, INK, 5); c.move_to(-12, -140); c.line_to(12, -140); c.line_to(22, -54); c.line_to(-22, -54); c.close_path(); fillstroke(c, WHITE, INK, 3.5)
    else: rrect(c, -22, -172, 44, 80, 10); fillstroke(c, col, INK, 5); c.rectangle(-21, -100, 42, 42); fillstroke(c, (0.36, 0.40, 0.52), INK, 5); [(c.move_to(d * 13, -98), c.line_to(d * 13, -171)) for d in (-1, 1)]; stroke(c, (0.46, 0.28, 0.20), 6)
    for d, (hx, hy) in zip((-1, 1), hands):
        c.move_to(d * 19, -160); c.line_to((d * 19 + hx) / 2 + d * 9, (-160 + hy) / 2 + 8); c.line_to(hx, hy); stroke(c, INK, 6.5); c.arc(hx, hy, 8.5, 0, 7); fillstroke(c, skin, INK, 4)
    c.translate(0, -206)
    if fem: c.arc(0, -4, 36, 0.86 * math.pi, 2.14 * math.pi); c.line_to(30, 26); c.line_to(-30, 26); c.close_path(); fillstroke(c, hair, INK, 4.5)
    c.arc(0, 0, 29, 0, 7); fillstroke(c, skin, INK, 5)
    if fem: c.arc(0, -3, 30, 1.08 * math.pi, 1.92 * math.pi); c.curve_to(6, -10, -6, -26, -28, -13); c.close_path(); fillstroke(c, hair, INK, 3.5)
    else: c.arc(0, -8, 28, 1.02 * math.pi, 1.98 * math.pi); c.close_path(); fillstroke(c, hair, INK, 3.5); (c.move_to(-46, -16), c.curve_to(-20, -8, 20, -8, 46, -16), c.curve_to(20, -28, -20, -28, -46, -16), c.close_path(), fillstroke(c, (0.90, 0.78, 0.50), INK, 4), rrect(c, -22, -48, 44, 30, 10), fillstroke(c, (0.90, 0.78, 0.50), INK, 4)) if kind == "man" else None
    for d in (-1, 1):
        if mood in ("happy", "sleep"): c.new_sub_path(); c.arc(d * 11, 0 if mood == "happy" else -5, 5.5, (1.1 if mood == "happy" else 0.1) * math.pi, (1.9 if mood == "happy" else 0.9) * math.pi); stroke(c, INK, 3.3)
        elif mood == "shock": c.arc(d * 11, -3, 7.5, 0, 7); fillstroke(c, WHITE, INK, 2.6); c.arc(d * 11, -2, 3, 0, 7); c.set_source_rgb(*INK); c.fill()
        else: c.arc(d * 11 + (4 if mood == "shy" else 0), -2 + (4 if mood == "shy" else 0), 3.6, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "shy": c.move_to(d * 5, -11); c.line_to(d * 17, -8); stroke(c, INK, 3)
    if mood == "happy": c.new_sub_path(); c.arc(0, 7, 10, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.5)
    elif mood == "shock": oval(c, 0, 15, 5, 6.5); c.set_source_rgb(*INK); c.fill()
    elif mood == "shy": c.new_sub_path(); c.arc(0, 21, 8, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 3.3)
    else: c.move_to(-8, 13); c.line_to(8, 13); stroke(c, INK, 3.3)
    if old and not fem: c.move_to(-20, 12); c.curve_to(-18, 48, 18, 48, 20, 12); c.curve_to(10, 22, -10, 22, -20, 12); c.close_path(); fillstroke(c, hair, INK, 3.5)
    c.restore()


def hills(c, t, sky=SKY):
    c.arc(820, 860, 90, 0, 7); c.set_source_rgb(1.0, 0.78, 0.40); c.fill()
    for y, col, a, f in ((1130, HILL1, 90, 0.006), (1290, HILL2, 70, 0.008), (1450, HILL3, 50, 0.010)): c.move_to(-60, 2000); [c.line_to(x, y + a * math.sin(x * f + y)) for x in range(-60, 1160, 20)]; c.line_to(1160, 2000); c.close_path(); fillstroke(c, col, INK, 11)
    c.move_to(640, 1500); c.curve_to(560, 1600, 760, 1680, 600, 2000); c.line_to(840, 2000); c.curve_to(900, 1700, 700, 1610, 700, 1500); c.close_path(); fillstroke(c, (0.58, 0.80, 0.94), INK, 10)


def cabin(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); [(rrect(c, -150, -52 - 44 * i, 300, 48, 22), fillstroke(c, WOOD, INK, 7)) for i in range(4)]; c.move_to(-185, -176); c.line_to(0, -300); c.line_to(185, -176); c.close_path(); fillstroke(c, WOOD2, INK, 10); c.rectangle(80, -310, 44, 80); fillstroke(c, STEEL, INK, 8); rrect(c, -34, -120, 68, 118, 8); fillstroke(c, WOOD2, INK, 8); c.restore()


def syringe(c, x, y, s, r, fill=1.0, col=DYE):
    """Big cartoon syringe pointing right; (x, y) = needle tip."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(0, 0); c.line_to(-90, 0); stroke(c, INK, 12); c.move_to(-4, 0); c.line_to(-90, 0); stroke(c, STEEL, 4); rrect(c, -380, -52, 292, 104, 18); fillstroke(c, WHITE, INK, 12); w = 268 * fill; rrect(c, -100 - w, -40, w, 80, 10); c.set_source_rgb(*col); c.fill(); px = -106 - w; c.rectangle(px - 12, -42, 18, 84); fillstroke(c, INK, INK, 3); c.move_to(px, 0); c.line_to(px - 230, 0); stroke(c, INK, 24); c.move_to(px, 0); c.line_to(px - 226, 0); stroke(c, STEEL, 10); rrect(c, px - 250, -48, 26, 96, 8); fillstroke(c, STEEL, INK, 9); [(c.move_to(-140 - 50 * i, -50), c.line_to(-140 - 50 * i, -24)) for i in range(5)]; stroke(c, INK, 5); c.restore()


def cell(c, x, y, s, t, k=0.0, mood="happy", r=0.0):
    """Red blood cell. k = 0 red, 1 brown."""
    c.save(); c.translate(x, y + 7 * math.sin(t * 3 + x * 0.01) * s); c.rotate(r + 0.08 * math.sin(t * 2 + y)); c.scale(s, s); oval(c, 0, 0, 104, 78); fillstroke(c, mix(REDC, BROWN, k), INK, 11); oval(c, 0, 4, 58, 38); c.set_source_rgba(*mix(REDC2, BROWN2, k), 0.55); c.fill()
    for d in (-1, 1):
        c.arc(d * 25, -10, 16, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 25 + 2, -8, 6.5, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "sad": c.save(); c.arc(d * 25, -10, 14, 0, 7); c.clip(); c.rectangle(d * 25 - 18, -30, 36, 17); c.set_source_rgb(*mix(REDC, BROWN, k)); c.fill(); c.restore()
    c.new_sub_path(); (c.arc(0, 14, 17, 0.1 * math.pi, 0.9 * math.pi) if mood == "happy" else c.arc(0, 38, 14, 1.15 * math.pi, 1.85 * math.pi)); stroke(c, INK, 7); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.52); bg(c, (0.99, 0.91, 0.76), (0.82, 0.64, 0.46)); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.3), shake=kick(t, 0.05, 12) + kick(t, m, 26), t=t); rrect(c, 60, 690, 960, 960, 20); fillstroke(c, WOOD, INK, 15); rrect(c, 104, 734, 872, 872, 10); fillstroke(c, (0.90, 0.86, 0.74), INK, 10); c.save(); rrect(c, 108, 738, 864, 864, 8); c.clip(); md = "calm" if t < m else "shock"
    for i, (x, y, s, kd, cl) in enumerate(((300, 1600, 2.75, "man", None), (560, 1600, 2.7, "woman", None), (790, 1600, 2.7, "man", (0.60, 0.74, 0.56)), (180, 1720, 2.6, "girl", (0.94, 0.70, 0.40)), (430, 1720, 2.6, "boy", (0.80, 0.52, 0.44)), (680, 1720, 2.6, "girl", (0.62, 0.72, 0.60)), (900, 1720, 2.6, "boy", None))): folk(c, x, y, s, t, SKINB if t > 0.12 + 0.09 * i else SKINP, kd, md, None, cl)
    c.restore(); q = 0.5 - clamp(t / 0.15); (c.rectangle(-300, -300, 1700, 2600), c.set_source_rgba(1, 1, 1, 0.8 * q), c.fill()) if q > 0 else None
    if t < m: tag(c, "FAMILY PHOTO", 540, 1725, pop(t, 0.35), 84, INK, WHITE, -0.02)
    else: k = ease_out((t - m) / 0.28); syringe(c, 420 + 480 * k, 1740, 1.45, -0.03, 1.0); tag(c, "THE CURE: MORE BLUE", 540, 1540, pop(t, m + 0.2), 72, WHITE, DYE, -0.02)


def s_hills(c, ck, lips, t):
    t0 = ck.scene_t[HILLS][0]; m = at(ck, HILLS, 0.64); bg(c, SKY, HILL3); cam(c, z=1.03 + 0.02 * (t - t0) / 4, shake=kick(t, m, 12), t=t); hills(c, t); cabin(c, 230, 1560, 1.15); [puff(c, 340, 1200, ((t * 0.5 + i / 3) % 1), 0.7, 4, i) for i in range(3)]
    for i, (x, kd, cl) in enumerate(((330, "woman", None), (510, "boy", None), (940, "man", (0.60, 0.74, 0.56)))): folk(c, x, 1840, 2.25 * pop(t, t0 + 0.25 + 0.16 * i), t, SKINB, kd, "calm" if t < m else "shy", None, cl)
    tag(c, "KENTUCKY, USA", 500, 780, pop(t, t0 + 0.15) if t < m else 0, 88, INK, GOLD, -0.02)
    if t > m: [text(c, "?", x, y + 14 * math.sin(t * 3 + x), 150, col) for x, y, col in ((330, 1240, RED), (560, 1180, WHITE), (930, 1210, RED))]; tag(c, "WHY BLUE?", 500, 800, pop(t, m), 112, WHITE, DYE, -0.03)


def s_old(c, ck, lips, t):
    t0 = ck.scene_t[OLD][0]; m = at(ck, OLD, 0.52); bg(c, (0.88, 0.94, 0.90), (0.62, 0.76, 0.66)); cam(c, z=1.03, shake=kick(t, m, 14), t=t)
    if t < m:
        character(c, "doc", 260, 1820, 2.8, "think", t, 1, t % 3 < 0.1); folk(c, 800, 1820, 2.8, t, SKINB, "man", "calm"); c.move_to(320, 1470); c.curve_to(420, 1680, 640, 1680, 790, 1480); stroke(c, INK, 14); c.arc(794, 1470, 30, 0, 7); fillstroke(c, STEEL, INK, 9); rrect(c, 210, 700, 660, 390, 24); fillstroke(c, PAPER, INK, 14)
        for i, (lab, v) in enumerate((("HEART:", "FINE"), ("LUNGS:", "FINE"), ("COLOR:", "BLUE"))): T_ = t0 + 0.2 + 0.32 * i; (text(c, lab, 400, 800 + 110 * i, 76, INK), text(c, v, 690, 800 + 110 * i, 80, GREEN if i < 2 else DYE)) if t > T_ else None
        return
    j = 34 * abs(math.sin(t * 6)); folk(c, 260, 1820, 2.7, t, SKINB, "woman", "happy", ((-44, -190), (44, -190)), None, old=True, lift=j); folk(c, 830, 1820, 2.7, t + 1, SKINB, "man", "happy", ((-44, -190), (44, -190)), (0.60, 0.74, 0.56), old=True, lift=34 - j); c.save(); c.translate(545, 1700); rrect(c, -170, -90, 340, 200, 18); fillstroke(c, WHITE, INK, 12); c.rectangle(-170, -20, 340, 30); c.set_source_rgb(*SKINB); c.fill(); text(c, "85", 0, -110, 170, RED); [(oval(c, d * 48, -262 + 4 * math.sin(t * 16 + d), 12, 22), fillstroke(c, (1.0, 0.6, 0.2), INK, 5)) for d in (-1, 1)]; c.restore(); tag(c, "80 AND THRIVING", 540, 800, pop(t, m), 92, INK, GOLD, -0.02); confetti(c, t, 34)


def s_blood(c, ck, lips, t):
    t0 = ck.scene_t[BLOOD][0]; m = at(ck, BLOOD, 0.44); f = at(ck, BLOOD, 0.74); k = ease_inout((t - m) / 0.5)
    bg(c, VEIN, VEIN); cam(c, z=1.03, shake=kick(t, m, 16), t=t); [(c.move_to(-60, y), c.curve_to(300, y - 50 + 16 * math.sin(t * 2), 760, y + 60, 1140, y), stroke(c, INK, 40), c.move_to(-60, y), c.curve_to(300, y - 50 + 16 * math.sin(t * 2), 760, y + 60, 1140, y), stroke(c, VEIN2, 22)) for y in (700, 1660)]
    for i in range(9): u = (t * 0.16 + i / 9) % 1; y = (900, 1160, 1430)[i % 3] + 34 * math.sin(i * 2.3); bad = i % 3 != 1; cell(c, -140 + 1360 * u, y, 1.0 + 0.12 * (i % 2), t, k if bad else 0, "sad" if bad and t > m else "happy")
    if t > m: tag(c, "CHOCOLATE BROWN", 540, 1290, pop(t, m + 0.1), 84, WHITE, BROWN, -0.02)
    else: tag(c, "NORMAL BLOOD: RED", 540, 1290, pop(t, t0 + 0.2), 74, WHITE, REDC, 0.02)
    if t > f: q = pop(t, f); c.save(); c.translate(540, 1770); SC(c, q); rrect(c, -440, -90, 880, 180, 24); fillstroke(c, WHITE, INK, 12); c.arc(-330, 0, 50, 0, 7); fillstroke(c, BROWN, INK, 9); text(c, "+ SKIN =", -110, 24, 72, INK); c.arc(150, 0, 50, 0, 7); fillstroke(c, SKINB, INK, 9); text(c, "BLUE", 310, 25, 80, DYE); c.restore()


def s_gene(c, ck, lips, t):
    t0 = ck.scene_t[GENE][0]; m = at(ck, GENE, 0.56); bg(c, (0.95, 0.92, 0.98), (0.76, 0.70, 0.86)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); folk(c, 230, 1450, 2.15, t, SKINP, "man", "calm"); folk(c, 850, 1450, 2.15, t, SKINP, "woman", "calm")
    for x, T_ in ((230, t0 + 0.35), (850, t0 + 0.6)):
        z = pop(t, T_); u = ease_in((t - m + 0.35) / 0.35) if t > m - 0.35 else 0; X, Y = x + (540 - x) * u, 1120 + 440 * u; X += (170 if x < 540 else -170) * (1 - u); (c.save(), c.translate(X, Y), SC(c, z * (1 - 0.5 * u)), c.rotate(0.1 * math.sin(t * 4 + x)), rrect(c, -62, -80, 124, 160, 16), fillstroke(c, WHITE, INK, 10), rrect(c, -44, -62, 88, 124, 10), fillstroke(c, SKINB, INK, 6), text(c, "B", 0, 30, 84, WHITE), c.restore()) if z and u < 1 else None
    tag(c, "HIDDEN BLUE GENES", 540, 770, pop(t, t0 + 0.2) if t < m else 0, 78, INK, GOLD, -0.02)
    if t > m: folk(c, 540, 1860, 2.75 * pop(t, m), t, SKINB, "boy", "happy", ((-50, -190), (50, -190))); burst(c, 540, 1600, (t - m) / 0.45, 170, 340, 16, DYE, 14); tag(c, "BOTH PARENTS NEEDED", 540, 770, pop(t, m), 74, WHITE, DYE, 0.02)


def s_idea(c, ck, lips, t):
    t0 = ck.scene_t[IDEA][0]; a, m = at(ck, IDEA, 0.36), at(ck, IDEA, 0.70); bg(c, (0.84, 0.93, 0.95), (0.58, 0.73, 0.78)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 18), t=t); character(c, "doc", 230, 1820, 2.8, "think" if t < a else "point", t, 1, t % 3 < 0.1, 0)
    folk(c, 700, 1820, 2.6, t, SKINB, "woman", "calm" if t < a else "shock", None if t < m else ((-54, -204), (54, -204))); folk(c, 920, 1820, 2.6, t + 1, SKINB, "man", "calm" if t < a else "shock", None if t < m else ((-54, -204), (54, -204)), (0.60, 0.74, 0.56))
    if t < a: tag(c, "1960s", 800, 800, pop(t, t0 + 0.15), 92, INK, WHITE, 0.03); z = pop(t, t0 + 0.6); (c.save(), c.translate(260, 1010), SC(c, z), c.arc(0, -20, 72, 0.80 * math.pi, 2.20 * math.pi), c.line_to(30, 80), c.line_to(-30, 80), c.close_path(), fillstroke(c, (1, 0.9, 0.4), INK, 11), rrect(c, -30, 78, 60, 40, 8), fillstroke(c, STEEL, INK, 8), c.restore()) if z else None
    else:
        k = ease_out((t - a) / 0.3); syringe(c, 160 + 520 * k, 1040, 1.25, 0.03 * math.sin(t * 4)); tag(c, "BLUE DYE", 330, 912, pop(t, a + 0.25), 50, WHITE, DYE, -0.03)
        if t > m: speech(c, 560, 790, "WE'RE ALREADY BLUE!", pop(t, m), (180, 330), 76, RED)
        else: tag(c, "TRUST ME", 660, 780, pop(t, a + 0.35), 96, INK, GOLD, 0.02)


def s_pinkb(c, ck, lips, t):
    t0 = ck.scene_t[PINKB][0]; a, m = at(ck, PINKB, 0.14), at(ck, PINKB, 0.62); k = ease_inout((t - a) / (m - a)); bg(c, mix((0.80, 0.88, 0.99), (1.0, 0.90, 0.84), k), mix((0.58, 0.68, 0.86), (0.90, 0.70, 0.62), k)); cam(c, z=1.03 + 0.03 * k, shake=kick(t, m, 24), t=t)
    if t > m: [(c.save(), c.translate(540, 1300), c.rotate(i * math.pi / 8 + 0.3 * t), c.move_to(0, 0), c.line_to(-70, -1300), c.line_to(70, -1300), c.close_path(), c.set_source_rgba(1, 1, 0.85, 0.5), c.fill(), c.restore()) for i in range(16)]
    J = 40 * abs(math.sin(t * 6)) if t > m else 0; sk = mix(SKINB, SKINP, k); md = "calm" if t < a else "shock" if t < m else "happy"; H = ((-40, -120), (40, -120)) if t < m else ((-54, -204), (54, -204)); folk(c, 310, 1850, 3.4, t, sk, "woman", md, H, lift=J); folk(c, 780, 1850, 3.4, t + 1, sk, "man", md, H, (0.60, 0.74, 0.56), lift=J)
    c.save(); c.translate(540, 830); c.arc(0, 0, 112, 0, 7); fillstroke(c, WHITE, INK, 14); q = clamp((t - t0) / (m - t0)); c.move_to(0, 0); c.arc(0, 0, 92, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.25 * q); c.close_path(); c.set_source_rgba(*RED, 0.4); c.fill(); an = 0.5 * math.pi * q; c.move_to(0, 0); c.line_to(82 * math.sin(an), -82 * math.cos(an)); stroke(c, INK, 13); c.rectangle(-16, -140, 32, 30); fillstroke(c, STEEL, INK, 8); c.restore() if t < m else c.restore(); (tag(c, "MINUTES", 760, 830, pop(t, t0 + 0.2), 62, INK, WHITE, 0.03) if t < m else None)
    if t > m: tag(c, "NOT BLUE!", 540, 830, pop(t, m), 136, WHITE, RED, -0.03); confetti(c, t, 44)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.46); e = ck.times[END][1] + 0.35
    if t < m:
        bg(c, VEIN, VEIN); cam(c, z=1.03, t=t); w = -200 + 1500 * ease_inout((t - t0 - 0.25) / (m - t0 - 0.35)); [cell(c, 200 + 340 * (i % 3), 860 + 270 * (i // 3), 1.2, t, 1 - clamp((w - (200 + 340 * (i % 3))) / 120), "sad" if w < 200 + 340 * (i % 3) else "happy") for i in range(12)]; oval(c, w, 1260, 90, 90); [(c.arc(w + 50 * math.sin(t * 5 + i), 760 + 100 * i, 60, 0, 7), c.set_source_rgba(*DYE, 0.75), c.fill()) for i in range(11)]; c.new_path(); tag(c, "BLOOD: FIXED", 540, 780, pop(t, m - 0.55), 92, WHITE, GREEN, -0.02); return
    bg(c, (0.99, 0.93, 0.80), (0.80, 0.66, 0.52)); cam(c, z=1.03, shake=kick(t, m, 12) + kick(t, e, 26), t=t); character(c, "doc", 260, 1820, 2.8, "point" if t < e else "shocked", t, 1, t % 3 < 0.1, lips.level(t))
    if t < e: folk(c, 790, 1820, 3.0, t, SKINP, "boy", "happy", ((-46, -120), (46, -120)), BLUE); c.save(); c.translate(790, 1580)
    else: folk(c, 790, 1820, 3.0, t, (0.34, 0.54, 0.98), "boy", "shock", ((-54, -200), (54, -200)), BLUE); [(oval(c, 790 + 130 * math.sin(i * 1.7), 1800 + 26 * math.cos(i * 2.1), 60, 20), c.set_source_rgb(*DYE), c.fill()) for i in range(6)]; puff(c, 790, 1500, (t - e) / 0.6, 2.0, 10, 3); c.save(); c.translate(960, 1790); c.rotate(1.35)
    c.move_to(-70, -60); c.line_to(70, -60); c.line_to(56, 60); c.line_to(-56, 60); c.close_path(); fillstroke(c, STEEL, INK, 10); c.save(); c.translate(0, -60); c.scale(1, 0.3); c.arc(0, 0, 70, 0, 7); c.restore(); fillstroke(c, DYE, INK, 9); text(c, "DYE", 0, 26, 44, INK); c.restore()
    if t < e: slam(c, "DO NOT TRY THIS", 540, 830, 108, t, m + 0.15, -0.03)
    else: tag(c, "TOO LATE.", 540, 830, pop(t, e), 136, WHITE, DYE, 0.03)


DRAW = [s_hook, s_hills, s_old, s_blood, s_gene, s_idea, s_pinkb, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"shutterf": 0.4, "jab": 0.5, "banjo": 2.4, "huhq": 0.6, "thump2": 1.2, "partyh": 0.8, "bubbly": 2.4, "sourn": 0.9, "genep": 0.3, "popkid": 0.5, "bulb": 0.6, "nooo": 0.8, "tickt": 1.8, "glowup": 1.4, "splashd": 0.9, "wipe": 1.2, "buzzx": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35
    ev = [(0.02, "shutterf"), (A(HOOK, 0.52), "jab"), (S(HILLS) + 0.1, "banjo"), (A(HILLS, 0.64), "huhq"), (S(OLD) + 0.2, "thump2"), (A(OLD, 0.52), "partyh"), (S(BLOOD) + 0.05, "bubbly"), (A(BLOOD, 0.44), "sourn"), (S(GENE) + 0.35, "genep"), (S(GENE) + 0.6, "genep"), (A(GENE, 0.56), "popkid"), (S(IDEA) + 0.6, "bulb"), (A(IDEA, 0.36), "jab"), (A(IDEA, 0.70), "nooo"), (S(PINKB) + 0.1, "tickt"), (A(PINKB, 0.62), "glowup"), (S(END) + 0.2, "wipe"), (A(END, 0.46) + 0.15, "buzzx"), (e, "splashd")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "shutterf": return 0.15 * lo(2) * (np.exp(-t * 60) + (t > 0.13) * np.exp(-np.maximum(0, t - 0.13) * 60)) + 0.04 * S(2400 + 1500 * t) * fade
    if kind == "jab": return 0.10 * S(500 + 1600 * t / d) * np.exp(-t * 8) + 0.14 * lo(4) * np.exp(-t * 26)
    if kind == "banjo": return 0.055 * sum((S(f) + 0.6 * S(2 * f) + 0.4 * S(3 * f)) * (t > i * 0.15) * np.exp(-np.maximum(0, t - i * 0.15) * 11) for i, f in enumerate((392, 494, 587, 392, 659, 587, 494, 392, 440, 494, 587, 784))) * end
    if kind == "huhq": return 0.11 * S(300 + 300 * t / d) * fade
    if kind == "thump2": q = t % 0.6; return 0.24 * S(62) * (np.exp(-q * 22) + 0.7 * (q > 0.17) * np.exp(-np.maximum(0, q - 0.17) * 24)) * end
    if kind == "partyh": return 0.06 * np.sign(S(440 + 240 * np.minimum(1, t * 3))) * 0.6 * fade
    if kind == "bubbly": q = t % 0.19; return 0.09 * S(260 + 120 * np.sin(np.floor(t / 0.19) * 2.4) + 1300 * q) * np.exp(-q * 20) * end
    if kind == "sourn": return 0.07 * (S(330 - 90 * t / d) + S(311 - 90 * t / d)) * fade
    if kind == "genep": return 0.13 * S(700 + 900 * t) * np.exp(-t * 18)
    if kind == "popkid": return 0.20 * S(330 + 1700 * t) * np.exp(-t * 14)
    if kind == "bulb": return 0.08 * (S(1319) + 0.6 * S(1976)) * np.exp(-t * 6)
    if kind == "nooo": return 0.08 * sum(S(f * (1.2 - 0.35 * t / d)) for f in (262, 330)) * fade
    if kind == "tickt": q = t % 0.2; return 0.13 * lo(2) * np.exp(-q * 150) + 0.06 * S(1200 + 300 * (np.floor(t / 0.2) % 2)) * np.exp(-q * 80)
    if kind == "glowup": return arp((523, 659, 784, 1047, 1319, 1568), 0.09, 0.055, 4)
    if kind == "splashd": return 0.18 * lo(6) * np.exp(-t * 6) * np.minimum(1, t * 60) + 0.08 * S(500 - 380 * t / d) * np.exp(-t * 7)
    if kind == "wipe": return 0.10 * lo(10) * fade + 0.05 * S(300 + 700 * t / d) * fade
    return 0.09 * np.sign(S(150)) * 0.6 * ((t % 0.25) < 0.18) * end
