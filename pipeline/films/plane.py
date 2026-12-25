"""181 "He ate a plane": hand-animated Reel. One man, one Cessna, and a very suspicious banana."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti
from films.twowombs import page

# beats (briefs/181_he_ate_an_airplane.json)
HOOK, LIST, NORMAL, BANANA, PLAQUE, PROOF, PICA, END = range(8)
SHOTS = [HOOK, LIST, NORMAL, BANANA, PLAQUE, PROOF, PICA, END]
SKY, TAR, SKIN, HAIR, STEEL, STEEL2, WOOD, WOOD2, GREEN, SICK, YEL, GUT, GUT2, XRAY, BONE, CLOTH, WALL = (0.70, 0.88, 0.98), (0.56, 0.58, 0.62), (0.99, 0.86, 0.76), (0.24, 0.17, 0.15), (0.80, 0.84, 0.90), (0.56, 0.62, 0.70), (0.70, 0.48, 0.32), (0.48, 0.31, 0.21), (0.30, 0.64, 0.38), (0.70, 0.84, 0.48), (0.99, 0.86, 0.26), (0.98, 0.66, 0.66), (0.84, 0.42, 0.48), (0.06, 0.11, 0.22), (0.78, 0.92, 1.0), (0.97, 0.95, 0.92), (0.98, 0.91, 0.78)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def eater(c, x, y, s, t, mood="happy", hands=((-66, -96), (66, -96)), chew=0.0, tint=0.0, face=1, lean=0.0):
    """Monsieur: striped shirt, big belly, grand moustache, napkin. mood: happy | shock | sick | flat | gape. chew 0..1."""
    if s < 0.03: return
    skin = tuple(u + (v - u) * tint for u, v in zip(SKIN, SICK)); ch = chew * abs(math.sin(t * 13)); c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); [(c.move_to(d * 18, -52), c.line_to(d * 20, -3), c.line_to(d * 34, -2)) for d in (-1, 1)]; stroke(c, INK, 8); c.translate(0, 1.5 * math.sin(t * 2.2))
    c.move_to(-24, -168); c.curve_to(-62, -150, -66, -60, -38, -46); c.line_to(38, -46); c.curve_to(66, -60, 62, -150, 24, -168); c.close_path(); c.save(); c.clip_preserve(); c.set_source_rgb(*WHITE); c.fill(); [(c.rectangle(-80, -160 + 24 * i, 160, 11), c.set_source_rgb(*BLUE), c.fill()) for i in range(5)]; c.rectangle(-80, -66, 160, 40); c.set_source_rgb(0.24, 0.26, 0.36); c.fill(); c.restore(); c.move_to(-24, -168); c.curve_to(-62, -150, -66, -60, -38, -46); c.line_to(38, -46); c.curve_to(66, -60, 62, -150, 24, -168); c.close_path(); stroke(c, INK, 5.5)
    c.move_to(-22, -170); c.line_to(22, -170); c.line_to(0, -118); c.close_path(); fillstroke(c, WHITE, INK, 4.5)
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 32 + hx) / 2 + d * 10, (-156 + hy) / 2 + 10
        for q, lw in ((INK, 17), (WHITE, 9.5)): c.move_to(d * 32, -152); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 10.5, 0, 7); fillstroke(c, skin, INK, 4.5)
    c.translate(0, -206); c.save(); c.scale(1 + 0.05 * ch, 1 - 0.05 * ch); c.arc(0, 0, 37, 0, 7); fillstroke(c, skin, INK, 5.5)
    c.move_to(-38, -6); c.curve_to(-44, -46, 44, -46, 38, -6); c.curve_to(26, -26, -26, -26, -38, -6); c.close_path(); fillstroke(c, HAIR, INK, 4.5)
    for d in (-1, 1):
        if mood == "happy": c.new_sub_path(); c.arc(d * 14, -4, 6.5, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.8)
        elif mood == "sick": [(c.move_to(d * 14 - 5.5, -7 - e * 5), c.line_to(d * 14 + 5.5, -7 + e * 5)) for e in (-1, 1)]; stroke(c, INK, 3.8)
        else:
            if mood in ("shock", "gape"): c.arc(d * 14, -8, 9, 0, 7); fillstroke(c, WHITE, INK, 3)
            c.arc(d * 14, -7, 3.8, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "gape": oval(c, 0, 23, 13, 11); fillstroke(c, (0.45, 0.08, 0.12), INK, 4); c.rectangle(-8, 14, 16, 5); c.set_source_rgb(1, 1, 1); c.fill()
    elif mood == "shock": oval(c, 0, 27, 6, 6); c.set_source_rgb(*INK); c.fill()
    elif mood == "sick": c.move_to(-12, 27); [c.line_to(-12 + 6 * i, 27 + (4 if i % 2 else -2)) for i in range(5)]; stroke(c, INK, 3.8)
    elif chew > 0.05: oval(c, 0, 25, 8, 2 + 5 * ch); c.set_source_rgb(0.45, 0.08, 0.12); c.fill_preserve(); stroke(c, INK, 3.5)
    else: c.new_sub_path(); c.arc(0, 19, 8, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.8)
    my = 10 if mood != "gape" else 6; [(c.move_to(0, my - 1), c.curve_to(d * 5, my - 7, d * 13, my - 5, d * 18, my + 1), c.curve_to(d * 22, my + 4, d * 27, my + 1, d * 27, my - 6), c.curve_to(d * 34, my + 6, d * 22, my + 13, d * 13, my + 9), c.curve_to(d * 7, my + 8, d * 3, my + 7, 0, my + 5), c.close_path()) for d in (-1, 1)]; c.set_source_rgb(*HAIR); c.fill(); c.restore(); c.restore()


def cessna(c, x, y, s, t, bites=0.0, r=0.0, spin=1.0, face=False):
    """Little high-wing plane, side view, nose left. (x, y) = centre. bites 0..1 eats it from the nose."""
    if s < 0.03 or bites >= 1: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.push_group()
    [(c.move_to(q, 60), c.line_to(q + e, 128), stroke(c, INK, 13), c.arc(q + e, 138, 27, 0, 7), fillstroke(c, (0.2, 0.2, 0.24), INK, 9), c.arc(q + e, 138, 9, 0, 7), c.set_source_rgb(*STEEL), c.fill()) for q, e in ((-190, -14), (-20, 16))]
    c.move_to(-300, 0); c.curve_to(-300, -50, -240, -60, -190, -62); c.line_to(-130, -122); c.line_to(30, -122); c.line_to(100, -58); c.line_to(330, -36); c.line_to(330, 6); c.curve_to(160, 54, 40, 78, -60, 78); c.line_to(-230, 74); c.curve_to(-290, 66, -300, 40, -300, 0); c.close_path(); fillstroke(c, WHITE, INK, 12)
    c.move_to(-298, 18); c.line_to(320, -14); stroke(c, RED, 18); c.move_to(-178, -64); c.line_to(-126, -110); c.line_to(-60, -110); c.line_to(-60, -60); c.close_path(); fillstroke(c, (0.62, 0.84, 0.96), INK, 9); c.move_to(-40, -110); c.line_to(24, -110); c.line_to(74, -60); c.line_to(-40, -60); c.close_path(); fillstroke(c, (0.62, 0.84, 0.96), INK, 9)
    c.move_to(236, -46); c.line_to(300, -170); c.line_to(356, -170); c.line_to(340, -34); c.close_path(); fillstroke(c, RED, INK, 12); rrect(c, 250, -44, 120, 24, 11); fillstroke(c, WHITE, INK, 9); rrect(c, -170, -152, 230, 36, 17); fillstroke(c, RED, INK, 12)
    h = 118 * abs(math.cos(t * 30 * spin)) + 12 if spin else 118; oval(c, -318, 0, 11, h); fillstroke(c, STEEL2, INK, 8); c.arc(-312, 0, 20, 0, 7); fillstroke(c, GOLD, INK, 9)
    if bites > 0:
        c.set_operator(cairo.OPERATOR_CLEAR); X = -360 + 760 * bites; c.rectangle(-500, -400, X + 500 - 40, 800); c.fill(); [(c.arc(X - 34 + 12 * (i % 2), -200 + 66 * i, 46, 0, 7), c.fill()) for i in range(7)]; c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint(); c.restore()


def bike(c, x, y, s, t, r=0.0):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for d in (-1, 1): c.arc(d * 74, 0, 50, 0, 7); stroke(c, INK, 13); [(c.move_to(d * 74, 0), c.line_to(d * 74 + 46 * math.cos(a + t * 3), 46 * math.sin(a + t * 3))) for a in (0, 1.26, 2.51, 3.77, 5.03)]; stroke(c, STEEL2, 4)
    P = lambda *p: (c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]])
    for q, lw in ((INK, 19), (RED, 9)): P((-74, 0), (-30, -78), (52, -78), (0, 0), (-74, 0)); P((-38, -96), (0, 0)); P((74, 0), (46, -104), (74, -118)); stroke(c, q, lw)
    rrect(c, -66, -112, 54, 17, 8); fillstroke(c, INK, INK, 3); c.restore()


def tv(c, x, y, s, t, r=0.0):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); [(c.move_to(0, -70), c.line_to(d * 44, -128)) for d in (-1, 1)]; stroke(c, INK, 8); rrect(c, -110, -76, 220, 160, 20); fillstroke(c, WOOD, INK, 11); rrect(c, -90, -56, 140, 118, 18); fillstroke(c, (0.62, 0.84, 0.96), INK, 8); [(c.move_to(-76, -36 + 24 * i), c.line_to(36, -36 + 24 * i)) for i in range(4)]; c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(7); c.stroke(); [(c.arc(80, q, 11, 0, 7), fillstroke(c, GOLD, INK, 5)) for q in (-30, 8)]; c.restore()


def cart(c, x, y, s, t, r=0.0):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-96, -76); c.line_to(106, -56); c.line_to(80, 28); c.line_to(-66, 28); c.close_path(); fillstroke(c, STEEL, INK, 11); [(c.move_to(-86 + 40 * i, -74 + 4 * i), c.line_to(-58 + 30 * i, 26)) for i in range(1, 5)]; [(c.move_to(-86 + 8 * i, -44 + 26 * i), c.line_to(98 - 9 * i, -28 + 20 * i)) for i in range(2)]; stroke(c, INK, 5); c.move_to(-96, -76); c.line_to(-140, -94); stroke(c, INK, 17); c.move_to(-60, 28); c.line_to(-52, 62); c.line_to(76, 62); stroke(c, INK, 9); [(c.arc(q, 80, 16, 0, 7), fillstroke(c, (0.25, 0.25, 0.3), INK, 7)) for q in (-44, 68)]; c.restore()


def banana(c, x, y, s, t, face=True, r=0.0):
    if s < 0.03: return
    c.save(); c.translate(x, y + 7 * math.sin(t * 4)); c.rotate(r + 0.05 * math.sin(t * 6)); c.scale(s, s); c.move_to(66, -150); c.curve_to(120, -20, 60, 128, -96, 134); c.curve_to(-116, 134, -120, 108, -100, 100); c.curve_to(-10, 70, 26, -40, 30, -140); c.curve_to(32, -166, 58, -170, 66, -150); c.close_path(); fillstroke(c, YEL, INK, 12); rrect(c, 32, -186, 34, 40, 7); fillstroke(c, WOOD2, INK, 9); c.move_to(76, -70); c.curve_to(74, 10, 30, 84, -50, 112); stroke(c, (0.86, 0.68, 0.12), 8)
    if face: [(c.arc(q, w, 12, 0, 7), fillstroke(c, WHITE, INK, 5), c.arc(q, w + 1, 5, 0, 7), c.set_source_rgb(*INK), c.fill()) for q, w in ((36, -12), (68, -8))]; c.new_sub_path(); c.arc(48, 14, 13, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
    c.restore()


def bin_tummy(c, x, y, s, t, mood="ouch"):
    """A stomach with opinions."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 5)); c.scale(s, s)
    for q, lw in ((INK, 74), (GUT, 50)): c.move_to(-46, -200); c.curve_to(-46, -150, -40, -130, -20, -110); c.move_to(-90, 96); c.curve_to(-150, 110, -160, 150, -160, 190); stroke(c, q, lw)
    c.move_to(-58, -120); c.curve_to(30, -160, 160, -130, 150, -10); c.curve_to(140, 110, 20, 170, -110, 126); c.curve_to(-130, 90, -110, 70, -80, 66); c.curve_to(-20, 50, -20, -20, -58, -120); c.close_path(); fillstroke(c, GUT, INK, 13); c.save(); c.translate(56, -6)
    for d in (-1, 1): c.arc(d * 27, -14, 18, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 27, -13, 7, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(d * 10, -36); c.line_to(d * 44, -46 if mood == "mad" else -30); stroke(c, INK, 8)
    if mood == "mad": c.move_to(-18, 34); c.curve_to(-8, 22, 8, 22, 18, 34); stroke(c, INK, 8)
    else: oval(c, 0, 30, 12, 13); c.set_source_rgb(*INK); c.fill()
    c.restore(); c.restore()


def chomps(ck_t, t0, n, gap): return min(n, max(0, int((ck_t - t0) / gap) + 1)) if ck_t > t0 else 0


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.44), at(ck, HOOK, 0.80); gap = max((m - a) / 6, 0.12); n = chomps(t, a, 6, gap); last = a + gap * (n - 1); bg(c, SKY, TAR); cam(c, z=1.02, shake=kick(t, 0.05, 10) + (kick(t, last, 24, 0.22) if n else 0), t=t); [(c.arc(q + 30 * i, 760 + (i % 2) * -26 + dy, 52, 0, 7), c.set_source_rgba(1, 1, 1, 0.75), c.fill()) for q, dy in ((90, 380), (820, 300)) for i in range(4)]; [(c.rectangle(80 + 250 * i, 1780, 150, 20), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for i in range(5)]
    cessna(c, 725 - 22 * n, 1520 + 6 * n, 0.98 + 0.03 * n, t, n / 6 * 0.56 if n else 0, spin=1.0 if t < a else 0); c.save(); eater(c, 215, 1860, 2.75, t, "happy" if t < a - 0.15 or t > m else "gape", ((-66, -96), (66, -96)) if t < a - 0.4 else ((-60, -190), (66, -178)) if t < m else ((-60, -108), (30, -100)), 0.0 if t < a else 0.8 if t > m else 0, lean=0.10 * (a - 0.15 < t < m)); c.restore()
    if n and t < m + 0.2: burst(c, 440, 1380, (t - last) / 0.22, 60, 230, 12, GOLD, 13); tag(c, "CHOMP!", 760 - 40 * (n % 2), 1150 + 40 * (n % 2), 1.0, 96, WHITE, RED, 0.08 * (-1) ** n)
    if t > m: page(c, 770, 1130, 1.12 * pop(t, m), "YEARS", "2", r=0.05)
    tag(c, "MENU: ONE AIRPLANE" if t < m else "BURP.", 540, 780, pop(t, 0.12 if t < m else m), 84 if t < m else 120, INK if t < m else WHITE, GOLD if t < m else RED, -0.02)


def s_list(c, ck, lips, t):
    t0 = ck.scene_t[LIST][0]; T_ = [t0 + 0.15, at(ck, LIST, 0.22), at(ck, LIST, 0.38)]; m = at(ck, LIST, 0.62); i = sum(t > q for q in T_) - 1; i = max(i, 0); fn, lab, num = ((bike, "BICYCLES", 18), (tv, "TVs", 7), (cart, "SHOPPING CARTS", 15))[i]; bg(c, WALL, (0.82, 0.64, 0.48)); cam(c, z=1.03, shake=(kick(t, m, 24) if t > m else 5 * (t > T_[i] + 0.2)), t=t)
    if t < m:
        eater(c, 820, 1860, 3.1, t, "gape", ((-70, -120), (70, -120)), face=1); rrect(c, -60, 1500, 640, 60, 20); fillstroke(c, (0.3, 0.3, 0.36), INK, 12); [(c.arc(30 + 110 * j, 1530, 19, 0, 7), fillstroke(c, STEEL, INK, 7)) for j in range(6)]; [(c.rectangle(x, 1560, 30, 400), fillstroke(c, STEEL2, INK, 8)) for x in (60, 480)]
        for j in range(5):
            u = ((t - T_[i]) * 1.5 + j / 5) % 1; x = -120 + 700 * min(u / 0.72, 1); k = clamp((u - 0.72) / 0.28); X, Y = x + (800 - 580) * k, 1400 - 200 * math.sin(math.pi * 0.62 * k) + 92 * k; (fn(c, X, Y, 0.92 * (1 - 0.86 * k), t, 1.3 * k) if u < 0.985 else None)
        n = min(num, 1 + int((t - T_[i]) / 0.055)); tag(c, f"{lab}: {n}", 540, 780, pop(t, T_[i], 0.2), 84, INK, WHITE, -0.02); return
    bg(c, (0.60, 0.14, 0.20), (0.42, 0.10, 0.16)); [(c.save(), c.translate(540, 1300), c.rotate(q * math.pi / 8 + t * 0.2), c.move_to(0, 0), c.line_to(-90, -1500), c.line_to(90, -1500), c.close_path(), c.set_source_rgba(1, 0.9, 0.6, 0.16), c.fill(), c.restore()) for q in range(16)]; eater(c, 540, 1870, 3.7, t, "happy", ((-86, -210), (86, -210))); oval(c, 540 + 86 * 3.7, 1050, 40, 10); c.new_path(); c.save(); c.translate(540 + 318, 1090); c.rotate(0.2); [(c.move_to(-16 + 16 * q, -110), c.line_to(-16 + 16 * q, -60)) for q in range(3)]; c.move_to(0, -60); c.line_to(0, 60); stroke(c, INK, 17); c.restore(); tag(c, "MR. EATS EVERYTHING", 540, 780, pop(t, m), 82, INK, GOLD, -0.02); confetti(c, t, 26, 900)


def s_normal(c, ck, lips, t):
    t0 = ck.scene_t[NORMAL][0]; m = at(ck, NORMAL, 0.42); e = at(ck, NORMAL, 0.84)
    if t < m:
        bg(c, XRAY, XRAY, False); cam(c, z=1.03, shake=kick(t, t0 + 0.3, 14), t=t); rrect(c, 130, 890, 820, 940, 24); fillstroke(c, (0.10, 0.19, 0.34), STEEL2, 16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(540, 930); c.line_to(540, 1300); c.set_source_rgba(*BONE, 0.7); c.set_line_width(34); c.stroke()
        for i in range(5): [(c.move_to(540 + d * 20, 980 + 62 * i), c.curve_to(540 + d * (200 + 20 * i), 950 + 62 * i, 540 + d * (300 + 14 * i), 1030 + 62 * i, 540 + d * (250 + 14 * i), 1090 + 62 * i)) for d in (-1, 1)]
        c.set_source_rgba(*BONE, 0.55); c.set_line_width(24); c.stroke(); c.push_group(); bin_tummy(c, 520, 1500, 1.75, t); c.pop_group_to_source(); c.paint_with_alpha(0.42); [fn(c, x, y, s * pop(t, t0 + 0.35 + 0.14 * i), t, r) for i, (fn, x, y, s, r) in enumerate(((bike, 590, 1430, 0.72, 0.4), (tv, 520, 1590, 0.52, -0.3), (cart, 700, 1560, 0.46, 0.5)))]; yy = 890 + (t * 520) % 940; c.rectangle(140, yy, 800, 12); c.set_source_rgba(0.7, 0.95, 1, 0.55); c.fill(); tag(c, "SUPER STOMACH?", 540, 780, pop(t, t0 + 0.15), 84, INK, GOLD, -0.02); return
    bg(c, (0.88, 0.95, 0.94), (0.66, 0.78, 0.78)); cam(c, z=1.03, shake=kick(t, e, 28), t=t); character(c, "doc", 260, 1870, 3.0, "point", t, 1, t % 3 < 0.1, lips.level(t)); c.save(); c.translate(730, 1370); c.rotate(0.02); rrect(c, -280, -400, 560, 800, 16); fillstroke(c, PAPER, INK, 14); rrect(c, -90, -440, 180, 74, 16); fillstroke(c, STEEL, INK, 10); text(c, "TEST RESULTS", 0, -270, 70, INK); [(text(c, lab, -60, -150 + 130 * i, 58, INK), c.save(), c.translate(190, -172 + 130 * i), SC(c, pop(t, m + 0.35 + 0.3 * i)), c.move_to(-32, 0), c.line_to(-8, 26), c.line_to(38, -32), stroke(c, GREEN, 17), c.restore()) for i, lab in enumerate(("BLOOD", "BIOPSY", "HUMAN"))]; c.restore(); slam(c, "NORMAL.", 720, 1660, 124, t, e, -0.10, GREEN); tag(c, "HIS OWN DOCTOR", 540, 780, pop(t, m), 92, INK, WHITE, -0.02)


def s_banana(c, ck, lips, t):
    t0 = ck.scene_t[BANANA][0]; a, m = at(ck, BANANA, 0.42), at(ck, BANANA, 0.62); bg(c, (0.96, 0.92, 0.84) if t < m else (0.90, 0.95, 0.72), (0.74, 0.58, 0.46)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 28), t=t); o = t > m
    eater(c, 330, 1700, 3.2, t, "happy" if not o else "sick", ((-60, -108), (44, -190 if (t * 3) % 1 < 0.5 else -120)) if not o else ((-78, -190), (-50, -224)), 0.0 if t < a else 0.9 if not o else 0, tint=0.9 * clamp((t - m) / 0.5), lean=0 if not o else -0.14); rrect(c, 20, 1620, 1040, 64, 16); fillstroke(c, CLOTH, INK, 13); c.rectangle(60, 1684, 960, 300); fillstroke(c, (0.88, 0.30, 0.32), INK, 12); [(c.rectangle(60 + 160 * i, 1690, 80, 300), c.set_source_rgba(1, 1, 1, 0.45), c.fill()) for i in range(6)]; oval(c, 760, 1610, 220, 40); fillstroke(c, WHITE, INK, 11)
    if not o: r = random.Random(4); [(c.save(), c.translate(760 + dx, 1586 - dy), c.rotate(r.uniform(-1, 1)), rrect(c, -14, -34, 28, 68, 6), fillstroke(c, STEEL, INK, 8), rrect(c, -30, -46, 60, 26, 7), fillstroke(c, STEEL2, INK, 8), c.restore()) for dx, dy in ((-110, 0), (-40, 6), (40, 0), (110, 4), (-70, 58), (0, 66), (70, 58), (0, 124))]; tag(c, "NUTS AND BOLTS: YUM" if t > a else "THE WEIRDEST PART", 540, 780, pop(t, a if t > a else t0 + 0.15), 66, WHITE if t > a else INK, GREEN if t > a else WHITE, -0.02)
    else: banana(c, 760, 1400 - 30 * abs(math.sin(t * 7)), 1.35 * pop(t, m), t); tag(c, "NOT THE BANANA!", 540, 780, pop(t, m), 100, WHITE, RED, -0.02); speech(c, 820, 1060, "HELLO!", pop(t, m + 0.4), (-20, 130), 80)


def s_plaque(c, ck, lips, t):
    t0 = ck.scene_t[PLAQUE][0]; m = at(ck, PLAQUE, 0.76); n = chomps(t, m, 4, 0.24); last = m + 0.24 * (n - 1); bg(c, (0.24, 0.20, 0.44), (0.40, 0.16, 0.26)); cam(c, z=1.03, shake=kick(t, t0 + 0.3, 12) + (kick(t, last, 26, 0.22) if n else 0), t=t); [(c.move_to(q, 560), c.line_to(q + 60, 560), c.line_to(540 + 260 + (q - 540) * 0.3, 1760), c.line_to(540 - 260 + (q - 540) * 0.3, 1760), c.close_path(), c.set_source_rgba(1, 1, 0.8, 0.13), c.fill()) for q in (150, 510, 870)]
    eater(c, 300, 1860, 3.1, t, "happy" if t < m - 0.2 or n >= 4 else "gape", ((-70, -100), (72, -170)), 0.9 if n >= 4 else 0)
    if n < 4:
        c.push_group(); c.save(); c.translate(740, 1330); c.rotate(0.04 * math.sin(t * 3)); SC(c, pop(t, t0 + 0.15)); rrect(c, -230, -250, 460, 500, 26); fillstroke(c, WOOD, INK, 15); rrect(c, -190, -210, 380, 420, 16); fillstroke(c, GOLD, INK, 11); text(c, "WORLD'S", 0, -110, 72, INK); text(c, "STRANGEST", 0, -20, 54, INK); text(c, "DIET", 0, 76, 90, INK); [(c.arc(d * 160, q, 11, 0, 7), fillstroke(c, STEEL, INK, 5)) for d in (-1, 1) for q in (-180, 180)]; c.restore()
        if n: c.set_operator(cairo.OPERATOR_CLEAR); X = 500 + 125 * n; c.rectangle(300, 900, X - 340, 900); c.fill(); [(c.arc(X - 40 + 12 * (i % 2), 1060 + 72 * i, 50, 0, 7), c.fill()) for i in range(8)]; c.set_operator(cairo.OPERATOR_OVER)
        c.pop_group_to_source(); c.paint()
    if n: burst(c, 540, 1230, (t - last) / 0.22, 60, 240, 12, GOLD, 13)
    tag(c, "CONGRATULATIONS!" if t < m else "HE ATE THE AWARD", 540, 780, pop(t, t0 + 0.15 if t < m else m), 86, INK if t < m else WHITE, GOLD if t < m else RED, -0.02); confetti(c, t, 24, 900) if t < m else None


def s_proof(c, ck, lips, t):
    t0 = ck.scene_t[PROOF][0]; m = at(ck, PROOF, 0.66); bg(c, (0.90, 0.92, 0.96), (0.68, 0.70, 0.78)); cam(c, z=1.03, shake=kick(t, t0 + 0.5, 16) + kick(t, m, 14), t=t)
    if t < m: character(c, "doc", 230, 1870, 3.0, "think", t, 1, t % 3 < 0.1); x = 690 + 130 * math.sin(t * 2.4); c.push_group(); cessna(c, 700, 1460, 0.92, t, 0, spin=0); c.pop_group_to_source(); c.paint_with_alpha(0.25); c.save(); c.rectangle(350, 1250, 670, 420); c.set_dash([26, 20]); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore(); text(c, "?", 700, 1540, 260, RED); c.arc(x, 1440, 110, 0, 7); c.set_source_rgba(1, 1, 1, 0.45); c.fill_preserve(); stroke(c, INK, 18); c.move_to(x + 78, 1518); c.line_to(x + 160, 1610); stroke(c, INK, 36); tag(c, "FACT CHECK", 540, 780, pop(t, t0 + 0.15), 104, WHITE, BLUE, -0.02); slam(c, "NOT PROVEN", 680, 1130, 92, t, t0 + 0.6, 0.05); return
    eater(c, 310, 1870, 3.2, t, "flat" if t % 1.6 < 1.2 else "happy", ((-64, -100), (64, -100))); character(c, "doc", 800, 1870, 2.9, "shrug", t, -1, False, lips.level(t)); c.save(); c.translate(345, 1250 + 3 * math.sin(t * 30)); c.rotate(0.3); c.move_to(0, 0); c.new_path(); rrect(c, 0, -14, 96, 28, 13); fillstroke(c, STEEL2, INK, 8); c.arc(4, 0, 17, 0, 7); fillstroke(c, GOLD, INK, 7); c.restore(); tag(c, "VERY SUSPICIOUS", 540, 780, pop(t, m), 92, INK, WHITE, -0.02)


def s_pica(c, ck, lips, t):
    t0 = ck.scene_t[PICA][0]; m = at(ck, PICA, 0.60); e = at(ck, PICA, 0.84)
    if t < m:
        bg(c, (0.94, 0.92, 1.0), (0.74, 0.70, 0.88)); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 10), t=t); character(c, "boy", 270, 1870, 2.9, "think", t, 1); [(c.arc(400 + 45 * i, 1200 - 50 * i, 12 + 7 * i, 0, 7), fillstroke(c, WHITE, INK, 8)) for i in range(3)]; P = [(610, 1130, 120), (760, 1040, 140), (890, 1160, 122), (800, 1290, 140), (640, 1280, 122)]; [(c.arc(x, y, r + 11, 0, 7), c.set_source_rgb(*INK), c.fill()) for x, y, r in P]; [(c.arc(x, y, r, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for x, y, r in P]
        i = int((t - t0) / 0.75) % 4; k = ease_back(clamp(((t - t0) % 0.75) / 0.22)); c.save(); c.translate(752, 1170); SC(c, 0.92 * k)
        if i == 0: rrect(c, -90, -70, 180, 140, 26); fillstroke(c, (0.74, 0.92, 1.0), INK, 12); c.move_to(-54, -36); c.line_to(-20, -36); stroke(c, WHITE, 14); lab = "ICE"
        elif i == 1: c.move_to(-130, 70); c.curve_to(-90, -90, 90, -90, 130, 70); c.close_path(); fillstroke(c, WOOD2, INK, 12); [(c.arc(q, w, 11, 0, 7), c.set_source_rgb(*WOOD), c.fill()) for q, w in ((-50, 20), (10, -10), (60, 34))]; lab = "DIRT"
        elif i == 2: c.rotate(-0.4); rrect(c, -110, -28, 220, 56, 18); fillstroke(c, WHITE, INK, 12); lab = "CHALK"
        else: rrect(c, -110, -60, 220, 120, 34); fillstroke(c, PINK, INK, 12); text(c, "SOAP", 0, 22, 62, WHITE); lab = "SOAP"
        c.restore(); text(c, lab, 752, 1350, 66, INK); tag(c, "PICA", 540, 780, pop(t, t0 + 0.15), 130, WHITE, (0.46, 0.34, 0.70), -0.02); return
    bg(c, (0.99, 0.80, 0.76), (0.90, 0.58, 0.56)); fl = 0.5 + 0.5 * math.sin(t * 7); cam(c, z=1.03, shake=kick(t, m, 22) + kick(t, e, 22), t=t); bin_tummy(c, 500, 1310, 2.1, t, "ouch"); [(c.save(), c.translate(x, y), c.rotate(r + 0.1 * math.sin(t * 9)), c.move_to(-40, 26), c.line_to(-14, -36), c.line_to(6, 4), c.line_to(34, -30), c.line_to(40, 26), c.close_path(), fillstroke(c, STEEL, INK, 10), c.restore()) for x, y, r in ((470, 1130, 0.3), (420, 1480, -0.4), (680, 1510, 0.8), (165, 1650, 0.2))]
    c.move_to(900, 960); c.line_to(1020, 1170); c.line_to(780, 1170); c.close_path(); fillstroke(c, YEL if fl > 0.3 else GOLD, INK, 14); text(c, "!", 900, 1146, 150, INK); tag(c, "SHARP METAL CUTS", 540, 780, pop(t, m), 78, WHITE, RED, -0.02) if t < e else tag(c, "OR GETS STUCK", 540, 780, pop(t, e), 98, WHITE, RED, 0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.42); e = ck.times[END][1] + 0.35; o = t > e
    if t < m: bg(c, (0.98, 0.88, 0.86), (0.80, 0.62, 0.60)); cam(c, z=1.03, shake=kick(t, t0 + 0.4, 28), t=t); character(c, "doc", 540, 1880, 3.7, "deadpan", t, 1, False, lips.level(t)); slam(c, "NEVER TRY THIS", 540, 790, 98, t, t0 + 0.4, -0.03); return
    if not o:
        bg(c, (0.88, 0.95, 0.90), (0.66, 0.78, 0.66)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); bin_tummy(c, 285, 1450, 1.22 * pop(t, m), t, "mad"); c.save(); c.translate(815, 1800); SC(c, pop(t, m + 0.15)); c.move_to(-170, -480); c.line_to(170, -480); c.line_to(136, 0); c.line_to(-136, 0); c.close_path(); fillstroke(c, GREEN, INK, 14); rrect(c, -196, -530, 392, 64, 18); fillstroke(c, (0.22, 0.50, 0.30), INK, 13)
        for j in range(3): c.save(); c.translate(0, -230); c.rotate(j * 2.094); c.move_to(-52, -72); c.line_to(44, -72); stroke(c, WHITE, 27); c.move_to(36, -112); c.line_to(92, -72); c.line_to(36, -32); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        c.restore(); text(c, "=", 545, 1500, 200, INK); c.move_to(490, 1540); c.line_to(600, 1330); stroke(c, RED, 26); tag(c, "BIG DIFFERENCE", 540, 780, pop(t, m), 94, INK, WHITE, -0.02); return
    u = t - e; bg(c, SKY, TAR); cam(c, z=1.03, shake=kick(t, e, 30, 0.6), t=t); eater(c, 270, 1870, 3.3, t, "gape" if u < 0.7 else "shock", ((-64, -110), (30, -110))); k = ease_out(clamp(u / 0.9)); X, Y = 330 + 420 * k, 1190 - 60 * k + 260 * k * k; c.save(); c.translate(X, Y); c.rotate(t * 16); SC(c, 0.5 + 0.9 * k); [(c.save(), c.rotate(q), oval(c, 0, -88, 26, 88), fillstroke(c, STEEL2, INK, 11), c.restore()) for q in (0, math.pi)]; c.arc(0, 0, 32, 0, 7); fillstroke(c, GOLD, INK, 11); c.restore(); tag(c, "BUUURP!", 540, 790, pop(t, e), 140, WHITE, RED, -0.03)


DRAW = [s_hook, s_list, s_normal, s_banana, s_plaque, s_proof, s_pica, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"engine": 1.8, "crunch": 0.35, "burpy": 0.9, "conveyor": 2.4, "clank2": 0.4, "showt": 1.2, "xrayh": 1.6, "ticks3": 1.0, "stampg": 0.5, "sneakb": 0.9, "yumm": 0.7, "ewww": 1.0, "award": 1.3, "detect": 1.3, "whirr": 1.0, "bubble3": 0.6, "alarm2": 1.6, "nonono": 0.9, "bigburp": 1.3, "propel": 1.2}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; a, m = A(HOOK, 0.44), A(HOOK, 0.80); g = max((m - a) / 6, 0.12); p = A(PLAQUE, 0.76)
    ev = [(0.03, "engine"), (m + 0.1, "burpy"), (S(LIST) + 0.1, "conveyor"), (A(LIST, 0.62), "showt"), (S(NORMAL) + 0.1, "xrayh"), (A(NORMAL, 0.42) + 0.35, "ticks3"), (A(NORMAL, 0.84), "stampg"), (S(BANANA) + 0.1, "sneakb"), (A(BANANA, 0.42), "yumm"), (A(BANANA, 0.62), "ewww"), (S(PLAQUE) + 0.15, "award"), (S(PROOF) + 0.1, "detect"), (S(PROOF) + 0.6, "stampg"), (A(PROOF, 0.66) + 0.2, "whirr"), (S(PICA) + 0.15, "bubble3"), (S(PICA) + 0.9, "bubble3"), (S(PICA) + 1.65, "bubble3"), (A(PICA, 0.60), "alarm2"), (S(END) + 0.4, "stampg"), (A(END, 0.42) + 0.1, "nonono"), (e, "bigburp"), (e + 0.15, "propel")]
    ev += [(a + g * i, "crunch") for i in range(6)] + [(p + 0.24 * i, "crunch") for i in range(4)] + [(A(LIST, f), "clank2") for f in (0.12, 0.22, 0.31, 0.40, 0.50)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "engine": return 0.07 * (S(92) + 0.6 * S(184) + 0.3 * S(276)) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)) * end * np.minimum(1, t * 10) + 0.04 * lo(9) * end
    if kind == "crunch": return 0.26 * lo(2) * np.exp(-t * 30) * (0.4 + 0.6 * (np.sin(2 * np.pi * 46 * t) > 0)) + 0.10 * S(1650) * np.exp(-t * 26) + 0.12 * S(130) * np.exp(-t * 22)
    if kind == "burpy": return 0.11 * np.sign(S(96 - 22 * t / d + 10 * np.sin(2 * np.pi * 19 * t))) * 0.6 * fade + 0.07 * lo(14) * fade
    if kind == "bigburp": return (0.15 * np.sign(S(84 - 26 * t / d + 13 * np.sin(2 * np.pi * 16 * t))) * 0.6 + 0.08 * S(168 - 40 * t / d) + 0.09 * lo(12)) * np.minimum(1, t * 14) * end * np.exp(-t * 0.9)
    if kind == "conveyor": return 0.05 * lo(6) * end + 0.05 * S(62) * end + 0.05 * S(420) * np.exp(-(t % 0.13) * 60) * end
    if kind == "clank2": return 0.09 * (S(1180) + 0.7 * S(1790) + 0.5 * S(2630)) * np.exp(-t * 17)
    if kind == "showt": return 0.05 * sum(S(f) for f in (392, 494, 587, 784)) * np.where(t < 0.12, np.exp(-t * 7), np.where(t < 0.17, 0, np.exp(-np.maximum(0, t - 0.17) * 3))) * end
    if kind == "xrayh": return 0.05 * S(210 + 40 * np.sin(2 * np.pi * 1.6 * t)) * fade + 0.07 * S(1300) * np.exp(-(t % 0.4) * 20) * end
    if kind == "ticks3": return arp((880, 988, 1175), 0.3, 0.09, 13)
    if kind == "stampg": return 0.26 * S(100) * np.exp(-t * 17) + 0.11 * lo(4) * np.exp(-t * 32)
    if kind == "sneakb": return 0.10 * sum(S(f) * (t > i * 0.2) * np.exp(-np.maximum(0, t - i * 0.2) * 15) for i, f in enumerate((220, 262, 247, 294))) * end
    if kind == "yumm": return 0.08 * (S(240 + 60 * np.sin(2 * np.pi * 1.5 * t)) + 0.4 * S(480 + 120 * np.sin(2 * np.pi * 1.5 * t))) * fade + 0.07 * lo(2) * np.exp(-(t % 0.15) * 40) * end
    if kind == "ewww": return 0.09 * S(620 - 390 * t / d + 26 * np.sin(2 * np.pi * 7 * t)) * fade + 0.16 * S(88) * np.exp(-t * 11)
    if kind == "award": return arp((523, 659, 784, 1047, 784, 1047), 0.11, 0.06, 4)
    if kind == "detect": return arp((233, 277, 330, 311, 277), 0.2, 0.08, 6)
    if kind == "whirr": return 0.06 * S(150 + 90 * np.minimum(1, t * 3)) * (0.5 + 0.5 * np.sin(2 * np.pi * 21 * t)) * fade
    if kind == "bubble3": return 0.13 * S(380 + 900 * t) * np.exp(-t * 11) * end
    if kind == "alarm2": return 0.07 * S(np.where(t % 0.4 < 0.2, 740, 560)) * end * np.minimum(1, t * 30) * np.exp(-t * 0.9)
    if kind == "nonono": return 0.09 * (S(156) + 0.5 * S(312) + 0.3 * S(468)) * ((t < 0.22) | (t > 0.3)) * np.exp(-t * 1.2) * end
    return 0.09 * S(320 - 130 * t / d) * (0.5 + 0.5 * np.sin(2 * np.pi * (30 - 12 * t) * t)) * fade + 0.09 * (S(1250) + S(1900)) * (t > 0.85) * np.exp(-np.maximum(0, t - 0.85) * 18)
