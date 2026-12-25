"""177 "Cheers to bacteria": hand-animated Reel. A doctor, a disgusting drink, and the world's worst breath."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti
from films.laugh import ha, has

# beats (briefs/177_he_drank_the_evidence.json)
HOOK, BLAME, GERM, DRINK, BREATH, SCOPE, PRIZE, END = range(8)
SHOTS = [HOOK, BLAME, GERM, DRINK, BREATH, SCOPE, PRIZE, END]
GER, GER2, BROTH, BROTH2, GUT, GUT2, GUT3, SORE, SKIN, HAIR, COAT, STEEL, WOOD, WOOD2, GREEN, STINK, CHILI, CLOUDC, GLASS = (0.46, 0.80, 0.42), (0.24, 0.54, 0.28), (0.72, 0.50, 0.26), (0.54, 0.35, 0.17), (0.97, 0.66, 0.66), (0.86, 0.46, 0.50), (0.60, 0.22, 0.30), (0.86, 0.20, 0.22), (0.99, 0.87, 0.78), (0.70, 0.48, 0.26), (1.0, 1.0, 1.0), (0.82, 0.86, 0.90), (0.66, 0.46, 0.30), (0.44, 0.28, 0.19), (0.26, 0.64, 0.42), (0.68, 0.78, 0.26), (0.90, 0.22, 0.18), (0.48, 0.50, 0.60), (0.86, 0.95, 1.0)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def sci(c, x, y, s, t, mood="calm", hands=((-40, -92), (40, -92)), face=1, tint=0.0, lean=0.0, kind="him", medal=False):
    """kind him = the young doctor (white coat, side parting). kind her = his wife. mood: calm | happy | shock | sick | mad | drink."""
    if s < 0.03: return
    her = kind == "her"; b = 1.5 * math.sin(t * 2.2 + x); skin = tuple(u + (v - u) * tint for u, v in zip(SKIN, (0.72, 0.84, 0.52))); body = (0.96, 0.62, 0.40) if her else COAT; hair = (0.36, 0.20, 0.14) if her else HAIR; c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); [(c.move_to(d * 11, -66), c.line_to(d * 14, -3), c.line_to(d * 25, -2)) for d in (-1, 1)]; stroke(c, INK, 6.5); c.translate(0, b)
    if her: c.move_to(-18, -172); c.line_to(18, -172); c.line_to(40, -56); c.line_to(-40, -56); c.close_path(); fillstroke(c, body, INK, 5)
    else:
        c.move_to(-24, -174); c.curve_to(-36, -168, -36, -100, -36, -46); c.line_to(36, -46); c.curve_to(36, -100, 36, -168, 24, -174); c.close_path(); fillstroke(c, body, INK, 5); c.move_to(0, -140); c.line_to(0, -48); stroke(c, INK, 3.5); c.move_to(-14, -174); c.line_to(0, -138); c.line_to(14, -174); c.close_path(); fillstroke(c, (0.50, 0.70, 0.92), INK, 3.5); c.move_to(-4, -170); c.line_to(4, -170); c.line_to(5, -152); c.line_to(0, -143); c.line_to(-5, -152); c.close_path(); fillstroke(c, RED, INK, 2.5); rrect(c, 11, -122, 17, 18, 3); stroke(c, INK, 3); c.move_to(17, -124); c.line_to(17, -134); stroke(c, BLUE, 4)
    if medal: [(c.move_to(d * 16, -172), c.line_to(0, -122), stroke(c, BLUE, 7)) for d in (-1, 1)]; c.arc(0, -112, 17, 0, 7); fillstroke(c, GOLD, INK, 4.5); text(c, "1", 0, -104, 22, INK)
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 30 + hx) / 2 + d * 11, (-160 + hy) / 2 + 9
        for q, lw in ((INK, 16), (body, 8.5)): c.move_to(d * (20 if her else 28), -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 9.5, 0, 7); fillstroke(c, skin, INK, 4.5)
    c.translate(0, -208)
    if her: c.arc(0, -3, 38, 0.80 * math.pi, 2.20 * math.pi); c.curve_to(44, 40, 24, 44, 22, 30); c.line_to(-22, 30); c.curve_to(-24, 44, -44, 40, -30, 20); c.close_path(); fillstroke(c, hair, INK, 4.5)
    c.arc(0, 0, 30, 0, 7); fillstroke(c, skin, INK, 5)
    if her: c.arc(0, -2, 31, 1.05 * math.pi, 1.95 * math.pi); c.curve_to(14, -22, -8, -26, -29, -8); c.close_path(); fillstroke(c, hair, INK, 3.5)
    else: c.move_to(-31, -4); c.curve_to(-40, -34, -14, -46, 8, -40); c.curve_to(32, -40, 38, -18, 31, -2); c.curve_to(26, -18, 14, -20, -8, -18); c.curve_to(-20, -18, -27, -14, -31, -4); c.close_path(); fillstroke(c, hair, INK, 4)
    for d in (-1, 1):
        if mood in ("happy", "drink"): c.new_sub_path(); c.arc(d * 11, 1 if mood == "happy" else -3, 6, (1.1 if mood == "happy" else 0.1) * math.pi, (1.9 if mood == "happy" else 0.9) * math.pi); stroke(c, INK, 3.4)
        elif mood == "sick": [(c.move_to(d * 11 - 5, -2 - e * 5), c.line_to(d * 11 + 5, -2 + e * 5)) for e in (-1, 1)]; stroke(c, INK, 3.4)
        else:
            if mood == "shock": c.arc(d * 11, -2, 8, 0, 7); fillstroke(c, WHITE, INK, 2.8)
            c.arc(d * 11, -1, 3.4, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "mad": c.move_to(d * 4, -10); c.line_to(d * 18, -15); stroke(c, INK, 3.6)
    if mood == "happy": c.new_sub_path(); c.arc(0, 8, 11, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.5)
    elif mood in ("shock", "drink"): oval(c, 0, 16, 5.5, 6.5); c.set_source_rgb(*INK); c.fill()
    elif mood == "sick": c.move_to(-12, 15); c.curve_to(-6, 9, -2, 21, 4, 14); c.curve_to(7, 10, 10, 14, 13, 17); stroke(c, INK, 3.5)
    else: c.move_to(-8, 14); c.line_to(8, 14); stroke(c, INK, 3.4)
    c.restore()


def germ(c, x, y, s, t, mood="sly", r=0.0, col=GER):
    """The corkscrew germ: wavy body, whips at the tail."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r + 0.06 * math.sin(t * 3 + x)); c.scale(s, s)
    for i in range(3): c.move_to(-104, 6 * i - 6); [c.line_to(-104 - 13 * j, (i - 1) * 15 * j / 5 + 13 * math.sin(j * 1.1 - t * 14 + i)) for j in range(1, 9)]; stroke(c, INK, 7)
    P = [(-104 + 8.6 * j, 23 * math.sin(j * 0.52 + t * 5)) for j in range(25)]
    for q, lw in ((INK, 84), (col, 62)): c.new_path(); [c.line_to(*p) for p in P]; c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, q, lw)
    c.new_path(); [c.line_to(a, b - 17) for a, b in P[2:15]]; c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); ex, ey = P[20]
    for d in (-1, 1):
        c.arc(ex + d * 18, ey - 9, 15, 0, 7); fillstroke(c, WHITE, INK, 5.5); c.arc(ex + d * 18 + 3, ey - 7, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "sly": c.move_to(ex + d * 7, ey - 22); c.line_to(ex + d * 34, ey - 31); stroke(c, INK, 7)
    if mood == "shock": oval(c, ex, ey + 19, 7, 9); c.set_source_rgb(*INK); c.fill()
    else: c.new_sub_path(); c.arc(ex, ey + 9, 13, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
    c.restore()


def glass(c, x, y, s, fill, t, r=0.0, germs=3):
    """Beaker of broth; (x, y) = bottom centre."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-86, -250); c.line_to(-76, -10); c.curve_to(-74, 4, 74, 4, 76, -10); c.line_to(86, -250); c.close_path(); c.set_source_rgba(*GLASS, 0.75); c.fill(); h = 218 * clamp(fill)
    if h > 6: w = 76 + 10 * h / 250; c.save(); c.move_to(-86, -250); c.line_to(-76, -10); c.curve_to(-74, 4, 74, 4, 76, -10); c.line_to(86, -250); c.close_path(); c.clip(); c.move_to(-120, 20); [c.line_to(q, -h + 5 * math.sin(q * 0.06 + t * 6)) for q in range(-120, 121, 12)]; c.line_to(120, 20); c.close_path(); c.set_source_rgb(*BROTH); c.fill(); [germ(c, -14 + 34 * math.sin(t * 1.3 + i * 2.1), -36 - (h - 60) * i / max(germs - 1, 1), 0.34, t + i, "sly", 0.5 * math.sin(t + i)) for i in range(germs) if h > 60]; c.restore()
    c.move_to(-86, -250); c.line_to(-76, -10); c.curve_to(-74, 4, 74, 4, 76, -10); c.line_to(86, -250); stroke(c, INK, 13); [(c.move_to(82 - 2 * i, -60 - 44 * i), c.line_to(52, -60 - 44 * i)) for i in range(4)]; stroke(c, INK, 6); c.restore()


def chili(c, x, y, s, t, mood="shock"):
    c.save(); c.translate(x, y + 5 * math.sin(t * 5)); c.scale(s, s); [(c.move_to(q, 70), c.line_to(q, 126), c.line_to(q + 16, 126)) for q in (-24, 14)]; stroke(c, INK, 10); c.move_to(-58, -84); c.curve_to(-84, 10, -40, 90, 6, 90); c.curve_to(50, 88, 90, 122, 104, 96); c.curve_to(74, 60, 74, -40, 48, -84); c.curve_to(10, -106, -30, -104, -58, -84); c.close_path(); fillstroke(c, CHILI, INK, 11); c.move_to(-46, -88); c.curve_to(-20, -112, 20, -112, 38, -88); c.curve_to(20, -70, -26, -70, -46, -88); c.close_path(); fillstroke(c, GREEN, INK, 9); c.move_to(-4, -104); c.curve_to(-6, -140, 20, -148, 30, -146); stroke(c, INK, 18); c.move_to(-4, -106); c.curve_to(-6, -138, 20, -146, 28, -145); stroke(c, GREEN, 7); _face(c, -6, -14, mood); c.restore()


def storm(c, x, y, s, t, mood="shock"):
    c.save(); c.translate(x, y + 5 * math.sin(t * 4 + 1)); c.scale(s, s); [(c.move_to(q, 60), c.line_to(q, 126), c.line_to(q + 16, 126)) for q in (-24, 14)]; stroke(c, INK, 10); P = ((-70, 14, 50), (-34, -40, 56), (30, -48, 60), (74, 10, 52), (0, 26, 58)); [(c.arc(a, b, r + 10, 0, 7), c.set_source_rgb(*INK), c.fill()) for a, b, r in P]; [(c.arc(a, b, r, 0, 7), c.set_source_rgb(*CLOUDC), c.fill()) for a, b, r in P]; _face(c, 0, -10, mood); c.restore()


def _face(c, x, y, mood):
    for d in (-1, 1):
        c.arc(x + d * 23, y, 17, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(x + d * 23, y + 2, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "shock": oval(c, x, y + 34, 8, 10); c.set_source_rgb(*INK); c.fill()
    else: c.new_sub_path(); c.arc(x, y + 20, 18, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)


def stink(c, x0, x1, y, k, t, n=9):
    """Green breath rolling from x0 to x1."""
    for i in range(n):
        u = (i + 0.5) / n
        if u > k: continue
        X = x0 + (x1 - x0) * u; r = 34 + 46 * u; c.arc(X, y + 26 * math.sin(i * 1.9 + t * 4), r, 0, 7); c.set_source_rgba(*STINK, 0.82); c.fill_preserve(); c.set_source_rgba(*INK, 0.55); c.set_line_width(6); c.stroke()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.55); q = ease_inout((t - m + 0.25) / 0.4); bg(c, (0.86, 0.94, 0.98), (0.64, 0.78, 0.84)); cam(c, z=1.02 + 0.04 * q, shake=kick(t, 0.05, 14) + kick(t, m, 16), t=t); X, Y, S = 380, 1880, 3.7; f = 0.95 * (1 - 0.42 * clamp((t - m - 0.1) / 2.2)); hx, hy = 78 - 30 * q, -120 - 92 * q
    sci(c, X, Y, S, t, "calm" if q < 0.5 else "drink", ((-42, -92), (hx, hy)), lean=-0.05 * q); gx, gy = 728 + 6 * q, 1596 - 560 * q; glass(c, gx, gy, 1.35, f, t, -1.9 * q, 3)
    if t < m - 0.2: tag(c, "BACTERIA", 740, 960, pop(t, 0.15), 84, WHITE, GER2, 0.04); [germ(c, 760 + 40 * math.sin(t * 2), 810, 0.95 * pop(t, 0.35), t)]
    else: tag(c, "GULP. GULP.", 560, 775, pop(t, m), 98, WHITE, RED, 0.04)


def s_blame(c, ck, lips, t):
    t0 = ck.scene_t[BLAME][0]; a, m = at(ck, BLAME, 0.66), at(ck, BLAME, 0.84); bg(c, (0.92, 0.90, 0.84), (0.62, 0.58, 0.54)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 14), t=t); [(c.move_to(0, y), c.line_to(W, y)) for y in range(980, 1560, 116)]; c.set_source_rgba(0, 0, 0, 0.22); c.set_line_width(6); c.stroke(); [text(c, f"{6 - i} FT", 70, 970 + 116 * i, 40, (0.5, 0.48, 0.46)) for i in range(5)]
    tag(c, "ULCER SUSPECTS", 540, 780, pop(t, t0 + 0.15), 96, INK, GOLD, -0.02)
    for x, T_, fn, lab in ((310, a, storm, "STRESS"), (780, m, chili, "SPICY FOOD")):
        k = pop(t, T_)
        if t < T_: rrect(c, x - 150, 1190, 300, 500, 150); c.set_source_rgba(0.16, 0.15, 0.18, 0.88); c.fill(); text(c, "?", x, 1510 + 12 * math.sin(t * 4 + x), 230, WHITE)
        if k > 0.03: fn(c, x, 1470, 1.75 * k, t, "shock"); c.save(); c.translate(x, 1800); SC(c, k); rrect(c, -210, -64, 420, 128, 12); fillstroke(c, INK, INK, 8); text(c, lab, 0, 24, 68, WHITE); c.restore(); q = (t - T_) / 0.25; (c.rectangle(-300, -300, 1700, 2600), c.set_source_rgba(1, 1, 1, 0.7 * (1 - q)), c.fill()) if 0 < q < 1 else None


def s_germ(c, ck, lips, t):
    t0 = ck.scene_t[GERM][0]; m = at(ck, GERM, 0.66)
    if t < m: bg(c, GUT, GUT); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 14), t=t); [(c.move_to(-60, 680 + 170 * i), c.curve_to(300, 620 + 170 * i + 14 * math.sin(t * 2 + i), 700, 780 + 170 * i, 1140, 690 + 170 * i)) for i in range(8)]; c.set_source_rgba(*GUT2, 0.5); c.set_line_width(26); c.stroke(); k = pop(t, t0 + 0.1, 0.4); germ(c, 560, 1250, 3.0 * k, t, "sly", -0.12); [germ(c, x, y, 0.75 * pop(t, t0 + 0.6 + 0.1 * i), t + i, "sly", r) for i, (x, y, r) in enumerate(((200, 1600, 0.3), (860, 1640, -0.3), (860, 880, 0.2)))]; tag(c, "THE REAL SUSPECT", 500, 780, pop(t, t0 + 0.35), 84, WHITE, GER2, -0.03); return
    bg(c, (0.94, 0.90, 0.98), (0.72, 0.64, 0.80)); cam(c, z=1.03, shake=4, t=t); sci(c, 540, 1500, 2.2, t, "mad", ((-42, -92), (56, -190))); germ(c, 700, 1010, 0.62, t); [(character(c, "doc", x, 1890, 2.0, "wave", t + i, d, True, 2 if math.sin(t * 24 + i) > -0.2 else 1)) for i, (x, d) in enumerate(((170, 1), (400, 1), (690, -1), (920, -1)))]; has(c, 540, 1350, t, 10, 520, 5, 1.2); tag(c, "HILARIOUS.", 540, 790, pop(t, m), 100, INK, WHITE, -0.02)


def s_drink(c, ck, lips, t):
    t0 = ck.scene_t[DRINK][0]; a, m = at(ck, DRINK, 0.42), at(ck, DRINK, 0.76)
    if t < a:
        bg(c, (0.88, 0.95, 0.92), (0.66, 0.80, 0.74)); cam(c, z=1.03, t=t); rrect(c, 60, 1590, 960, 60, 14); fillstroke(c, WOOD, INK, 13); c.rectangle(90, 1650, 900, 260); fillstroke(c, WOOD2, INK, 12); glass(c, 540, 1590, 2.3, 0.30 + 0.62 * clamp((t - t0 - 0.2) / 1.2), t, 0, 4); T = clamp((t - t0 - 0.1) / 0.4); c.save(); c.translate(830 - 40 * T, 940); c.rotate(-0.9 * T); rrect(c, -80, -110, 160, 220, 20); fillstroke(c, RED, INK, 12); rrect(c, -80, -40, 160, 90, 4); fillstroke(c, WHITE, INK, 7); text(c, "BEEF", 0, 22, 52, INK); c.restore(); (c.move_to(700, 960), c.curve_to(610, 940, 590, 1000, 585, 1200), stroke(c, INK, 34), c.move_to(700, 960), c.curve_to(610, 940, 590, 1000, 585, 1200), stroke(c, BROTH, 19)) if 0.9 < T and t < t0 + 1.5 else None; tag(c, "1984", 210, 780, pop(t, t0 + 0.1), 100, INK, GOLD, -0.04); germ(c, 250, 1130 + 30 * math.sin(t * 4), 1.0, t, "sly", 0.7); return
    if t < m: q = ease_out((t - a) / 0.25); f = 0.9 * (1 - clamp((t - a - 0.15) / 0.55)); bg(c, (1.0, 0.86, 0.50), (0.90, 0.66, 0.34)); cam(c, z=1.03 + 0.07 * q, shake=kick(t, a, 16), t=t); [(c.save(), c.translate(540, 1240), c.rotate(i * math.pi / 8), c.move_to(0, 0), c.line_to(-80, -1300), c.line_to(80, -1300), c.close_path(), c.set_source_rgba(1, 1, 1, 0.28), c.fill(), c.restore()) for i in range(16)]; sci(c, 400, 2070, 4.6, t, "drink", ((-46, -92), (46, -208)), lean=-0.05); glass(c, 752, 1050, 1.5, f, t, -1.9, 3); tag(c, "LIKE A SHOT", 540, 765, pop(t, a + 0.1), 104, WHITE, RED, -0.02); return
    bg(c, (0.94, 0.90, 0.84), (0.74, 0.64, 0.56)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); sci(c, 300, 1820, 3.0, t, "happy", ((-46, -96), (40, -96))); sci(c, 800, 1820, 2.8, t, "calm", ((-42, -100), (42, -100)), -1, kind="her"); speech(c, 330, 1010, "SO... SOUP?", pop(t, m + 0.1), (-20, 130), 74); tag(c, "WIFE: NOT TOLD", 560, 790, pop(t, m + 0.35), 88, WHITE, RED, -0.02)


def s_breath(c, ck, lips, t):
    t0 = ck.scene_t[BREATH][0]; a, m = at(ck, BREATH, 0.24), at(ck, BREATH, 0.62)
    if t < m:
        k = clamp((t - a) / 0.6); bg(c, (0.95, 0.92, 0.84), (0.76, 0.66, 0.54)); cam(c, z=1.03, shake=kick(t, a + 0.6, 16), t=t); w = clamp((t - a - 0.4) / 0.6); sci(c, 250, 1820, 3.0, t, "happy" if t < a else "drink", tint=0.35 * k); rrect(c, 470, 1700, 160, 40, 10); fillstroke(c, WOOD, INK, 9); [(c.rectangle(x, 1740, 20, 130), fillstroke(c, WOOD2, INK, 7)) for x in (490, 590)]; c.move_to(515, 1600); c.line_to(585, 1600); c.line_to(575, 1700); c.line_to(525, 1700); c.close_path(); fillstroke(c, BLUE, INK, 9)
        for d in (-1, 0, 1): c.save(); c.translate(550 + 14 * d, 1602); c.rotate(0.35 * d + 1.9 * w * (d or 0.8)); c.move_to(0, 0); c.line_to(0, -120); stroke(c, GREEN, 9); [(c.arc(18 * math.cos(j * 1.257), -130 + 18 * math.sin(j * 1.257), 14, 0, 7), fillstroke(c, tuple(u + (v - u) * w for u, v in zip(PINK, WOOD)), INK, 4)) for j in range(5)]; c.arc(0, -130, 10, 0, 7); fillstroke(c, GOLD, INK, 3); c.restore()
        kn = ease_out((t - a - 0.6) / 0.3) if t > a + 0.6 else 0; sci(c, 850 + 40 * kn, 1820, 2.8, t, "calm" if kn == 0 else "sick", ((-42, -100), (42, -100)) if kn == 0 else ((-14, -186), (52, -204)), -1, kind="her", lean=0.20 * kn); stink(c, 320, 820, 1190, k, t); tag(c, "GOOD MORNING!" if t < a else "PUTRID.", 540, 790, pop(t, t0 + 0.1) if t < a else pop(t, a + 0.6), 86 if t < a else 130, INK if t < a else WHITE, WHITE if t < a else GER2, -0.02); return
    bg(c, (0.84, 0.94, 0.95), (0.62, 0.78, 0.80)); T = (t - m) % 0.8; cam(c, z=1.03, shake=10 * math.exp(-T * 7), t=t); [(c.move_to(0, y), c.line_to(W, y)) for y in range(700, 1560, 140)]; c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(7); c.stroke(); L = 0.42 + 0.12 * math.exp(-T * 7); sci(c, 380, 1820, 3.0, t, "sick", ((60, -110), (80, -120)), tint=0.7, lean=L); c.save(); c.translate(780, 1830); c.move_to(-130, -210); c.line_to(130, -210); c.line_to(100, 0); c.line_to(-100, 0); c.close_path(); fillstroke(c, STEEL, INK, 13); c.save(); c.translate(0, -210); c.scale(1, 0.26); c.arc(0, 0, 130, 0, 7); c.restore(); fillstroke(c, (0.60, 0.64, 0.70), INK, 11); c.restore(); tag(c, "BLEH!", 860, 1090, ease_back(clamp(T / 0.15)), 96, WHITE, GER2, 0.07); c.save(); c.translate(540, 830); rrect(c, -230, -120, 460, 230, 22); fillstroke(c, WHITE, INK, 13); rrect(c, -230, -120, 460, 80, 22); fillstroke(c, RED, INK, 13); text(c, "EVERY MORNING", 0, -62, 50, WHITE); text(c, "6:00 AM", 0, 66, 92, INK); c.restore()


def s_scope(c, ck, lips, t):
    t0 = ck.scene_t[SCOPE][0]; a, m = at(ck, SCOPE, 0.42), at(ck, SCOPE, 0.80)
    if t < m:
        bg(c, GUT3, GUT3); cam(c, z=1.03, shake=kick(t, a, 18), t=t)
        for i, (R, q) in enumerate(((760, 1.0), (600, 0.92), (450, 0.82), (310, 0.66), (190, 0.44))): c.new_path(); [c.line_to(540 + (R + 26 * math.sin(j * 1.1 + i + t)) * math.cos(j * math.pi / 22), 1210 + (R + 26 * math.cos(j * 0.9 + i)) * math.sin(j * math.pi / 22)) for j in range(44)]; c.close_path(); c.set_source_rgb(*[v * q for v in GUT]); c.fill_preserve(); c.set_source_rgba(*GUT3, 0.5); c.set_line_width(10); c.stroke()
        for x, y, r in ((280, 1420, 86), (760, 1000, 74), (730, 1510, 80), (330, 960, 58)): g = 1 + 0.08 * math.sin(t * 7 + x); [(c.arc(x, y, r * g * v, 0, 7), c.set_source_rgba(*SORE, o), c.fill()) for v, o in ((1.3, 0.35), (1.0, 0.7), (0.6, 1.0))]
        if t > a: [germ(c, x, y, 0.95 * pop(t, a + 0.07 * i), t + i, "shock", r) for i, (x, y, r) in enumerate(((560, 1230, 0), (300, 1220, 0.4), (780, 1240, -0.4), (480, 1520, 0.2), (520, 940, -0.2)))]
        c.new_path(); c.rectangle(-300, -300, 1700, 2600); c.new_sub_path(); c.arc(540, 1210, 500, 0, 2 * math.pi); c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(0.07, 0.07, 0.11); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.arc(540, 1210, 500, 0, 7); stroke(c, INK, 20); c.arc(90, 700, 18, 0, 7); c.set_source_rgba(*RED, 1 if t % 0.8 < 0.5 else 0.15); c.fill(); text(c, "TUMMY CAM", 265, 718, 46, WHITE); tag(c, "FOUND YOU!" if t > a else "SCANNING...", 540, 1720, pop(t, a) if t > a else pop(t, t0 + 0.1), 92, WHITE, RED if t > a else BLUE, -0.02); return
    bg(c, (1.0, 0.92, 0.62), (0.92, 0.74, 0.42)); cam(c, z=1.03, shake=kick(t, m, 24), t=t); sci(c, 540, 1860 - 60 * abs(math.sin(t * 7)), 3.6, t, "happy", ((-62, -230), (62, -230)), tint=0.5); slam(c, "I WAS RIGHT!", 540, 800, 128, t, m, -0.03, GREEN); confetti(c, t, 40)


def s_prize(c, ck, lips, t):
    t0 = ck.scene_t[PRIZE][0]; a, m = at(ck, PRIZE, 0.26), at(ck, PRIZE, 0.72)
    if t < m:
        bg(c, GUT, GUT); cam(c, z=1.03, shake=kick(t, a, 24), t=t); [(c.move_to(-60, 680 + 170 * i), c.curve_to(300, 620 + 170 * i, 700, 780 + 170 * i, 1140, 690 + 170 * i)) for i in range(8)]; c.set_source_rgba(*GUT2, 0.5); c.set_line_width(26); c.stroke(); k = ease_out((t - a + 0.35) / 0.35) if t > a - 0.35 else 0; q = clamp((t - a) / 0.9); [germ(c, x + (x - 400) * 1.7 * q + 300 * q, y - 500 * q + 700 * q * q, 1.05, t + i, "shock" if t > a - 0.3 else "sly", 6 * q * (1 if i % 2 else -1)) for i, (x, y) in enumerate(((640, 1120), (780, 1370), (620, 1610)))]
        c.save(); c.translate(-250 + 620 * k, 1360); c.rotate(-0.35 + 0.08 * math.sin(t * 6)); c.save(); c.move_to(-60, -80); c.curve_to(-250, -120, -330, -20, -380, 90); c.curve_to(-260, 60, -190, 120, -80, 90); c.close_path(); fillstroke(c, RED, INK, 12); c.restore(); rrect(c, -190, -90, 380, 180, 90); fillstroke(c, WHITE, INK, 14); c.save(); rrect(c, -184, -84, 368, 168, 84); c.clip(); c.rectangle(-190, -90, 190, 180); c.set_source_rgb(*BLUE); c.fill(); c.restore(); c.move_to(0, -88); c.line_to(0, 88); stroke(c, INK, 9); _face(c, 90, -14, "happy"); c.restore(); burst(c, 640, 1360, (t - a) / 0.5, 150, 420, 18, GOLD, 16); tag(c, "ANTIBIOTIC MAN", 540, 780, pop(t, a), 88, WHITE, BLUE, -0.02); (tag(c, "BYE BYE, GERMS", 540, 1800, pop(t, a + 0.5), 84, INK, GOLD, 0.02) if t > a + 0.5 else None); return
    bg(c, (0.20, 0.20, 0.42), (0.46, 0.18, 0.24)); cam(c, z=1.03, shake=kick(t, m, 20), t=t); [(c.move_to(q, 560), c.line_to(q + 70, 560), c.line_to(540 + 230 + (q - 540) * 0.2, 1700), c.line_to(540 - 230 + (q - 540) * 0.2, 1700), c.close_path(), c.set_source_rgba(1, 1, 0.8, 0.13), c.fill()) for q in (150, 505, 860)]; rrect(c, 260, 1660, 560, 260, 14); fillstroke(c, GOLD, INK, 14); text(c, "2005", 540, 1800, 120, INK); sci(c, 540, 1664, 2.9, t, "happy", ((-62, -226), (62, -226)), medal=True); tag(c, "NOBEL PRIZE!", 540, 800, pop(t, m), 112, INK, GOLD, -0.02); confetti(c, t, 44)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.46); e = ck.times[END][1] + 0.35; bg(c, (0.96, 0.90, 0.82), (0.76, 0.62, 0.52)); cam(c, z=1.03, shake=kick(t, m, 14) + kick(t, e, 24), t=t)
    sci(c, 280, 1820, 3.0, t, "happy" if t < e else "shock", ((-46, -96), (46, -96)), tint=0.35, medal=True); sci(c, 810, 1820, 2.9, t, "mad", ((-46, -96), (46, -96)) if t < e else ((-70, -150), (46, -96)), kind="her")
    if t < e:
        [(lambda k: (c.arc(360 + 200 * k, 1190 - 60 * k + 14 * math.sin(i + t * 3), 24 + 26 * k, 0, 7), c.set_source_rgba(*STINK, 0.8 * (1 - k)), c.fill()))((t * 0.5 + i / 4) % 1) for i in range(4)]; tag(c, "ARGUMENT: WON", 540, 780, pop(t, t0 + 0.2) if t < m else 0, 90, INK, GOLD, -0.02)
        if t > m: slam(c, "DON'T TRY THIS", 540, 800, 116, t, m, -0.03)
    else:
        k = ease_back(clamp((t - e) / 0.3)); c.save(); c.translate(575, 1372 + 10 * math.sin(t * 6)); c.rotate(-0.08); c.scale(k, k); rrect(c, -40, -24, 460, 48, 22); fillstroke(c, BLUE, INK, 12); rrect(c, -210, -30, 190, 60, 18); fillstroke(c, BLUE, INK, 12); [(rrect(c, -200 + 34 * i, -92, 28, 64, 6), fillstroke(c, (WHITE, (0.62, 0.90, 0.98))[i % 2], INK, 7)) for i in range(5)]; c.move_to(-206, -92); c.curve_to(-180, -150, -120, -90, -90, -126); c.curve_to(-60, -150, -40, -110, -36, -92); c.close_path(); fillstroke(c, (0.60, 0.94, 0.80), INK, 9); c.restore(); tag(c, "BRUSH. NOW.", 540, 830, pop(t, e), 128, WHITE, RED, -0.03)


DRAW = [s_hook, s_blame, s_germ, s_drink, s_breath, s_scope, s_prize, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"bubbg": 1.4, "gulps": 1.4, "mugshot": 0.4, "sneaky": 1.6, "crowdha": 1.7, "pourb": 1.3, "awkw": 0.9, "stinkw": 1.0, "blehh": 0.6, "scanb": 1.3, "aha": 0.7, "yayy": 1.1, "heroh": 1.0, "powww": 0.6, "anthem": 1.7, "scrubb": 1.1, "slamn": 0.4}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(BREATH, 0.62)
    ev = [(0.05, "bubbg"), (A(HOOK, 0.55), "gulps"), (A(BLAME, 0.66), "mugshot"), (A(BLAME, 0.84), "mugshot"), (S(GERM) + 0.1, "sneaky"), (A(GERM, 0.66), "crowdha"), (S(DRINK) + 0.35, "pourb"), (A(DRINK, 0.42) + 0.1, "gulps"), (A(DRINK, 0.76) + 0.2, "awkw"), (A(BREATH, 0.24), "stinkw"), (S(SCOPE) + 0.1, "scanb"), (A(SCOPE, 0.42), "aha"), (A(SCOPE, 0.80), "yayy"), (A(PRIZE, 0.26) - 0.3, "heroh"), (A(PRIZE, 0.26), "powww"), (A(PRIZE, 0.72), "anthem"), (A(END, 0.46), "slamn"), (e, "powww"), (e + 0.15, "scrubb")]
    t = m
    while t < ck.times[BREATH][1] + 0.3: ev.append((t, "blehh")); t += 0.8
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "bubbg": q = t % 0.17; return 0.10 * S(300 + 170 * np.sin(np.floor(t / 0.17) * 2.1) + 1500 * q) * np.exp(-q * 22) * end
    if kind == "gulps": q = t % 0.36; return 0.19 * S(300 - 330 * q) * np.exp(-((q - 0.08) * 15) ** 2) * end + 0.14 * S(180 + 300 * q) * np.exp(-((q - 0.2) * 18) ** 2) * end
    if kind == "mugshot": return 0.17 * lo(2) * np.exp(-t * 45) + 0.05 * S(2100 + 1800 * t) * np.exp(-t * 9)
    if kind == "sneaky": return 0.10 * sum(S(f) * (t > i * 0.2) * np.exp(-np.maximum(0, t - i * 0.2) * 14) for i, f in enumerate((196, 233, 262, 233, 196, 185, 196, 294))) * end
    if kind == "crowdha":
        o = np.zeros(n)
        for f0, r, a in ((210, 5.0, 0.0), (260, 5.7, 0.1), (330, 6.3, 0.2)): tt = np.maximum(0, t - a); q = (tt * r) % 1; f = f0 * (1.08 - 0.16 * q) * (1 - 0.15 * tt / d); ph = 2 * np.pi * np.cumsum(f) / sr; o += 0.035 * sum(np.sin(k * ph) * np.exp(-((k * f0 - 800) / 480) ** 2) for k in range(1, 7)) * np.clip(q * 14, 0, 1) * np.exp(-np.maximum(0, q - 0.12) * 5) * (t > a)
        return o * end
    if kind == "pourb": return 0.10 * lo(7) * fade + 0.05 * S(330 + 500 * t / d + 50 * np.sin(2 * np.pi * 12 * t)) * fade
    if kind == "awkw": q = t % 0.3; return 0.05 * S(4200) * (np.sin(2 * np.pi * 26 * t) > 0) * (q < 0.17) * fade
    if kind == "stinkw": return 0.12 * lo(14) * fade + 0.06 * S(180 - 90 * t / d + 14 * np.sin(2 * np.pi * 7 * t)) * fade
    if kind == "blehh": return 0.10 * np.sign(S(150 - 60 * t / d + 22 * np.sin(2 * np.pi * 21 * t))) * 0.5 * fade + 0.14 * lo(11) * fade
    if kind == "scanb": q = t % 0.33; return 0.07 * S(1200) * (q < 0.07) + 0.03 * S(300 + 400 * t / d) * fade
    if kind == "aha": return arp((784, 1047, 1319), 0.07, 0.07, 6)
    if kind == "yayy": return arp((523, 659, 784, 1047), 0.09, 0.055, 4) + 0.06 * lo(5) * fade
    if kind == "heroh": return 0.05 * sum(S(f) for f in (392, 494, 587)) * np.minimum(1, t * 20) * ((t < 0.16) | (t > 0.24)) * end
    if kind == "powww": return 0.22 * S(130 * np.exp(-t * 5) + 45) * np.exp(-t * 9) + 0.16 * lo(4) * np.exp(-t * 18)
    if kind == "anthem": return arp((523, 523, 659, 784, 784, 1047), 0.17, 0.065, 3)
    if kind == "scrubb": return 0.10 * (nz - lo(5)) * 0.7 * np.abs(np.sin(2 * np.pi * 4.6 * t)) * end
    return 0.24 * S(105) * np.exp(-t * 20) + 0.09 * lo(5) * np.exp(-t * 36)
