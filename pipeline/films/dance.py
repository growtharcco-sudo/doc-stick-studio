"""180 "They could not stop": hand-animated Reel. The dancing plague of 1518, and the worst prescription ever."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.clarity import brain
from films.twowombs import page

# beats (briefs/180_they_could_not_stop.json)
HOOK, MANY, CURE, BAND, WORSE, SHRINE, WHY, END = range(8)
SHOTS = [HOOK, MANY, CURE, BAND, WORSE, SHRINE, WHY, END]
SKINS, HAIRS = ((0.99, 0.87, 0.78), (0.94, 0.78, 0.66), (0.99, 0.90, 0.82)), ((0.55, 0.32, 0.18), (0.20, 0.15, 0.16), (0.92, 0.70, 0.30), (0.74, 0.36, 0.18))
COLS = ((0.86, 0.24, 0.26), (0.24, 0.52, 0.80), (0.30, 0.66, 0.42), (0.95, 0.66, 0.22), (0.56, 0.36, 0.70), (0.20, 0.64, 0.64), (0.92, 0.48, 0.60))
DAY, DUSK, STREET, STREET2, PLAS, BEAM, ROOFC, WOOD, WOOD2, STONE, CREAM, NIGHT, STEEL, GREEN = (0.72, 0.89, 0.98), (0.98, 0.74, 0.52), (0.78, 0.72, 0.66), (0.40, 0.40, 0.54), (0.98, 0.94, 0.84), (0.46, 0.30, 0.22), (0.80, 0.42, 0.34), (0.72, 0.50, 0.33), (0.50, 0.33, 0.22), (0.72, 0.72, 0.78), (0.99, 0.95, 0.86), (0.13, 0.15, 0.32), (0.80, 0.84, 0.90), (0.30, 0.64, 0.42)
BPM = 2 * math.pi * 2.1                                                    # everyone dances on the same beat
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0
mix = lambda a, b, k: tuple(u + (v - u) * k for u, v in zip(a, b))


# ------------------------------------------------------------------ cast
def dancer(c, x, y, s, t, i=0, mood="help", go=1.0, her=None, col=None, shoes=INK, down=0.0, prop=None):
    """A 1518 townsperson who can't stop. i picks the outfit and the moves. go 0..1 = how hard they dance.
    mood: help | happy | tired | calm. down 0..1 = lying on the ground. prop: drum | pipe | fiddle."""
    if s < 0.03: return
    her = i % 2 == 0 if her is None else her; col = col or COLS[i % 7]; skin, hair = SKINS[i % 3], HAIRS[(i * 3) % 4]; p = t * BPM + (i % 2) * math.pi; b = go * abs(math.sin(p)) * 26; sw = go * math.sin(p) * 16; mv = i % 4
    c.save(); c.translate(x, y - b * s * (1 - down)); c.rotate(-1.45 * down); c.translate(0, 0); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for d in (-1, 1):                                                        # legs kick out in turn
        k = go * max(0, math.sin(p) * d); kx, ky = sw * 0.6 + d * (17 + 30 * k), -42 - 26 * k; fx, fy = d * (17 + 40 * k), -4 - 44 * k + b * (1 - k) * 0.5
        c.move_to(sw + d * 9, -82); c.line_to(kx, ky); c.line_to(fx, fy); stroke(c, INK, 8); c.move_to(fx, fy); c.line_to(fx + d * 17, fy + 1); stroke(c, INK, 17 if shoes != INK else 9); (c.move_to(fx, fy), c.line_to(fx + d * 17, fy + 1), stroke(c, shoes, 9)) if shoes != INK else None
    q = -sw * 0.5; hem = 50 if her else 38
    c.move_to(q - 19, -170); c.line_to(q + 19, -170); c.line_to(sw + hem, -60 if her else -78); c.curve_to(sw + 14, -52 if her else -72, sw - 14, -52 if her else -72, sw - hem, -60 if her else -78); c.close_path(); fillstroke(c, col, INK, 5.5)
    c.move_to(q * 0.4 - 26, -112); c.line_to(q * 0.4 + 26, -112); stroke(c, GOLD, 6)
    a = math.sin(p) * go
    if prop: H = {"drum": ((-34, -112 + 14 * math.sin(p)), (34, -112 - 14 * math.sin(p))), "pipe": ((8, -182), (34, -172)), "fiddle": ((-44, -168), (24 + 26 * math.sin(p), -150))}[prop]
    elif go < 0.05: H = ((-40, -98), (40, -98))
    else: H = (((-58, -216 + 34 * a), (58, -216 - 34 * a)), ((-66 - 8 * a, -150 - 50 * a), (66 - 8 * a, -150 + 50 * a)), ((-40, -100), (62, -214 + 18 * a)), ((-62 + 50 * a, -196), (62 + 50 * a, -196)))[mv]
    for d, (hx, hy) in zip((-1, 1), H):
        mx, my = (q + d * 20 + hx) / 2 + d * 9, (-160 + hy) / 2 + 10
        for cc, lw in ((INK, 16), (col, 8.5)): c.move_to(q + d * 18, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, cc, lw)
        c.arc(hx, hy, 9, 0, 7); fillstroke(c, skin, INK, 4.5)
    c.translate(q * 1.5, -204); c.rotate(0.16 * a)
    if her: c.arc(0, -2, 37, 0.85 * math.pi, 2.15 * math.pi); c.curve_to(48 - 18 * a, 34, 30 - 18 * a, 46, 20, 24); c.line_to(-20, 24); c.curve_to(-30 - 18 * a, 46, -48 - 18 * a, 34, -33, 14); c.close_path(); fillstroke(c, hair, INK, 4.5)
    c.arc(0, 0, 30, 0, 7); fillstroke(c, skin, INK, 5)
    if her: c.arc(0, -2, 31, 1.04 * math.pi, 1.96 * math.pi); c.curve_to(10, -24, -10, -24, -30, -6); c.close_path(); fillstroke(c, WHITE if i % 4 == 0 else hair, INK, 3.8)
    else: c.move_to(-34, -10); c.curve_to(-32, -46, 26, -48, 34, -12); c.close_path(); fillstroke(c, COLS[(i + 3) % 7], INK, 4.5); c.move_to(20, -30); c.curve_to(34, -62, 50, -60, 58, -50); stroke(c, INK, 8); c.move_to(20, -30); c.curve_to(34, -62, 50, -60, 58, -50); stroke(c, WHITE, 3.5)
    for d in (-1, 1):
        if mood == "happy": c.new_sub_path(); c.arc(d * 11, 3, 6, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.4)
        elif mood == "tired": [(c.move_to(d * 11 - 5, 1 - e * 5), c.line_to(d * 11 + 5, 1 + e * 5)) for e in (-1, 1)]; stroke(c, INK, 3.4)
        elif mood == "calm": c.new_sub_path(); c.arc(d * 11, -1, 6, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.4)
        else: c.arc(d * 11, 0, 8, 0, 7); fillstroke(c, WHITE, INK, 2.8); c.arc(d * 11, 1, 3.2, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood in ("happy", "calm"): c.new_sub_path(); c.arc(0, 10, 10, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.4)
    elif mood == "tired": c.move_to(-9, 16); c.line_to(9, 14); stroke(c, INK, 3.4)
    else: oval(c, 0, 17, 6, 6 + 2 * abs(a)); c.set_source_rgb(*INK); c.fill()
    c.restore()
    if prop:
        c.save(); c.translate(x, y - b * s); c.scale(s, s)
        if prop == "drum": rrect(c, -34, -104, 68, 54, 8); fillstroke(c, RED, INK, 5.5); oval(c, 0, -104, 34, 11); fillstroke(c, CREAM, INK, 5); [(c.move_to(-30 + 15 * j, -94 if j % 2 else -56), c.line_to(-15 + 15 * j, -56 if j % 2 else -94)) for j in range(4)]; stroke(c, GOLD, 4)
        elif prop == "pipe": c.move_to(2, -190); c.line_to(62, -160); stroke(c, INK, 15); c.move_to(2, -190); c.line_to(62, -160); stroke(c, GOLD, 7)
        else: c.save(); c.translate(-26, -172); c.rotate(-0.3); oval(c, 0, 0, 26, 15); fillstroke(c, WOOD, INK, 5); c.move_to(-24, 0); c.line_to(-52, 0); stroke(c, INK, 7); c.restore(); c.move_to(-46, -196); c.line_to(26 + 26 * math.sin(p), -150); stroke(c, INK, 4)
        c.restore()


def sweat(c, x, y, t, s=1.0):
    for i in range(6):
        k = (t * 1.6 + i / 6) % 1; a = -2.6 + 0.42 * i; X, Y = x + (70 + 130 * k) * s * math.cos(a), y + (60 + 110 * k) * s * math.sin(a) + 90 * k * k * s
        c.save(); c.translate(X, Y); c.scale(s * (1 - 0.5 * k), s * (1 - 0.5 * k)); c.move_to(0, -20); c.curve_to(13, -2, 12, 12, 0, 12); c.curve_to(-12, 12, -13, -2, 0, -20); c.close_path(); fillstroke(c, (0.60, 0.84, 0.98), INK, 4); c.restore()


def house(c, x, y, w, h, i=0, lit=0.0):
    """Half-timbered house. (x, y) = bottom left."""
    c.move_to(x - 22, y - h); c.line_to(x + w / 2, y - h - 150); c.line_to(x + w + 22, y - h); c.close_path(); fillstroke(c, ROOFC if i % 2 else (0.62, 0.40, 0.46), INK, 10); c.rectangle(x, y - h, w, h); fillstroke(c, PLAS if i % 2 else (0.98, 0.88, 0.76), INK, 10)
    for k in range(1, 3): c.move_to(x, y - h + h * k / 3); c.line_to(x + w, y - h + h * k / 3)
    c.move_to(x, y - h); c.line_to(x + w / 2, y - 2 * h / 3); c.line_to(x + w, y - h); c.move_to(x + w / 2, y - h); c.line_to(x + w / 2, y - h * 2 / 3); stroke(c, BEAM, 12)
    for d in (0.27, 0.73): rrect(c, x + w * d - 30, y - h * 0.60, 60, 72, 6); fillstroke(c, mix(DAY, (1, 0.86, 0.36), lit), INK, 7)


def street(c, t, night=0.0, floor=True):
    for i, (x, w, h) in enumerate(((-60, 270, 560), (225, 250, 470), (490, 260, 600), (765, 250, 500), (1030, 240, 560))): house(c, x, GROUND + 6, w, h, i, night)
    if night > 0: c.rectangle(-300, -300, 1700, GROUND + 300); c.set_source_rgba(0.08, 0.10, 0.34, 0.45 * night); c.fill()


def notes(c, t, n=9, y0=700, y1=1300, seed=2):
    r = random.Random(seed)
    for i in range(n):
        k = (t * 0.45 + r.random()) % 1; x, y = r.uniform(60, 1020) + 26 * math.sin(t * 4 + i), y1 - (y1 - y0) * k; c.save(); c.translate(x, y); c.rotate(0.25 * math.sin(t * 5 + i)); oval(c, 0, 0, 17, 13, -0.3); c.set_source_rgb(*INK); c.fill(); c.move_to(15, -3); c.line_to(15, -62); c.curve_to(22, -44, 40, -42, 38, -22); stroke(c, INK, 7); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.52), at(ck, HOOK, 0.78); u = max(0, t - m + 0.1); cyc = 0.5 - 0.5 * math.cos(u * 2 * math.pi / 0.62) if t > m - 0.1 and u < 2.5 else 0; day = 1 + min(5, int(u / 0.42)) if t > m else 1
    bg(c, mix(DAY, NIGHT, cyc), mix(STREET, STREET2, cyc)); cam(c, z=1.02 + 0.05 * clamp((t - a) / 1.0), shake=kick(t, 0.05, 10) + kick(t, a, 24) + (5 if t > m else 0), t=t); street(c, t, cyc)
    dancer(c, 540, 1860, 3.3, t, 0, "happy" if t < a else "help", 1.0, True, COLS[0]); sweat(c, 540, 1180, t, 1.2) if t > a else None
    if t < a: notes(c, t, 0); tag(c, "CUTE.", 540, 790, pop(t, 0.35), 120, INK, WHITE, -0.03)
    elif t < m: tag(c, "CAN'T STOP!", 540, 790, pop(t, a), 124, WHITE, RED, -0.03)
    else: tag(c, "DAY " + str(day), 540, 790, 1 + 0.16 * max(0, 1 - ((u % 0.42) / 0.16)) * (day < 6), 140, INK, GOLD, -0.02)


def s_many(c, ck, lips, t):
    t0 = ck.scene_t[MANY][0]; a, m = at(ck, MANY, 0.30), at(ck, MANY, 0.70); bg(c, DAY, STREET); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 28) + (6 if t > m else 0), t=t); street(c, t)
    rows = ((1610, 0.95, 9), (1700, 1.15, 8), (1790, 1.4, 6), (1890, 1.7, 5)); k = 0; tot = 28; n = 1 if t < a else 14 if t < m else tot; ord_ = random.Random(3).sample(range(tot), tot); z = ord_.index(0); ord_[z], ord_[25] = ord_[25], 0
    for y, s, cnt in rows:
        for j in range(cnt):
            x = 1080 * (j + 0.5) / cnt + (20 if cnt % 2 else -10); r = ord_[k]; T_ = 0 if r == 0 else a + 0.09 * r if r < 14 else m + 0.05 * (r - 14); (dancer(c, x, y, s * (1 if r == 0 else pop(t, T_, 0.22)), t, k if r else 0, "help", 1.0, None if r else True, None if r else COLS[0]) if r < n else None); k += 1
    num = 1 if t < a else 1 + int(33 * clamp((t - a) / 1.1)) if t < m else 34 + int(366 * clamp((t - m) / 0.8)); lab = f"DANCERS: {num}" if num < 400 else "UP TO 400!"; (tag(c, "NO MUSIC, BY THE WAY", 540, 790, pop(t, t0 + 0.2), 66, INK, WHITE, -0.02) if t < a else tag(c, lab, 540, 790, 1.0 + 0.12 * (num >= 400), 100, WHITE if num >= 400 else INK, RED if num >= 400 else GOLD, -0.02))


def s_cure(c, ck, lips, t):
    t0 = ck.scene_t[CURE][0]; a, m = at(ck, CURE, 0.44), at(ck, CURE, 0.76); bg(c, (0.94, 0.90, 0.80), (0.70, 0.58, 0.46)); cam(c, z=1.03, shake=kick(t, a, 18) + kick(t, m, 30), t=t)
    if t < m:
        rrect(c, 90, 900, 240, 250, 10); fillstroke(c, DAY, INK, 12); c.move_to(210, 900); c.line_to(210, 1150); stroke(c, INK, 8); robe(c, 290, 1870, 3.1, t, "think" if t < a else "point", 0 if t < a else lips.level(t)); dancer(c, 780, 1870, 2.7, t, 2, "help", 1.0, True, COLS[4])
        if t > a: k = pop(t, a, 0.35); g = clamp((t - a) / 0.7); c.save(); c.translate(560, 1330); SC(c, k); rrect(c, -30, -250, 60, 380, 30); fillstroke(c, WHITE, INK, 11); c.arc(0, 150, 56, 0, 7); fillstroke(c, RED, INK, 11); c.rectangle(-13, 130 - 350 * g, 26, 350 * g); c.set_source_rgb(*RED); c.fill(); c.restore(); [oval(c, 560 + 36 * math.sin(t * 6 + i * 2), 1060 - 110 * ((t * 1.3 + i / 4) % 1), 15, 15) or c.set_source_rgba(1, 1, 1, 0.8) or c.fill_preserve() or stroke(c, INK, 5) for i in range(4) if g >= 1]
        tag(c, "DOCTOR, 1518" if t < a else "HOT BLOOD!", 540, 780, pop(t, t0 + 0.15 if t < a else a), 92 if t < a else 124, INK if t < a else WHITE, WHITE if t < a else RED, -0.02); return
    k = pop(t, m, 0.3); c.save(); c.translate(540, 1300); c.rotate(-0.04 + 0.012 * math.sin(t * 5)); SC(c, k); rrect(c, -400, -400, 800, 900, 14); fillstroke(c, PAPER, INK, 15); text(c, "PRESCRIPTION", 0, -285, 92, INK); c.move_to(-340, -245); c.line_to(340, -245); stroke(c, INK, 8); text(c, "Dance.", 0, -110, 120, INK); text(c, "Then dance", 0, 40, 112, INK); text(c, "some more.", 0, 165, 112, INK); c.move_to(-300, 400); c.curve_to(-240, 300, -200, 460, -140, 380); c.curve_to(-90, 320, -60, 440, 0, 370); stroke(c, BLUE, 11); c.restore(); slam(c, "MORE DANCING", 555, 1700, 100, t, m + 0.55, -0.08)
    tag(c, "THE CURE:", 540, 770, pop(t, m), 104, INK, GOLD, -0.02)


def robe(c, x, y, s, t, pose, mouth=0):
    """Doc Stick as a town physician: dark robe and flat cap."""
    character(c, "doc", x, y, s, pose, t, 1, t % 3.1 < 0.1, mouth); b = 1.6 * math.sin(t * 2.2); c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, b); c.move_to(-18, -150); c.line_to(18, -150); c.line_to(40, -30); c.line_to(-40, -30); c.close_path(); fillstroke(c, (0.24, 0.22, 0.36), INK, 5); c.move_to(0, -148); c.line_to(0, -32); stroke(c, GOLD, 6); c.move_to(-40, -226); c.curve_to(-46, -262, 46, -262, 40, -226); c.close_path(); fillstroke(c, (0.24, 0.22, 0.36), INK, 5); c.restore()


def s_band(c, ck, lips, t):
    t0 = ck.scene_t[BAND][0]; a, m = at(ck, BAND, 0.30), at(ck, BAND, 0.62); bg(c, DAY, STREET); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 16) + kick(t, a, 14) + kick(t, m, 22) + 4 * abs(math.sin(t * BPM)) * (t > a), t=t); street(c, t); k = ease_back(clamp((t - t0 - 0.05) / 0.35)); y = 1600 + 500 * (1 - k)
    [(c.rectangle(x, y + 40, 34, 400), fillstroke(c, WOOD2, INK, 9)) for x in (90, 370, 676, 956)]; rrect(c, 30, y, 1020, 70, 10); fillstroke(c, WOOD, INK, 13)
    for i in range(12): xx = 60 + 87 * i; c.arc(xx, y - 0 - 720 + 26 * math.sin(i * 1.4), 1, 0, 7); c.new_path()
    if t > a: [dancer(c, x, y, 2.0 * pop(t, a + 0.13 * i), t, j, "happy", 0.45, h, col, prop=p) for i, (x, j, h, col, p) in enumerate(((210, 1, False, COLS[1], "drum"), (540, 3, False, COLS[2], "pipe"), (870, 5, False, COLS[3], "fiddle")))]; notes(c, t, 9, 820, 1300)
    if t > m: [dancer(c, x, 1905, 1.35 * pop(t, m + 0.06 * i), t, i, "happy" if i in (1, 4) else "help", 1, None, None) for i, x in enumerate((90, 270, 450, 640, 820, 1000))]
    tag(c, "CITY-FUNDED!" if t < m else "+ EXTRA DANCERS", 540, 780, pop(t, t0 + 0.3 if t < m else m), 104 if t < m else 92, INK if t < m else WHITE, GOLD if t < m else RED, -0.02)


def s_worse(c, ck, lips, t):
    t0 = ck.scene_t[WORSE][0]; a, m = at(ck, WORSE, 0.24), at(ck, WORSE, 0.58); q = ease_inout((t - m) / 0.6); bg(c, mix(DUSK, (0.42, 0.42, 0.58), q), mix(STREET, STREET2, q)); cam(c, z=1.03, shake=kick(t, t0 + 0.3, 20) + (6 * (1 - q) if t > a else 0), t=t); street(c, t, 0.75 * q)
    for i, (x, y, s) in enumerate(((120, 1640, 1.2), (400, 1630, 1.2), (690, 1640, 1.2), (960, 1630, 1.2), (250, 1760, 1.5), (560, 1770, 1.5), (850, 1760, 1.5), (110, 1890, 1.8), (420, 1890, 1.8), (740, 1890, 1.8))): f = ease_in(clamp((t - m - 0.09 * i) / 0.4)) if i in (1, 4, 6, 8) else 0; dancer(c, x + (70 * s * f), y - 12 * f, s * (pop(t, a + 0.05 * i) if i > 3 else 1), t, i + 1, "tired" if t > m else "help", (1 - f) * (1 - 0.65 * q), down=f)
    tag(c, "IT GOT WORSE.", 540, 780, pop(t, t0 + 0.3), 108, WHITE, RED, -0.02) if t < m else tag(c, "NOT A CURE.", 540, 780, pop(t, m), 100, INK, WHITE, -0.02)


def s_shrine(c, ck, lips, t):
    t0 = ck.scene_t[SHRINE][0]; a, m = at(ck, SHRINE, 0.28), at(ck, SHRINE, 0.76)
    if t < a: bg(c, (0.96, 0.88, 0.82), (0.74, 0.62, 0.56)); cam(c, z=1.03, shake=kick(t, t0 + 0.55, 24), t=t); k = pop(t, t0 + 0.05); c.save(); c.translate(540, 1300); SC(c, k); c.arc(0, 0, 330, 0, 7); fillstroke(c, WHITE, INK, 16); oval(c, -90, 130, 70, 52, -0.3); oval(c, 110, 90, 70, 52, -0.3); c.set_source_rgb(*INK); c.fill(); c.move_to(-26, 120); c.line_to(-26, -150); c.line_to(174, -190); c.line_to(174, 80); stroke(c, INK, 28); c.restore(); k2 = clamp((t - t0 - 0.4) / 0.18); c.arc(540, 1300, 330, 0, 7) if k2 > 0 else None; stroke(c, RED, 50) if k2 > 0 else None; (c.move_to(540 - 230, 1300 - 230), c.line_to(540 - 230 + 460 * k2, 1300 - 230 + 460 * k2), stroke(c, RED, 50)) if k2 > 0 else None; tag(c, "NO MORE MUSIC", 540, 780, pop(t, t0 + 0.5), 100, WHITE, RED, -0.02); return
    q = ease_out((t - m) / 0.8); bg(c, (0.90, 0.84, 0.94), (0.62, 0.56, 0.70)); cam(c, z=1.03, shake=kick(t, a, 10), t=t); c.move_to(250, 1570); c.line_to(250, 1060); c.curve_to(250, 860, 830, 860, 830, 1060); c.line_to(830, 1570); c.close_path(); fillstroke(c, STONE, INK, 14); c.move_to(330, 1570); c.line_to(330, 1090); c.curve_to(330, 940, 750, 940, 750, 1090); c.line_to(750, 1570); c.close_path(); fillstroke(c, (0.99, 0.88, 0.56), INK, 11)
    for i in range(9): x = 372 + 42 * i; h = 60 + (i * 37) % 60; rrect(c, x - 12, 1560 - h, 24, h, 5); fillstroke(c, WHITE, INK, 6); fl = 1 + 0.2 * math.sin(t * 13 + i); oval(c, x, 1560 - h - 22, 9, 17 * fl); fillstroke(c, GOLD, INK, 4.5)
    [dancer(c, x, 1870, 2.3 * pop(t, a + 0.1 * i), t, j, "help" if q < 0.4 else "calm", 1 - q, h, col, RED) for i, (x, j, h, col) in enumerate(((190, 0, True, COLS[4]), (540, 3, False, COLS[1]), (890, 2, True, COLS[2])))]
    if t < m: tag(c, "RED SHOES ON", 540, 780, pop(t, a), 100, WHITE, RED, -0.02); [(c.save(), c.translate(x, 1740), c.move_to(0, -60), c.line_to(0, 0), c.move_to(-24, -26), c.line_to(0, 4), c.line_to(24, -26), stroke(c, RED, 13), c.restore()) for x in (365, 715)] if (t * 3) % 1 < 0.6 else None
    else: tag(c, "FINALLY.", 540, 780, pop(t, m), 124, INK, GOLD, -0.02)


def s_why(c, ck, lips, t):
    t0 = ck.scene_t[WHY][0]; a, m = at(ck, WHY, 0.34), at(ck, WHY, 0.72)
    if t < a: bg(c, (0.90, 0.94, 1.0), (0.66, 0.74, 0.88)); cam(c, z=1.03, t=t); robe(c, 540, 1880, 3.6, t, "shrug", 0); [text(c, "?", x, y + 14 * math.sin(t * 4 + x), s, col) for x, y, s, col in ((170, 1130, 210, RED), (900, 1090, 250, BLUE), (130, 1520, 150, GOLD), (960, 1500, 170, RED)) if t > t0 + 0.1]; tag(c, "500 YEARS LATER", 540, 780, pop(t, t0 + 0.15), 90, INK, WHITE, -0.02); return
    if t < m:
        bg(c, (0.34, 0.24, 0.42), (0.24, 0.16, 0.32)); cam(c, z=1.03, shake=7 * clamp((t - a) / 1.5), t=t); g = clamp((t - a) / 1.6); brain(c, 540 + 6 * math.sin(t * 47) * g, 1330, 290 * (1 + 0.05 * math.sin(t * 12) * g), 0.25 * math.sin(t * 2), t)
        for i, (lab, x, y, col) in enumerate((("FAMINE", 250, 1000, GOLD), ("DISEASE", 820, 1050, (0.62, 0.84, 0.46)), ("FLOODS", 240, 1680, (0.60, 0.84, 0.98)), ("FEAR", 830, 1660, RED))): tag(c, lab, x, y, pop(t, a + 0.2 + 0.24 * i), 80, INK if i < 3 else WHITE, col, (-0.08, 0.07, 0.06, -0.07)[i])
        tag(c, "BEST GUESS", 540, 780, pop(t, a), 100, INK, WHITE, -0.02); return
    bg(c, (0.98, 0.90, 0.80), (0.82, 0.66, 0.52)); cam(c, z=1.03, shake=kick(t, m, 12), t=t)
    for i, x in enumerate((170, 415, 660, 905)):
        on = t > m + 0.25 + 0.3 * i; dancer(c, x, 1860, 1.95, t, i, "help" if on else "calm", 1.0 if on else 0.0, None, None)
        if i < 3 and t > m + 0.35 + 0.3 * i: k = clamp((t - m - 0.35 - 0.3 * i) / 0.2); c.move_to(x + 20, 1270); c.curve_to(x + 70, 1170, x + 60 + 110 * k, 1170, x + 30 + 190 * k, 1260); stroke(c, RED, 13); X, Y = x + 30 + 190 * k, 1262; c.move_to(X - 38, Y - 14); c.line_to(X, Y + 4); c.line_to(X + 8, Y - 38); stroke(c, RED, 13)
    tag(c, "STRESS, SPREADING", 540, 790, pop(t, m), 88, WHITE, RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.52); e = ck.times[END][1] + 0.35; o = t > e; bg(c, (0.90, 0.95, 0.88) if not o else mix(COLS[int((t - e) * 1.2 + 1) % 7], WHITE, 0.45), (0.68, 0.78, 0.64)); cam(c, z=1.03, shake=kick(t, e, 26) + (5 if o else 0), t=t)
    if not o:
        character(c, "doc", 540, 1870, 3.7, "deadpan", t, 1, t % 3 < 0.1, lips.level(t))
        if t > m: k = abs(math.sin(t * BPM)); c.move_to(620, 1870); c.line_to(690, 1870 - 46 * k); stroke(c, INK, 21); [(c.move_to(720 + 30 * i, 1850 - 20 * i), c.line_to(745 + 30 * i, 1828 - 24 * i)) for i in range(3)] if k > 0.6 else None; stroke(c, RED, 12)
        tag(c, "STRESS IS PHYSICAL" if t < m else "DO NOT HIRE A BAND", 540, 780, pop(t, t0 + 0.15 if t < m else m), 82, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)
    else:
        [dancer(c, x, 1660, 1.5 * pop(t, e + 0.05 * i), t, i + 1, "happy") for i, x in enumerate((130, 330, 750, 950))]; p = t * BPM; c.save(); c.translate(540, 1870 - 60 * abs(math.sin(p))); c.rotate(0.14 * math.sin(p)); character(c, "doc", 0, 0, 3.4, "shocked", t, 1 if math.sin(p) > 0 else -1, False, 0, 0.0); c.restore(); notes(c, t, 9, 820, 1500, 5); tag(c, "OH NO.", 540, 790, pop(t, e), 150, WHITE, RED, -0.03)


DRAW = [s_hook, s_many, s_cure, s_band, s_worse, s_shrine, s_why, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"steps": 2.0, "ohno": 0.7, "daytick": 0.3, "crowdup": 1.2, "hum": 0.8, "boilup": 1.0, "stampd": 0.5, "build": 0.7, "jig": 4.2, "jigend": 2.2, "womp": 1.4, "thudd": 0.4, "scratch": 0.6, "chime": 1.6, "shrugq": 0.6, "tension": 1.8, "zapp": 0.35, "taptap": 0.25}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(HOOK, 0.78); w = A(WORSE, 0.58); y = A(WHY, 0.72)
    ev = [(0.05, "steps"), (A(HOOK, 0.52), "ohno"), (S(MANY) + 0.05, "steps"), (A(MANY, 0.30), "crowdup"), (A(MANY, 0.70), "crowdup"), (S(CURE) + 0.2, "hum"), (A(CURE, 0.44), "boilup"), (A(CURE, 0.76), "ohno"), (A(CURE, 0.76) + 0.55, "stampd"), (S(BAND) + 0.1, "build"), (A(BAND, 0.30), "jig"), (S(WORSE) + 0.3, "ohno"), (w + 0.1, "womp"), (S(SHRINE) + 0.1, "scratch"), (S(SHRINE) + 0.45, "stampd"), (A(SHRINE, 0.76), "chime"), (S(WHY) + 0.1, "shrugq"), (A(WHY, 0.34), "tension"), (e, "ohno"), (e + 0.1, "jigend")]
    ev += [(m + 0.42 * i, "daytick") for i in range(6)] + [(w + 0.4 + 0.09 * i, "thudd") for i in (1, 4, 6, 8)] + [(y + 0.35 + 0.3 * i, "zapp") for i in range(3)]
    t = A(END, 0.52)
    while t < ck.times[END][1] + 0.2: ev.append((t, "taptap")); t += 1 / 4.2
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    beat = 1 / 4.2
    if kind == "steps": q = t % beat; return (0.13 * S(105) * np.exp(-q * 34) + 0.05 * lo(6) * np.exp(-q * 60)) * end
    if kind == "ohno": return 0.055 * sum(S(f) for f in (311, 392, 466)) * np.exp(-t * 5) * end + 0.20 * S(82) * np.exp(-t * 12)
    if kind == "daytick": return 0.12 * S(880) * np.exp(-t * 24) + 0.10 * S(140) * np.exp(-t * 26)
    if kind == "crowdup": q = t % (beat / 2); return 0.10 * S(280 + 520 * t / d) * np.exp(-q * 28) * end + 0.05 * lo(7) * fade
    if kind == "hum": return 0.08 * (S(168 - 22 * t) + 0.5 * S(336 - 44 * t) + 0.25 * S(504 - 66 * t)) * fade
    if kind == "boilup": q = t % 0.075; return 0.09 * S(300 + 700 * t / d + 260 * np.sin(np.floor(t / 0.075) * 2.7)) * np.exp(-q * 32) * end + 0.04 * lo(3) * t / d * end
    if kind == "stampd": return 0.26 * S(98) * np.exp(-t * 17) + 0.11 * lo(4) * np.exp(-t * 32)
    if kind == "build": q = t % 0.17; return (0.16 * S(230) * np.exp(-q * 46) + 0.09 * lo(3) * np.exp(-q * 70)) * end
    if kind in ("jig", "jigend"):
        T = np.array([587, 698, 880, 698, 784, 698, 659, 587, 523, 659, 784, 659, 698, 659, 587, 587, 587, 698, 880, 1047, 988, 880, 784, 698, 659, 784, 659, 554, 587, 587, 880, 587]); st = beat / 2; k = np.floor(t / st).astype(int); q = t - k * st; f = T[k % len(T)].astype(float); ph = 2 * np.pi * np.cumsum(f) / sr
        qb = t % beat; return (0.050 * (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * np.minimum(1, q * 90) * np.exp(-q * 6) + 0.020 * (S(147) + S(220)) + 0.13 * S(92) * np.exp(-qb * 26) + 0.035 * lo(2) * np.exp(-((t + beat / 2) % beat) * 50)) * end
    if kind == "womp": return 0.09 * sum(S(f * (1 - 0.10 * np.maximum(0, t - 0.75))) * (t > a) * np.exp(-np.maximum(0, t - a) * (6 if a < 0.7 else 2.5)) for f, a in ((233, 0), (220, 0.25), (208, 0.5), (196, 0.75))) * end
    if kind == "thudd": return 0.20 * S(88) * np.exp(-t * 22) + 0.08 * lo(8) * np.exp(-t * 30)
    if kind == "scratch": return 0.13 * lo(3) * np.abs(np.sin(2 * np.pi * (4 - 3 * t) * t * 2)) * end + 0.05 * S(900 - 1200 * t) * fade
    if kind == "chime": return arp((523, 659, 784, 1047), 0.18, 0.06, 2.4)
    if kind == "shrugq": return 0.09 * S(np.where(t < 0.24, 330, 470)) * np.where(t < 0.24, np.exp(-t * 7), np.exp(-(t - 0.24) * 7)) * end
    if kind == "tension": return 0.05 * (S(110 + 60 * t / d) + S(116 + 66 * t / d)) * (0.3 + 0.7 * t / d) * end + 0.10 * S(62) * np.exp(-(t % 0.42) * 14) * end
    if kind == "zapp": return 0.08 * np.sign(S(700 + 1600 * t)) * 0.5 * np.exp(-t * 14) + 0.06 * lo(2) * np.exp(-t * 26)
    return 0.17 * S(190) * np.exp(-t * 48) + 0.07 * lo(4) * np.exp(-t * 80)
