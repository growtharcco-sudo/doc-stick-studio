"""179 "Seventeen rabbits": hand-animated Reel. The hoax that fooled the King's surgeon (1726)."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti
from films.guest import baby
from films.hiswomb import womb
from films.frogtest import rabbit
from films.queen import crown, drapes, hall
from films.smoke import geo
from films.twowombs import mum, page

# beats (briefs/179_seventeen_rabbits.json)
HOOK, KING, THEORY, FIELD, POOP, CAUGHT, RUIN, END = range(8)
SHOTS = [HOOK, KING, THEORY, FIELD, POOP, CAUGHT, RUIN, END]
STRAW, WOOD, WOOD2, GREEN, GREEN2, GUT, GUT2, NIGHT, PURPLE, SKYB, POO, CORN, COATB, COATP, STEEL = (0.96, 0.86, 0.62), (0.70, 0.48, 0.32), (0.48, 0.31, 0.21), (0.48, 0.74, 0.40), (0.28, 0.54, 0.28), (0.99, 0.76, 0.78), (0.92, 0.58, 0.64), (0.13, 0.14, 0.27), (0.46, 0.30, 0.58), (0.72, 0.89, 0.98), (0.42, 0.28, 0.18), (0.98, 0.80, 0.26), (0.24, 0.42, 0.72), (0.44, 0.36, 0.30), (0.82, 0.86, 0.90)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0
rab = lambda c, x, y, s, t, mood="deadpan": rabbit(c, x, y, s, t, mood) if s > 0.03 else None


# ------------------------------------------------------------------ cast and props
def mary(c, x, y, s, t, mood="happy", hands=((-42, -100), (42, -100)), belly=0.0, lean=0.0, face=1):
    """Mary: coral dress, white mob cap."""
    mum(c, x, y, s, t, mood, hands, face, belly, lean, "b"); c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); c.translate(0, -206 + 1.5 * math.sin(t * 2.2 + x)); c.move_to(-38, -8); c.curve_to(-48, -52, 48, -52, 38, -8); c.close_path(); fillstroke(c, WHITE, INK, 4.5); [(c.arc(-36 + 12 * i, -8 - 5 * math.sin(math.pi * i / 6), 7.5, 0, 7), fillstroke(c, WHITE, INK, 3.2)) for i in range(7)]; c.move_to(-37, -18); c.curve_to(-14, -27, 14, -27, 37, -18); stroke(c, BLUE, 5); c.restore()


def cottage(c, t):
    bg(c, STRAW, WOOD); return


def window(c, x, y):
    rrect(c, x - 110, y - 120, 220, 240, 10); fillstroke(c, SKYB, INK, 11); c.move_to(x, y - 120); c.line_to(x, y + 120); c.move_to(x - 110, y); c.line_to(x + 110, y); stroke(c, INK, 8)


def king(c, x, y, s, t, pose="think", face=1):
    geo(c, x, y, s, t, pose, face, PURPLE, False, "doc"); crown(c, x, y - 238 * s, 1.0 * s); yy = y + (-207 + 1.6 * math.sin(t * 2.2 + 1.7)) * s; [(c.arc(x + d * 11 * s, yy, 7.5 * s, 0, 7), fillstroke(c, WHITE, INK, 2.6 * s), c.arc(x + (d * 11 + 2) * s, yy + s, 3.2 * s, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]


def teapot(c, x, y, s, t, face=False, legs=False):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 4)); c.scale(s, s)
    if legs: [(c.move_to(d * 34, 60), c.line_to(d * 34, 118), c.line_to(d * 34 + 20, 118)) for d in (-1, 1)]; stroke(c, INK, 11)
    c.arc(-96, 4, 44, 0.5 * math.pi, 1.5 * math.pi); stroke(c, INK, 34); c.arc(-96, 4, 44, 0.5 * math.pi, 1.5 * math.pi); stroke(c, BLUE, 15)
    c.move_to(80, 34); c.curve_to(130, 26, 118, -44, 160, -56); c.line_to(186, -34); c.curve_to(156, -20, 160, 66, 84, 66); c.close_path(); fillstroke(c, BLUE, INK, 10); oval(c, 0, 6, 104, 82); fillstroke(c, BLUE, INK, 11); c.move_to(-54, -66); c.curve_to(-40, -104, 40, -104, 54, -66); c.close_path(); fillstroke(c, WHITE, INK, 10); c.arc(0, -108, 13, 0, 7); fillstroke(c, GOLD, INK, 8)
    if face: _eyes(c, 0, -8)
    c.restore()


def cactus(c, x, y, s, t, face=False, legs=False):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(0.05 * math.sin(t * 4)); c.scale(s, s)
    if legs: [(c.move_to(d * 26, 70), c.line_to(d * 26, 118), c.line_to(d * 26 + 20, 118)) for d in (-1, 1)]; stroke(c, INK, 11)
    for q, lw in ((INK, 56), (GREEN, 34)): c.move_to(-60, 20); c.line_to(-112, 20); c.line_to(-112, -40); c.move_to(60, -6); c.line_to(112, -6); c.line_to(112, -70); stroke(c, q, lw)
    rrect(c, -68, -122, 136, 200, 64); fillstroke(c, GREEN, INK, 11); [(c.move_to(px, py), c.line_to(px + 13 * (1 if px > 0 else -1), py - 11)) for px, py in ((-42, -76), (42, -76), (-46, 46), (46, 46), (0, -96), (0, 58))]; stroke(c, INK, 5)
    if not legs: c.move_to(-76, 60); c.line_to(76, 60); c.line_to(58, 124); c.line_to(-58, 124); c.close_path(); fillstroke(c, (0.86, 0.50, 0.32), INK, 10)
    c.arc(10, -128, 16, 0, 7); fillstroke(c, PINK, INK, 7)
    if face: _eyes(c, 0, -22)
    c.restore()


def _eyes(c, x, y):
    for d in (-1, 1):
        c.arc(x + d * 27, y, 17, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(x + d * 27, y + 2, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.new_sub_path(); c.arc(x, y + 18, 15, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)


def ears(c, x, y, s, t):
    """Bunny-ear headband."""
    for d in (-1, 1): c.save(); c.translate(x + d * 34 * s, y); c.rotate(d * (0.16 + 0.10 * math.sin(t * 8 + d))); oval(c, 0, -58 * s, 21 * s, 66 * s); fillstroke(c, WHITE, INK, 9 * s); oval(c, 0, -52 * s, 9 * s, 42 * s); c.set_source_rgb(*PINK); c.fill(); c.restore()


# ------------------------------------------------------------------ shots
SPOT = [(560, 1850), (720, 1850), (880, 1850), (1010, 1850), (640, 1730), (800, 1730), (950, 1730), (560, 1610), (720, 1610), (880, 1610), (1010, 1610), (640, 1490), (800, 1490), (950, 1490), (720, 1370), (880, 1370), (800, 1250)]

def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.44), at(ck, HOOK, 0.72); cottage(c, t); cam(c, z=1.02, shake=kick(t, 0.05, 12) + kick(t, m, 28) + 5 * (a < t < m), t=t); window(c, 250, 1010) if t < 0 else None; n = 1 if t < a else 17 if t > m else 1 + int(16 * (t - a) / (m - a))
    T0 = lambda i: 0.15 if i == 0 else a + (m - a) * i / 16
    for i in sorted(range(17), key=lambda i: SPOT[i][1]): x, y = SPOT[i]; rab(c, x, y - (abs(math.sin(t * 7 + i)) * 14 if t > m else 0), 0.62 * pop(t, T0(i), 0.2), t + i, "shock" if i % 5 == 2 else "deadpan")
    mary(c, 270, 1870, 3.4, t, "happy" if t < m else "flat", ((-42, -100), (42, -100)) if t < m else ((-42, -100), (66, -176))); c.save(); c.translate(540, 800); rrect(c, -330, -76, 660, 152, 18); fillstroke(c, WHITE, INK, 13); text(c, "RABBITS:", -90, 30, 84, INK); SCk = 1 + 0.25 * max(0, 1 - (t - m) / 0.3) * (t > m); c.translate(200, 0); SC(c, SCk); text(c, str(n), 0, 40, 116, RED); c.restore()
    if t > m: burst(c, 790, 1560, (t - m) / 0.5, 330, 620, 20, GOLD, 16)


def s_king(c, ck, lips, t):
    t0 = ck.scene_t[KING][0]; m = at(ck, KING, 0.50)
    if t < m: hall(c, t); cam(c, z=1.03, shake=kick(t, t0 + 0.5, 10), t=t); drapes(c); king(c, 290, 1850, 2.65, t, "deadpan"); geo(c, 770, 1850, 2.8, t, "shocked", -1, (0.72, 0.20, 0.22)); rab(c, 545, 1850, 0.62, t); speech(c, 640, 985, "IT'S REAL, SIR!", pop(t, t0 + 0.5), (120, 130), 76); tag(c, "KING'S SURGEON", 540, 790, pop(t, t0 + 0.15), 88, INK, GOLD, -0.02); return
    bg(c, (0.86, 0.90, 0.82), (0.62, 0.58, 0.50)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); rrect(c, 70, 880, 940, 780, 16); fillstroke(c, PAPER, INK, 14); womb(c, 540, 1270, 2.0, t, "shock", "wave"); [rab(c, 540 + d * (355 + 6 * math.sin(t * 9)), 1130 + 12 * math.sin(t * 9 + d), 0.50 * pop(t, m + 0.2 + 0.12 * (d > 0)), t + d, "shock") for d in (-1, 1)]; [(c.move_to(540 + d * 265, 1570), c.curve_to(540 + d * 340, 1550, 540 + d * 360, 1400, 540 + d * 345, 1210), c.move_to(540 + d * 345 - 30, 1250), c.line_to(540 + d * 345, 1205), c.line_to(540 + d * 345 + 30, 1250)) for d in (-1, 1)]; stroke(c, RED, 12); text(c, "RABBITS HERE", 540, 1590, 66, RED)
    tag(c, "HIS THEORY", 540, 780, pop(t, m), 100, WHITE, RED, -0.02); geo(c, 230, 2020, 1.9, t, "point", 1, (0.72, 0.20, 0.22)) if 0 else None; tag(c, "(NO. JUST NO.)", 540, 1770, pop(t, m + 0.9), 80, INK, GOLD, 0.02)


def s_theory(c, ck, lips, t):
    t0 = ck.scene_t[THEORY][0]; m = at(ck, THEORY, 0.52); b0 = t0 if t < m else m; tea = t < m; fn = teapot if tea else cactus; bg(c, (0.90, 0.94, 1.0) if tea else (1.0, 0.94, 0.82), (0.66, 0.74, 0.88) if tea else (0.88, 0.74, 0.54)); cam(c, z=1.03, shake=kick(t, b0 + 1.0, 18), t=t)
    mum(c, 270, 1840, 3.1, t, "flat", ((-34, -84), (42, -84)), belly=0.9, who="a" if tea else "b"); fn(c, 760, 1010, 1.1 * pop(t, b0 + 0.15), t); [(c.move_to(370 + 60 * i, 1190 - 34 * i), c.line_to(400 + 60 * i, 1173 - 34 * i)) for i in range(4) if t > b0 + 0.25]; stroke(c, RED, 13); u = b0 + 1.0
    if t > u: fn(c, 760, 1660, 1.35 * pop(t, u), t, True, True); burst(c, 760, 1640, (t - u) / 0.5, 200, 430, 16, GOLD, 14); c.move_to(760, 1200); c.line_to(760, 1370); c.move_to(715, 1325); c.line_to(760, 1375); c.line_to(805, 1325); stroke(c, INK, 18)
    tag(c, "SEES A TEAPOT" if tea else "SEES A CACTUS", 540, 780, pop(t, b0 + 0.1), 92, INK, WHITE, -0.02); tag(c, "NOT TRUE, BY THE WAY", 540, 1790, pop(t, m + 1.2), 60, WHITE, RED) if not tea else None


def s_field(c, ck, lips, t):
    t0 = ck.scene_t[FIELD][0]; a, m = at(ck, FIELD, 0.24), at(ck, FIELD, 0.70); bg(c, SKYB, GREEN); cam(c, z=1.03, shake=kick(t, a, 24) + kick(t, m, 20), t=t); c.arc(965, 960, 66, 0, 7); fillstroke(c, GOLD, INK, 11); [(c.move_to(x, GROUND + 40 + (x * 7) % 90), c.line_to(x - 12, GROUND + 5 + (x * 7) % 90), c.move_to(x, GROUND + 40 + (x * 7) % 90), c.line_to(x + 12, GROUND + 2 + (x * 7) % 90)) for x in range(30, 1080, 86)]; stroke(c, GREEN2, 9)
    if t < m:
        j = clamp((t - a + 0.1) / 0.45); jump = 260 * math.sin(math.pi * clamp((t - a) / 0.4)) if t > a else 0; y = 1850 + 330 * (1 - ease_back(j)); rab(c, 760, y, 1.5 if t > a - 0.1 else 0, t, "shock"); oval(c, 760, 1890, 230, 74); fillstroke(c, GREEN2, INK, 12); [(oval(c, 760 + q, 1850 - 24 * math.cos(q / 80), 66, 58), fillstroke(c, GREEN2, INK, 10)) for q in (-150, -50, 50, 150)]; oval(c, 760, 1890, 200, 56); c.set_source_rgb(*GREEN2); c.fill(); mary(c, 290, 1850 - jump, 3.0, t, "happy" if t < a else "shock", ((-42, -100), (42, -100)) if t < a else ((-60, -218), (60, -218)))
        tag(c, "LA LA LA..." if t < a else "BOO!", 540 if t < a else 740, 800 if t < a else 1150, pop(t, t0 + 0.1 if t < a else a), 84 if t < a else 150, INK if t < a else WHITE, WHITE if t < a else RED, -0.03); return
    mary(c, 270, 1850, 3.0, t, "flat"); [rab(c, x, y - 50 * abs(math.sin(t * 8 + i)), s * pop(t, m + 0.07 * i), t + i) for i, (x, y, s) in enumerate(((560, 1640, 0.62), (740, 1620, 0.62), (920, 1640, 0.62), (620, 1850, 0.95), (880, 1850, 0.95)))]; speech(c, 700, 1090, "HI, MOM!", pop(t, m + 0.15), (40, 170), 96); tag(c, "LOGIC. 1726.", 540, 800, pop(t, m), 104, INK, GOLD, -0.02)


def s_poop(c, ck, lips, t):
    t0 = ck.scene_t[POOP][0]; a, m = at(ck, POOP, 0.38), at(ck, POOP, 0.68)
    if t < m:
        o = t > a; bg(c, (0.88, 0.92, 0.88), (0.66, 0.70, 0.62)); cam(c, z=1.03, shake=kick(t, a, 18), t=t); rrect(c, 420, 1690, 600, 44, 12); fillstroke(c, WOOD, INK, 12); [(c.rectangle(x, 1734, 34, 220), fillstroke(c, WOOD2, INK, 9)) for x in (470, 930)]; geo(c, 230, 1870, 3.2, t, "think", 1, COATB); r = random.Random(5); [(c.arc(720 + dx, 1662 - dy, 30, 0, 7), fillstroke(c, POO, INK, 8)) for dx, dy in ((-105, 0), (-36, 0), (36, 0), (105, 0), (-70, 50), (0, 50), (70, 50), (-34, 100), (34, 100), (0, 148))] if not o else None
        if o:
            k = pop(t, a, 0.3); c.save(); c.translate(690, 1290); SC(c, k); c.move_to(170, 180); c.line_to(300, 330); stroke(c, INK, 62); c.move_to(170, 180); c.line_to(296, 326); stroke(c, WOOD, 36); c.arc(0, 0, 265, 0, 7); fillstroke(c, WHITE, INK, 24); c.arc(0, 20, 165, 0, 7); fillstroke(c, POO, INK, 12); [(c.save(), c.rotate(q), c.move_to(-60, z), c.line_to(70, z - 16), stroke(c, INK, 20), c.move_to(-60, z), c.line_to(70, z - 16), stroke(c, STRAW, 9), c.restore()) for q, z in ((0.3, -70), (-0.7, 40), (1.2, 60), (2.2, -40))]; [(oval(c, x, y, 25, 29), fillstroke(c, CORN, INK, 7)) for x, y in ((-70, -40), (60, 90), (75, -30), (-40, 110))]; c.restore(); tag(c, "HAY", 860, 1030, pop(t, a + 0.35), 78, INK, STRAW, 0.08); tag(c, "CORN", 520, 1560, pop(t, a + 0.7), 78, INK, CORN, -0.08)
        else: c.arc(640 + 60 * math.sin(t * 4), 1470, 96, 0, 7); c.set_source_rgba(1, 1, 1, 0.5); c.fill_preserve(); stroke(c, INK, 15)
        tag(c, "POOP INSPECTOR" if not o else "AHA!", 540, 790, pop(t, t0 + 0.15 if not o else a), 92 if not o else 130, INK if not o else WHITE, WHITE if not o else RED, -0.02); return
    bg(c, GUT, GUT2); cam(c, z=1.03, shake=kick(t, m, 12) + kick(t, m + 1.0, 26), t=t); [(c.move_to(-60, 700 + 160 * i), c.curve_to(300, 640 + 160 * i, 700, 790 + 160 * i, 1140, 700 + 160 * i)) for i in range(6)]; c.set_source_rgba(*GUT2, 0.6); c.set_line_width(24); c.stroke()
    [(c.rectangle(x, 960, 26, 640), fillstroke(c, WOOD2, INK, 9)) for x in (150, 904)]; rrect(c, 110, 900, 860, 170, 16); fillstroke(c, GREEN2, INK, 13); text(c, "WOMB SALAD BAR", 540, 1016, 88, WHITE); rrect(c, 90, 1560, 900, 270, 14); fillstroke(c, WOOD, INK, 13); [(oval(c, 220 + 214 * i, 1548, 92, 40), fillstroke(c, WHITE, INK, 9), [(c.arc(220 + 214 * i + q, 1520 - 14 * math.cos(q / 26), 27, 0, 7), fillstroke(c, col, INK, 6)) for q in (-44, 0, 44)]) for i, col in enumerate((GREEN, CORN, RED, STRAW))]; rab(c, 540, 1490, 1.05, t, "deadpan" if t < m + 1.0 else "shock"); slam(c, "DOESN'T EXIST", 540, 1700, 116, t, m + 1.0, -0.06); tag(c, "INSIDE A WOMB:", 540, 780, pop(t, m), 90, INK, WHITE, -0.02)


def s_caught(c, ck, lips, t):
    t0 = ck.scene_t[CAUGHT][0]; a, m = at(ck, CAUGHT, 0.24), at(ck, CAUGHT, 0.70)
    if t < m:
        o = t > a; bg(c, NIGHT, (0.22, 0.20, 0.34)); cam(c, z=1.03, shake=kick(t, a, 26), t=t); rrect(c, 760, 960, 290, 860, 12); fillstroke(c, WOOD2, INK, 13); tag(c, "MARY", 905, 1110, 1, 60, INK, PAPER); c.arc(800, 1440, 17, 0, 7); fillstroke(c, GOLD, INK, 7); x = 130 + 230 * clamp((t - t0) / max(a - t0, 0.1))
        if o: c.move_to(540, 560); c.line_to(740, 1880); c.line_to(20, 1880); c.close_path(); c.set_source_rgba(1, 0.95, 0.6, 0.35); c.fill(); oval(c, 380, 1860, 350, 60); c.set_source_rgba(1, 0.95, 0.6, 0.45); c.fill()
        geo(c, x, 1850 - (18 * abs(math.sin(t * 9)) if not o else 0), 2.9, t, "shocked" if o else "deadpan", 1, COATP); sx, sy = x + 150, 1700; rab(c, sx, sy + 40 - (60 if o else 20 * abs(math.sin(t * 5))), 0.72, t, "shock" if o else "deadpan"); c.move_to(sx - 90, sy - 20); c.curve_to(sx - 130, sy + 150, sx + 130, sy + 150, sx + 90, sy - 20); c.curve_to(sx + 40, sy + 6, sx - 40, sy + 6, sx - 90, sy - 20); c.close_path(); fillstroke(c, (0.80, 0.68, 0.48), INK, 11)
        tag(c, "TIPTOE. TIPTOE." if not o else "CAUGHT!", 540, 790, pop(t, t0 + 0.1 if not o else a), 88 if not o else 136, INK if not o else WHITE, WHITE if not o else RED, -0.02); return
    cottage(c, t); cam(c, z=1.03, shake=kick(t, m, 12) + kick(t, m + 0.75, 26), t=t); window(c, 850, 1160); mary(c, 380, 1850, 3.2, t, "flat", ((-62, -178), (62, -178))); rab(c, 800, 1850, 1.25, t, "deadpan"); speech(c, 720, 975, "OKAY, FINE.", pop(t, m + 0.1), (-150, 150), 80); slam(c, "HOAX", 540, 780, 150, t, m + 0.75, -0.05)


def s_ruin(c, ck, lips, t):
    t0 = ck.scene_t[RUIN][0]; m = at(ck, RUIN, 0.46)
    if t < m:
        k = pop(t, t0 + 0.1, 0.4); bg(c, (0.80, 0.80, 0.84), (0.56, 0.56, 0.62)); cam(c, z=1.03, shake=kick(t, t0 + 0.35, 18), t=t); c.save(); c.translate(540, 1290); c.rotate(-0.03 + 3 * (1 - clamp((t - t0) / 0.4))); SC(c, k); rrect(c, -420, -480, 840, 980, 10); fillstroke(c, PAPER, INK, 14); text(c, "THE DAILY GOSSIP", 0, -390, 78, INK); c.move_to(-380, -350); c.line_to(380, -350); stroke(c, INK, 7); text(c, "RABBIT DOCTOR!", 0, -248, 88, RED); rrect(c, -380, -200, 440, 500, 8); fillstroke(c, STRAW, INK, 9); [(c.rectangle(90, -190 + 44 * i, 280 - 60 * (i % 3 == 2), 16), c.set_source_rgba(0, 0, 0, 0.28), c.fill()) for i in range(11)]; [(c.rectangle(-380, 350 + 44 * i, 750 - 200 * (i == 2), 16), c.set_source_rgba(0, 0, 0, 0.28), c.fill()) for i in range(3)]; geo(c, -160, 290, 1.65, t, "shocked", 1, (0.72, 0.20, 0.22)); ears(c, -160, 290 - 238 * 1.65, 0.95, t); c.restore(); tag(c, "CAREER: OVER", 540, 760, pop(t, t0 + 0.5), 88, WHITE, RED, 0.03) if 0 else None; return
    bg(c, (0.52, 0.22, 0.28), (0.36, 0.16, 0.20)); cam(c, z=1.03, shake=kick(t, m + 0.5, 14), t=t); geo(c, 250, 1800, 2.8, t, "shocked", 1, (0.72, 0.20, 0.22)); rab(c, 820, 1640, 1.7, t, "deadpan"); rrect(c, 40, 1610, 1000, 60, 14); fillstroke(c, WHITE, INK, 13); c.rectangle(80, 1670, 920, 300); fillstroke(c, (0.94, 0.92, 0.90), INK, 12); oval(c, 500, 1600, 170, 34); fillstroke(c, STEEL, INK, 10); c.save(); c.translate(500, 1560); c.rotate(0.05 * math.sin(t * 9)); c.move_to(-46, 14); c.line_to(60, -20); c.line_to(74, 14); c.close_path(); fillstroke(c, (0.98, 0.56, 0.20), INK, 9); c.restore(); tag(c, "TODAY'S SPECIAL?", 540, 790, pop(t, m), 88, INK, GOLD, -0.02) if t < m + 0.8 else tag(c, "NOPE. 50 YEARS.", 540, 790, pop(t, m + 0.8), 94, WHITE, RED, 0.02); speech(c, 750, 985, "GOOD CHOICE.", pop(t, m + 1.2), (20, 130), 68)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a = at(ck, END, 0.36); e = ck.times[END][1] + 0.35; bg(c, (0.90, 0.95, 0.88), (0.68, 0.78, 0.64)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, a + 0.7, 14) + kick(t, e, 26), t=t)
    character(c, "doc", 230, 1870, 2.7, "shocked" if t > e else "point", t, 1, False, 0 if t > e else lips.level(t), 0.8 if t > e else 0)
    if t < e:
        rrect(c, 420, 880, 600, 740, 18); fillstroke(c, WHITE, INK, 14); text(c, "HUMANS MAKE:", 720, 970, 66, INK); c.move_to(440, 1010); c.line_to(1000, 1010); stroke(c, INK, 7)
        if t > a: k = pop(t, a); baby(c, 590, 1285, 0.72 * max(k, 0.04), t, "smug", arms="up"); c.save(); c.translate(840, 1180); SC(c, k); c.move_to(-60, 0); c.line_to(-16, 46); c.line_to(66, -58); stroke(c, GREEN2, 30); c.restore()
        if t > a + 0.7: k = pop(t, a + 0.7); rab(c, 590, 1580, 0.62 * k, t, "shock"); c.save(); c.translate(840, 1470); SC(c, k); [(c.move_to(-54, -54 * d), c.line_to(54, 54 * d)) for d in (-1, 1)]; stroke(c, RED, 30); c.restore()
        tag(c, "FOR THE RECORD", 540, 760, pop(t, t0 + 0.1), 86, INK, GOLD, -0.02)
    else: y = 1850 - 150 * abs(math.sin((t - e) * 7)); s = 1.9; k = pop(t, e, 0.25); baby(c, 720, y, s * max(k, 0.04), t, "smug", arms="front"); ears(c, 720, y - 312 * s, s * max(k, 0.04), t); tag(c, "WAIT...", 540, 800, pop(t, e + 0.1), 130, WHITE, RED, -0.03)


DRAW = [s_hook, s_king, s_theory, s_field, s_poop, s_caught, s_ruin, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"hop": 0.35, "tallyup": 1.6, "ding17": 0.9, "fanfare": 1.3, "scribble": 0.9, "teaw": 0.8, "babyhuh": 0.6, "birdsong": 1.0, "boo": 0.7, "bunnies": 1.0, "hmmm": 0.8, "aha2": 0.7, "loungy": 1.2, "buzzno": 0.7, "tiptoe": 1.5, "caught": 0.9, "sighh": 0.7, "stampbig": 0.5, "spinpap": 0.7, "cricket": 1.2, "tick2": 0.35, "boingbig": 0.6}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; a, m = A(HOOK, 0.44), A(HOOK, 0.72); q = A(END, 0.36); th = A(THEORY, 0.52)
    ev = [(0.15, "hop"), (m, "ding17"), (S(KING) + 0.1, "fanfare"), (A(KING, 0.50) + 0.1, "scribble"), (S(THEORY) + 0.15, "teaw"), (S(THEORY) + 1.0, "babyhuh"), (th + 0.15, "teaw"), (th + 1.0, "babyhuh"), (S(FIELD) + 0.05, "birdsong"), (A(FIELD, 0.24), "boo"), (A(FIELD, 0.70), "bunnies"), (S(POOP) + 0.2, "hmmm"), (A(POOP, 0.38), "aha2"), (A(POOP, 0.68), "loungy"), (A(POOP, 0.68) + 1.0, "buzzno"), (S(CAUGHT) + 0.05, "tiptoe"), (A(CAUGHT, 0.24), "caught"), (A(CAUGHT, 0.70) + 0.1, "sighh"), (A(CAUGHT, 0.70) + 0.75, "stampbig"), (S(RUIN) + 0.05, "spinpap"), (A(RUIN, 0.46) + 0.2, "cricket"), (q, "tick2"), (q + 0.7, "buzzno")]
    ev += [(a + (m - a) * i / 16, "hop") for i in range(1, 17, 2)] + [(e + i * math.pi / 7, "boingbig") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "hop": return 0.13 * S(330 + 1500 * t) * np.exp(-t * 17) * end
    if kind == "ding17": return arp((1047, 1319, 1568), 0.05, 0.07, 4) + 0.16 * S(120 * np.exp(-t * 6) + 45) * np.exp(-t * 10)
    if kind == "fanfare": return 0.045 * sum(S(f * np.where(t < 0.16, 1, np.where(t < 0.32, 1.0, 1.335))) for f in (392, 494, 588, 784)) * np.where(t < 0.15, 1, np.where(t < 0.18, 0, np.where(t < 0.31, 1, np.where(t < 0.34, 0, np.exp(-np.maximum(0, t - 0.34) * 2.6))))) * end
    if kind == "scribble": return 0.11 * (nz - lo(6)) * 0.6 * np.abs(np.sin(2 * np.pi * 5.5 * t)) * end
    if kind == "teaw": return 0.09 * S(480 + 420 * t / d + 24 * np.sin(2 * np.pi * 8 * t)) * fade
    if kind == "babyhuh": return 0.18 * S(260 + 700 * np.minimum(t, 0.1) / 0.1) * np.exp(-t * 14) + 0.06 * S(900 + 200 * np.sin(2 * np.pi * 10 * t)) * (t > 0.18) * np.exp(-np.maximum(0, t - 0.18) * 9) * end
    if kind == "birdsong": q = t % 0.24; return 0.06 * S(2300 + 1300 * np.sin(2 * np.pi * 11 * t)) * np.exp(-q * 16) * end
    if kind == "boo": return 0.12 * np.sign(S(520 - 260 * t / d)) * 0.5 * np.exp(-t * 5) * end + 0.20 * S(95) * np.exp(-t * 11) + 0.10 * lo(3) * np.exp(-t * 22)
    if kind == "bunnies": q = t % 0.13; return 0.10 * S(520 + 190 * np.sin(np.floor(t / 0.13) * 2.3) + 1500 * q) * np.exp(-q * 20) * end
    if kind == "hmmm": return 0.08 * (S(170 - 24 * t) + 0.5 * S(340 - 48 * t) + 0.25 * S(510 - 72 * t)) * fade
    if kind == "aha2": return arp((784, 988, 1319), 0.07, 0.07, 6)
    if kind == "loungy": return arp((349, 440, 523, 659, 587, 440), 0.17, 0.055, 4)
    if kind == "buzzno": return 0.09 * (S(147) + 0.5 * S(294) + 0.3 * S(441)) * ((t < 0.22) | (t > 0.3)) * end
    if kind == "tiptoe": return 0.10 * sum(S(f) * (t > i * 0.22) * np.exp(-np.maximum(0, t - i * 0.22) * 18) for i, f in enumerate((262, 311, 294, 349, 330, 392))) * end
    if kind == "caught": return 0.055 * sum(S(f) for f in (311, 370, 440, 523)) * np.exp(-t * 3.5) * end + 0.18 * S(80) * np.exp(-t * 12)
    if kind == "sighh": return 0.10 * lo(9) * fade + 0.05 * S(330 - 170 * t / d) * fade
    if kind == "stampbig": return 0.26 * S(100) * np.exp(-t * 17) + 0.11 * lo(4) * np.exp(-t * 32)
    if kind == "spinpap": return 0.13 * lo(5) * np.abs(np.sin(2 * np.pi * (3 + 5 * t) * t)) * end + 0.16 * S(110) * (t > 0.4) * np.exp(-np.maximum(0, t - 0.4) * 20)
    if kind == "cricket": q = t % 0.36; return 0.045 * S(4300) * (np.sin(2 * np.pi * 27 * t) > 0) * (q < 0.18) * fade
    if kind == "tick2": return 0.10 * S(1250 + 500 * (t > 0.09)) * np.exp(-(t % 0.09) * 14) * end
    if kind == "tallyup": return 0.05 * S(400 + 500 * t / d) * fade
    return 0.17 * S(170 + 520 * np.abs(np.sin(2 * np.pi * 5 * t)) * np.exp(-t * 5)) * np.exp(-t * 6) * end
