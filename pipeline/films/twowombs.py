"""178 "Anyone else in there?": hand-animated Reel. Two wombs, three babies, one very surprised mum."""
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

# beats (briefs/178_she_gave_birth_twice.json)
HOOK, TWO, TUBES, FLATS, SCAN, SISTERS, ODDS, END = range(8)
SHOTS = [HOOK, TWO, TUBES, FLATS, SCAN, SISTERS, ODDS, END]
WMB, WMB2, BRICK, BRICK2, ROOF, TEAL, CORAL, BROWNSK, PALESK, BLACKH, REDH, WOOD, WOOD2, NIGHT, SONO, GREEN, STEEL = (0.98, 0.56, 0.64), (0.86, 0.36, 0.48), (0.90, 0.56, 0.46), (0.74, 0.40, 0.34), (0.42, 0.30, 0.42), (0.20, 0.66, 0.64), (0.98, 0.56, 0.44), (0.80, 0.58, 0.42), (0.99, 0.87, 0.78), (0.15, 0.11, 0.13), (0.62, 0.36, 0.20), (0.70, 0.48, 0.32), (0.48, 0.31, 0.21), (0.10, 0.12, 0.24), (0.45, 0.72, 0.90), (0.26, 0.64, 0.42), (0.80, 0.84, 0.90)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def mum(c, x, y, s, t, mood="happy", hands=((-42, -100), (42, -100)), face=1, belly=0.0, lean=0.0, who="a"):
    """A mum. who a = teal dress, plait and scarf; b = coral dress, red bob. belly 0..1 grows the bump. mood: happy | shock | ouch | flat."""
    if s < 0.03: return
    skin, dress, hair = (BROWNSK, TEAL, BLACKH) if who == "a" else (PALESK, CORAL, REDH); c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); [(c.move_to(d * 12, -50), c.line_to(d * 14, -3), c.line_to(d * 25, -2)) for d in (-1, 1)]; stroke(c, INK, 6.5); c.translate(0, 1.5 * math.sin(t * 2.2 + x))
    if who == "a": c.move_to(-22, -196); c.curve_to(-50, -170, -44, -130, -40, -98); stroke(c, INK, 20); c.move_to(-22, -196); c.curve_to(-50, -170, -44, -130, -40, -98); stroke(c, hair, 13); c.arc(-40, -94, 8, 0, 7); fillstroke(c, RED, INK, 3)
    c.move_to(-19, -172); c.line_to(19, -172); c.curve_to(30, -130, 38, -90, 44, -42); c.line_to(-44, -42); c.curve_to(-38, -90, -30, -130, -19, -172); c.close_path(); fillstroke(c, dress, INK, 5)
    if belly > 0.02: oval(c, 4, -102, 25 + 17 * belly, 24 + 16 * belly); fillstroke(c, dress, INK, 5); c.arc(6, -96, 2.6, 0, 7); c.set_source_rgb(*INK); c.fill()
    if who == "a": c.move_to(-21, -171); c.curve_to(-8, -154, 12, -154, 21, -171); c.line_to(27, -150); c.curve_to(12, -136, -12, -136, -26, -150); c.close_path(); fillstroke(c, GOLD, INK, 4)
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 26 + hx) / 2 + d * 11, (-160 + hy) / 2 + 9
        for q, lw in ((INK, 16), (dress, 8.5)): c.move_to(d * 20, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 9.5, 0, 7); fillstroke(c, skin, INK, 4.5)
    c.translate(0, -206)
    if who == "b": c.arc(0, -3, 38, 0.80 * math.pi, 2.20 * math.pi); c.curve_to(44, 34, 28, 40, 22, 26); c.line_to(-22, 26); c.curve_to(-28, 40, -44, 34, -30, 20); c.close_path(); fillstroke(c, hair, INK, 4.5)
    c.arc(0, 0, 31, 0, 7); fillstroke(c, skin, INK, 5); c.arc(0, -1, 32, 1.03 * math.pi, 1.97 * math.pi); c.curve_to(20, -20, 6, -24, 0, -24); c.curve_to(-8, -24, -22, -18, -32, -4); c.close_path(); fillstroke(c, hair, INK, 3.8)
    for d in (-1, 1):
        if mood == "happy": c.new_sub_path(); c.arc(d * 11, 3, 6, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.4)
        elif mood == "ouch": c.move_to(d * 17, -5); c.line_to(d * 6, 1); c.line_to(d * 17, 6); stroke(c, INK, 3.4)
        else:
            if mood == "shock": c.arc(d * 11, 0, 8.5, 0, 7); fillstroke(c, WHITE, INK, 2.8)
            c.arc(d * 11, 1, 3.4, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "happy": c.new_sub_path(); c.arc(0, 10, 10, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.5)
    elif mood == "shock": oval(c, 0, 18, 6, 7.5); c.set_source_rgb(*INK); c.fill()
    elif mood == "ouch": c.move_to(-11, 17); [c.line_to(-11 + 5.5 * i, 17 + (4 if i % 2 else -2)) for i in range(5)]; stroke(c, INK, 3.4)
    else: c.move_to(-8, 16); c.line_to(8, 16); stroke(c, INK, 3.4)
    c.restore()


def bag(c, x, y, s, col=BLUE):
    c.save(); c.translate(x, y); SC(c, s); rrect(c, -26, -150, 52, 40, 10); stroke(c, INK, 11); rrect(c, -78, -118, 156, 118, 16); fillstroke(c, col, INK, 11); [(c.move_to(q, -114), c.line_to(q, -4)) for q in (-42, 42)]; stroke(c, INK, 7); c.restore()


def page(c, x, y, k, top, big, col=RED, r=0.0, w=300):
    """Tear-off calendar page, centred."""
    if k <= 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); SC(c, k); rrect(c, -w / 2, -130, w, 260, 20); fillstroke(c, WHITE, INK, 12); rrect(c, -w / 2, -130, w, 86, 20); fillstroke(c, col, INK, 12); text(c, top, 0, -68, 54, WHITE); text(c, big, 0, 92, 142, INK); [(c.move_to(q, -152), c.line_to(q, -112)) for q in (-w / 3.4, w / 3.4)]; stroke(c, INK, 12); c.restore()


def tube(c, x, y, s, t, mood="happy", r=0.0, d=1):
    """One Mullerian duct: a shy pink noodle with a face."""
    if s < 0.02: return
    c.save(); c.translate(x, y + 7 * math.sin(t * 5 + d)); c.rotate(r); c.scale(s, s)
    [(c.move_to(e * 26, 96), c.line_to(e * 26, 168), c.line_to(e * 26 + 20, 168)) for e in (-1, 1)]; stroke(c, INK, 11)
    for f in range(5): a = -math.pi / 2 + d * 0.75 + (f - 2) * 0.42; [(c.move_to(d * 128, -118), c.line_to(d * 128 + L * math.cos(a), -118 + L * math.sin(a)), stroke(c, q, lw)) for q, lw, L in ((INK, 24, 66), (WMB2, 11, 64))]
    for q, lw in ((INK, 62), (WMB, 40)): c.move_to(d * 30, -52); c.curve_to(d * 70, -56, d * 104, -72, d * 126, -112); stroke(c, q, lw)
    rrect(c, -78, -96, 156, 200, 34); fillstroke(c, WMB, INK, 12); [(c.rectangle(-72, y, 144, 20), c.set_source_rgb(*WMB2), c.fill()) for y in (-66, 62)]
    for e in (-1, 1):
        if mood == "no": c.move_to(e * 34, -34); c.line_to(e * 8, -22); stroke(c, INK, 8)
        c.arc(e * 21, -6, 9.5, 0, 7); c.set_source_rgb(*INK); c.fill(); oval(c, e * 38, 16, 11, 7); c.set_source_rgba(*RED, 0.35); c.fill()
    if mood == "no": c.move_to(-14, 30); c.line_to(14, 30); stroke(c, INK, 7)
    else: c.new_sub_path(); c.arc(0, 12, 17, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)
    c.restore()


def flat(c, x, y, w, h, wall, num):
    """One apartment, cut open. (x, y) = top left."""
    rrect(c, x, y, w, h, 10); fillstroke(c, wall, INK, 14); c.rectangle(x + 7, y + h - 74, w - 14, 67); c.set_source_rgb(*WOOD); c.fill(); c.move_to(x, y + h - 74); c.line_to(x + w, y + h - 74); stroke(c, INK, 8); rrect(c, x + w / 2 - 92, y + 24, 184, 72, 12); fillstroke(c, GOLD, INK, 8); text(c, num, x + w / 2, y + 78, 52, INK)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.34), at(ck, HOOK, 0.80); bg(c, (0.84, 0.94, 0.95), (0.62, 0.78, 0.80)); cam(c, z=1.02, shake=kick(t, 0.05, 12) + kick(t, m, 28), t=t)
    n = 1 if t < a else min(26, 1 + int(25 * clamp((t - a) / 0.75))); page(c, 540, 830, 1 + 0.05 * math.sin(t * 50) * (a < t < a + 0.75), "DAY", str(n), r=0.02 * math.sin(t * 60) if a < t < a + 0.75 else -0.02)
    q = clamp((t - m) / 0.3); mum(c, 300, 1850, 3.3, t, "happy" if t < a + 0.7 else "shock", ((-42, -100), (42, -100)) if t < m else ((-56, -222), (56, -222)), belly=0.55 * (1 - q)); k = pop(t, 0.12); k > 0.03 and baby(c, 560, 1850, 0.98 * k, t, "smug", arms="hips")
    if t > m: [baby(c, x + 420 * (1 - ease_back(clamp((t - m - 0.07 * i) / 0.32))), 1850, 0.98, t + i, "smug" if i else "bliss", arms="up") for i, x in enumerate((755, 945))]; burst(c, 860, 1640, (t - m) / 0.5, 160, 460, 16, GOLD, 14); tag(c, "TWINS!", 780, 1240, pop(t, m), 120, WHITE, RED, 0.05); confetti(c, t, 26, 1000)


def s_two(c, ck, lips, t):
    t0 = ck.scene_t[TWO][0]; m = at(ck, TWO, 0.80); q = ease_inout((t - m + 0.3) / 0.35); bg(c, (0.34, 0.16, 0.30), (0.52, 0.26, 0.38)); cam(c, z=1.03, shake=kick(t, m, 24), t=t)
    for x, on in ((300, 1), (780, q)): c.move_to(x - 40, 560); c.line_to(x + 40, 560); c.line_to(x + 240, 1720); c.line_to(x - 240, 1720); c.close_path(); c.set_source_rgba(1, 0.96, 0.75, 0.24 * on); c.fill(); oval(c, x, 1720, 240, 46); c.set_source_rgba(1, 0.96, 0.75, 0.38 * on); c.fill()
    womb(c, 285, 1330, 1.22, t, "happy" if t < m else "shock", "wave" if t < m else "down"); tag(c, "WOMB 1", 290, 1640, pop(t, t0 + 0.3), 74, INK, WHITE)
    if t < m: c.save(); rrect(c, 560, 1040 - 1000 * q, 440, 690, 10); fillstroke(c, RED, INK, 13); [(c.move_to(560 + 73 * i, 1046 - 1000 * q), c.line_to(560 + 73 * i, 1724 - 1000 * q)) for i in range(1, 6)]; stroke(c, (0.62, 0.10, 0.14), 11); text(c, "?", 780, 1470 - 1000 * q, 260, WHITE); c.restore(); tag(c, "WAIT. WHAT?", 540, 800, pop(t, t0 + 0.1), 104, INK, GOLD, -0.03)
    else: womb(c, 795, 1330, 1.22, t, "happy", "wave"); tag(c, "WOMB 2", 790, 1640, pop(t, m + 0.1), 74, WHITE, RED); speech(c, 740, 860, "HI, NEIGHBOR!", pop(t, m + 0.1), (60, 180), 72)


def s_tubes(c, ck, lips, t):
    t0 = ck.scene_t[TUBES][0]; a, m = at(ck, TUBES, 0.44), at(ck, TUBES, 0.80); bg(c, (1.0, 0.90, 0.88), (0.96, 0.76, 0.76)); cam(c, z=1.03, shake=kick(t, a + 0.35, 22) + kick(t, m, 18), t=t)
    if t < a + 0.35:
        k = pop(t, t0 + 0.05, 0.35); g = ease_in(clamp((t - a) / 0.35)); [tube(c, 540 + d * (215 - 115 * g), 1330, 1.28 * k, t, "happy", -d * 0.12 * g, d) for d in (-1, 1)]; tag(c, "BEFORE BIRTH", 540, 790, pop(t, t0 + 0.2), 92, INK, WHITE, -0.02)
    elif t < m: womb(c, 540, 1320, 2.3 * (0.8 + 0.2 * ease_back(clamp((t - a - 0.35) / 0.3))), t, "happy", "wave"); burst(c, 540, 1300, (t - a - 0.35) / 0.5, 260, 560, 18, GOLD, 16); tag(c, "2 BECOME 1", 540, 800, pop(t, a + 0.35), 112, WHITE, WMB2, -0.02); tag(c, "THE USUAL WAY", 540, 1780, pop(t, a + 0.6), 74, INK, WHITE)
    else: g = ease_out((t - m) / 0.25); [tube(c, 540 + d * (130 + 85 * g), 1330, 1.28, t, "no", d * 0.10 * g, d) for d in (-1, 1)]; c.move_to(540, 1010); [c.line_to(540 + (18 if i % 2 else -18), 1010 + 66 * i) for i in range(1, 11)]; stroke(c, INK, 11); tag(c, "NOPE.", 540, 800, pop(t, m), 140, WHITE, RED, 0.03); tag(c, "GOT TWO WOMBS", 540, 1780, pop(t, m + 0.25), 78, INK, GOLD)


def s_flats(c, ck, lips, t):
    t0 = ck.scene_t[FLATS][0]; a, m = at(ck, FLATS, 0.34), at(ck, FLATS, 0.76); bg(c, (0.70, 0.88, 0.98), (0.56, 0.76, 0.48)); cam(c, z=1.03, shake=kick(t, t0 + 0.25, 12) + kick(t, a, 16) + kick(t, m, 12), t=t)
    c.move_to(50, 900); c.line_to(540, 700); c.line_to(1030, 900); c.close_path(); fillstroke(c, ROOF, INK, 14); text(c, "WOMB TOWERS", 540, 862, 70, WHITE); c.rectangle(80, 900, 920, 800); fillstroke(c, BRICK, INK, 14)
    flat(c, 112, 940, 410, 560, (1.0, 0.86, 0.88), "APT 1"); flat(c, 558, 940, 410, 560, (0.86, 0.92, 1.0) if t > a else (0.20, 0.20, 0.32), "APT 2"); baby(c, 317, 1452, 1.0 * max(pop(t, t0 + 0.2), 0.03), t, "smug", arms="chill")
    if t > a: [baby(c, x, 1452, 0.82 * max(pop(t, a + 0.1 * i), 0.03), t + i, "bliss" if i else "smug", arms="up") for i, x in enumerate((666, 862))]
    else: [(c.arc(763 + d * 30, 1330, 13, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for d in (-1, 1) if t % 1.3 > 0.12]
    if t > m: k = ease_out((t - m) / 0.3); character(c, "doc", -120 + 400 * k, 1880, 1.75, "deadpan", t, 1, t % 3 < 0.1); c.save(); c.translate(-20 + 400 * k, 1740); c.rotate(0.12); rrect(c, -52, -66, 104, 132, 8); fillstroke(c, PAPER, INK, 8); c.move_to(-26, 4); c.line_to(-6, 28); c.line_to(30, -28); stroke(c, GREEN, 13); c.restore(); speech(c, 745, 1770, "ONE BABY. DONE!", pop(t, m + 0.15), (-300, 30), 62)
    else: rrect(c, 470, 1540, 140, 160, 8); fillstroke(c, WOOD2, INK, 11)


def s_scan(c, ck, lips, t):
    t0 = ck.scene_t[SCAN][0]; a, m = at(ck, SCAN, 0.36), at(ck, SCAN, 0.72)
    if t < m:
        o = t > a; bg(c, (0.98, 0.90, 0.78) if not o else (1.0, 0.76, 0.70), (0.80, 0.62, 0.48)); cam(c, z=1.03, shake=kick(t, a, 22), t=t); rrect(c, 690, 860, 270, 300, 12); fillstroke(c, (0.62, 0.84, 0.96), INK, 12); c.move_to(825, 860); c.line_to(825, 1160); c.move_to(690, 1010); c.line_to(960, 1010); stroke(c, INK, 9)
        mum(c, 380, 1850, 3.7, t, "ouch" if o else "happy", ((-30, -96), (40, -92)) if o else ((-46, -100), (46, -100)), belly=0.55 + (0.12 * abs(math.sin(t * 9)) if o else 0), lean=0.10 if o else 0); baby(c, 800, 1850, 0.95, t, "shock" if o else "smug", look=(-1, 0)); bag(c, 960, 1850, 0.8) if not o else None
        if o: [(c.save(), c.translate(400, 1500), c.rotate(-0.5 + 0.36 * i), c.move_to(215, 0), c.line_to(250, -18), c.line_to(268, 16), c.line_to(310, -6), stroke(c, RED, 14), c.restore()) for i in range(5) if (t * 5 + i) % 2 < 1.5]
        tag(c, "OW." if o else "HOME SWEET HOME", 540 if not o else 400, 780, pop(t, a if o else t0 + 0.15), 130 if o else 84, WHITE if o else INK, RED if o else WHITE, -0.03); return
    bg(c, NIGHT, (0.18, 0.20, 0.34)); cam(c, z=1.03, shake=kick(t, m, 24), t=t); rrect(c, 60, 900, 960, 760, 40); fillstroke(c, STEEL, INK, 15); rrect(c, 110, 950, 860, 660, 20); fillstroke(c, (0.03, 0.05, 0.10), INK, 11); c.save(); rrect(c, 116, 956, 848, 648, 18); c.clip()
    c.move_to(540, 830); c.line_to(1130, 1680); c.line_to(-50, 1680); c.close_path(); c.set_source_rgb(0.14, 0.22, 0.34); c.fill(); rn = random.Random(int(t * 12)); [(c.rectangle(rn.uniform(110, 960), rn.uniform(950, 1600), 9, 4), c.set_source_rgba(0.8, 0.9, 1, rn.uniform(0.05, 0.3)), c.fill()) for _ in range(260)]
    [baby(c, x, 1580, 1.55 * max(pop(t, m + 0.08 * i), 0.03), t + i, "smug" if i else "bliss", arms="up") for i, x in enumerate((345, 735))]; c.rectangle(110, 950, 860, 660); c.set_source_rgba(*SONO, 0.26); c.fill(); y = 950 + (t * 420) % 660; c.rectangle(110, y, 860, 10); c.set_source_rgba(0.7, 0.95, 1, 0.5); c.fill(); c.restore(); tag(c, "STILL IN HERE!", 540, 790, pop(t, m), 108, INK, GOLD, -0.02); tag(c, "SCAN: 2 MORE BABIES", 540, 1760, pop(t, m + 0.3), 72, WHITE, RED)


def s_sisters(c, ck, lips, t):
    t0 = ck.scene_t[SISTERS][0]; a, m = at(ck, SISTERS, 0.46), at(ck, SISTERS, 0.74)
    if t < a: bg(c, (0.99, 0.93, 0.80), (0.90, 0.74, 0.50)); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 12), t=t); mum(c, 540, 1850, 3.5, t, "happy", ((-34, -84), (42, -84)), belly=1.0, who="b"); [(womb(c, 540 + d * 355, 1200, 0.72 * pop(t, t0 + 0.35 + 0.15 * d), t + d, "happy", "wave"), tag(c, "1 BABY", 540 + d * 355, 1370, pop(t, t0 + 0.55 + 0.15 * d), 60, INK, WHITE)) for d in (-1, 1)]; tag(c, "ALABAMA, 2023", 540, 790, pop(t, t0 + 0.1), 88, WHITE, BLUE, -0.02); return
    bg(c, (0.96, 0.90, 1.0), (0.78, 0.68, 0.88)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 22), t=t)
    for i, (x, T_, d) in enumerate(((290, a + 0.05, "19"), (790, m, "20"))):
        k = pop(t, T_); page(c, x, 1035, k, "DEC", d, RED if i == 0 else BLUE, (-0.04, 0.04)[i])
        if k > 0.03: rrect(c, x - 180, 1640, 360, 200, 20); fillstroke(c, (PINK, (0.72, 0.86, 1.0))[i], INK, 12); c.move_to(x - 180, 1690); [c.curve_to(x - 180 + 60 * j + 15, 1740, x - 180 + 60 * j + 45, 1740, x - 180 + 60 * (j + 1), 1690) for j in range(6)]; stroke(c, WHITE, 16); baby(c, x, 1640, 1.25 * k, t + i, "smug" if i else "bliss", arms="up")
    if t > m: confetti(c, t, 34); burst(c, 790, 1400, (t - m) / 0.5, 200, 460, 16, GOLD, 14)
    tag(c, "SISTERS", 540, 770, pop(t, a), 96, INK, GOLD, -0.02) if t < m else tag(c, "2 BIRTHDAYS!", 540, 770, pop(t, m), 108, WHITE, RED, -0.02)


def s_odds(c, ck, lips, t):
    t0 = ck.scene_t[ODDS][0]; m = at(ck, ODDS, 0.72); z = 1.03 + 0.05 * clamp((t - t0) / 3); bg(c, NIGHT, NIGHT, False); cam(c, z=z, shake=kick(t, m, 28), t=t); rn = random.Random(4)
    for i in range(17):
        for j in range(16):
            x, y = 40 + 62 * i + (31 if j % 2 else 0), 930 + 62 * j; u = clamp((t - t0) * 2.4 - (i + j) / 22); g = 0.32 + 0.10 * math.sin(t * 3 + rn.uniform(0, 7)); c.arc(x, y, 17 * u, 0, 7); c.set_source_rgba(0.62, 0.66, 0.90, g); c.fill()
    if t > m: k = pop(t, m, 0.35); [(c.save(), c.translate(540, 1390), c.rotate(i * math.pi / 7 + t * 0.5), c.move_to(0, 0), c.line_to(-70, -1100), c.line_to(70, -1100), c.close_path(), c.set_source_rgba(*GOLD, 0.20), c.fill(), c.restore()) for i in range(14)]; c.arc(540, 1390, 330 * k, 0, 7); fillstroke(c, GOLD, INK, 14); mum(c, 540, 1640, 2.05 * k, t, "happy", ((-58, -222), (58, -222)), who="b"); slam(c, "1 IN A MILLION", 540, 800, 110, t, m, -0.03)
    else: tag(c, "THE ODDS?", 540, 800, pop(t, t0 + 0.15), 110, INK, WHITE, -0.02); c.arc(540 + 330 * math.sin(t * 3), 1390 + 210 * math.cos(t * 2.3), 74, 0, 7); stroke(c, GOLD, 16)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.62); e = ck.times[END][1] + 0.35; bg(c, (0.90, 0.95, 0.88), (0.68, 0.78, 0.64)); cam(c, z=1.03, shake=kick(t, m, 8) + kick(t, e, 26), t=t)
    o = ease_out((t - e) / 0.25) if t > e else 0; rrect(c, 560, 1010, 440, 820, 14); fillstroke(c, INK, INK, 14); c.save(); c.rectangle(566, 1016, 428, 808); c.clip()
    if t > e: c.rectangle(560, 1010, 440, 820); c.set_source_rgb(1.0, 0.86, 0.88); c.fill(); [baby(c, x, y, s, t + i, "smug" if i % 2 else "bliss", arms="up") for i, (x, y, s) in enumerate(((680, 1420, 0.62), (880, 1420, 0.62), (780, 1620, 0.76), (670, 1820, 0.9), (890, 1820, 0.9)))]
    c.restore(); w = 440 * (1 - 0.86 * o); rrect(c, 560, 1010, w, 820, 14); fillstroke(c, WMB, INK, 14)
    if o < 0.4: text(c, "WOMB 2", 780, 1160, 84, WHITE); c.arc(940, 1450, 20, 0, 7); fillstroke(c, GOLD, INK, 8)
    knock = 1 if m < t < e and (t - m) % 0.34 < 0.12 else 0; character(c, "doc", 300, 1850, 3.0, "shocked" if t > e else "point" if t > m else "deadpan", t, 1, False, 0 if t > e else lips.level(t), 0.8 if t > e else 0)
    if t > e: tag(c, "HELLO!", 780, 880, pop(t, e), 130, WHITE, RED, 0.04); confetti(c, t, 30, 900)
    elif t > m: tag(c, "KNOCK KNOCK", 540, 800, pop(t, m), 104, INK, GOLD, -0.02); [(c.arc(540, 1330, 40 + 34 * i, -0.6, 0.6), stroke(c, INK, 10)) for i in range(3) if knock]
    else: tag(c, "DOCTOR'S CHECKLIST", 540, 800, pop(t, t0 + 0.15), 72, INK, WHITE, -0.02)


DRAW = [s_hook, s_two, s_tubes, s_flats, s_scan, s_sisters, s_odds, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"babypop": 0.5, "flipcal": 0.8, "tada": 1.2, "dundun": 1.1, "curtain": 0.5, "helloo": 0.7, "squish": 0.6, "merge": 0.9, "nopeb": 0.7, "doorbell": 1.1, "lightsw": 0.5, "stampy": 0.4, "ouchy": 0.6, "sonar": 1.5, "cakey": 1.0, "drumr": 1.4, "jackpot": 1.4, "knockk": 0.25, "partyb": 1.6}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; m = A(END, 0.62)
    ev = [(0.12, "babypop"), (A(HOOK, 0.34), "flipcal"), (A(HOOK, 0.80), "tada"), (S(TWO) + 0.15, "dundun"), (A(TWO, 0.80) - 0.3, "curtain"), (A(TWO, 0.80) + 0.1, "helloo"), (S(TUBES) + 0.1, "squish"), (A(TUBES, 0.44) + 0.3, "merge"), (A(TUBES, 0.80), "nopeb"), (S(FLATS) + 0.15, "doorbell"), (A(FLATS, 0.34), "lightsw"), (A(FLATS, 0.34) + 0.12, "babypop"), (A(FLATS, 0.76) + 0.2, "stampy"), (S(SCAN) + 0.15, "doorbell"), (A(SCAN, 0.36), "ouchy"), (A(SCAN, 0.72), "sonar"), (S(SISTERS) + 0.3, "babypop"), (A(SISTERS, 0.46), "cakey"), (A(SISTERS, 0.74), "tada"), (S(ODDS) + 0.2, "drumr"), (A(ODDS, 0.72), "jackpot"), (e, "partyb")]
    t = m
    while t < ck.times[END][1] + 0.05: ev.append((t, "knockk")); t += 0.34
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "babypop": return 0.20 * S(320 + 900 * np.minimum(t, 0.09) / 0.09) * np.exp(-t * 16) + 0.07 * S(1300 + 260 * np.sin(2 * np.pi * 9 * t)) * (t > 0.16) * np.exp(-np.maximum(0, t - 0.16) * 12) * end
    if kind == "flipcal": q = t % 0.05; return 0.15 * lo(2) * np.exp(-q * 90) * end
    if kind == "tada": return 0.055 * sum(S(f) for f in (392, 523, 659, 784)) * np.where(t < 0.13, np.exp(-t * 6), np.where(t < 0.17, 0, np.exp(-np.maximum(0, t - 0.17) * 3.2))) * end
    if kind == "dundun": return 0.16 * (S(98) + 0.5 * S(196)) * np.where(t < 0.3, np.exp(-t * 9), np.exp(-np.maximum(0, t - 0.32) * 4)) * end
    if kind == "curtain": return 0.13 * lo(4) * fade + 0.03 * S(500 + 900 * t / d) * fade
    if kind == "helloo": return 0.09 * (S(np.where(t < 0.28, 620, 470)) + 0.4 * S(np.where(t < 0.28, 1240, 940))) * np.where(t < 0.28, np.exp(-t * 6), np.exp(-(t - 0.28) * 6)) * end
    if kind == "squish": return 0.13 * lo(9) * fade * (0.5 + 0.5 * np.sin(2 * np.pi * 13 * t)) + 0.10 * S(200 + 260 * t / d) * fade
    if kind == "merge": return arp((523, 659, 784, 1047, 1319), 0.05, 0.06, 5) + 0.15 * S(150 * np.exp(-t * 6) + 60) * np.exp(-t * 10)
    if kind == "nopeb": return 0.10 * (S(155) + 0.5 * S(310) + 0.3 * S(465)) * ((t < 0.22) | (t > 0.3)) * end
    if kind == "doorbell": return 0.12 * (S(784) * np.exp(-t * 5) * (t < 0.42) + S(622) * (t >= 0.42) * np.exp(-np.maximum(0, t - 0.42) * 5)) * end
    if kind == "lightsw": return 0.20 * lo(2) * np.exp(-t * 130) + 0.03 * S(120) * np.exp(-t * 6)
    if kind == "stampy": return 0.22 * S(120) * np.exp(-t * 22) + 0.09 * lo(4) * np.exp(-t * 40)
    if kind == "ouchy": return 0.10 * np.sign(S(740 - 500 * t / d)) * 0.4 * np.exp(-t * 6) * end + 0.16 * S(90) * np.exp(-t * 12)
    if kind == "sonar": q = t % 0.7; return 0.13 * S(980) * np.exp(-q * 6) * end + 0.02 * lo(3) * fade
    if kind == "cakey": return arp((523, 523, 587, 523, 698, 659), 0.12, 0.06, 6)
    if kind == "drumr": q = t % 0.055; return 0.13 * lo(3) * np.exp(-q * 60) * (0.35 + 0.65 * t / d) * end
    if kind == "jackpot": q = t % 0.09; return 0.07 * S(1000 + 500 * (np.floor(t / 0.09) % 3)) * np.exp(-q * 14) * end + 0.14 * S(110) * np.exp(-t * 10)
    if kind == "knockk": return 0.24 * S(210) * np.exp(-t * 42) + 0.10 * lo(5) * np.exp(-t * 70)
    return arp((523, 659, 784, 1047, 784, 1047), 0.10, 0.06, 4) + 0.05 * S(560 + 420 * np.sin(2 * np.pi * 1.7 * t)) * fade
