"""163 "Napoleon's little general": hand-animated Reel. A very small box with a very big hat takes a 150 year trip to New Jersey."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.monkey import eiffel
from films.smoke import censor
from films.octoheart import confetti

# beats (briefs/163_napoleon_in_new_jersey.json)
HOOK, ISLE, TRIP, SHOW, SOLD, BED, TEST, END = range(8)
SHOTS = [HOOK, ISLE, TRIP, SHOW, SOLD, BED, TEST, END]
NAVY, HAT, WINE, SEA, SAND, GREEN, WOOD, NIGHT, JGREEN = (0.20, 0.28, 0.50), (0.16, 0.16, 0.22), (0.62, 0.14, 0.26), (0.40, 0.70, 0.84), (0.96, 0.86, 0.62), (0.30, 0.64, 0.42), (0.58, 0.38, 0.25), (0.30, 0.32, 0.56), (0.14, 0.48, 0.32)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def bicorn(c, x, y, s, r=0.0):
    """Napoleon's hat, worn sideways. (x, y) = middle of the band."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-70, 4); c.curve_to(-60, -20, -44, -62, 0, -62); c.curve_to(44, -62, 60, -20, 70, 4); c.curve_to(40, -10, -40, -10, -70, 4); c.close_path(); fillstroke(c, HAT, INK, 5); [(c.arc(14, -32, q, 0, 7), c.set_source_rgb(*col), c.fill()) for q, col in ((13, BLUE), (9, WHITE), (5, RED))]; c.restore()


def napoleon(c, x, y, s, t, mood="proud", face=1, ghost=0.0):
    """Hand in the coat, always. mood: proud | shock | sleep | sad."""
    if ghost: c.push_group()
    b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s)
    if ghost: c.translate(0, 6 * math.sin(t * 2)); c.move_to(-34, -80); c.curve_to(-40, -20, -30, 0, -22, -14); c.curve_to(-14, 6, -6, 6, 0, -14); c.curve_to(8, 6, 16, 6, 22, -14); c.curve_to(30, 0, 40, -20, 34, -80); c.close_path(); fillstroke(c, WHITE, INK, 4.5)
    else: [(rrect(c, d * 13 - 9, -76, 18, 72, 5), fillstroke(c, WHITE, INK, 4), rrect(c, d * 13 - 11, -34, 24, 34, 5), fillstroke(c, HAT, INK, 4)) for d in (-1, 1)]
    c.translate(0, b); c.move_to(-24, -178); c.line_to(24, -178); c.curve_to(44, -130, 44, -90, 40, -62); c.line_to(-40, -62); c.curve_to(-44, -90, -44, -130, -24, -178); c.close_path(); fillstroke(c, NAVY, INK, 5); c.move_to(-13, -178); c.line_to(13, -178); c.line_to(20, -64); c.line_to(-20, -64); c.close_path(); fillstroke(c, WHITE, INK, 3.5); [(c.arc(-24, -150 + 24 * i, 3.6, 0, 7), c.arc(24, -150 + 24 * i, 3.6, 0, 7), c.set_source_rgb(*GOLD), c.fill()) for i in range(4)]
    for d in (-1, 1): oval(c, d * 33, -168, 16, 9); fillstroke(c, GOLD, INK, 3.5)
    c.move_to(-34, -160); c.line_to(-54, -122); c.line_to(-40, -86); stroke(c, INK, 15); c.move_to(-34, -160); c.line_to(-54, -122); c.line_to(-40, -86); stroke(c, NAVY, 8); c.move_to(34, -160); c.line_to(52, -124); c.line_to(10, -120); stroke(c, INK, 15); c.move_to(34, -160); c.line_to(52, -124); c.line_to(12, -120); stroke(c, NAVY, 8)
    c.arc(0, -210, 30, 0, 7); fillstroke(c, WHITE, INK, 5.5)
    for d in (-1, 1):
        if mood == "sleep" or t % 3 < 0.1: c.move_to(d * 11 - 5, -207); c.line_to(d * 11 + 5, -207); stroke(c, INK, 3)
        elif mood == "shock": c.arc(d * 11, -209, 9, 0, 7); fillstroke(c, WHITE, INK, 2.8); c.arc(d * 11, -208, 3, 0, 7); c.set_source_rgb(*INK); c.fill()
        else: c.arc(d * 11, -208, 3.8, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(d * 5, -217 if mood == "proud" else -221); c.line_to(d * 17, -221 if mood == "proud" else -216); stroke(c, INK, 3)
    if mood == "shock": oval(c, 0, -191, 6, 8); c.set_source_rgb(*INK); c.fill()
    elif mood == "sad": c.arc(0, -186, 8, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 3)
    else: c.move_to(-9, -194); c.line_to(9, -196); stroke(c, INK, 3)
    bicorn(c, 0, -226 - (10 if mood == "shock" else 0), 0.86); c.restore()
    if ghost: c.pop_group_to_source(); c.paint_with_alpha(ghost)


def general(c, x, y, s, t, mood="smug", arms="hips", walk=False, face=1, shades=False, r=0.0):
    """The Little General: a small velvet box with legs. Always shut. (x, y) = feet."""
    if s < 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s); b = 3 * math.sin(t * (15 if walk else 2.6)); 
    for d in (-1, 1): w_ = 14 * math.sin(t * 15) * d * walk; c.move_to(d * 34, -46); c.line_to(d * 36 + w_, -6); c.line_to(d * 36 + w_ + 18, -4); stroke(c, INK, 11)
    c.translate(0, b); A = {"hips": (-116, -96, -84, -70), "up": (-118, -168, -132, -214 + 9 * math.sin(t * 12)), "down": (-106, -84, -110, -46)}[arms]; [(c.move_to(d * 80, -120), c.line_to(-d * A[0], A[1]), c.line_to(-d * A[2], A[3])) for d in (-1, 1)]; stroke(c, INK, 11)
    rrect(c, -88, -190, 176, 150, 16); fillstroke(c, WINE, INK, 10); c.move_to(-86, -146); c.line_to(86, -146); stroke(c, INK, 7); rrect(c, -14, -160, 28, 34, 6); fillstroke(c, GOLD, INK, 6); [(c.arc(d * 74, -54, 7, 0, 7), c.arc(d * 74, -176, 7, 0, 7), c.set_source_rgb(*GOLD), c.fill()) for d in (-1, 1)]
    for d in (-1, 1): oval(c, d * 90, -178, 26, 13); fillstroke(c, GOLD, INK, 6)
    if shades: [(rrect(c, d * 34 - 24, -124, 48, 30, 10), fillstroke(c, HAT, INK, 5)) for d in (-1, 1)]; c.move_to(-12, -112); c.line_to(12, -112); stroke(c, INK, 6)
    else:
        for d in (-1, 1):
            ex, ey = d * 36, -106
            if mood == "sleep" or (t % 2.9 < 0.1): c.move_to(ex - 13, ey); c.line_to(ex + 13, ey); stroke(c, WHITE, 7)
            else: c.arc(ex, ey, 21, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(ex + 3, ey + 1, 7 if mood == "shock" else 10, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "sad": c.move_to(ex - d * 18, ey - 32); c.line_to(ex + d * 16, ey - 24); stroke(c, INK, 6)
            if mood == "smug": c.move_to(ex - 23, ey - 11); c.line_to(ex + 23, ey - 11); stroke(c, WINE, 12); c.move_to(ex - 22, ey - 6); c.line_to(ex + 22, ey - 6); stroke(c, INK, 5)
    if mood == "shock": oval(c, 0, -70, 9, 12); c.set_source_rgb(*WHITE); c.fill()
    elif mood == "sad": c.arc(0, -58, 14, 1.15 * math.pi, 1.85 * math.pi); stroke(c, WHITE, 6)
    elif mood != "sleep": c.move_to(-16, -72); c.curve_to(-6, -62, 10, -62, 20, -78); stroke(c, WHITE, 6)
    bicorn(c, 0, -190, 1.30, -0.05); c.restore()


def suitcase(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -90, -120, 180, 122, 16); fillstroke(c, WOOD, INK, 10); c.move_to(-30, -120); c.curve_to(-30, -156, 30, -156, 30, -120); stroke(c, INK, 11); [(c.rectangle(q, -120, 16, 120), c.set_source_rgb(0.40, 0.25, 0.16), c.fill()) for q in (-60, 44)]; c.restore()


def visitor(c, x, y, s, t, kind, pose="deadpan", face=1): character(c, kind, x, y, s, pose, t, face, (t + x) % 3 < 0.1)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m, w = at(ck, HOOK, 0.30), at(ck, HOOK, 0.76); bg(c, (0.72, 0.90, 0.98), (0.56, 0.76, 0.46)); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.4), shake=kick(t, 0.03, 12) + kick(t, m + 0.2, 22), t=t); c.move_to(300, 1560); c.line_to(780, 1560); c.line_to(1400, 2300); c.line_to(-320, 2300); c.close_path(); fillstroke(c, (0.46, 0.46, 0.52), INK, 10); [(c.move_to(540, 1600 + 90 * i), c.line_to(540, 1640 + 100 * i), stroke(c, GOLD, 14 + 4 * i)) for i in range(4)]
    k = ease_back((t - m) / 0.35) if t > m else 0; c.save(); c.translate(700, 1560 + 1300 * (1 - clamp(k))); [(c.rectangle(x, -420, 26, 440), fillstroke(c, (0.7, 0.72, 0.76), INK, 9)) for x in (-190, 164)]; rrect(c, -330, -700, 660, 330, 30); fillstroke(c, JGREEN, INK, 13); rrect(c, -310, -680, 620, 290, 22); stroke(c, WHITE, 8); text(c, "WELCOME TO", 0, -590, 70, WHITE); text(c, "NEW JERSEY", 0, -474, 90, WHITE); c.restore()
    napoleon(c, 205, 1810, 2.55, t, "proud" if t < m + 0.2 else "shock"); q = ease_out((t - m - 0.1) / 0.7); x = 1250 - 500 * q
    if t > m: general(c, x, 1790, 1.35, t, "smug", "up" if q >= 1 else "hips", q < 1, -1); suitcase(c, x + 175, 1800, 0.95)
    if m + 0.9 < t: tag(c, "BONJOUR.", 750, 1325, ease_back((t - m - 0.9) / 0.25), 72, WHITE, RED, 0.05)
    if t > w: tag(c, "SUPPOSEDLY", 470, 1800, ease_back((t - w) / 0.25), 60, INK, GOLD, -0.02)


def s_isle(c, ck, lips, t):
    t0 = ck.scene_t[ISLE][0]; m = at(ck, ISLE, 0.66); u = clamp((t - m) / 0.9); bg(c, NIGHT, (0.24, 0.40, 0.60)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); r = random.Random(3); [(c.arc(r.uniform(20, 1060), r.uniform(690, 1250), r.uniform(3, 7), 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for _ in range(28)]; c.arc(880, 830, 84, 0, 7); fillstroke(c, (1, 0.95, 0.76), INK, 9)
    c.save(); c.translate(540, 1800); c.scale(1, 0.42); c.arc(0, 0, 500, 0, 7); c.restore(); fillstroke(c, SAND, INK, 12); c.move_to(170, 1700); c.curve_to(200, 1500, 150, 1350, 230, 1180); stroke(c, INK, 48); c.move_to(170, 1700); c.curve_to(200, 1500, 150, 1350, 230, 1180); stroke(c, WOOD, 28); [(c.save(), c.translate(230, 1180), c.rotate(a + 0.04 * math.sin(t * 2)), oval(c, 88, 0, 96, 27), fillstroke(c, GREEN, INK, 9), c.restore()) for a in (-0.3, 0.6, 2.5, 3.5, -1.5)]
    c.rectangle(330, 1600, 560, 60); fillstroke(c, WOOD, INK, 11); [(c.rectangle(x, 1660, 32, 110), fillstroke(c, WOOD, INK, 9)) for x in (356, 832)]; rrect(c, 330, 1500, 110, 104, 26); fillstroke(c, WHITE, INK, 9); c.arc(440, 1520, 68, 0, 7); fillstroke(c, WHITE, INK, 11); [(c.move_to(440 + d * 26 - 12, 1522), c.line_to(440 + d * 26 + 12, 1522)) for d in (-1, 1)]; stroke(c, INK, 7); c.move_to(424, 1552); c.line_to(456, 1552); stroke(c, INK, 7); bicorn(c, 440, 1480, 1.95, -0.10); c.move_to(500, 1600); c.curve_to(540, 1490, 640, 1480, 880, 1520); c.line_to(890, 1600); c.close_path(); fillstroke(c, (0.90, 0.88, 0.94), INK, 11)
    napoleon(c, 440, 1330 - 60 * clamp((t - t0) / 3), 1.25, t, "proud" if t < m else "shock", 1, 0.62)
    if t > m - 0.4: q = ease_out((t - m + 0.4) / 0.3) * (1 - ease_in((t - m - 0.2) / 0.8)); hx = 1200 - 440 * q; c.move_to(1300, 1560); c.line_to(hx + 40, 1480); stroke(c, INK, 78); c.move_to(1300, 1560); c.line_to(hx + 40, 1480); stroke(c, HAT, 56); c.arc(hx, 1470, 44, 0, 7); fillstroke(c, WHITE, INK, 11); (general(c, hx - 30, 1500, 0.62, t, "shock", "up") if t > m - 0.05 else None)
    tag(c, "1821", 540, 780, ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0, 110, INK, GOLD, -0.02); (tag(c, "YOINK!", 740, 1190, ease_back((t - m) / 0.2), 100, WHITE, RED, 0.06) if t > m else None)


def s_trip(c, ck, lips, t):
    t0 = ck.scene_t[TRIP][0]; a, b = ck.times[TRIP]; m = at(ck, TRIP, 0.52); u = ease_inout((t - t0 - 0.2) / max(0.5, m - t0 - 0.3)); bg(c, SEA, SEA, False); cam(c, z=1.03, shake=kick(t, m, 14), t=t); r = random.Random(7); [(c.move_to(X + 10 * math.sin(t * 2 + X), Y), c.rel_curve_to(18, -16, 36, -16, 54, 0), stroke(c, (0.66, 0.86, 0.94), 8)) for X, Y in [(r.uniform(0, 1020), r.uniform(700, 1850)) for _ in range(22)]]
    c.move_to(1180, 640); c.curve_to(900, 760, 840, 900, 960, 1040); c.curve_to(760, 1240, 800, 1500, 960, 1700); c.line_to(1180, 1980); c.close_path(); fillstroke(c, (0.66, 0.80, 0.52), INK, 11); text(c, "AFRICA", 965, 1450, 46, INK, outline=12); text(c, "EUROPE", 965, 800, 46, INK, outline=12); c.save(); c.translate(260, 1690); c.scale(1.25, 0.8); c.arc(0, 0, 100, 0, 7); c.restore(); fillstroke(c, SAND, INK, 11); text(c, "ST HELENA", 260, 1840, 54, INK, outline=12); c.save(); c.translate(690, 960); c.scale(0.9, 1.25); c.arc(0, 0, 92, 0, 7); c.restore(); fillstroke(c, (0.60, 0.78, 0.48), INK, 11); text(c, "CORSICA", 660, 1130, 54, INK, outline=12)
    P = lambda v: ((1 - v) ** 3 * 270 + 3 * (1 - v) ** 2 * v * 80 + 3 * (1 - v) * v ** 2 * 420 + v ** 3 * 560, (1 - v) ** 3 * 1600 + 3 * (1 - v) ** 2 * v * 1250 + 3 * (1 - v) * v ** 2 * 1300 + v ** 3 * 960); [(c.arc(*P(i / 26), 8, 0, 7), c.set_source_rgb(*RED), c.fill()) for i in range(27) if i / 26 < u]
    x, y = P(u)
    if u < 1: c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(t * 5)); c.move_to(-120, -30); c.line_to(120, -30); c.line_to(84, 40); c.line_to(-84, 40); c.close_path(); fillstroke(c, WOOD, INK, 11); c.move_to(64, -30); c.line_to(64, -250); stroke(c, INK, 13); c.move_to(56, -240); c.curve_to(-40, -190, -40, -110, 56, -70); c.close_path(); fillstroke(c, WHITE, INK, 9); general(c, -50, -22, 0.55, t, "smug", "hips"); c.restore()
    else:
        yr = int(1821 + 95 * ease_out((t - m) / max(0.4, (b - m) * 0.9))); c.save(); c.translate(400, 1330); rrect(c, -250, -150, 500, 300, 26); fillstroke(c, WHITE, INK, 13); text(c, "FAMILY HEIRLOOM", 0, -78, 50, INK); text(c, str(yr), 0, 76, 170, RED); c.restore(); general(c, 690, 975, 0.72, t, "smug", "hips")
    tag(c, "CARRIED BY HIS PRIEST", 400, 730, ease_back((t - t0 - 0.25) / 0.3) if t > t0 + 0.25 else 0, 54, INK, WHITE, -0.02)


def s_show(c, ck, lips, t):
    t0 = ck.scene_t[SHOW][0]; m = at(ck, SHOW, 0.50); n = at(ck, SHOW, 0.82); bg(c, (0.94, 0.88, 0.80), (0.70, 0.54, 0.46)); cam(c, z=1.03, shake=kick(t, m, 16) + kick(t, n, 12), t=t); c.move_to(470, 600); c.line_to(610, 600); c.line_to(790, 1560); c.line_to(290, 1560); c.close_path(); c.set_source_rgba(1, 1, 0.8, 0.55); c.fill(); rrect(c, 400, 1330, 280, 250, 10); fillstroke(c, WHITE, INK, 12); rrect(c, 370, 1300, 340, 50, 10); fillstroke(c, WHITE, INK, 11); text(c, "1927", 540, 1480, 84, INK)
    general(c, 540, 1296, 1.35, t, "smug" if t < m else "sad", "hips" if t < m else "down"); tag(c, "NEW YORK MUSEUM", 540, 760, ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0, 72, INK, GOLD, -0.02)
    visitor(c, 150, 1830, 2.15, t, "girl", "deadpan" if t < m else "point"); visitor(c, 930, 1830, 2.15, t, "boy", "deadpan" if t < m else "shrug", -1); visitor(c, 380, 1880, 1.8, t + 1, "boy", "think"); visitor(c, 720, 1880, 1.8, t + 2, "girl", "think" if t < n else "shocked", -1)
    for d in (-1, 1): c.move_to(540 + d * 300, 1590); c.curve_to(540 + d * 260, 1680, 540 + d * 160, 1680, 540 + d * 130, 1600); stroke(c, INK, 20); c.move_to(540 + d * 300, 1590); c.curve_to(540 + d * 260, 1680, 540 + d * 160, 1680, 540 + d * 130, 1600); stroke(c, RED, 10)
    if t > m: speech(c, 250, 1210, "THAT'S IT?", ease_back((t - m) / 0.25), (-60, 150), 62)
    if t > n: tag(c, "\"SHOELACE\"", 810, 935, ease_back((t - n) / 0.22), 66, WHITE, RED, 0.05)


def s_sold(c, ck, lips, t):
    t0 = ck.scene_t[SOLD][0]; p, m = at(ck, SOLD, 0.40), at(ck, SOLD, 0.72); bg(c, (0.86, 0.90, 0.84), (0.60, 0.48, 0.40)); cam(c, z=1.03 + 0.05 * ease_inout((t - p) / 0.4), shake=kick(t, m, 26), t=t); rrect(c, 640, 1290, 380, 540, 16); fillstroke(c, WOOD, INK, 13); character(c, "girl", 830, 1330, 2.0, "point" if t < m else "wave", t, -1, t % 3 < 0.1); rrect(c, 640, 1290, 380, 540, 16); fillstroke(c, WOOD, INK, 13); text(c, "AUCTION", 830, 1430, 74, GOLD); text(c, "PARIS 1977", 830, 1520, 58, WHITE); a = -0.7 if t < m - 0.12 else 0.15; c.save(); c.translate(690, 1270); c.rotate(a); c.move_to(0, 0); c.line_to(0, -120); stroke(c, INK, 15); rrect(c, -56, -170, 112, 58, 10); fillstroke(c, (0.42, 0.26, 0.18), INK, 9); c.restore(); general(c, 940, 1290, 0.62, t, "shock" if t < m else "smug", "up" if t > m else "hips")
    visitor(c, 480, 1840, 1.9, t, "boy", "think", 1); up = t > p; character(c, "doc", 230, 1820, 2.9, "wave" if up else "deadpan", t, 1, t % 3 < 0.1, 0) if False else None
    character(c, "boy", 215, 1820, 2.9, "wave" if up else "deadpan", t, 1, t % 3.2 < 0.1); g = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(215, 1820); c.scale(2.9, 2.9); c.translate(0, g); c.arc(0, -214, 31.5, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.80, 0.80, 0.86), INK, 4); c.move_to(18, -214); c.line_to(54, -212); stroke(c, (0.86, 0.90, 0.84), 10); [(c.arc(d * 11, -209, 9.5, 0, 7), stroke(c, INK, 3)) for d in (-1, 1)]; c.move_to(-20, -176); c.line_to(20, -176); c.line_to(32, -64); c.line_to(-32, -64); c.close_path(); fillstroke(c, WHITE, INK, 4.5); c.restore()
    if up: c.save(); c.translate(395, 1190 + 12 * math.sin(t * 12)); rrect(c, -14, 40, 28, 90, 8); fillstroke(c, WOOD, INK, 8); c.arc(0, 0, 66, 0, 7); fillstroke(c, WHITE, INK, 11); text(c, "ME!", 0, 20, 56, RED); c.restore(); tag(c, "A UROLOGIST", 340, 930, ease_back((t - p) / 0.28), 76, WHITE, BLUE, -0.04)
    slam(c, "SOLD! $3,000", 560, 740, 108, t, m, -0.02)


def s_bed(c, ck, lips, t):
    t0 = ck.scene_t[BED][0]; m = at(ck, BED, 0.52); n = at(ck, BED, 0.82); bg(c, (0.40, 0.42, 0.66), (0.34, 0.26, 0.34)); cam(c, z=1.03 + 0.04 * ease_inout((t - m) / 0.5), shake=kick(t, n, 20), t=t); rrect(c, 110, 740, 260, 270, 14); fillstroke(c, (0.20, 0.22, 0.42), WHITE, 14); c.arc(280, 830, 42, 0, 7); c.set_source_rgb(1, 0.95, 0.74); c.fill()
    c.rectangle(60, 1260, 46, 560); fillstroke(c, WOOD, INK, 11); c.rectangle(974, 1360, 46, 460); fillstroke(c, WOOD, INK, 11); c.rectangle(90, 1520, 900, 64); fillstroke(c, WOOD, INK, 11); rrect(c, 90, 1420, 900, 110, 24); fillstroke(c, WHITE, INK, 11); rrect(c, 112, 1370, 220, 90, 38); fillstroke(c, WHITE, INK, 10); c.arc(235, 1350, 74, 0, 7); fillstroke(c, WHITE, INK, 12); c.arc(235, 1338, 78, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.80, 0.80, 0.86), INK, 9); [(c.arc(235 + d * 28, 1354, 13, 0.1 * math.pi, 0.9 * math.pi), stroke(c, INK, 7)) for d in (-1, 1)]; c.arc(235, 1384, 14, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6); c.move_to(320, 1440); c.curve_to(420, 1330, 640, 1340, 985, 1400); c.line_to(985, 1520); c.line_to(320, 1520); c.close_path(); fillstroke(c, BLUE, INK, 12); text(c, "Z z z", 380 + 8 * math.sin(t * 2), 1250, 74, WHITE)
    rrect(c, 340, 1610, 470, 200, 20); fillstroke(c, (0.42, 0.28, 0.20), INK, 12); c.move_to(520, 1610); c.curve_to(520, 1590, 630, 1590, 630, 1610); stroke(c, INK, 13); c.rectangle(356, 1680, 438, 90); c.set_source_rgb(0.10, 0.08, 0.12); c.fill(); c.save(); c.rectangle(356, 1680, 438, 90); c.clip(); [(c.arc(575 + d * 56, 1726, 27, 0, 7), fillstroke(c, WHITE, INK, 6), c.arc(575 + d * 56 + 12 * math.sin(t * 1.6), 1728, 12, 0, 7), c.set_source_rgb(*INK), c.fill()) if t % 2.7 > 0.12 else (c.move_to(575 + d * 56 - 18, 1726), c.line_to(575 + d * 56 + 18, 1726), stroke(c, WHITE, 6)) for d in (-1, 1)]; c.restore()
    tag(c, "THE LITTLE GENERAL", 575, 1838, ease_back((t - t0 - 0.6) / 0.3) if t > t0 + 0.6 else 0, 50, INK, GOLD, -0.02)
    if t > m: speech(c, 720, 860, "CAN WE SEE IT?", ease_back((t - m) / 0.25), (260, 120), 68)
    slam(c, "NO.", 640, 1100, 170, t, n, -0.06)


def s_test(c, ck, lips, t):
    t0 = ck.scene_t[TEST][0]; a, b = at(ck, TEST, 0.38), at(ck, TEST, 0.80); bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, b, 18), t=t); character(c, "doc", 200, 1810, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t))
    for T_, y, q1, q2, col, lab in ((t0 + 0.2, 810, "IS IT A", "PENIS?", GREEN, "YES"), (at(ck, TEST, 0.50), 1080, "IS IT", "NAPOLEON'S?", RED, "???")):
        if t > T_: k = ease_back((t - T_) / 0.28); c.save(); c.translate(640, y); SC(c, k); rrect(c, -360, -125, 720, 250, 26); fillstroke(c, WHITE, INK, 13); text(c, q1, -140, -18, 62, INK); text(c, q2, -140, 58, 50, INK); T2 = a if lab == "YES" else b; (lambda k2: (c.save(), c.translate(235, 0), c.rotate(-0.12), SC(c, k2), rrect(c, -105, -68, 210, 136, 16), fillstroke(c, WHITE, col, 13), text(c, lab, 0, 34, 92, col), c.restore()))(ease_back((t - T2) / 0.2) if t > T2 else 0.001) if t > T2 else None; c.restore()
    sx = 700; rrect(c, sx - 230, 1680, 460, 60, 14); fillstroke(c, (0.78, 0.82, 0.88), INK, 11); general(c, sx, 1680, 1.35, t, "shock" if a - 0.8 < t < b else "smug", "up" if t < b else "hips"); v = (t * 0.6) % 1; c.move_to(sx - 200, 1370 + 290 * v); c.line_to(sx + 200, 1370 + 290 * v); c.set_source_rgba(0.95, 0.25, 0.25, 0.7); c.set_line_width(13); c.stroke()


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.52); y = 1240; bg(c, (0.76, 0.78, 0.94), (0.60, 0.62, 0.78)); cam(c, z=1.03, shake=kick(t, m, 18), t=t)
    k = ease_out((t - m + 0.15) / 0.3); c.save(); c.translate(0, 320 * (1 - k)); c.save(); c.rectangle(-60, 240, 1200, y - 240); c.clip(); c.rectangle(-60, 640, 1200, 700); c.set_source_rgb(0.78, 0.80, 0.96); c.fill(); eiffel(c, 880, y, 0.80); c.rectangle(90, y - 170, 330, 200); fillstroke(c, (0.90, 0.88, 0.84), INK, 11); c.arc(255, y - 170, 130, math.pi, 0); c.close_path(); fillstroke(c, GOLD, INK, 11); c.move_to(255, y - 300); c.line_to(255, y - 360); stroke(c, INK, 11); text(c, "R.I.P.", 255, y - 70, 80, INK); napoleon(c, 590, y - 30, 1.6, t, "sad", 1, 0.85); c.restore(); tag(c, "PARIS", 180, 760, 1 if t > t0 + 0.15 else 0, 64, INK, WHITE, -0.03); c.restore()
    c.save(); c.translate(1200 * (1 - k), 0); c.rectangle(-80, y, 1240, 900); fillstroke(c, (0.62, 0.88, 0.98), INK, 13); c.rectangle(-80, 1560, 1240, 100); fillstroke(c, SEA, INK, 8); c.rectangle(-80, 1640, 1240, 700); fillstroke(c, SAND, INK, 10); c.arc(560, 1350, 60, 0, 7); fillstroke(c, GOLD, INK, 9); c.move_to(240, 1860); c.line_to(240, 1430); stroke(c, INK, 16); c.arc(240, 1450, 190, math.pi, 0); c.close_path(); fillstroke(c, RED, INK, 12); [(c.move_to(240, 1262), c.line_to(240 + q, 1450), stroke(c, WHITE, 12)) for q in (-95, 0, 95)]
    c.move_to(370, 1740); c.line_to(690, 1800); c.move_to(370, 1740); c.line_to(300, 1590); stroke(c, INK, 40); c.move_to(370, 1740); c.line_to(690, 1800); c.move_to(370, 1740); c.line_to(300, 1590); stroke(c, WHITE, 22); general(c, 480, 1770, 1.35, t, "smug", "hips", False, 1, True, -0.14); c.save(); c.translate(790, 1800); c.move_to(-46, -110); c.line_to(46, -110); c.line_to(34, 10); c.line_to(-34, 10); c.close_path(); fillstroke(c, (0.99, 0.62, 0.30), INK, 9); c.move_to(10, -110); c.line_to(40, -170); stroke(c, RED, 11); c.restore(); tag(c, "NEW JERSEY", 815, 1370, 1, 66, WHITE, JGREEN, 0.03); (tag(c, "RETIRED", 815, 1500, ease_back((t - m - 0.5) / 0.25), 62, INK, GOLD, -0.04) if t > m + 0.5 else None); c.restore()


DRAW = [s_hook, s_isle, s_trip, s_show, s_sold, s_bed, s_test, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"march": 1.3, "signup": 0.5, "bonj": 0.5, "windn": 1.6, "yoink": 0.45, "seaw": 1.8, "yearz": 1.2, "murmur": 1.2, "awk": 0.5, "slapq": 0.25, "paddle": 0.3, "gavel": 0.5, "snore": 1.5, "knockd": 0.5, "nog": 0.4, "scang": 0.9, "yesd": 0.4, "huhq": 0.5, "uke": 1.4}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "march"), (A(HOOK, 0.30), "signup"), (A(HOOK, 0.30) + 0.9, "bonj"), (S(ISLE) + 0.1, "windn"), (A(ISLE, 0.66), "yoink"), (S(TRIP) + 0.1, "seaw"), (A(TRIP, 0.52) + 0.1, "yearz"), (S(SHOW) + 0.1, "murmur"), (A(SHOW, 0.50), "awk"), (A(SHOW, 0.82), "slapq"), (A(SOLD, 0.40), "paddle"), (A(SOLD, 0.72), "gavel"), (S(BED) + 0.1, "snore"), (A(BED, 0.52), "knockd"), (A(BED, 0.82), "nog"), (S(TEST) + 0.1, "scang"), (A(TEST, 0.38), "yesd"), (A(TEST, 0.80), "huhq"), (A(END, 0.52), "uke")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "march": q = np.minimum(t % 0.32, 1); return 0.07 * (nz - lo(4)) * np.exp(-q * 26) + 0.04 * (nz - lo(3)) * np.exp(-((t + 0.16) % 0.32) * 40)
    if kind == "signup": return 0.18 * S(150) * np.exp(-t * 14) + 0.07 * S(700 + 300 * t) * np.exp(-t * 8)
    if kind == "bonj": return arp((659, 784, 988), 0.1, 0.045, 5)
    if kind == "windn": return 0.07 * lo(18) * (0.6 + 0.4 * S(1.1)) * fade * 2.4
    if kind == "yoink": return 0.12 * S(300 + 1500 * (t / d) ** 2) * fade
    if kind == "seaw": return 0.06 * lo(12) * (0.6 + 0.4 * S(0.8)) * fade * 2.2
    if kind == "yearz": return 0.07 * S(1500) * np.exp(-(t % 0.075) * 110) * np.minimum(1, (d - t) * 4)
    if kind == "murmur": return 0.05 * lo(22) * (0.5 + 0.5 * S(5)) * fade * 3
    if kind == "awk": return 0.10 * S(np.where(t < 0.22, 330, 247)) * fade
    if kind == "slapq": return 0.12 * (nz - lo(3)) * np.exp(-t * 34)
    if kind == "paddle": return 0.10 * S(500 + 1400 * t) * np.exp(-t * 12)
    if kind == "gavel": q = t % 0.2; return 0.20 * (S(240) + 0.4 * S(610)) * np.exp(-q * 34) * (t < 0.4)
    if kind == "snore": return 0.05 * np.sign(S(62 + 10 * np.sin(2 * np.pi * 0.7 * t))) * 0.6 * np.abs(S(0.66)) + 0.03 * lo(8) * np.abs(S(0.66))
    if kind == "knockd": q = t % 0.14; return 0.17 * S(310) * np.exp(-q * 50) * (t < 0.42)
    if kind == "nog": return 0.09 * np.sign(S(140)) * 0.6 * np.minimum(1, (d - t) * 9)
    if kind == "scang": return 0.06 * S(500 + 400 * np.abs(S(1.6))) * fade
    if kind == "yesd": return arp((988, 1319), 0.09, 0.07, 7)
    if kind == "huhq": return 0.11 * S(380 + 380 * t / d) * fade
    return arp((523, 659, 784, 1047, 784, 659, 784), 0.16, 0.05, 7)
