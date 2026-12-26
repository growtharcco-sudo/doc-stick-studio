"""187 "Your sex drive has a brake": hand-animated sex ed Reel. A love car, two pedals and a mountain of dishes."""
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

# beats (briefs/187_sex_drive_has_a_brake.json)
HOOK, MODEL, LIST, WRONG, HOUSE, SLOW, NO, END = range(8)
SHOTS = [HOOK, MODEL, LIST, WRONG, HOUSE, SLOW, NO, END]
SKYB, GRASS, ROAD, CAR, CAR2, GO, GO2, STOPC, STOP2, PLATE, STEEL, WOOD, WOOD2, NIGHT, CREAM, BLUSH, SOFA, FOAM, YEL = (0.74, 0.90, 0.99), (0.56, 0.78, 0.46), (0.38, 0.39, 0.46), (0.96, 0.32, 0.46), (0.78, 0.18, 0.32), (0.42, 0.76, 0.42), (0.24, 0.54, 0.28), (0.90, 0.26, 0.24), (0.64, 0.12, 0.14), (0.96, 0.98, 1.0), (0.78, 0.82, 0.88), (0.74, 0.52, 0.35), (0.50, 0.33, 0.22), (0.18, 0.16, 0.34), (0.99, 0.95, 0.86), (1.0, 0.88, 0.90), (0.36, 0.58, 0.70), (0.90, 0.97, 1.0), (0.99, 0.84, 0.30)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0
her = lambda c, x, y, s, t, mood="happy", hands=((-44, -98), (44, -98)), **k: adult(c, x, y, s, t, "lab", mood, hands, 1, **k)
him = lambda c, x, y, s, t, mood="happy", hands=((-44, -98), (44, -98)), **k: adult(c, x, y, s, t, "tee", mood, hands, 3, **k)


# ------------------------------------------------------------------ props
def dish(c, x, y, s, r=0.0, col=PLATE, dirt=True):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); oval(c, 0, 0, 120, 25); fillstroke(c, col, INK, 10); oval(c, 0, -5, 70, 11); stroke(c, (0.74, 0.80, 0.88), 5); [(oval(c, q, -7, 15, 6), c.set_source_rgb(0.62, 0.42, 0.24), c.fill()) for q in (-34, 14, 48)] if dirt else None; c.restore()


def pile(c, x, y, s, t, n=9, wob=0.0):
    """Tower of dirty dishes. (x, y) = bottom centre."""
    if s < 0.03: return
    for i in range(n): dish(c, x + (12 * math.sin(i * 2.1) + wob * i * i * 0.35 * math.sin(t * 5)) * s, y - (16 + 33 * i) * s, s, 0.05 * math.sin(i * 3.3) + wob * 0.02 * i * math.sin(t * 5), (PLATE, (0.80, 0.90, 0.99), (0.99, 0.88, 0.84))[i % 3])
    k = n; tx = x + wob * k * k * 0.35 * math.sin(t * 5) * s; ty = y - (16 + 33 * k) * s; c.save(); c.translate(tx, ty); c.scale(s, s); c.move_to(-46, -66); c.line_to(-36, 16); c.line_to(36, 16); c.line_to(46, -66); c.close_path(); fillstroke(c, YEL, INK, 10); c.arc(56, -26, 21, -1.4, 1.4); stroke(c, INK, 9); c.restore()


def car(c, x, y, s, t, speed=1.0, r=0.0, smoke=False):
    """The Sex Drive. (x, y) = centre of the ground line, facing right."""
    if s < 0.03: return
    b = 4 * math.sin(t * 38) * min(speed, 1); c.save(); c.translate(x, y + b * s); c.rotate(r); c.scale(s, s)
    c.move_to(-300, -70); c.curve_to(-320, -170, -280, -190, -210, -196); c.line_to(-60, -200); c.curve_to(-20, -290, 40, -300, 74, -296); c.line_to(110, -200); c.curve_to(250, -196, 310, -170, 312, -96); c.line_to(306, -62); c.close_path(); fillstroke(c, CAR, INK, 14)
    c.move_to(-30, -206); c.curve_to(0, -270, 40, -278, 62, -276); c.line_to(86, -206); c.close_path(); fillstroke(c, SKYB, INK, 10); c.move_to(-296, -110); c.line_to(300, -110); stroke(c, WHITE, 11); heart(c, 256, -146, 0.40, YEL); heart(c, -170, -150, 0.46, WHITE); rrect(c, -110, -160, 250, 62, 12); fillstroke(c, WHITE, INK, 8); text(c, "SEX DRIVE", 15, -113, 42, INK)
    for q in (-180, 190): c.arc(q, -46, 58, 0, 7); fillstroke(c, (0.20, 0.20, 0.26), INK, 11); c.arc(q, -46, 25, 0, 7); fillstroke(c, STEEL, INK, 8); a = t * 22 * speed; [(c.move_to(q, -46), c.line_to(q + 23 * math.cos(a + e), -46 + 23 * math.sin(a + e))) for e in (0, 2.09, 4.19)]; stroke(c, INK, 6)
    c.restore()


def road(c, t, speed=1.0, y=1700):
    c.rectangle(-300, y, 1700, 900); c.set_source_rgb(*ROAD); c.fill(); c.move_to(-300, y); c.line_to(1400, y); stroke(c, INK, 13); off = (t * 900 * speed) % 260; [(c.rectangle(-300 + 260 * i - off, y + 90, 150, 20), c.set_source_rgba(1, 1, 1, 0.85), c.fill()) for i in range(8)]


def pedal(c, x, y, s, t, kind="go", mood=None, press=0.0):
    """Pedal people. kind: go (green gas) | stop (red brake). (x, y) = bottom centre, about 330 tall."""
    if s < 0.03: return
    go = kind == "go"; col, col2 = (GO, GO2) if go else (STOPC, STOP2); mood = mood or ("happy" if go else "mad"); j = 9 * abs(math.sin(t * 7)) if go else 0; c.save(); c.translate(x, y); c.scale(s, s)
    [(c.move_to(d * 34, -44), c.line_to(d * 36, -4), c.line_to(d * 58, -4)) for d in (-1, 1)]; stroke(c, INK, 13); c.translate(0, -j + 34 * press); c.scale(1 + 0.08 * press, 1 - 0.16 * press)
    if go: w = 26 * math.sin(t * 9); [(c.move_to(d * 90, -170), c.line_to(d * 146, -210), c.line_to(d * 164, -286 + w * d)) for d in (-1, 1)]; stroke(c, INK, 15); [(c.arc(d * 164, -286 + w * d, 17, 0, 7), fillstroke(c, col, INK, 8)) for d in (-1, 1)]
    rrect(c, -96, -314, 192, 276, 34); fillstroke(c, col, INK, 14); X = not go and mood == "mad" and press == 0; [(c.move_to(-66, q), c.line_to(66, q)) for q in ((-88, -66) if not X else ())]; stroke(c, col2, 11); text(c, "GO" if go else "NOPE", 0, -56 if X else -104, 62 if go else 54, WHITE)
    if not go: c.move_to(-104, -168); c.line_to(40, -128); c.move_to(104, -168); c.line_to(-40, -128); stroke(c, INK, 40) if mood == "mad" and press == 0 else c.new_path(); c.move_to(-104, -168); c.line_to(40, -128); c.move_to(104, -168); c.line_to(-40, -128); stroke(c, col, 21) if mood == "mad" and press == 0 else c.new_path()
    c.translate(0, -232)
    for d in (-1, 1):
        if mood == "sleep": c.new_sub_path(); c.arc(d * 36, 0, 15, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 8); continue
        c.arc(d * 36, 0, 23, 0, 7); fillstroke(c, WHITE, INK, 7); c.arc(d * 36, 2, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "mad": c.move_to(d * 10, -20); c.line_to(d * 62, -42); stroke(c, INK, 12)
    if mood == "happy": c.new_sub_path(); c.arc(0, 26, 24, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 9)
    elif mood == "mad": c.new_sub_path(); c.arc(0, 58, 21, 1.2 * math.pi, 1.8 * math.pi); stroke(c, INK, 9)
    else: oval(c, 0, 42, 12, 13); c.set_source_rgb(*INK); c.fill()
    c.restore()


def block(c, x, y, k, lab, col, r=0.0, w=440):
    if k < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); SC(c, k); rrect(c, -w / 2, -58, w, 116, 16); fillstroke(c, col, INK, 12); text(c, lab, 0, 23, 64, WHITE); c.restore()


def suds(c, x, y, t, n=9, w=190):
    [(c.arc(x + w * math.sin(i * 2.4 + 0.3 * t), y - 130 * ((t * 0.35 + i / n) % 1), 13 + (i * 7) % 17, 0, 7), c.set_source_rgba(*FOAM, 0.92), c.fill_preserve(), stroke(c, INK, 5)) for i in range(n)]


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.36), at(ck, HOOK, 0.68); v = 1 - ease_out((t - m) / 0.25) if t > m else 1; bg(c, SKYB, GRASS); cam(c, z=1.02, shake=(5 * v if t < m else kick(t, m, 60, 0.55)), t=t); c.arc(900, 930, 84, 0, 7); fillstroke(c, YEL, INK, 12); D = t if t < m else m; [(c.arc((q - D * 60) % 1300 - 100 + 44 * i, 1040 + (i % 2) * -24 + e, 46, 0, 7), c.set_source_rgba(1, 1, 1, 0.9), c.fill()) for q, e in ((200, 0), (900, 90)) for i in range(4)]; road(c, D, 1.0)
    x = 520 + 14 * math.sin(t * 3) * v; [heart(c, x - 380 - 380 * ((D * 1.6 + i / 5) % 1), 1620 - 170 * ((D * 1.6 + i / 5) % 1), 0.75 * (1 - ((D * 1.6 + i / 5) % 1)), RED) for i in range(5)] if t < m else None; tilt = 0.10 * (1 - clamp((t - m) / 0.5)) if t > m else -0.02; car(c, x, 1780, 1.28, t, v, tilt)
    if t < a: tag(c, "VROOOM!", 540, 780, pop(t, 0.12), 136, WHITE, (0.96, 0.32, 0.46), -0.04)
    elif t < m: tag(c, "BUT ALSO A...", 540, 780, pop(t, a), 104, INK, WHITE, -0.02);
    else:
        u = clamp((t - m) / 0.16); pile(c, 570, 1400 - 700 * (1 - u), 1.0, t, 9, 0.35 * math.exp(-(t - m) * 1.2)); [puff(c, q, 1790, clamp((t - m) / 0.8), 1.7, seed=i + 1) for i, q in enumerate((230, 800))]; tag(c, "SCREEECH!", 540, 770, pop(t, m, 0.2), 132, WHITE, RED, 0.03)


def s_model(c, ck, lips, t):
    t0 = ck.scene_t[MODEL][0]; a, b = at(ck, MODEL, 0.44), at(ck, MODEL, 0.72); bg(c, (0.94, 0.90, 1.0), (0.76, 0.68, 0.88)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, b, 18), t=t); rrect(c, 60, 900, 960, 250, 30); fillstroke(c, (0.30, 0.28, 0.44), INK, 14); [(c.arc(140 + 100 * i, 1100, 21, 0, 7), fillstroke(c, (RED, YEL, GO, BLUE, PINK)[(i + int(t * 3)) % 5], INK, 8)) for i in range(9)]; text(c, "CONTROL ROOM: YOU", 540, 1016, 68, WHITE)
    pedal(c, 290, 1850, 1.35 * pop(t, t0 + 0.35), t, "go"); pedal(c, 790, 1850, 1.35 * pop(t, t0 + 0.8), t, "stop")
    if t < a: tag(c, "KINSEY INSTITUTE", 540, 770, pop(t, t0 + 0.15), 88, INK, WHITE, -0.02)
    elif t < b: speech(c, 360, 1255, "YES PLEASE!", pop(t, a), (-40, 130), 74); tag(c, "THE GAS", 540, 770, pop(t, a), 116, WHITE, GO2, -0.02)
    else: speech(c, 740, 1255, "NOT NOW.", pop(t, b), (40, 130), 78); tag(c, "THE BRAKE", 540, 770, pop(t, b), 116, WHITE, RED, -0.02)


def s_list(c, ck, lips, t):
    t0 = ck.scene_t[LIST][0]; m = at(ck, LIST, 0.32); T_ = [at(ck, LIST, f) for f in (0.44, 0.55, 0.67, 0.86)]
    if t < m: bg(c, (0.88, 0.97, 0.86), (0.64, 0.82, 0.60)); cam(c, z=1.03, shake=0, t=t); pedal(c, 540, 1850, 2.0, t, "go"); hearts(c, 540, 1230, t, 9, 420, 330); tag(c, "WHATEVER YOU LIKE", 540, 770, pop(t, t0 + 0.15), 82, WHITE, GO2, -0.02); return
    n = sum(t > q for q in T_); bg(c, (1.0, 0.86, 0.82), (0.90, 0.60, 0.56)); cam(c, z=1.03, shake=sum(kick(t, q, 26, 0.3) for q in T_), t=t); pr = min(1.0, 0.25 * n); pedal(c, 540, 1870, 1.45, t, "stop", "shock" if n > 1 else "mad", pr); top = 1870 - 1.45 * (314 - 34 * pr - 45 * pr)
    for i, (q, lab, col) in enumerate(zip(T_, ("STRESS", "WORRY", "FEELING JUDGED", "KNOCK KNOCK"), (STOP2, (0.42, 0.34, 0.60), (0.24, 0.42, 0.62), WOOD2))):
        if t > q - 0.14: u = clamp((t - q + 0.14) / 0.14); block(c, 540 + (12, -14, 10, -8)[i], top - 62 - 122 * i - 800 * (1 - u), 1, lab, col, (0.02, -0.03, 0.02, -0.02)[i], (340, 330, 640, 520)[i])
    tag(c, "ON THE BRAKE:", 540, 770, pop(t, m), 100, INK, WHITE, -0.02) if n < 4 else None


def s_wrong(c, ck, lips, t):
    t0 = ck.scene_t[WRONG][0]; m = at(ck, WRONG, 0.62); o = t > m; bg(c, (0.99, 0.90, 0.74), GRASS); cam(c, z=1.03, shake=9 if not o else kick(t, m, 24), t=t); road(c, 0, 0); car(c, 560, 1790, 1.18, t, 2.4 if not o else 0, -0.03 if not o else 0)
    if not o: [(c.arc(270 - 230 * u + 30 * math.sin(i * 3), 1760 - 260 * u, 40 + 70 * u, 0, 7), c.set_source_rgba(0.62, 0.62, 0.66, 0.8 * (1 - u)), c.fill()) for i, u in enumerate((t * 1.5 + j / 7) % 1 for j in range(7))]; tag(c, "MORE GAS! MORE GAS!", 540, 780, 1 + 0.03 * math.sin(t * 40), 80, WHITE, GO2, -0.02)
    else: k = pop(t, m); c.save(); c.translate(560, 1230); SC(c, k); c.arc(0, 0, 265, 0, 7); fillstroke(c, CREAM, INK, 20); c.save(); c.arc(0, 0, 255, 0, 7); c.clip(); pedal(c, 0, 230, 0.98, t, "stop", "shock", 0.9); c.move_to(-70, -380); c.line_to(-70, -150); c.line_to(-104, -150); c.curve_to(-116, -100, 150, -100, 140, -130); c.curve_to(120, -168, 70, -168, 60, -190); c.line_to(60, -380); c.close_path(); fillstroke(c, WOOD2, INK, 14); c.restore(); c.restore(); tag(c, "FOOT ON THE BRAKE", 540, 780, pop(t, m), 84, WHITE, RED, -0.02)


def s_house(c, ck, lips, t):
    t0 = ck.scene_t[HOUSE][0]; m = at(ck, HOUSE, 0.52); bg(c, (0.99, 0.93, 0.84), WOOD); cam(c, z=1.03, shake=kick(t, m, 14), t=t); rrect(c, 560, 1500, 500, 330, 44); fillstroke(c, SOFA, INK, 14); him(c, 800, 1800, 2.3, t, "happy", ((-56, -120), (66, -186))); rrect(c, 540, 1620, 520, 220, 40); fillstroke(c, SOFA, INK, 14); rrect(c, 930, 1330, 34, 90, 9); fillstroke(c, INK, INK, 4)
    s = 2.9; her(c, 260, 1870, s, t, "flat" if t < m else "sick", ((-62, -128), (62, -128)), lean=0.03 * math.sin(t * 5)); rrect(c, 40, 1870 - 128 * s - 14, 440, 28, 10); fillstroke(c, WOOD2, INK, 10); [dish(c, 70 + 8 * math.sin(i * 2) + 5 * i * 0.3 * math.sin(t * 5), 1870 - 128 * s - 30 - 26 * i, 0.62, 0.04 * math.sin(i * 3)) for i in range(13)]; [dish(c, 450 + 8 * math.sin(i * 2.7) - 5 * i * 0.3 * math.sin(t * 5), 1870 - 128 * s - 30 - 26 * i, 0.62, 0.04 * math.sin(i * 2)) for i in range(11)]
    g = 1 - 0.78 * ease_inout((t - m) / 1.2); k = pop(t, m - 0.2); (c.save(), c.translate(800, 1110), SC(c, k), rrect(c, -215, -96, 430, 192, 26), fillstroke(c, WHITE, INK, 13), text(c, "DESIRE", 0, -22, 62, INK), rrect(c, -180, 6, 360, 56, 24), fillstroke(c, STEEL, INK, 9), rrect(c, -175, 11, max(350 * g, 46), 46, 20), c.set_source_rgb(*(GO if g > 0.5 else RED)), c.fill(), c.restore()) if k > 0.03 else None
    speech(c, 770, 1080, "BABE, WHERE'S...", pop(t, t0 + 0.5), (10, 130), 48) if t < m - 0.2 else None; tag(c, "TWO REAL STUDIES" if t < m else "DESIRE: GOING DOWN", 540, 770, pop(t, t0 + 0.12 if t < m else m), 88 if t < m else 78, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)


def s_slow(c, ck, lips, t):
    t0 = ck.scene_t[SLOW][0]; m = at(ck, SLOW, 0.42)
    if t < m:
        bg(c, NIGHT, (0.28, 0.24, 0.46)); f = (t - t0) % 0.9; cam(c, z=1.03, shake=9 * math.exp(-f * 9), t=t); k = 1 + 0.12 * math.exp(-f * 8); c.save(); c.translate(540, 1330); c.scale(1.9 * k, 1.9 * k); c.move_to(40, -210); c.line_to(-90, 30); c.line_to(-10, 30); c.line_to(-50, 210); c.line_to(100, -40); c.line_to(16, -40); c.close_path(); fillstroke(c, YEL, INK, 10); [(c.arc(d * 22 + 4, -8, 9, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; c.restore(); tag(c, "OUT OF NOWHERE", 540, 770, pop(t, t0 + 0.12), 92, INK, YEL, -0.02); return
    g = ease_inout((t - m) / 1.8); bg(c, (0.20, 0.18, 0.36), (0.32, 0.26, 0.38)); cam(c, z=1.03, t=t); c.arc(540, 1560, 330 + 150 * g + 12 * math.sin(t * 7), 0, 7); c.set_source_rgba(1, 0.66, 0.26, 0.10 + 0.16 * g); c.fill(); her(c, 190, 1850, 2.4, t, "happy", ((-44, -98), (62, -136)), kick_=0); him(c, 890, 1850, 2.4, t, "happy", ((-62, -136), (44, -98)))
    [(c.save(), c.translate(540, 1800), c.rotate(r), rrect(c, -190, -26, 380, 52, 24), fillstroke(c, WOOD2, INK, 12), c.restore()) for r in (0.24, -0.24)]
    for col, w, h in (((0.96, 0.36, 0.20), 165, 470), ((1.0, 0.62, 0.18), 112, 330), (YEL, 62, 190)): H = h * (0.16 + 0.84 * g) * (1 + 0.05 * math.sin(t * 11 + w)); wq = w * (0.4 + 0.6 * g); c.move_to(540 - wq, 1770); c.curve_to(540 - wq * 1.3, 1770 - H * 0.5, 540 - wq * 0.2, 1770 - H * 0.6, 540 + 14 * math.sin(t * 9), 1770 - H); c.curve_to(540 + wq * 0.4, 1770 - H * 0.55, 540 + wq * 1.3, 1770 - H * 0.5, 540 + wq, 1770); c.close_path(); fillstroke(c, col, INK, 11)
    hearts(c, 540, 1240, t, 6, 180, 200) if g > 0.7 else None; tag(c, "SLOW BURN" if t < at(ck, SLOW, 0.84) else "ALSO NORMAL", 540, 770, pop(t, m if t < at(ck, SLOW, 0.84) else at(ck, SLOW, 0.84)), 118 if t < at(ck, SLOW, 0.84) else 104, WHITE if t < at(ck, SLOW, 0.84) else INK, (0.96, 0.36, 0.20) if t < at(ck, SLOW, 0.84) else WHITE, -0.02)


def s_no(c, ck, lips, t):
    t0 = ck.scene_t[NO][0]; m = at(ck, NO, 0.44); bg(c, (0.90, 0.95, 1.0), (0.70, 0.78, 0.88)); cam(c, z=1.03, shake=kick(t, t0 + 0.3, 14) + kick(t, m, 24), t=t)
    if t < m: pedal(c, 540, 1860, 2.1 * pop(t, t0 + 0.05), t, "stop", "mad"); tag(c, "NOT A CHALLENGE", 540, 770, pop(t, t0 + 0.3), 92, WHITE, RED, -0.02); return
    her(c, 260, 1870, 2.6, t, "flat" if t < m + 1.1 else "happy", ((-44, -98), (78, -176))); him(c, 800, 1870, 2.6, t, "happy", ((-44, -98), (44, -98)) if t < m + 1.1 else ((-44, -98), (62, -186))); speech(c, 330, 960, "NOT TONIGHT.", pop(t, m), (-60, 230), 66); (speech(c, 760, 1110, "COOL. SNACKS?", pop(t, m + 1.1), (30, 95), 56) if t > m + 1.1 else None); tag(c, "NO IS THE ANSWER", 540, 770, pop(t, m + 0.1), 90, WHITE, RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.62); e = ck.times[END][1] + 0.35; o = t > e
    if o:
        u = clamp((t - e) / 2.2); bg(c, SKYB, GRASS); cam(c, z=1.03, shake=5, t=t); road(c, t, 1.4); [heart(c, 170 - 260 * ((t * 1.6 + i / 5) % 1), 1620 - 170 * ((t * 1.6 + i / 5) % 1), 0.75 * (1 - ((t * 1.6 + i / 5) % 1)), RED) for i in range(5)]; car(c, 560, 1790, 1.2, t, 1.6, -0.03); pedal(c, 200, 1320 - 60 * abs(math.sin(t * 6)), 0.62, t, "stop", "sleep"); speech(c, 650, 1080, "I'M OFF DUTY.", pop(t, e + 0.3), (-330, 110), 62); tag(c, "VROOOM!", 540, 780, pop(t, e), 136, WHITE, CAR, -0.04); return
    bg(c, (0.99, 0.93, 0.84), WOOD); cam(c, z=1.03, shake=kick(t, m, 20), t=t); rrect(c, 90, 960, 250, 250, 12); fillstroke(c, NIGHT, INK, 13); c.arc(270, 1030, 28, 0, 7); c.set_source_rgb(*CREAM); c.fill(); c.move_to(215, 960); c.line_to(215, 1210); stroke(c, INK, 9)
    if t < m:
        [(rrect(c, x - 25, 1530, 50, 190, 8), fillstroke(c, CREAM, INK, 10), oval(c, x, 1494, 15, 30 + 4 * math.sin(t * 13 + x)), fillstroke(c, YEL, INK, 7)) for x in (420, 540, 660)]; rrect(c, 300, 1710, 480, 50, 14); fillstroke(c, WOOD2, INK, 12); [(c.rectangle(x, 1760, 34, 120), fillstroke(c, WOOD2, INK, 9)) for x in (330, 716)]; k = clamp((t - at(ck, END, 0.40)) / 0.2); (c.move_to(330, 1420), c.line_to(330 + 420 * k, 1420 + 330 * k), stroke(c, RED, 34)) if k > 0 else None; (c.move_to(750, 1420), c.line_to(750 - 420 * k, 1420 + 330 * k), stroke(c, RED, 34)) if k > 0 else None; tag(c, "CANDLES?", 540, 770, pop(t, t0 + 0.12), 118, INK, WHITE, -0.02); return
    him(c, 330, 1880, 3.1, t, "happy", ((-44, -98), (84, -122 + 8 * math.sin(t * 13)))); X = 330 + 100 * 3.1; dish(c, X + 20, 1880 - 128 * 3.1, 0.95, 0.1 * math.sin(t * 9), PLATE, False); [(c.save(), c.translate(X + 20 + q, 1880 - 128 * 3.1 + w), c.rotate(t * 2), [(c.save(), c.rotate(j * math.pi / 2), c.move_to(0, 0), c.curve_to(6, -14, 9, -30, 0, -46), c.curve_to(-9, -30, -6, -14, 0, 0), c.close_path(), fillstroke(c, YEL, INK, 5), c.restore()) for j in range(4)], c.restore()) for q, w in ((-110, -70), (100, -90), (30, -150))]; rrect(c, 480, 1640, 360, 60, 16); fillstroke(c, STEEL, INK, 13); c.rectangle(500, 1700, 320, 300); fillstroke(c, (0.60, 0.74, 0.82), INK, 12); suds(c, 660, 1640, t, 9, 140); her(c, 885, 1880, 2.6, t, "love", ((-56, -206), (50, -206))); hearts(c, 900, 1230, t, 7, 150, 260); tag(c, "DISHES. DONE.", 540, 770, pop(t, m), 112, WHITE, RED, -0.03)


DRAW = [s_hook, s_model, s_list, s_wrong, s_house, s_slow, s_no, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"vroom": 2.4, "screech": 1.0, "crashd": 1.1, "boot9": 0.9, "yesp": 0.7, "nopep": 0.7, "lovely": 1.4, "weight": 0.5, "knock9": 0.6, "revv": 2.6, "wrongp": 0.7, "clatter": 1.6, "tvhum": 1.6, "drain9": 1.2, "zapz": 0.5, "firec": 2.4, "firm": 0.6, "okchime": 0.7, "candle": 0.9, "xout": 0.6, "shine": 1.4, "vroom2": 2.0}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(HOOK, 0.68)
    ev = [(0.05, "vroom"), (m - 0.05, "screech"), (m + 0.12, "crashd"), (S(MODEL) + 0.1, "boot9"), (A(MODEL, 0.44), "yesp"), (A(MODEL, 0.72), "nopep"), (S(LIST) + 0.1, "lovely"), (S(WRONG) + 0.05, "revv"), (A(WRONG, 0.62), "wrongp"), (S(HOUSE) + 0.1, "clatter"), (A(HOUSE, 0.52), "drain9"), (A(SLOW, 0.42), "firec"), (S(NO) + 0.3, "firm"), (A(NO, 0.44), "firm"), (A(NO, 0.44) + 1.1, "okchime"), (S(END) + 0.1, "candle"), (A(END, 0.40), "xout"), (A(END, 0.62), "shine"), (e, "vroom2")]
    ev += [(A(LIST, f), "weight") for f in (0.44, 0.55, 0.67)] + [(A(LIST, 0.86), "knock9")]; t = S(SLOW) + 0.02
    while t < A(SLOW, 0.42): ev.append((t, "zapz")); t += 0.9
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    eng = lambda f: 0.07 * (np.sign(S(f)) * 0.5 + S(2 * f) * 0.5 + 0.4 * S(3 * f))
    if kind == "vroom": return eng(62 + 70 * np.minimum(1, t * 1.4) + 8 * np.sin(2 * np.pi * 1.5 * t)) * np.minimum(1, t * 8) * end
    if kind == "vroom2": return eng(70 + 95 * np.minimum(1, t * 1.2)) * np.minimum(1, t * 10) * end
    if kind == "revv": return eng(80 + 120 * np.abs(np.sin(2 * np.pi * 0.8 * t))) * np.minimum(1, t * 8) * end + 0.03 * lo(4) * end
    if kind == "screech": return (0.06 * S(1450 - 330 * t + 40 * np.sin(2 * np.pi * 31 * t)) + 0.04 * S(1890 - 420 * t) + 0.05 * (nz - lo(3)) * 0.5) * np.exp(-t * 2.2) * end
    if kind == "crashd": return sum(0.055 * (S(f) + 0.6 * S(1.51 * f)) * (t > a) * np.exp(-np.maximum(0, t - a) * 15) for f, a in ((1900, 0), (2350, 0.07), (1650, 0.15), (2700, 0.24), (2100, 0.36), (1500, 0.5), (2500, 0.62))) * end + 0.20 * S(95) * np.exp(-t * 14)
    if kind == "boot9": return arp((330, 440, 554, 659), 0.12, 0.05, 6)
    if kind == "yesp": return 0.10 * S(np.where(t < 0.2, 587, 880)) * np.where(t < 0.2, np.exp(-t * 5), np.exp(-(t - 0.2) * 5)) * end
    if kind == "nopep": return 0.11 * (S(np.where(t < 0.22, 196, 147)) + 0.4 * S(np.where(t < 0.22, 392, 294))) * np.where(t < 0.22, np.exp(-t * 4), np.exp(-(t - 0.22) * 5)) * end
    if kind == "lovely": return arp((523, 659, 784, 988, 1175), 0.12, 0.045, 3)
    if kind == "weight": return 0.26 * S(82) * np.exp(-t * 15) + 0.11 * lo(6) * np.exp(-t * 28)
    if kind == "knock9": return sum((0.24 * S(205) * np.exp(-np.maximum(0, t - a) * 40) + 0.09 * lo(5) * np.exp(-np.maximum(0, t - a) * 65)) * (t > a) for a in (0, 0.17, 0.34)) * end
    if kind == "wrongp": return 0.10 * (S(147) + 0.5 * S(294) + 0.3 * S(441)) * ((t < 0.22) | (t > 0.3)) * end
    if kind == "clatter": return sum(0.04 * (S(f) + 0.6 * S(1.47 * f)) * (t > a) * np.exp(-np.maximum(0, t - a) * 20) for f, a in zip((2100, 1700, 2500, 1900, 2300, 1600, 2700, 2000), np.arange(8) * 0.18)) * end
    if kind == "tvhum": return 0.03 * lo(20) * fade
    if kind == "drain9": return 0.09 * S(620 * np.exp(-t * 1.3) + 70) * end * np.minimum(1, t * 20)
    if kind == "zapz": return 0.13 * (nz - lo(2)) * 0.6 * np.exp(-t * 16) + 0.09 * np.sign(S(1500 * np.exp(-t * 9) + 90)) * 0.5 * np.exp(-t * 11)
    if kind == "firec": r = (rng.random(n) > 0.9993).astype(float); return (0.05 * lo(14) * (0.8 + 0.2 * np.sin(2 * np.pi * 3 * t)) + 0.35 * np.convolve(r, np.exp(-np.arange(500) / 70), "same") * lo(2) * 0.5) * fade
    if kind == "firm": return 0.20 * S(110) * np.exp(-t * 14) + 0.07 * S(220) * np.exp(-t * 7) * end
    if kind == "okchime": return arp((659, 988), 0.12, 0.08, 6)
    if kind == "candle": return arp((440, 554, 659), 0.18, 0.045, 3)
    if kind == "xout": return 0.12 * lo(4) * ((t < 0.12) | ((t > 0.2) & (t < 0.32))) * 1.4 + 0.10 * S(160) * np.exp(-t * 9)
    return arp((1319, 1568, 1976, 2637, 3136), 0.08, 0.035, 3.5) + arp((392, 523, 659, 784), 0.08, 0.045, 3)
