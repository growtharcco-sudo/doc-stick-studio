"""134 "STD from a toilet seat": hand-animated Reel. The toilet seat goes on trial. Judge: Doc Stick. Jury: toilet rolls."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.clarity import on_face, PHONE

# beats (briefs/134_toilet_seat_std.json)
HOOK, TRIAL, GERMS, SEAT, CHANCE, VERDICT, WARN, NOSYM, BEFORE, TEST, DIRTY, CHECK, TEN = range(13)
SHOTS = [HOOK, TRIAL, GERMS, SEAT, CHANCE, VERDICT, WARN, NOSYM, TEST, DIRTY]
TILE, TFLOOR, WOOD, DWOOD, CHINA, WATER = (0.74, 0.87, 0.88), (0.56, 0.70, 0.74), (0.62, 0.40, 0.26), (0.46, 0.28, 0.18), (0.97, 0.98, 1.0), (0.45, 0.75, 0.92)
GREEN, PURPLE, ORANGE = (0.55, 0.78, 0.32), (0.66, 0.46, 0.82), (0.95, 0.58, 0.25)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


def oval(c, x, y, rx, ry, a=0, b=7): c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, a, b); c.restore()


# ------------------------------------------------------------------ cast
def face(c, x, y, s, t, mood, look=(0, 0), seed=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for d in (-1, 1):
        ex = d * 27
        if mood == "happy": c.arc(ex, 4, 13, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7); continue
        if mood == "dead": [(c.move_to(ex - 10, -10 * q), c.line_to(ex + 10, 10 * q)) for q in (-1, 1)]; stroke(c, INK, 6); continue
        bl = 0.12 if (t + seed) % 2.6 < 0.1 else 1; oval(c, ex, 0, 18, 20 * bl); fillstroke(c, WHITE, INK, 4.5); oval(c, ex + look[0] * 7, look[1] * 8, 8, 9 * bl); c.set_source_rgb(*INK); c.fill()
        if mood in ("sad", "worried"): c.move_to(ex - 15, -26 - d * 6); c.line_to(ex + 15, -26 + d * 6); stroke(c, INK, 6)
        if mood == "evil": c.move_to(ex - 16, -22 - 0 + (-8 if d < 0 else 6)); c.line_to(ex + 16, -22 + (6 if d < 0 else -8)); stroke(c, INK, 7)
    if mood == "happy": c.arc(0, 18, 20, 0, math.pi); c.close_path(); fillstroke(c, (0.55, 0.12, 0.14), INK, 5)
    elif mood in ("smug", "evil"): c.move_to(-20, 32); c.curve_to(-6, 44, 12, 42, 24, 26); stroke(c, INK, 6)
    elif mood == "shock": oval(c, 0, 40, 11, 14); c.set_source_rgb(*INK); c.fill()
    elif mood == "sad": c.arc(0, 48, 16, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 6)
    elif mood == "dead": c.move_to(-14, 32); c.line_to(14, 32); stroke(c, INK, 6); oval(c, 7, 39, 7, 10); fillstroke(c, PINK, INK, 4)
    else: c.move_to(-16 + 3 * math.sin(t * 20), 36); c.curve_to(-6, 28, 4, 44, 16, 34); stroke(c, INK, 6)
    if mood == "smug":
        for d in (-1, 1): rrect(c, d * 27 - 25, -17, 50, 34, 12); c.set_source_rgb(0.08, 0.08, 0.10); c.fill(); c.move_to(d * 27 - 12, -9); c.line_to(d * 27 - 2, -9); stroke(c, WHITE, 5)
        c.move_to(-52, -10); c.line_to(52, -10); stroke(c, (0.08, 0.08, 0.10), 9)
    c.restore()


def toilet(c, x, y, s, t, mood="worried", look=(0, 0), arms=None, sweat=False, r=0.0, hop=0.0):
    """The defendant. (x, y) = foot. arms: None | up | shrug | hips."""
    c.save(); c.translate(x, y - hop); c.rotate(r); c.scale(s, s)
    if arms:
        for d in (-1, 1):
            q = {"up": [(150, -210 - 14 * math.sin(t * 14 + d)), (172, -300 - 20 * math.sin(t * 14 + d))], "shrug": [(150, -120), (172, -182)], "hips": [(158, -120), (100, -70)]}[arms]
            c.move_to(d * 84, -150); [c.line_to(d * a, b) for a, b in q]; stroke(c, INK, 12)
    rrect(c, -92, -372, 184, 170, 20); fillstroke(c, (0.88, 0.91, 0.95), INK, 8); rrect(c, -104, -392, 208, 34, 14); fillstroke(c, CHINA, INK, 8); rrect(c, 50, -345, 36, 16, 8); fillstroke(c, GOLD, INK, 4)
    c.move_to(-104, -140); c.curve_to(-100, -70, -62, -58, -56, -34); c.line_to(-72, 0); c.line_to(72, 0); c.line_to(56, -34); c.curve_to(62, -58, 100, -70, 104, -140); c.close_path(); fillstroke(c, CHINA, INK, 8)
    c.move_to(-70, -112); c.curve_to(-64, -84, -46, -76, -40, -60); stroke(c, (0.80, 0.86, 0.92), 9)
    oval(c, 0, -252, 92, 104); fillstroke(c, CHINA, INK, 8)                    # open lid = face
    oval(c, 0, -145, 118, 34); fillstroke(c, CHINA, INK, 8); oval(c, 0, -147, 78, 17); fillstroke(c, WATER, INK, 6)
    face(c, 0, -262, 1.0, t, mood, look, 0.6)
    if sweat:
        for i in range(3): q = (t * 1.1 + i / 3) % 1; oval(c, (-70, 74, 62)[i] + (-1 if i == 0 else 1) * 26 * q, -330 + 100 * q * q + 20 * i, 8, 12); c.set_source_rgba(0.35, 0.65, 0.92, 1 - q); c.fill()
    c.restore()


def germ(c, x, y, s, t, col, mood="evil", look=(0, 0), seed=0, cold=0.0, r=0.0):
    c.save(); c.translate(x + 5 * cold * math.sin(t * 70 + seed), y); c.rotate(r); c.scale(s * (1 + 0.04 * math.sin(t * 6 + seed)), s * (1 - 0.04 * math.sin(t * 6 + seed)))
    col = tuple(a + (b - a) * 0.75 * cold for a, b in zip(col, (0.62, 0.82, 0.96)))
    for i in range(10):
        a = 2 * math.pi * i / 10 + 0.12 * math.sin(t * 5 + i + seed); c.move_to(70 * math.cos(a), 70 * math.sin(a)); c.line_to(98 * math.cos(a), 98 * math.sin(a)); stroke(c, INK, 13); oval(c, 102 * math.cos(a), 102 * math.sin(a), 13, 13); fillstroke(c, col, INK, 6)
    oval(c, 0, 0, 78, 74); fillstroke(c, col, INK, 8); oval(c, -34, -44, 15, 9); c.set_source_rgba(1, 1, 1, 0.6); c.fill(); face(c, 0, -8, 0.95, t, mood, look, seed); c.restore()


def roll(c, x, y, s, t, i, mood="worried", look=(0, -0.8)):
    """A juror."""
    c.save(); c.translate(x, y - 6 * abs(math.sin(t * 3 + i))); c.scale(s, s); c.move_to(-62, -110); c.line_to(-62, 0); c.curve_to(-62, 26, 62, 26, 62, 0); c.line_to(62, -110); c.close_path(); fillstroke(c, WHITE, INK, 7)
    c.move_to(62, -90); c.line_to(86, -84); c.line_to(86, 10 + 5 * math.sin(t * 4 + i)); c.line_to(62, 6); fillstroke(c, WHITE, INK, 6); oval(c, 0, -110, 62, 20); fillstroke(c, (0.94, 0.94, 0.96), INK, 7); oval(c, 0, -110, 22, 8); fillstroke(c, (0.72, 0.56, 0.42), INK, 5); face(c, 0, -52, 0.66, t, mood, look, i * 0.7); c.restore()


def tiles(c, wall=TILE, y1=GROUND):
    c.save(); c.rectangle(-1500, -500, 4500, 500 + y1); c.clip()
    for x in range(-1500, 3000, 150): c.move_to(x, -500); c.line_to(x, y1)
    for y in range(-440, int(y1), 150): c.move_to(-1500, y); c.line_to(3000, y)
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(7); c.stroke(); c.restore()


def court(c, t, u, gav, lips, pose="deadpan", tmood="worried", tarms=None, hop=0.0, jmood="worried", sweat=True):
    """Doc on the bench (left), toilet in the dock (right), a jury of toilet rolls in front. gav = seconds since the gavel hit."""
    for x in range(-600, 1800, 210): rrect(c, x, 300, 180, 1150, 12); fillstroke(c, (0.70, 0.48, 0.33), (0.52, 0.33, 0.22), 7)
    doc(c, 285, 1.75, pose, t, lips, y=1370)
    for d in (-1, 1): oval(c, 285 + d * 0, 0, 0.1, 0.1)
    rrect(c, 20, 1190, 540, 420, 14); fillstroke(c, WOOD, INK, 10); rrect(c, -10, 1160, 600, 56, 12); fillstroke(c, DWOOD, INK, 9); rrect(c, 70, 1262, 440, 118, 10); fillstroke(c, PAPER, INK, 7); text(c, "THE PEOPLE", 290, 1310, 42); text(c, "VS. TOILET SEAT", 290, 1360, 42, RED)
    a = -0.95 * (1 - math.exp(-max(0, gav) * 9)) if gav >= 0 else -0.95 * clamp(1 + (gav + 0.12) * -8 if gav > -0.12 else 1)
    c.save(); c.translate(395, 1140); rrect(c, 40, -4, 110, 24, 8); fillstroke(c, DWOOD, INK, 6); c.rotate(a); c.move_to(0, 0); c.line_to(95, -20); stroke(c, INK, 22); c.move_to(0, 0); c.line_to(95, -20); stroke(c, GOLD, 11); c.translate(95, -20); rrect(c, -30, -46, 60, 92, 10); fillstroke(c, WOOD, INK, 7); c.restore()
    toilet(c, 815, 1400, 1.45, t, tmood, (-0.8, 0.1), tarms, sweat, hop=hop)
    for i in range(5): c.move_to(655 + 80 * i, 1300); c.line_to(655 + 80 * i, 1600)
    stroke(c, INK, 26)
    for i in range(5): c.move_to(655 + 80 * i, 1300); c.line_to(655 + 80 * i, 1600)
    stroke(c, WOOD, 12); rrect(c, 615, 1275, 400, 46, 14); fillstroke(c, DWOOD, INK, 9)
    for i in range(5): roll(c, 130 + 205 * i, 1750, 1.2, t, i, jmood, (0.3 if i < 3 else 0, -0.9))


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    e = ck.times[HOOK][1]; bg(c, TILE, TFLOOR, False); hit = max(0.9, e - 0.55); cam(c, x=CX + 30 * clamp(t / 2.5), z=1.02 + 0.07 * clamp(t / 2.6) + 0.08 * ease_out((t - hit) / 0.2), shake=kick(t, 0.0, 14) + kick(t, hit, 26), t=t); tiles(c); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)
    j = 16 * abs(math.sin(t * 9)) * (t < 0.7); character(c, "boy", 170, GROUND + 60, 2.0, "point", t, 1, t % 2.9 < 0.1); character(c, "girl", 935, GROUND + 60, 2.0, "think" if t < hit else "shocked", t, -1, False)
    toilet(c, 555, GROUND + 70, 1.72, t, "shock" if t < 0.8 or t > hit else "worried", (-0.9, 0.1) if t < hit else (0, 0), "shrug" if t < hit else "up", True, hop=j)
    k = ease_back((t - hit) / 0.22) if t > hit else 0
    if k > 0: c.save(); c.translate(555, 800); c.rotate(-0.05); SC(c, k); oval(c, 0, 0, 185, 88); c.set_source_rgb(*INK); c.fill(); c.move_to(-20, 60); c.line_to(6, 150); c.line_to(60, 60); c.close_path(); fillstroke(c, WHITE, INK, 9); oval(c, 0, 0, 177, 80); c.set_source_rgb(*WHITE); c.fill(); text(c, "ME?!", 0, 40, 112, RED); c.restore()


def s_trial(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(TRIAL)]; hit = ck.times[TRIAL][1] - 0.35; bg(c, WOOD, DWOOD, False); u = t - t0; k = ease_inout(u / 1.4)
    cam(c, x=CX + 170 * (1 - k), y=CY + 90 * (1 - k), z=1.45 - 0.45 * k, shake=kick(t, hit, 24), t=t); court(c, t, u, t - hit, lips); burst(c, 510, 1130, (t - hit) / 0.35, 60, 170, col=GOLD, w=10)


def s_germs(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(GERMS)]; u = t - t0; bg(c, (0.95, 0.68, 0.62), (0.88, 0.52, 0.50), False); cam(c, z=1 + 0.07 * ease_inout(u / 3), t=t)
    for i in range(7): oval(c, (i * 211 + 60 * math.sin(t + i)) % 1200 - 60, 760 + 105 * i, 120, 70); c.set_source_rgba(1, 0.85, 0.80, 0.25); c.fill()
    for i, (x, col) in enumerate(((255, GREEN), (540, PURPLE), (825, ORANGE))): germ(c, x, 1195 + 14 * math.sin(t * 2.4 + i * 1.4), 1.35, t, col, "smug" if i == 1 else "happy", (0, 0), i, r=0.06 * math.sin(t * 2 + i))
    for i in range(3): x = 255 + 285 * i; c.move_to(x + 125, 1180); c.line_to(x + 146, 1130 + 6 * math.sin(t * 3 + i)); stroke(c, INK, 10); c.move_to(x + 118, 1068); c.line_to(x + 176, 1068); c.line_to(x + 147, 1118); c.close_path(); fillstroke(c, (1, 0.85, 0.35), INK, 6)
    c.move_to(20, 1290)
    for x in range(20, 1061, 20): c.line_to(x, 1290 + 12 * math.sin(x * 0.03 + t * 5))
    c.line_to(1000, 1660); c.curve_to(980, 1730, 100, 1730, 80, 1660); c.close_path(); fillstroke(c, (0.62, 0.86, 0.95), INK, 11)
    c.move_to(20, 1400); c.line_to(80, 1660); c.curve_to(100, 1740, 980, 1740, 1000, 1660); c.line_to(1060, 1400); c.curve_to(800, 1446, 280, 1446, 20, 1400); c.close_path(); fillstroke(c, WOOD, INK, 11)
    for i in range(1, 9): c.move_to(20 + 116 * i, 1420); c.line_to(80 + 102 * i, 1700)
    stroke(c, DWOOD, 7); q = ck.times[GERMS][1] - 0.62; text(c, "HOT TUB" if t < q else "YOU", 540, 1600, 130, WHITE if t < q else GOLD, outline=0)
    for i in range(16): p = (t * 0.9 + i * 0.137) % 1; oval(c, 90 + 60 * i, 1310 - 30 * p, 12 * (1 - p) + 2, 12 * (1 - p) + 2); c.set_source_rgba(1, 1, 1, 0.8 * (1 - p)); c.fill()
    for i in range(5):
        p = (t * 0.45 + i / 5) % 1; x = 130 + 205 * i; c.move_to(x, 1010 - 220 * p); c.curve_to(x + 40, 970 - 220 * p, x - 40, 920 - 220 * p, x, 880 - 220 * p); c.set_source_rgba(1, 1, 1, 0.55 * math.sin(math.pi * p)); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def _seat():
    a = np.linspace(-math.pi / 2 + 0.42, 1.5 * math.pi - 0.42, 40); return T.tube([(1.0 * math.cos(q), -1.22 * math.sin(q), 0) for q in a], 0.30, lambda k: (0.93, 0.96, 1.0), 16)


SEAT3 = _seat()


def s_seat(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(SEAT)]; u = t - t0; q = clamp(u / 2.0); bg(c, (0.60, 0.76, 0.88), (0.60, 0.76, 0.88), False); cam(c, z=1 + 0.06 * ease_inout(u / 2.6), shake=kick(t, t0 + 0.42, 14) + kick(t, t0 + 0.54, 14) + kick(t, t0 + 0.66, 14), t=t); tiles(c, y1=2600)
    r = random.Random(4)
    for i in range(26): x, y, v = r.uniform(-60, 1140), r.uniform(0, 1), r.uniform(0.18, 0.4); oval(c, x + 24 * math.sin(t * 2 + i), 620 + 1300 * ((y + v * t) % 1), 8, 8); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    T.draw(c, SEAT3, CX, 1360, 330, T.rot(-0.95, 0, 0.05 * math.sin(t * 0.9)), outline=18)
    for i, (x, y, col) in enumerate(((235, 1330, GREEN), (540, 1130, PURPLE), (845, 1330, ORANGE))):
        a = 0.28 + 0.12 * i; f = clamp((u - a) / 0.14); cold = ease_out((u - 0.7) / 0.6); die = t0 + 1.55 + 0.22 * i; g = clamp((t - die) / 0.35)
        yy = y - 900 * (1 - f); sl = (-1, 0, 1)[i]; germ(c, x + sl * 90 * ease_in(g), yy - 90 * math.sin(math.pi * g) * (g < 1), 1.05, t if g == 0 else die, col, "dead" if g > 0 else "shock" if u < 0.95 else "worried", (0, 0.4), i, cold * (g == 0) if g == 0 else 0.0, r=(sl or 1) * 1.45 * ease_out(g))
        if g > 0: burst(c, x, y, (t - die) / 0.4, 90, 190, col=WHITE, w=9)
    k = ease_back((u - 0.75) / 0.3)
    if u > 0.75: c.save(); c.translate(930, 830); SC(c, k); c.move_to(0, 0); rrect(c, -78, -52, 156, 104, 20); fillstroke(c, WHITE, INK, 8); text(c, "BRRR", 0, 20, 54, BLUE); c.restore()


def s_chance(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(CHANCE)]; u = t - t0; hit = ck.times[CHANCE][1] - 0.45; bg(c); cam(c, z=1 + 0.05 * ease_inout(u / 2.4), shake=kick(t, hit, 26), t=t)
    gx, gy, R = 560, 1190, 390; cols = [(0.45, 0.75, 0.42), (0.72, 0.80, 0.36), (0.95, 0.78, 0.28), (0.95, 0.55, 0.25), RED]
    for i, col in enumerate(cols): a, b = math.pi * (1 + i / 5), math.pi * (1 + (i + 1) / 5); c.arc(gx, gy, R, a, b); c.arc_negative(gx, gy, R - 130, b, a); c.close_path(); fillstroke(c, col, INK, 9)
    w = math.pi * (0.62 + 0.30 * math.sin(u * 5.2)) * (t < hit) if t < hit else math.pi * (0.03 + 0.5 * math.exp(-(t - hit) * 14) + 0.012 * math.sin(t * 40) * math.exp(-(t - hit) * 3)); a = math.pi + w
    c.save(); c.translate(gx, gy); c.rotate(a); c.move_to(0, -20); c.line_to(R - 60, 0); c.line_to(0, 20); c.close_path(); c.restore(); fillstroke(c, INK, INK, 6); c.arc(gx, gy, 42, 0, 7); fillstroke(c, GOLD, INK, 9)
    text(c, "ZERO", gx - 325, gy + 62, 56, (0.25, 0.55, 0.28)); text(c, "RUN", gx + 325, gy + 62, 56, RED); doc(c, 190, 1.55, "point", t, lips, y=1690)
    toilet(c, 820, 1690, 1.05, t, "worried" if t < hit else "happy", (-0.3, -0.9), "up" if t > hit else None, t < hit, hop=26 * abs(math.sin((t - hit) * 9)) if t > hit else 0)
    slam(c, "VIRTUALLY ZERO", 560, 1010, 92, t, hit, r=-0.05, col=(0.20, 0.52, 0.26))


def s_verdict(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(VERDICT)]; hit = ck.times[VERDICT][0] - 0.02; bg(c, WOOD, DWOOD, False); u = t - t0
    cam(c, x=CX + 60 * ease_out(u / 0.5), z=1.0 + 0.08 * ease_out(u / 0.6), shake=kick(t, hit, 30), t=t); court(c, t, u, t - hit, lips, tmood="happy" if t > hit + 0.1 else "worried", tarms="up" if t > hit + 0.1 else None, hop=50 * abs(math.sin((t - hit) * 8)) if t > hit else 0, jmood="happy" if t > hit + 0.1 else "worried", sweat=False)
    r = random.Random(8)
    if t > hit:
        for i in range(60): x, v = r.uniform(-40, 1160), r.uniform(700, 1300); col = (RED, BLUE, GOLD, PINK, GREEN)[i % 5]; y = 560 - r.uniform(0, 900) + v * (t - hit); c.save(); c.translate(x + 24 * math.sin(t * 5 + i), y); c.rotate(t * 6 + i); c.rectangle(-13, -7, 26, 14); c.set_source_rgb(*col); c.fill(); c.restore()
    slam(c, "NOT GUILTY", 590, 735, 118, t, hit + 0.12, r=-0.07, col=(0.20, 0.52, 0.26))


def s_warn(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(WARN)]; stop = ck.times[WARN][1] - 0.42; u = t - t0; bg(c); cam(c, z=1.0, shake=kick(t, stop, 26), t=t); go = stop - t0; k = clamp(u / go); x = 290 + 170 * k
    tl = 0.05 * math.sin(t * 26) * (t < stop) + 0.16 * math.exp(-max(0, t - stop) * 6) * math.sin((t - stop) * 18) * (t >= stop)
    character(c, "girl", x - 190, GROUND, 1.9, "point", t * (3 if t < stop else 1), 1)
    c.save(); c.translate(x + 90, GROUND - 30); c.rotate(tl); character(c, "boy", 0, -60, 1.75, "shocked", t, 1, False)
    c.move_to(-135, -300); c.line_to(135, -300); c.line_to(108, 0); c.line_to(-108, 0); c.close_path(); fillstroke(c, (0.48, 0.60, 0.52), INK, 10); rrect(c, -152, -326, 304, 46, 14); fillstroke(c, (0.40, 0.52, 0.45), INK, 9)
    for i in (-1, 0, 1): c.move_to(i * 62, -262); c.line_to(i * 52, -30)
    stroke(c, (0.38, 0.50, 0.43), 10); rrect(c, -80, -200, 160, 100, 10); fillstroke(c, PAPER, INK, 7); text(c, "EX", 0, -122, 84, RED); c.restore()
    for d in (-1, 1): c.save(); c.translate(x + 90 + d * 84, GROUND - 24); c.arc(0, 0, 30, 0, 7); fillstroke(c, (0.22, 0.22, 0.25), INK, 6); c.rotate(u * 9 * (t < stop)); c.move_to(0, 0); c.line_to(20, 0); stroke(c, WHITE, 5); c.restore()
    puff(c, x + 220, GROUND, (t - stop) / 0.5, 1.0); q = ease_back((t - stop + 0.18) / 0.25) if t > stop - 0.18 else 0; dx = 940 + 420 * (1 - q); doc(c, dx, 2.0, "deadpan", t, lips, face=-1)
    c.save(); c.translate(dx - 130, GROUND - 330); c.move_to(0, 0); c.line_to(0, 240); stroke(c, INK, 20); c.move_to(0, 0); c.line_to(0, 240); stroke(c, WOOD, 10); c.translate(0, -60); c.move_to(110 * math.cos(math.pi / 8), 110 * math.sin(math.pi / 8)); [c.line_to(110 * math.cos(math.pi / 8 + i * math.pi / 4), 110 * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(1, 8)]; c.close_path(); fillstroke(c, RED, INK, 9); text(c, "WAIT", 0, 24, 68, WHITE); c.restore()


def s_nosym(c, ck, lips, t):
    t0, b0 = ck.scene_t[SHOTS.index(NOSYM)][0], ck.at([BEFORE, 0]); u = t - t0; bg(c); cam(c, z=1 + 0.03 * u / 4, t=t); s = 2.7; bx = 330; character(c, "boy", bx, GROUND + 60, s, "wave", t, 1, t % 2.7 < 0.1)
    text(c, "FEELS FINE", bx, GROUND + 160, 62, (0.25, 0.55, 0.28)); k = ease_back((u - 0.35) / 0.35) if u > 0.35 else 0; lx, ly = 700, 1330
    if k > 0:                                                              # magnifier: the germs are hiding
        c.save(); c.translate(lx, ly); SC(c, k); c.rotate(0.03 * math.sin(t * 2)); c.move_to(150, 170); c.line_to(265, 300); stroke(c, INK, 60); c.move_to(150, 170); c.line_to(265, 300); stroke(c, WOOD, 40); c.arc(0, 0, 240, 0, 7); c.set_source_rgb(0.97, 0.76, 0.70); c.fill(); c.save(); c.arc(0, 0, 240, 0, 7); c.clip()
        germ(c, -105, 60, 0.92, t, GREEN, "happy", (0, 0), 1); germ(c, 112, 62, 0.92, t, ORANGE, "worried", (-0.8, 0), 2); germ(c, 0, -92, 0.86, t, PURPLE, "smug", (0, 0), 3); c.restore(); c.arc(0, 0, 240, 0, 7); stroke(c, INK, 34); c.arc(0, 0, 240, 0, 7); stroke(c, (0.80, 0.84, 0.88), 18)
        p = ease_back((u - 0.8) / 0.25) if u > 0.8 else 0; c.save(); c.translate(150, -190); SC(c, p); rrect(c, -105, -46, 210, 92, 26); fillstroke(c, WHITE, INK, 8); text(c, "SHHH", 0, 25, 70); c.restore(); c.restore()
        c.move_to(bx + 14, GROUND + 60 - 118 * s); c.line_to(lx - 240 * k, ly - 40); c.set_dash([18, 16]); stroke(c, INK, 7); c.set_dash([])
    if t > b0 - 0.05:                                                      # calendar runs backwards
        q = ease_back((t - b0 + 0.05) / 0.25); n = int(clamp((t - b0 - 0.25) / 1.1) * 7.99); lab = ["TODAY", "NOV", "SEP", "JUN", "MAR", "JAN", "LAST YEAR", "BEFORE YOU"][n]; f = (clamp((t - b0 - 0.25) / 1.1) * 7.99) % 1 if n < 7 else 1
        c.save(); c.translate(790, 830); SC(c, q); rrect(c, -210, -120, 420, 250, 18); fillstroke(c, WHITE, INK, 10); rrect(c, -210, -120, 420, 70, 18); fillstroke(c, RED, INK, 10)
        for d in (-1, 1): c.move_to(d * 110, -145); c.line_to(d * 110, -95); stroke(c, INK, 16)
        text(c, lab, 0, 62, 62 if len(lab) > 6 else 104, RED if n == 7 else INK)
        if n < 7: c.save(); c.translate(0, -50); c.scale(1, max(0.02, 1 - f)); c.rectangle(-200, 0, 400, 170); c.set_source_rgba(0.93, 0.93, 0.95, 0.9); c.fill(); c.restore()
        c.restore()


def s_test(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(TEST)]; hit = ck.times[TEST][1] - 0.45; u = t - t0; bg(c, (0.80, 0.90, 0.86), (0.66, 0.78, 0.74), False); cam(c, z=1 + 0.06 * ease_inout(u / 2), shake=kick(t, hit, 26), t=t); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)
    c.save(); c.translate(0, -40); rrect(c, 330, 760, 420, 130, 18); fillstroke(c, WHITE, INK, 9); c.rectangle(372, 810, 78, 28); c.rectangle(397, 785, 28, 78); c.set_source_rgb(*RED); c.fill(); text(c, "CLINIC", 590, 852, 76); c.restore()
    doc(c, 540, 2.05, "deadpan", t, lips)
    for i, (kind, x, f) in enumerate((("girl", 205, 1), ("boy", 875, -1))):
        k = ease_back((u - 0.12 * i) / 0.4); xx = x + (-1 if i == 0 else 1) * 500 * (1 - k); character(c, kind, xx, GROUND + 40, 2.05, "point", t, f, (t + i) % 2.8 < 0.1); c.save(); c.translate(xx + f * 128, GROUND + 40 - 172 * 2.05); c.rotate(0.06 * math.sin(t * 4 + i)); rrect(c, -62, -120, 124, 160, 12); fillstroke(c, PAPER, INK, 8); rrect(c, -28, -134, 56, 28, 8); fillstroke(c, GOLD, INK, 5); text(c, "TEST", 0, -58, 42)
        if t > hit: p = ease_out((t - hit) / 0.2); c.move_to(-28, -14); c.line_to(-6, 10); c.line_to(-6 + 38 * p, 10 - 50 * p); stroke(c, (0.22, 0.60, 0.30), 14)
        c.restore()
    slam(c, "GET TESTED", 540, 965, 96, t, hit, r=-0.05, col=(0.16, 0.48, 0.30))


def s_dirty(c, ck, lips, t):
    t0, k0, n0, e = ck.scene_t[SHOTS.index(DIRTY)][0], ck.at([CHECK, 0]), ck.at([TEN, 0]), ck.times[TEN][1]; u = t - t0; bg(c, (0.66, 0.58, 0.82), (0.54, 0.46, 0.70), False); cam(c, z=1 + 0.05 * ease_inout(u / 5), shake=kick(t, k0 + 0.12, 22) + kick(t, n0 + 0.2, 26), t=t)
    on = t > k0
    for i in range(6): a = i * math.pi / 3 + t * 0.7; c.move_to(CX, 1080); c.line_to(CX + 1700 * math.cos(a), 1080 + 1700 * math.sin(a)); c.line_to(CX + 1700 * math.cos(a + 0.3), 1080 + 1700 * math.sin(a + 0.3)); c.close_path(); c.set_source_rgba(*((RED, BLUE, GOLD, GREEN, PINK, PURPLE)[i]), 0.42 if on else 0.08); c.fill()
    q = ease_back((u + 0.05) / 0.4); sp = ease_inout((t - k0 + 0.18) / 0.45); R = T.rot(-0.06, math.pi * (1 - sp) + 0.16 * math.sin(t * 2.2) * sp, 0.05 * math.sin(t * 3)); px, py, ps = CX, 1130 + 900 * (1 - q), 420; T.draw(c, PHONE, px, py, ps, R, persp=0, outline=18)
    if not on or sp < 0.5:
        def back(): c.rotate(math.pi); rrect(c, -ps * 0.42, -ps * 0.90, 130, 130, 34); fillstroke(c, (0.30, 0.30, 0.35), INK, 6); [(c.arc(-ps * 0.42 + a, -ps * 0.90 + b, 22, 0, 7), fillstroke(c, (0.10, 0.10, 0.14), (0.6, 0.6, 0.65), 5)) for a, b in ((38, 38), (92, 92))]; text(c, "HIS", 0, 60, 150, WHITE)
        on_face(c, R, px, py, ps, 0.065, back)
    def screen():
        w, h = ps * 0.90, ps * 1.86; rrect(c, -w / 2, -h / 2, w, h, 34); fillstroke(c, (0.98, 0.92, 0.70), INK, 5); c.save(); rrect(c, -w / 2, -h / 2, w, h, 34); c.clip(); r = random.Random(5); cols = (GREEN, PURPLE, ORANGE, PINK, (0.95, 0.80, 0.30))
        for i in range(24): x = -w / 2 + 48 + (i % 4) * (w - 96) / 3 + r.uniform(-12, 12); y = -h / 2 + 70 + (i // 4) * (h - 130) / 5; a = k0 + 0.10 + 0.05 * (i if i < 6 else 6) + max(0, i - 5) * 0.035; kk = ease_back((t - a) / 0.25) if t > a else 0; kk > 0 and germ(c, x, y - 16 * abs(math.sin(t * 7 + i)), 0.50 * kk, t, cols[i % 5], ("happy", "smug", "evil")[i % 3], (0, 0), i, r=0.15 * math.sin(t * 7 + i * 2))
        c.restore()
    if sp > 0.45: on_face(c, R, px, py, ps, -0.065, screen)
    character(c, "boy", 140, 1790, 1.75, "shocked" if on else "deadpan", t, 1, False)
    sm = t > n0 + 0.5; tk = ease_back((t - n0 + 0.1) / 0.35) if t > n0 - 0.1 else 0
    if tk > 0: toilet(c, 900, 1800 + 600 * (1 - tk), 1.12, t, "smug" if sm else "happy", (-0.6, -0.4), "hips" if sm else "up", False, hop=18 * abs(math.sin(t * 7)))
    if t > n0 + 0.2: slam(c, "10X", 540, 1130, 250, t, n0 + 0.2, r=-0.09)


DRAW = [s_hook, s_trial, s_germs, s_seat, s_chance, s_verdict, s_warn, s_nosym, s_test, s_dirty]
CUT = {5}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"flush": 1.5, "gavel": 0.25, "bubbles": 1.6, "shiver": 0.8, "plop": 0.16, "cheer": 1.1, "disco": 2.4, "ratchet": 1.0}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]
    ev = [(0.02, "boing"), (max(0.9, E(HOOK) - 0.55), "pop"), (E(TRIAL) + 0.02, "gavel"), (S(GERMS) + 0.15, "bubbles"), (E(GERMS) - 0.62, "ding"), (S(SEAT) + 0.8, "shiver")]
    ev += [(S(SEAT) + 0.42 + 0.12 * i, "plop") for i in range(3)] + [(S(SEAT) + 1.6 + 0.22 * i, "pop") for i in range(3)] + [(S(CHANCE) + 0.2, "ratchet"), (E(CHANCE) - 0.42, "ding")]
    ev += [(at(VERDICT, -0.1), "gavel"), (E(VERDICT) - 0.1, "cheer"), (E(WARN) - 0.42, "skid"), (S(NOSYM) + 0.35, "pop"), (S(NOSYM) + 0.8, "pop")] + [(at(BEFORE, 0.25 + 0.15 * i), "paper") for i in range(7)]
    ev += [(E(TEST) + 0.03, "ding"), (at(CHECK, -0.15), "whoosh"), (at(CHECK, 0.15), "disco"), (at(TEN, 0.45), "pop"), (E(TEN) + 0.05, "flush")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); S = lambda f: np.sin(2 * np.pi * (f * t if np.isscalar(f) else np.cumsum(f) / sr)); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same")
    if kind == "flush": return 0.40 * lo(14) * np.minimum(1, t * 8) * np.exp(-np.maximum(0, t - 0.5) * 3) * (1 + 0.4 * S(9)) + 0.05 * S(420 - 220 * t / d) * fade
    if kind == "gavel": return 0.30 * (S(190) + 0.6 * S(310) + 0.5 * lo(5)) * np.exp(-t * 32)
    if kind == "bubbles":
        out = np.zeros(n)
        for i in range(14): a = int(rng.uniform(0, d - 0.1) * sr); m = int(0.07 * sr); q = np.arange(m) / sr; f = rng.uniform(300, 600); out[a:a + m] += 0.06 * np.sin(2 * np.pi * (f * q + 2600 * q * q)) * np.sin(np.pi * np.arange(m) / m)
        return out
    if kind == "shiver": return 0.07 * S(900 + 90 * S(17)) * (0.5 + 0.5 * S(17)) * fade
    if kind == "plop": return 0.22 * S(420 - 1700 * t) * np.exp(-t * 22)
    if kind == "cheer": return 0.13 * (nz - lo(3)) * fade * (0.6 + 0.4 * S(11)) + 0.05 * (S(784) + S(988) + S(1175)) * np.exp(-t * 4)
    if kind == "disco": b = t % 0.46; return (0.16 * np.sin(2 * np.pi * 62 * b) * np.exp(-b * 16) + 0.03 * nz * np.exp(-((t + 0.23) % 0.46) * 60)) * np.minimum(1, (d - t) * 4)
    return 0.10 * S(1500) * np.exp(-((t * 16) % 1) * 9) * np.minimum(1, (d - t) * 6)
