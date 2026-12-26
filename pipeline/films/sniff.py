"""184 "Armpit apple": hand-animated Valentine's Reel. One sweaty apple, 44 sweaty shirts, zero soulmates."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti

# beats (briefs/184_armpit_apple.json)
HOOK, EAT, SHIRTS, SNIFF, GENES, REVIEW, COUPLES, END = range(8)
SHOTS = [HOOK, EAT, SHIRTS, SNIFF, GENES, REVIEW, COUPLES, END]
SKINS = ((0.99, 0.87, 0.78), (0.80, 0.58, 0.42), (0.55, 0.37, 0.26), (0.95, 0.76, 0.60)); HAIRS = ((0.90, 0.68, 0.30), (0.17, 0.12, 0.13), (0.14, 0.10, 0.10), (0.50, 0.28, 0.16))
DIRN, APRON, LEAF, WOOD, WOOD2, STINK, SICK, NIGHT, CREAM, STEEL, TEAL, BLUSH, PURP = (0.80, 0.18, 0.26), (0.99, 0.95, 0.90), (0.26, 0.54, 0.34), (0.74, 0.52, 0.35), (0.50, 0.33, 0.22), (0.62, 0.78, 0.30), (0.70, 0.84, 0.50), (0.14, 0.17, 0.35), (0.99, 0.95, 0.80), (0.80, 0.84, 0.90), (0.24, 0.66, 0.66), (1.0, 0.86, 0.88), (0.52, 0.38, 0.72)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def adult(c, x, y, s, t, kind="heidi", mood="happy", hands=((-44, -98), (44, -98)), i=0, lean=0.0, face=1, tint=0.0, kick_=0.0):
    """Grown-ups. kind: heidi (dirndl, braids) | hans (hat, braces, shorts) | tee (man, white T-shirt) | lab (woman, coloured top).
    mood: happy | love | shock | sick | flat | sniff. tint 0..1 turns them green."""
    if s < 0.03: return
    skin = tuple(u + (v - u) * tint for u, v in zip(SKINS[i % 4], SICK)); hair = HAIRS[i % 4]; fem = kind in ("heidi", "lab"); top = {"heidi": WHITE, "hans": WHITE, "tee": WHITE, "lab": (PURP, TEAL, GOLD, PINK)[i % 4]}[kind]; bare = kind == "tee"
    c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s)
    for d in (-1, 1): q = 24 * kick_ * max(0, math.sin(t * 9) * d); c.move_to(d * 12, -60); c.line_to(d * (15 + q), -4 - q); c.line_to(d * (30 + q), -4 - q)
    stroke(c, INK, 8); c.translate(0, 1.5 * math.sin(t * 2.2 + x))
    if fem: c.move_to(-19, -172); c.line_to(19, -172); c.line_to(17, -118); c.line_to(46, -46); c.line_to(-46, -46); c.line_to(-17, -118); c.close_path(); fillstroke(c, DIRN if kind == "heidi" else top, INK, 5.5)
    else: c.move_to(-24, -172); c.line_to(24, -172); c.line_to(27, -80); c.line_to(-27, -80); c.close_path(); fillstroke(c, top, INK, 5.5); c.move_to(-27, -90); c.line_to(27, -90); c.line_to(29, -50); c.line_to(4, -50); c.line_to(0, -68); c.line_to(-4, -50); c.line_to(-29, -50); c.close_path(); fillstroke(c, WOOD2 if kind == "hans" else (0.30, 0.40, 0.62), INK, 5)
    if kind == "heidi": c.move_to(-19, -172); c.line_to(19, -172); c.line_to(16, -150); c.curve_to(6, -138, -6, -138, -16, -150); c.close_path(); fillstroke(c, WHITE, INK, 4); c.move_to(-14, -114); c.line_to(14, -114); c.line_to(28, -54); c.line_to(-28, -54); c.close_path(); fillstroke(c, APRON, INK, 4)
    if kind == "hans": [(c.move_to(d * 17, -170), c.line_to(d * 15, -90)) for d in (-1, 1)]; c.move_to(-16, -132); c.line_to(16, -132); stroke(c, LEAF, 7)
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 22 + hx) / 2 + d * 11, (-160 + hy) / 2 + 10
        for q, lw in ((INK, 17), (skin if bare else top, 9)): c.move_to(d * 21, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        if bare: c.move_to(d * 19, -162); c.line_to(d * 21 + (mx - d * 21) * 0.62, -160 + (my + 160) * 0.62); c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, INK, 26); c.move_to(d * 17, -162); c.line_to(d * 21 + (mx - d * 21) * 0.50, -160 + (my + 160) * 0.50); stroke(c, WHITE, 16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.arc(hx, hy, 10, 0, 7); fillstroke(c, skin, INK, 4.5)
    c.translate(0, -206)
    if kind == "heidi": [(c.arc(d * (33 + 2 * j), 14 + 17 * j, 10.5 - j, 0, 7), fillstroke(c, hair, INK, 4)) for d in (-1, 1) for j in range(4)]; [(c.arc(d * 39, 74, 6, 0, 7), fillstroke(c, RED, INK, 3.4)) for d in (-1, 1)]
    if kind == "lab": c.arc(0, -3, 38, 0.80 * math.pi, 2.20 * math.pi); c.curve_to(46, 36, 28, 42, 22, 26); c.line_to(-22, 26); c.curve_to(-28, 42, -46, 36, -30, 20); c.close_path(); fillstroke(c, hair, INK, 4.5)
    c.arc(0, 0, 32, 0, 7); fillstroke(c, skin, INK, 5.5); c.arc(0, -1, 33, 1.04 * math.pi, 1.96 * math.pi); (c.curve_to(16, -22, 6, -26, 0, -26), c.curve_to(-6, -26, -16, -22, -32, -5)) if fem else c.curve_to(14, -20, -14, -20, -33, -5); c.close_path(); fillstroke(c, hair, INK, 4)
    if kind == "hans": oval(c, 0, -23, 46, 8); fillstroke(c, LEAF, INK, 4.5); c.move_to(-25, -25); c.curve_to(-22, -58, 18, -62, 25, -25); c.close_path(); fillstroke(c, LEAF, INK, 4.5); c.move_to(20, -30); c.curve_to(26, -62, 42, -74, 52, -72); c.curve_to(50, -54, 38, -36, 24, -30); c.close_path(); fillstroke(c, WHITE, INK, 3.6)
    for d in (-1, 1):
        if mood == "love": heart(c, d * 13, -3, 0.17, RED)
        elif mood in ("happy", "sniff"): c.new_sub_path(); (c.arc(d * 12, 0, 6, 1.1 * math.pi, 1.9 * math.pi) if mood == "happy" else c.arc(d * 12, -5, 6, 0.1 * math.pi, 0.9 * math.pi)); stroke(c, INK, 3.6)
        elif mood == "sick": c.move_to(d * 18, -10); c.line_to(d * 7, -4); c.line_to(d * 18, 2); stroke(c, INK, 3.6)
        else: (c.arc(d * 12, -4, 9.5, 0, 7), fillstroke(c, WHITE, INK, 3)) if mood == "shock" else None; c.arc(d * 12, -3, 3.8, 0, 7); c.set_source_rgb(*INK); c.fill()
        oval(c, d * 21, 9, 6, 4); c.set_source_rgba(*RED, 0.30); c.fill()
    if mood in ("happy", "love"): c.new_sub_path(); c.arc(0, 9, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.6)
    elif mood == "shock": oval(c, 0, 18, 7, 9); c.set_source_rgb(*INK); c.fill()
    elif mood == "sick": c.move_to(-12, 18); [c.line_to(-12 + 6 * j, 18 + (4 if j % 2 else -2)) for j in range(5)]; stroke(c, INK, 3.6)
    else: c.move_to(-7, 16); c.line_to(7, 16); stroke(c, INK, 3.6)
    c.restore()


def slice_(c, x, y, s, t, r=0.0, bite=False, face=True):
    """An apple slice that has seen things."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r + 0.05 * math.sin(t * 5)); c.scale(s, s); c.move_to(-120, -40); c.curve_to(-96, 76, 96, 76, 120, -40); c.curve_to(60, -4, -60, -4, -120, -40); c.close_path(); fillstroke(c, CREAM, INK, 13); c.move_to(-120, -40); c.curve_to(-96, 76, 96, 76, 120, -40); stroke(c, INK, 27); c.move_to(-119, -38); c.curve_to(-94, 74, 94, 74, 119, -38); stroke(c, RED, 13)
    if face: [(c.arc(d * 24, 9, 7, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.new_sub_path(); c.arc(0, 14, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 5)
    c.restore()


def reek(c, x, y, t, n=4, h=190, w=70, a=0.95, col=STINK):
    for i in range(n):
        x0 = x + (i - (n - 1) / 2) * w; P = [(x0 + 19 * math.sin(j * 0.8 - t * 6 + i), y - h * j / 9) for j in range(10)]
        for q, lw in ((INK, 21), (col, 11)): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*q, a); c.set_line_width(lw); c.stroke()


def tee(c, x, y, s, t, num="", grime=0.0, r=0.0):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-44, -100); c.curve_to(-22, -74, 22, -74, 44, -100); c.line_to(128, -62); c.line_to(102, 6); c.line_to(72, -10); c.line_to(72, 112); c.line_to(-72, 112); c.line_to(-72, -10); c.line_to(-102, 6); c.line_to(-128, -62); c.close_path(); fillstroke(c, WHITE, INK, 13)
    if grime: [(oval(c, d * 72, -22, 25, 34), c.set_source_rgba(0.86, 0.80, 0.34, 0.75 * grime), c.fill()) for d in (-1, 1)]
    text(c, num, 0, 62, 92, RED) if num else None; c.restore()


def hall(c, t):
    bg(c, (0.99, 0.90, 0.70), WOOD); [(c.rectangle(x, 700, 44, 880), fillstroke(c, WOOD2, INK, 10)) for x in (-10, 1046)]
    c.move_to(0, 900); c.curve_to(300, 1010, 780, 1010, 1080, 900); stroke(c, INK, 7); [(c.save(), c.translate(60 + 120 * i, 900 + 82 * math.sin(math.pi * (60 + 120 * i) / 1080)), c.rotate(0.10 * math.sin(t * 3 + i)), c.move_to(-34, 0), c.line_to(34, 0), c.line_to(0, 70), c.close_path(), fillstroke(c, (RED, WHITE, LEAF)[i % 3], INK, 7), c.restore()) for i in range(9)]


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.50), at(ck, HOOK, 0.72); hall(c, t); cam(c, z=1.02, shake=kick(t, m, 34), t=t); hall(c, t)
    if t < m:
        adult(c, 330, 1880, 3.4, t, "heidi", "happy", ((-44, -98), (66, -130)), 0); adult(c, 810, 1880, 3.4, t, "hans", "love", ((-50, -120), (44, -98)), 3); k = pop(t, 0.5); slice_(c, 330 + 66 * 3.4 + 20, 1880 - 150 * 3.4, 0.95 * k, t); hearts(c, 570, 1210, t, 5, 70, 250); tag(c, "AWWW.", 540, 770, pop(t, 0.2), 120, INK, PINK, -0.03)
    else:
        u = t - m; adult(c, 400, 1950, 4.1, t, "heidi", "happy", ((-44, -98), (54, -252)), 0); X, Y = 400 + 26 * 4.1, 1950 - 142 * 4.1; k = pop(t, m, 0.25); reek(c, X + 60, Y - 110, t, 3, 200, 62) if u > 0.3 else None; slice_(c, X + 50, Y + 30, 1.05 * k, t, 0.35); adult(c, 900, 1900, 2.7, t, "hans", "shock", ((-60, -214), (60, -214)), 3); c.move_to(X + 250, Y - 60) if 0 else None; tag(c, "ARMPIT APPLE!", 540, 760, pop(t, m, 0.22), 104, WHITE, RED, -0.03)


def s_eat(c, ck, lips, t):
    t0 = ck.scene_t[EAT][0]; a, m = at(ck, EAT, 0.34), at(ck, EAT, 0.80); hall(c, t); cam(c, z=1.03, shake=kick(t, m, 24), t=t); hall(c, t)
    if t < m:
        p = t * 3.6; sw = math.sin(p); [adult(c, x + 44 * sw * d, 1870 - 40 * abs(math.sin(p + d)), 3.0, t, k, "happy", ((-58, -210 + 40 * sw), (58, -210 - 40 * sw)) if k == "hans" else ((-62, -120), (30, -126)), i, 0.09 * sw, 1, 0, 1.0) for x, d, k, i in ((300, 1, "heidi", 0), (790, -1, "hans", 3))]; X, Y = 300 + 44 * sw + 74, 1870 - 40 * abs(math.sin(p + 1)) - 140 * 3.0; slice_(c, X, Y, 0.44, t, 0.4, face=False); reek(c, X + 20, Y - 50, t, 2, 90 + 60 * clamp((t - t0) / 3), 44) if t > a else None
        tag(c, "OLD RURAL AUSTRIA" if t < a else "SOAKING UP THE SWEAT", 540, 780, pop(t, t0 + 0.15 if t < a else a), 82 if t < a else 66, INK, WHITE if t < a else STINK, -0.02)
    else: ch = abs(math.sin(t * 13)); adult(c, 540, 1960, 4.0, t, "hans", "love", ((-44, -98), (34, -178 - 6 * ch)), 3, tint=0.35 * clamp((t - m) / 0.8)); slice_(c, 540 + 40, 1960 - 189 * 4.0, 0.88, t, -0.35 + 0.08 * ch, face=False); [(c.save(), c.translate(600, 1130), c.rotate(-1.2 + 0.6 * i), c.move_to(170, 0), c.line_to(230 + 20 * ch, 0), stroke(c, GOLD, 15), c.restore()) for i in range(5)]; hearts(c, 540, 1150, t, 7, 420, 240); tag(c, "HE ATE IT.", 540, 770, pop(t, m), 128, WHITE, RED, -0.03)


def s_shirts(c, ck, lips, t):
    t0 = ck.scene_t[SHIRTS][0]; a, m = at(ck, SHIRTS, 0.42), at(ck, SHIRTS, 0.74)
    if t < a: bg(c, (0.88, 0.95, 0.97), (0.68, 0.80, 0.86)); cam(c, z=1.03, shake=kick(t, t0 + 0.4, 18), t=t); character(c, "doc", 270, 1870, 3.2, "point", t, 1, False, lips.level(t)); page_ = pop(t, t0 + 0.35); c.save(); c.translate(760, 1350); c.rotate(0.03); SC(c, page_); rrect(c, -230, -260, 460, 520, 18); fillstroke(c, PAPER, INK, 14); text(c, "1995", 0, -120, 150, RED); tee(c, 0, 90, 1.05, t); c.restore(); tag(c, "REAL SCIENCE", 540, 780, pop(t, t0 + 0.15), 104, WHITE, BLUE, -0.02); return
    n2 = t > m; u = clamp((t - a) / 2.4); bg(c, NIGHT, (0.24, 0.26, 0.44)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); c.arc(890, 900, 70, 0, 7); fillstroke(c, CREAM, INK, 11); r = random.Random(3); [(c.arc(r.uniform(20, 1060), r.uniform(850, 1250), 5, 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for _ in range(20)]
    for i, x in enumerate((165, 415, 665, 915)): adult(c, x, 1860, 2.15 * pop(t, a + 0.06 * i), t, "tee", "sick" if n2 and i % 2 else "flat" if n2 else "happy", ((-44, -98), (44, -98)), (0, 2, 1, 3)[i]); reek(c, x, 1330, t + i, 2, 60 + 170 * u, 54) if t > a + 0.4 else None
    tag(c, "NIGHT 1" if not n2 else "NIGHT 2. SAME SHIRT.", 540, 780, pop(t, a if not n2 else m), 116 if not n2 else 76, INK, WHITE if not n2 else STINK, -0.02)


def s_sniff(c, ck, lips, t):
    t0 = ck.scene_t[SNIFF][0]; m = at(ck, SNIFF, 0.56); bg(c, (0.94, 0.92, 1.0), (0.74, 0.70, 0.86)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); R = (("sick", 1), ("love", 0), ("shock", 0)) if t > m else (("sniff", 0),) * 3
    for i, x in enumerate((195, 540, 885)):
        md, tn = R[i]; s = 0.6 + 0.4 * math.sin(t * 9 + i); adult(c, x, 1720 - (14 * s if md == "sniff" else 60 * abs(math.sin(t * 7)) * (md == "love")), 2.45, t, "lab", md, ((-32, -106), (32, -106)) if md == "sniff" else ((-60, -210), (60, -210)) if md != "sick" else ((-30, -186), (30, -186)), i, tint=tn * 0.95 * clamp((t - m) / 0.4)); y = 1700; rrect(c, x - 135, y - 190, 270, 270, 14); fillstroke(c, WOOD, INK, 13); oval(c, x, y - 186, 74, 20); fillstroke(c, INK, INK, 6); text(c, "ABC"[i], x, y + 0, 130, WHITE); reek(c, x, y - 205, t + i, 2, 90, 54, 0.9) if md == "sniff" else None
        if md == "love": hearts(c, x, 1220, t, 5, 90, 220)
        if md == "sick": text(c, "EW", x, 1070 + 8 * math.sin(t * 9), 92, (0.36, 0.54, 0.16))
        if md == "shock": text(c, "?!", x, 1070 + 8 * math.sin(t * 9), 100, RED)
    tag(c, "SNIFF. SNIFF.", 540, 780, pop(t, t0 + 0.15), 110, INK, WHITE, -0.02) if t < m else tag(c, "OPINIONS VARIED", 540, 780, pop(t, m), 96, INK, GOLD, -0.02)


def s_genes(c, ck, lips, t):
    t0 = ck.scene_t[GENES][0]; m = at(ck, GENES, 0.62); bg(c, (1.0, 0.91, 0.90), (0.92, 0.74, 0.76)); cam(c, z=1.03, shake=kick(t, m, 22), t=t); A, B = (RED, GOLD, RED, GOLD, RED), (BLUE, TEAL, PURP, BLUE, TEAL)
    def strip(x, cols, k, nm):
        for j, col in enumerate(cols): y = 1130 + 92 * j; rrect(c, x - 74, y - 38, 148 * max(k, 0.02), 76, 16); fillstroke(c, col, INK, 10)
    o = t > m; adult(c, 200, 1880, 2.5, t, "lab", "love" if o else "sniff", ((-44, -98), (44, -98)) if not o else ((-58, -210), (58, -210)), 1); d2 = clamp((t - m) / 0.3); adult(c, 880, 1880, 2.5, t, "tee", "happy" if o else "flat", ((-44, -98), (44, -98)), 1); k = pop(t, t0 + 0.25); strip(455, A, k, ""); strip(625, B if o else A, k if not o else pop(t, m), "")
    if o: hearts(c, 540, 1130, t, 7, 330, 220); tag(c, "DIFFERENT GENES", 540, 780, pop(t, m), 92, WHITE, RED, -0.02); tag(c, "SMELLS GREAT", 540, 1780, pop(t, m + 0.35), 80, INK, PINK, 0.02)
    else: tag(c, "IMMUNE GENES", 540, 780, pop(t, t0 + 0.15), 100, INK, WHITE, -0.02); tag(c, "SAME: MEH", 540, 1780, pop(t, t0 + 1.0), 84, INK, STEEL, 0.02)


def s_review(c, ck, lips, t):
    t0 = ck.scene_t[REVIEW][0]; a, m = at(ck, REVIEW, 0.30), at(ck, REVIEW, 0.76)
    if t < a: bg(c, BLUSH, (0.96, 0.70, 0.74)); cam(c, z=1.03 + 0.04 * clamp(t - t0), shake=0, t=t); heart(c, 540, 1370, 4.6 + 0.2 * math.sin(t * 7), RED); text(c, "SOULMATE?", 540, 1350, 86, WHITE); [heart(c, 540 + 420 * math.cos(i * 0.785 + t * 0.5), 1340 + 400 * math.sin(i * 0.785 + t * 0.5), 0.6, PINK) for i in range(8)]; tag(c, "CAN YOU SNIFF OUT A...", 540, 780, pop(t, t0 + 0.1), 76, INK, WHITE, -0.02); return
    o = t > m; bg(c, (0.90, 0.92, 0.96), (0.68, 0.70, 0.78)); cam(c, z=1.03, shake=kick(t, m, 30), t=t); character(c, "doc", 240, 1870, 3.0, "think" if not o else "shrug", t, 1, t % 3 < 0.1, lips.level(t) if o else 0); X, Y, R = 720, 1500, 290; g = 0.75 * (1 - ease_inout((t - a - 0.4) / max(m - a - 0.5, 0.2))) + 0.03 * math.sin(t * 15) * (not o)
    for q0, q1, col in ((0, 0.33, STEEL), (0.33, 0.66, PINK), (0.66, 1, RED)): c.move_to(X, Y); c.arc(X, Y, R, math.pi * (1 + q0), math.pi * (1 + q1)); c.close_path(); fillstroke(c, col, INK, 12)
    an = math.pi * (1 + clamp(g, 0.02, 0.98)); c.move_to(X, Y); c.line_to(X + 235 * math.cos(an), Y + 235 * math.sin(an)); stroke(c, INK, 23); c.arc(X, Y, 34, 0, 7); fillstroke(c, GOLD, INK, 11); heart(c, X + 215, Y - 285, 0.75, RED); text(c, "MEH", X - 235, Y + 82, 62, INK); text(c, "LOVE", X + 215, Y + 82, 62, RED)
    tag(c, "ALL THE STUDIES, 2020", 540, 780, pop(t, a), 74, INK, WHITE, -0.02) if not o else slam(c, "NO CLEAR EFFECT", 540, 790, 88, t, m, -0.03)


def s_couples(c, ck, lips, t):
    t0 = ck.scene_t[COUPLES][0]; m = at(ck, COUPLES, 0.66); bg(c, (0.99, 0.95, 0.86), (0.86, 0.74, 0.58)); cam(c, z=1.03, shake=kick(t, m, 24), t=t)
    if t < m:
        r = random.Random(7); n = 0; tot = 11 * 9; g = clamp((t - t0 - 0.1) / max((m - t0) * 0.7, 0.3))
        for j in range(11):
            for i in range(9):
                n += 1; k = clamp(g * tot * 1.1 - n) if n < tot * 1.1 else 0; x, y = 92 + 112 * i, 985 + 84 * j; a, b = r.choice((RED, BLUE, GOLD, TEAL, PURP, PINK)), r.choice((RED, BLUE, GOLD, TEAL, PURP, PINK)); by = 5 * math.sin(t * 6 + n)
                if k > 0.05: [(c.arc(x + d * 23, y + by, 24 * k, 0, 7), fillstroke(c, q, INK, 6), (c.arc(x + d * 23 - 7, y + by - 2, 3.4, 0, 7), c.new_sub_path(), c.arc(x + d * 23 + 7, y + by - 2, 3.4, 0, 7), c.set_source_rgb(*INK), c.fill())) for d, q in ((-1, a), (1, b))]
        tag(c, f"MARRIED COUPLES: {int(3691 * g):,}", 540, 780, pop(t, t0 + 0.1), 72, INK, WHITE, -0.02); return
    for i, (x, sd) in enumerate(((330, 1), (750, 4))):
        u = clamp((t - m) / 0.7); y = 1420 - 380 * abs(math.cos(u * math.pi * 1.5)) * (1 - u); f = sd + 1 if u >= 1 else random.Random(int(t * 16) + sd).randint(1, 6); c.save(); c.translate(x, y); c.rotate((1 - u) * 9 * (1 if i else -1) + (0.14, -0.12)[i]); rrect(c, -150, -150, 300, 300, 46); fillstroke(c, WHITE, INK, 15); P = {1: ((0, 0),), 2: ((-1, -1), (1, 1)), 3: ((-1, -1), (0, 0), (1, 1)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1)), 5: ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)), 6: ((-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1))}[f]; [heart(c, 78 * px, 78 * py, 0.46, RED) for px, py in P]; c.restore()
    tag(c, "BASICALLY RANDOM", 540, 780, pop(t, m), 80, WHITE, RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.62); e = ck.times[END][1] + 0.35; o = t > e
    if t < m: bg(c, BLUSH, (0.95, 0.68, 0.74)); cam(c, z=1.03, shake=kick(t, t0 + 0.5, 12), t=t); character(c, "doc", 270, 1870, 3.2, "point", t, 1, False, lips.level(t)); c.save(); c.translate(760, 1420); SC(c, pop(t, t0 + 0.45)); c.scale(2.9, 2.9); heart(c, 0, 0, 1.22, INK); heart(c, 0, 0, 1.10, RED); heart(c, 0, 0, 0.92, CREAM); [(c.arc(q, w, 11, 0, 7), fillstroke(c, WOOD2, INK, 3.6), c.arc(q - 3, w - 3, 3, 0, 7), c.set_source_rgba(1, 1, 1, 0.5), c.fill()) for q, w in ((-34, -32), (34, -32), (-38, -4), (-12, -10), (13, -10), (38, -4), (-20, 18), (6, 16), (24, 20), (0, 40))]; c.restore(); hearts(c, 760, 1200, t, 5, 200, 220); tag(c, "CHOCOLATE: SAFE", 540, 780, pop(t, t0 + 0.2), 92, WHITE, RED, -0.02); return
    if not o:
        bg(c, (0.80, 0.93, 0.98), (0.60, 0.80, 0.90)); [(c.move_to(0, 900 + 130 * i), c.line_to(1080, 900 + 130 * i)) for i in range(6)]; cam(c, z=1.03, shake=0, t=t); [(c.move_to(-60, 850 + 130 * i), c.line_to(1140, 850 + 130 * i), c.move_to(150 * i + 80, 700), c.line_to(150 * i + 80, 1566)) for i in range(7)]; c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(7); c.stroke(); adult(c, 540, 1880, 3.5, t, "tee", "happy", ((-56, -224), (56, -224)), 3); rrect(c, 380, 880, 320, 46, 20); fillstroke(c, STEEL, INK, 12); r = random.Random(1)
        for i in range(34): x = r.uniform(390, 690); u = (t * 1.9 + r.random()) % 1; c.move_to(x + (x - 540) * 0.6 * u, 940 + 860 * u); c.line_to(x + (x - 540) * 0.6 * (u + 0.05), 940 + 860 * (u + 0.05)); c.set_source_rgba(*BLUE, 0.75); c.set_line_width(9); c.stroke()
        [(c.arc(540 + 150 * math.cos(i * 1.3) , 1130 + 30 * math.sin(i * 2.1) - 60 * (i % 3 == 0), 34 + 8 * math.sin(t * 4 + i), 0, 7), fillstroke(c, WHITE, INK, 7)) for i in range(9)] if 0 else [(c.arc(490 + 25 * i, 1040 - 16 * math.sin(math.pi * i / 4), 30 + 3 * math.sin(t * 5 + i), 0, 7), fillstroke(c, WHITE, INK, 8)) for i in range(5)]; tag(c, "SHOWER: PLEASE", 540, 780, pop(t, m), 100, INK, WHITE, -0.02); return
    u = ease_out((t - e) / 0.35); bg(c, BLUSH, (0.95, 0.68, 0.74)); cam(c, z=1.03, shake=kick(t, e + 0.3, 24), t=t); character(c, "doc", 290, 1870, 3.2, "shocked", t, 1, False, 0, 0.8); hx = 830 + 520 * (1 - u); adult(c, hx, 1880, 3.1, t, "heidi", "happy", ((-92, -160), (44, -98)), 0); slice_(c, hx - 92 * 3.1 - 20, 1880 - 186 * 3.1, 0.95, t, -0.1); reek(c, hx - 92 * 3.1 - 20, 1880 - 214 * 3.1, t, 3, 130, 50); tag(c, "FOR YOU!", 540, 780, pop(t, e + 0.2), 130, WHITE, RED, -0.03)


DRAW = [s_hook, s_eat, s_shirts, s_sniff, s_genes, s_review, s_couples, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"aww": 1.3, "popslice": 0.5, "horror": 0.9, "polka": 3.4, "crunchy": 0.35, "swoon": 1.4, "labding": 0.8, "crickets5": 1.8, "stinky": 1.6, "sniffs": 2.0, "verdict": 0.8, "locked": 0.6, "harp2": 1.4, "needle": 1.6, "stampr": 0.5, "couplesup": 1.6, "dice": 0.9, "choco": 1.0, "showers": 1.8, "surprise": 1.0}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(EAT, 0.80); h = A(HOOK, 0.72)
    ev = [(0.15, "aww"), (h, "popslice"), (h + 0.12, "horror"), (S(EAT) + 0.05, "polka"), (m + 0.1, "swoon"), (S(SHIRTS) + 0.35, "labding"), (A(SHIRTS, 0.42), "crickets5"), (A(SHIRTS, 0.74), "stinky"), (S(SNIFF) + 0.1, "sniffs"), (A(SNIFF, 0.56), "verdict"), (S(GENES) + 0.25, "locked"), (A(GENES, 0.62), "harp2"), (S(REVIEW) + 0.1, "aww"), (A(REVIEW, 0.30) + 0.4, "needle"), (A(REVIEW, 0.76), "stampr"), (S(COUPLES) + 0.1, "couplesup"), (A(COUPLES, 0.66), "dice"), (S(END) + 0.45, "choco"), (A(END, 0.62), "showers"), (e + 0.2, "surprise")]
    ev += [(m + 0.24 * i, "crunchy") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "aww": return arp((659, 784, 988, 1319), 0.12, 0.05, 3)
    if kind == "popslice": return 0.20 * S(300 + 900 * np.minimum(t, 0.08) / 0.08) * np.exp(-t * 16) + 0.08 * lo(5) * np.exp(-t * 20)
    if kind == "horror": return 0.05 * sum(S(f) for f in (311, 370, 440, 523)) * np.exp(-t * 3.6) * end + 0.18 * S(80) * np.exp(-t * 12)
    if kind == "polka":
        st = 0.218; k = np.floor(t / st).astype(int); q = t - k * st; bass = np.array([131, 196, 98, 196])[k // 2 % 4].astype(float); mel = np.array([523, 659, 784, 659, 698, 587, 494, 587, 523, 784, 659, 523, 587, 494, 523, 523])[k % 16].astype(float); ph = 2 * np.pi * np.cumsum(mel) / sr
        return (0.13 * S(bass) * np.exp(-q * 9) * (k % 2 == 0) + 0.035 * (S(330) + S(392)) * np.exp(-q * 16) * (k % 2 == 1) + 0.040 * (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * np.minimum(1, q * 80) * np.exp(-q * 5)) * end
    if kind == "crunchy": return 0.24 * lo(2) * np.exp(-t * 28) * (0.4 + 0.6 * (np.sin(2 * np.pi * 52 * t) > 0)) + 0.08 * S(170) * np.exp(-t * 24)
    if kind == "swoon": return 0.07 * S(520 + 260 * np.sin(np.pi * t / d) + 14 * np.sin(2 * np.pi * 6 * t)) * fade
    if kind == "labding": return arp((880, 1319), 0.10, 0.08, 6)
    if kind == "crickets5": return 0.045 * S(4200) * (np.sin(2 * np.pi * 26 * t) > 0) * ((t % 0.42) < 0.2) * fade
    if kind == "stinky": return 0.07 * S(150 + 26 * np.sin(2 * np.pi * 3 * t)) * fade + 0.05 * S(1900 + 300 * np.sin(2 * np.pi * 19 * t)) * fade * (np.sin(2 * np.pi * 2.3 * t) > 0)
    if kind == "sniffs": q = t % 0.5; return 0.17 * (nz - lo(5)) * 0.5 * np.where(q < 0.17, np.sin(np.pi * q / 0.17), np.where((q > 0.22) & (q < 0.36), np.sin(np.pi * np.clip(q - 0.22, 0, 0.14) / 0.14), 0)) * end
    if kind == "verdict": return 0.09 * S(np.where(t < 0.2, 220, np.where(t < 0.4, 784, 440))) * np.exp(-(t % 0.2) * 9) * end
    if kind == "locked": return 0.10 * S(330) * np.exp(-(t % 0.11) * 30) * (t < 0.55) * end
    if kind == "harp2": return arp((523, 587, 659, 784, 880, 1047, 1175, 1319), 0.055, 0.045, 3)
    if kind == "needle": return 0.08 * S(720 - 480 * t / d + 22 * np.sin(2 * np.pi * 9 * t)) * fade
    if kind == "stampr": return 0.26 * S(100) * np.exp(-t * 17) + 0.11 * lo(4) * np.exp(-t * 32)
    if kind == "couplesup": q = t % 0.055; return 0.08 * S(420 + 620 * t / d) * np.exp(-q * 60) * end
    if kind == "dice": return sum(0.17 * lo(3) * (t > a) * np.exp(-np.maximum(0, t - a) * 60) + 0.10 * S(420) * (t > a) * np.exp(-np.maximum(0, t - a) * 45) for a in (0.0, 0.16, 0.27, 0.42, 0.5, 0.66)) * end
    if kind == "choco": return arp((784, 988, 1175, 1568), 0.08, 0.05, 4)
    if kind == "showers": return 0.09 * (nz - lo(3)) * 0.5 * np.minimum(1, t * 6) * end + 0.05 * S(np.array([523, 587, 659, 523])[np.floor(t / 0.3).astype(int) % 4].astype(float)) * np.exp(-(t % 0.3) * 4) * end
    return 0.055 * sum(S(f) for f in (392, 494, 587, 784)) * np.where(t < 0.12, np.exp(-t * 7), np.where(t < 0.17, 0, np.exp(-np.maximum(0, t - 0.17) * 3.4))) * end
