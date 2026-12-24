"""149 "Heartbreak changes your heart": hand-animated Reel. A heart that balloons into an octopus pot, an octopus who moves in, and a very careful surprise party."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, ambulance, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.frozen import cake

# beats (briefs/149_heartbreak_octopus.json)
SHAPE, FLOOD, BALLOON, ATTACK, TRAP, NAME, HAPPY, EVENTS, WEEKS, CALL, GRANDMA = range(11)
SHOTS = [SHAPE, FLOOD, ATTACK, TRAP, HAPPY, EVENTS, WEEKS, CALL, GRANDMA]
HRED, HDARK, POT, POTD, SEA, SEAF, OCTO, OCTOD = (0.94, 0.33, 0.36), (0.74, 0.18, 0.24), (0.84, 0.54, 0.36), (0.62, 0.36, 0.22), (0.46, 0.76, 0.88), (0.92, 0.82, 0.60), (0.72, 0.50, 0.86), (0.54, 0.32, 0.70)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
H = [(10, -95), (95, -105), (100, -40), (104, -12), (84, 10), (62, 35), (52, 48), (40, 64), (28, 78), (18, 92), (8, 102), (0, 110)]
P = [(10, -92), (86, -104), (90, -52), (92, -24), (48, -24), (46, 4), (46, 34), (122, 44), (122, 100), (122, 152), (62, 172), (0, 172)]


# ------------------------------------------------------------------ cast
def shape(c, b, col=HRED, w=10):
    """Heart (b = 0) to octopus pot (b = 1)."""
    Q = [(p[0] + (q[0] - p[0]) * b, p[1] + (q[1] - p[1]) * b) for p, q in zip(H, P)]; c.move_to(0, -46)
    for i in range(0, 12, 3): c.curve_to(*Q[i], *Q[i + 1], *Q[i + 2])
    R = [(-x, y) for x, y in Q]
    for i in (9, 6, 3, 0): c.curve_to(*R[i + 1], *R[i], *(R[i - 1] if i else (0, -46)))
    c.close_path(); fillstroke(c, col, INK, w)


def hearty(c, x, y, s, t, b=0.0, mood="happy", beat=1.0, limbs=True, r=0.0, hat=False):
    """The heart with a face. b = ballooned. Its lower part stops beating when b > 0."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); p = math.exp(-((t * 1.5) % 1) * 7) * beat * (1 - 0.6 * b)
    if limbs:
        by = 100 + 62 * b; [(c.move_to(d * 26, by - 14), c.line_to(d * 32, by + 52), c.line_to(d * 52, by + 52)) for d in (-1, 1)]; up = mood in ("shock", "party"); [(c.move_to(d * 88, -46), c.line_to(d * 132, -76 if up else -10), c.line_to(d * 146, (-134 if up else 32) - 8 * math.sin(t * 12 + d) * up)) for d in (-1, 1)]; stroke(c, INK, 10)
    c.save(); c.scale(1 + 0.07 * p, 1 + 0.07 * p); shape(c, b); c.restore(); c.move_to(-66, -72); c.curve_to(-52, -86, -40, -86, -30, -80); stroke(c, (1, 0.72, 0.72), 11)
    fy = -34
    for d in (-1, 1):
        if mood in ("happy", "party"): c.arc(d * 30, fy, 12, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        elif mood == "dizzy": [(c.move_to(d * 30 - 9, fy - 9 * q), c.line_to(d * 30 + 9, fy + 9 * q)) for q in (-1, 1)]; stroke(c, INK, 6)
        elif mood == "sleep": c.arc(d * 30, fy - 4, 12, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
        else: c.arc(d * 30, fy, 17, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(d * 30, fy + (4 if mood == "sad" else 0), 8, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "sad": c.move_to(d * 14, fy - 28); c.line_to(d * 46, fy - 18); stroke(c, INK, 6); v = (t * 0.9 + 0.4 * (d > 0)) % 1; oval(c, d * 34, fy + 24 + 50 * v, 6, 10); c.set_source_rgba(0.45, 0.75, 0.98, 1 - v); c.fill()
    my = 2
    if mood in ("happy", "party", "sleep"): c.arc(0, my - 12, 16, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6)
    elif mood == "sad": c.arc(0, my + 10, 14, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 6)
    elif mood == "dizzy": c.move_to(-16, my); c.curve_to(-6, my - 12, 6, my + 12, 16, my); stroke(c, INK, 6)
    else: c.arc(0, my, 10, 0, 7); c.set_source_rgb(*INK); c.fill()
    if hat: c.save(); c.translate(40, -92); c.rotate(0.24); c.move_to(-34, 8); c.line_to(0, -78); c.line_to(34, 8); c.close_path(); fillstroke(c, GOLD, INK, 8); c.arc(0, -80, 13, 0, 7); fillstroke(c, BLUE, INK, 6); c.restore()
    c.restore()


def pot(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-52, -90); c.curve_to(-40, -50, -44, -30, -60, -6); c.curve_to(-130, 40, -128, 172, 0, 172); c.curve_to(128, 172, 130, 40, 60, -6); c.curve_to(44, -30, 40, -50, 52, -90); c.close_path(); fillstroke(c, POT, INK, 10); [(c.move_to(-100, 60 + 34 * i), c.curve_to(-40, 76 + 34 * i, 40, 76 + 34 * i, 100, 60 + 34 * i)) for i in range(2)]; stroke(c, POTD, 8); c.save(); c.translate(0, -90); c.scale(1, 0.26); c.arc(0, 0, 58, 0, 7); c.restore(); fillstroke(c, (0.36, 0.20, 0.14), INK, 9); c.restore()


def octopus(c, x, y, s, t, k=1.0, mood="happy", tents=True):
    """(x, y) = where the head meets the pot rim. k = how far out."""
    c.save(); c.translate(x, y); c.scale(s, s); up = 150 * k
    if tents:
        for i in range(6):
            d = -1 if i < 3 else 1; j = i % 3; w = 14 * math.sin(t * 3 + i); ex, ey = d * (92 + 38 * j), 40 - 62 * j + w
            for lw, col in ((36, INK), (21, OCTO)): c.move_to(d * 14, 6 - 0.35 * up); c.curve_to(d * 50, -60 * k, d * (70 + 30 * j), -40 * k - 30 * j, ex * k, ey * k); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.stroke()
    oval(c, 0, -up + 20, 80, 92); fillstroke(c, OCTO, INK, 9)
    for q in ((-40, -60, 9), (36, -66, 12), (8, -78, 7)): c.arc(q[0], q[1] - up + 48, q[2], 0, 7); c.set_source_rgb(*OCTOD); c.fill()
    for d in (-1, 1): c.arc(d * 28, -up + 28, 20, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 28, -up + 30, 9, 0, 7); c.set_source_rgb(*INK); c.fill(); oval(c, d * 54, -up + 58, 13, 8); c.set_source_rgba(*PINK, 0.7); c.fill()
    c.arc(0, -up + 56, 14, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 6); c.restore()


def ecg(c, x, y, w, t, col, flat=False):
    c.move_to(x, y); n = 90
    for i in range(n + 1): u = i / n; q = (u * 3 - t * 1.1) % 1; v = 0 if flat else (-70 * math.exp(-((q - 0.45) / 0.025) ** 2) + 34 * math.exp(-((q - 0.52) / 0.03) ** 2) - 16 * math.exp(-((q - 0.72) / 0.06) ** 2)); c.line_to(x + w * u, y + v)
    c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, col, 9)


def granny(c, x, y, s, t, pose="deadpan", face=1):
    character(c, "girl", x, y, s, pose, t, face, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b); G = (0.80, 0.80, 0.86); c.arc(-6, -246, 17, 0, 7); fillstroke(c, G, INK, 5); c.move_to(-28, -212); c.curve_to(-30, -246, 30, -246, 28, -212); c.curve_to(12, -230, -12, -230, -28, -212); c.close_path(); fillstroke(c, G, INK, 4.5)
    for d in (-1, 1): c.arc(d * 10 + 1, -211, 9.5, 0, 7); stroke(c, INK, 3)
    c.move_to(0, -150); c.line_to(-30, -78); c.line_to(30, -78); c.close_path(); fillstroke(c, (0.62, 0.48, 0.78), INK, 4); c.restore()


# ------------------------------------------------------------------ shots
def s_shape(c, ck, lips, t):
    d0, d1 = ck.times[SHAPE]; m = d0 + (d1 - d0) * 0.55; msg = 0.35; b = ease_back((t - m) / 0.45); bg(c, (1.0, 0.84, 0.84), (0.95, 0.66, 0.68)); cam(c, z=1.02 + 0.05 * clamp(t / 3), shake=kick(t, 0.03, 12) + kick(t, m, 28), t=t)
    for i in range(3): c.arc(560, 1290, 330 + 130 * i + 22 * math.exp(-((t * 1.5 - 0.12 * i) % 1) * 5), 0, 7); c.set_source_rgba(1, 1, 1, 0.28); c.set_line_width(26); c.stroke()
    hearty(c, 600, 1290 - 40 * b, 2.35, t, max(0, b), "shock" if t < m and t < 0.35 else "sad" if t < m else "dizzy", 1, True, 0.03 * math.sin(t * 2.2)); burst(c, 600, 1420, (t - m) / 0.45, 290, 480, 16, WHITE, 15)
    k = 1 if t < 0.1 else 1; c.save(); c.translate(190, 1010 + 6 * math.sin(t * 2)); c.rotate(-0.10); rrect(c, -120, -210, 240, 420, 34); fillstroke(c, (0.14, 0.14, 0.18), INK, 11); rrect(c, -100, -184, 200, 368, 20); fillstroke(c, WHITE, INK, 5); rrect(c, -84, -90, 168, 116, 22); fillstroke(c, (0.80, 0.88, 1.0), INK, 6); text(c, "IT'S", 0, -44, 44, INK); text(c, "OVER.", 0, 4, 48, RED); c.restore()
    tag(c, "REAL THING", 760, 840, ease_back((t - m - 0.35) / 0.3) if t > m + 0.35 else 0, 70, WHITE, RED, 0.05)


def s_flood(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(FLOOD)][0]; b0, b1 = ck.times[BALLOON]; m = b0 + (b1 - b0) * 0.62; u = t - t0; bg(c, (0.99, 0.90, 0.78), (0.99, 0.90, 0.78), False); cam(c, z=1.03 + 0.04 * ease_inout((t - b0) / 0.4), shake=4 * (0.6 < u and t < b0) + kick(t, m, 26), t=t); lv = 1960 - 420 * ease_inout((u - 0.6) / 1.8)
    for d in (-1, 1):                                                      # two taps
        x = 540 + d * 390; rrect(c, x - 46, 640, 92, 130, 10); fillstroke(c, (0.72, 0.76, 0.84), INK, 11); c.move_to(x, 770); c.curve_to(x, 850, x - d * 80, 830, x - d * 90, 900); stroke(c, INK, 66); c.move_to(x, 770); c.curve_to(x, 850, x - d * 80, 830, x - d * 90, 900); stroke(c, (0.72, 0.76, 0.84), 44)
        if u > 0.5: X = x - d * 92; c.rectangle(X - 26 + 4 * math.sin(t * 30), 905, 52, lv - 880); c.set_source_rgb(1.0, 0.70, 0.20); c.fill()
    b = ease_back((t - m) / 0.5) if t > m else 0; hearty(c, 540, 1240 - 40 * b + 10 * math.sin(t * 3), 2.15, t * (1.7 if t < m else 0.6), max(0, b), "shock" if t < m else "dizzy", 1.6, True, 0.05 * math.sin(t * 9) * (t < m))
    c.move_to(-300, lv); [c.line_to(q, lv + 16 * math.sin(q * 0.018 + t * 6)) for q in range(-300, 1420, 24)]; c.line_to(1420, 2400); c.line_to(-300, 2400); c.close_path(); c.set_source_rgba(1.0, 0.70, 0.20, 0.72); c.fill()
    tag(c, "STRESS HORMONES", 540, 1735, ease_back((u - 0.5) / 0.3) if u > 0.5 else 0, 78, INK, WHITE, -0.02)
    if t > b0 + 0.2: k = ease_back((t - b0 - 0.2) / 0.25); tag(c, "STUCK" if t < m else "BALLOONED", 780, 1010 if t < m else 850, k, 66, WHITE, RED, 0.06)


def s_attack(c, ck, lips, t):
    d0, d1 = ck.times[ATTACK]; t0 = ck.scene_t[SHOTS.index(ATTACK)][0]; m = d0 + (d1 - d0) * 0.80; bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); rrect(c, 330, 690, 690, 470, 34); fillstroke(c, (0.24, 0.28, 0.36), INK, 13); rrect(c, 364, 724, 622, 402, 18); fillstroke(c, (0.08, 0.16, 0.18), INK, 7)
    if t < m: c.save(); c.rectangle(370, 730, 610, 390); c.clip(); ecg(c, 370, 960, 612, t * 1.8, (0.95, 0.35, 0.32)); c.restore(); text(c, "HEART ATTACK?", 675, 818, 66, (1.0, 0.45, 0.42)) if (t * 3) % 1 < 0.7 else None
    else:
        text(c, "ARTERIES: CLEAR", 675, 818, 62, (0.45, 0.95, 0.60))
        for i in range(3): y = 890 + 74 * i; c.move_to(410, y); c.curve_to(560, y - 40, 780, y + 40, 940, y); stroke(c, (0.94, 0.42, 0.42), 34); c.move_to(410, y); c.curve_to(560, y - 40, 780, y + 40, 940, y); stroke(c, (1.0, 0.72, 0.70), 14); [(lambda v: (c.arc(410 + 530 * v, y - 24 * math.sin(2 * math.pi * v), 9, 0, 7), c.set_source_rgb(0.75, 0.10, 0.14), c.fill()))((t * 0.7 + j / 4 + i * 0.1) % 1) for j in range(4)]
    character(c, "doc", 215, 1810, 2.5, "point" if t < m else "shocked", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 430, 1600, 590, 90, 24); fillstroke(c, WHITE, INK, 11); [c.rectangle(x, 1690, 30, 120) or fillstroke(c, (0.7, 0.75, 0.82), INK, 8) for x in (470, 950)]; hearty(c, 725, 1470, 1.05, t * 1.4, 1.0, "dizzy", 1.2, False, 1.45)


def s_trap(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(TRAP)][0]; d0, d1 = ck.times[TRAP]; m = d0 + (d1 - d0) * 0.62; n0, n1 = ck.times[NAME]; o = n0 + 0.10; q = ease_inout((t - o + 0.15) / 0.4); bg(c, SEA, SEAF); cam(c, z=1.03, shake=kick(t, m, 14) + kick(t, o + 0.1, 16), t=t); r = random.Random(4)
    for i in range(16): v = (t * r.uniform(0.12, 0.28) + r.random()) % 1; c.arc(r.uniform(0, 1080) + 12 * math.sin(t * 2 + i), 1900 - 1300 * v, r.uniform(7, 20), 0, 7); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(5); c.stroke()
    for i in range(4): x = 70 + 310 * i; c.move_to(x, 1900); c.curve_to(x + 30 + 18 * math.sin(t * 1.6 + i), 1760, x - 30, 1680, x + 14 * math.sin(t * 1.6 + i), 1590); stroke(c, INK, 34); c.move_to(x, 1900); c.curve_to(x + 30 + 18 * math.sin(t * 1.6 + i), 1760, x - 30, 1680, x + 14 * math.sin(t * 1.6 + i), 1590); stroke(c, (0.34, 0.68, 0.46), 19)
    hx = 285 - 0 * q; hearty(c, hx, 1330, 1.75, t * 0.8, 1.0, "shock" if t > m else "dizzy", 1, False); tag(c, "HEART", 285, 1020, 1 if t > t0 + 0.2 else 0, 64, WHITE, RED, -0.04)
    k = ease_back((t - m) / 0.3) if t > m else 0
    if k > 0.02:
        text(c, "=", 540, 1400, 200, WHITE); c.save(); c.translate(800, 1330); SC(c, k)
        if t > o: w = ease_back((t - o) / 0.35); octopus(c, 0, -90 * 1.75 + 20, 1.55, t, w); pot(c, 0, 0, 1.75); [(c.save(), c.restore()) for _ in range(0)]; [(c.arc(d * 74, -150 + 5 * math.sin(t * 4 + d), 30, 0, 7), fillstroke(c, OCTO, INK, 8)) for d in (-1, 1)] if w > 0.7 else None
        else: pot(c, 0, 0, 1.75)
        c.restore()
        if t < o: tag(c, "OCTOPUS TRAP", 770, 1020, k, 58, INK, GOLD, 0.04)
    if t > o + 0.35: c.save(); c.translate(540, 752); SC(c, ease_back((t - o - 0.35) / 0.3)); rrect(c, -410, -92, 820, 184, 24); fillstroke(c, WHITE, INK, 12); text(c, "TAKOTSUBO", 0, -2, 104, RED); text(c, "JAPANESE FOR OCTOPUS POT", 0, 60, 46, INK); c.restore()


def confetti(c, t, n=40, y0=640):
    r = random.Random(8)
    for i in range(n): x, y = r.uniform(0, 1080), y0 + (r.uniform(0, 1250) + 300 * t) % 1280; c.save(); c.translate(x, y); c.rotate(t * 4 + i); c.rectangle(-11, -6, 22, 12); c.restore(); c.set_source_rgb(*(RED, GOLD, BLUE, PINK)[i % 4]); c.fill()


def s_happy(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HAPPY)][0]; d0, d1 = ck.times[HAPPY]; m = d0 + (d1 - d0) * 0.60; b = ease_back((t - m - 0.25) / 0.45) if t > m + 0.25 else 0; bg(c, (1.0, 0.92, 0.66), (0.98, 0.74, 0.48)); cam(c, z=1.03 + 0.05 * (t > m) * ease_out((t - m) / 0.3), shake=kick(t, m, 14) + kick(t, m + 0.25, 24), t=t)
    for i in range(12): a = i * math.pi / 6 + t * 0.35; c.move_to(CX, 1280); c.line_to(CX + 1800 * math.cos(a), 1280 + 1800 * math.sin(a)); c.line_to(CX + 1800 * math.cos(a + 0.26), 1280 + 1800 * math.sin(a + 0.26)); c.close_path(); c.set_source_rgba(1, 1, 1, 0.34); c.fill()
    confetti(c, t) if t > m else None; j = 60 * abs(math.sin((t - m) * 8)) * (m < t < m + 0.4); hearty(c, 540, 1270 - 30 * b - j, 2.5, t * 1.3, max(0, b), "sleep" if t < m else "party" if b < 0.5 else "dizzy", 1.4, True, 0.05 * math.sin(t * 5), t > m); tag(c, "TOO HAPPY", 540, 790, ease_back((t - m - 0.55) / 0.3) if t > m + 0.55 else 0, 100, WHITE, RED, -0.04)


def s_events(c, ck, lips, t):
    d0, d1 = ck.times[EVENTS]; T = [d0 + (d1 - d0) * f for f in (0.24, 0.50, 0.76)]; bg(c, (0.88, 0.84, 0.97), (0.88, 0.84, 0.97), False); cam(c, z=1.03, shake=sum(kick(t, x, 14, 0.2) for x in T), t=t)
    for i, (y, lab, col) in enumerate(((845, "WEDDING", (1.0, 0.84, 0.88)), (1215, "BIRTHDAY PARTY", (1.0, 0.93, 0.70)), (1585, "RUGBY WIN", (0.76, 0.92, 0.76)))):
        k = ease_back((t - T[i]) / 0.28) if t > T[i] else 0
        if k < 0.02: continue
        c.save(); c.translate(540, y); c.rotate(0.012 * (-1) ** i); SC(c, k); rrect(c, -460, -165, 920, 330, 34); fillstroke(c, col, INK, 12); c.save(); rrect(c, -460, -165, 920, 330, 34); c.clip(); text(c, lab, 0, -96, 54, INK)
        if i == 0: character(c, "boy", -330, 150, 0.95, "wave", t, 1, False); character(c, "girl", -170, 150, 0.95, "wave", t, -1, False); heart(c, -250, -10, 0.34); [(c.arc(d * 34 + 40, 60, 42, 0, 7), stroke(c, INK, 24), c.arc(d * 34 + 40, 60, 42, 0, 7), stroke(c, GOLD, 12)) for d in (-1, 1)]
        elif i == 1: cake(c, -290, 150, 0.70, t, "60"); [(c.move_to(20 + 90 * q, 150), c.curve_to(20 + 90 * q, 90, 40 + 90 * q, 60, 30 + 90 * q, 34), stroke(c, INK, 5), oval(c, 30 + 90 * q, -8 + 6 * math.sin(t * 3 + q), 34, 42), fillstroke(c, (RED, BLUE, PINK)[q + 1], INK, 8)) for q in (-1, 0, 1)]
        else: c.save(); c.translate(-250, 40); c.rotate(-0.5 + 0.2 * math.sin(t * 5)); oval(c, 0, 0, 104, 64); fillstroke(c, (0.80, 0.48, 0.28), INK, 10); c.move_to(-46, 0); c.line_to(46, 0); [(c.move_to(q, -14), c.line_to(q, 14)) for q in (-28, 0, 28)]; stroke(c, WHITE, 8); c.restore(); [(c.move_to(40 + d * 62, 146), c.line_to(40 + d * 62, -50)) for d in (-1, 1)]; c.move_to(-22, 60); c.line_to(102, 60); stroke(c, INK, 15)
        c.restore(); b = ease_back((t - T[i] - 0.22) / 0.35) if t > T[i] + 0.22 else 0; hearty(c, 320, -18, 0.86, t * 1.3 + i, max(0, b), "party" if b < 0.5 else "dizzy", 1.3, False, 0.06 * math.sin(t * 6 + i)); c.restore()


def s_weeks(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(WEEKS)][0]; d0, d1 = ck.times[WEEKS]; m = d0 + (d1 - d0) * 0.70; q = clamp((t - t0 - 0.2) / max(0.4, m - t0 - 0.2)); b = 1 - ease_back((q - 0.62) / 0.14); bg(c, (0.80, 0.93, 0.86), (0.58, 0.79, 0.68)); cam(c, z=1.03, shake=kick(t, m, 10), t=t)
    for i in range(4): x = 180 + 240 * i; on = q * 4 > i + 0.4; rrect(c, x - 96, 700, 192, 190, 18); fillstroke(c, WHITE, INK, 10); rrect(c, x - 96, 700, 192, 62, 18); fillstroke(c, RED, INK, 10); text(c, "WEEK", x, 748, 42, WHITE); text(c, str(i + 1), x, 868, 100, INK); (c.move_to(x - 46, 820), c.line_to(x - 12, 862), c.line_to(x + 60, 772), stroke(c, (0.20, 0.68, 0.36), 20)) if on else None
    hearty(c, 540, 1330, 2.35, t, max(0, b), "dizzy" if q < 0.62 else "happy", 1, True, 0.03 * math.sin(t * 2)); c.save(); c.translate(540 + 70 * 2.0, 1330 + 10); c.rotate(-0.6); [(rrect(c, -70, -22, 140, 44, 20), fillstroke(c, (0.98, 0.84, 0.64), INK, 8), rrect(c, -22, -22, 44, 44, 2), fillstroke(c, (0.92, 0.72, 0.50), INK, 6))]; c.restore(); (hearts(c, 540, 1130, t, 6, 330, 170) if t > m else None)


def s_call(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(CALL)][0]; d0, d1 = ck.times[CALL]; m = d0 + (d1 - d0) * 0.62; f = 0.5 + 0.5 * math.sin(t * 14); bg(c, (0.78, 0.86, 0.98), (0.56, 0.60, 0.70)); c.set_source_rgba(1, 0.2, 0.2, 0.10 * f * (t > m)); c.paint(); cam(c, z=1.03, shake=kick(t, m, 20), t=t)
    character(c, "doc", 250, 1700, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); k = ease_back((t - t0 - 0.3) / 0.3) if t > t0 + 0.3 else 0; c.save(); c.translate(710, 862); c.rotate(0.02); SC(c, k); rrect(c, -280, -170, 560, 340, 26); fillstroke(c, WHITE, INK, 12); text(c, "CHEST PAIN?", 0, -72, 76, RED); text(c, "DON'T GUESS.", 0, 22, 64, INK); text(c, "CALL.", 0, 126, 92, RED if t > m else (0.75, 0.75, 0.78)); c.restore()
    if t > m: ambulance(c, 1500 - 740 * ease_out((t - m) / 0.6), t, 0, 0)


def s_grandma(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(GRANDMA)][0]; d0, d1 = ck.times[GRANDMA]; m = d0 + (d1 - d0) * 0.55; bg(c, (1.0, 0.90, 0.78), (0.86, 0.66, 0.52)); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, m, 10), t=t)
    for i in range(5): c.save(); c.translate(100 + 220 * i, 690); c.rotate(0.12 * math.sin(t * 2 + i)); c.move_to(-60, 0); c.line_to(60, 0); c.line_to(0, 96); c.close_path(); fillstroke(c, (RED, BLUE, GOLD, PINK, OCTO)[i], INK, 8); c.restore()
    up = ease_back((t - m) / 0.35) if t > m else 0; lift = 330 * up
    for x, kd in ((640, "boy"), (930, "girl")): character(c, kd, x, 2010 - 0.35 * lift, 2.0, "shrug", t, -1, t % 2.7 < 0.1)
    octopus(c, 785, 1640 - 0.45 * lift, 1.05, t, 0.6, tents=False); c.save(); c.translate(785, 1640 - 0.45 * lift - 0.6 * 150 * 1.05 - 60); c.move_to(-34, 8); c.line_to(0, -80); c.line_to(34, 8); c.close_path(); fillstroke(c, GOLD, INK, 8); c.restore()
    rrect(c, 520, 1560, 620, 330, 56); fillstroke(c, (0.40, 0.68, 0.70), INK, 13); rrect(c, 480, 1640, 110, 250, 46); fillstroke(c, (0.32, 0.56, 0.60), INK, 13)
    granny(c, 230, 1800, 2.4, t, "deadpan" if t < m + 0.2 else "wave", 1); c.move_to(110, 1800); c.line_to(110, 1520); c.curve_to(110, 1470, 160, 1470, 160, 1510); stroke(c, INK, 16)
    if up > 0.02: c.save(); c.translate(560, 965); c.rotate(-0.02); SC(c, up); rrect(c, -430, -120, 860, 240, 22); fillstroke(c, WHITE, INK, 12); text(c, "SURPRISE PARTY", 0, -22, 84, RED); text(c, "IN 3 MINUTES. IS THAT OK?", 0, 70, 56, INK); c.restore()


DRAW = [s_shape, s_flood, s_attack, s_trap, s_happy, s_events, s_weeks, s_call, s_grandma]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"msg": 0.4, "inflate": 0.6, "pour": 1.6, "monitor": 1.3, "okd": 0.5, "octo": 0.5, "party": 0.7, "deflate": 0.8, "siren2": 1.3, "soft": 0.5, "thumpb": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "msg"), (F(SHAPE, 0.55), "inflate"), (S(FLOOD) + 0.5, "pour"), (F(BALLOON, 0.62), "inflate"), (S(ATTACK) + 0.2, "monitor"), (F(ATTACK, 0.80), "okd"), (F(TRAP, 0.62), "pop"), (at(NAME, 0.12), "octo"), (F(HAPPY, 0.60), "party"), (F(HAPPY, 0.60) + 0.3, "inflate"), (S(WEEKS) + 0.3, "deflate"), (F(CALL, 0.62), "siren2"), (F(GRANDMA, 0.55), "soft")]
    ev += [(F(EVENTS, f), "pop") for f in (0.24, 0.50, 0.76)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "msg": return 0.10 * S(np.where(t < 0.12, 1175, 880)) * np.exp(-(t % 0.12) * 12) * np.exp(-t * 4)
    if kind == "inflate": return 0.11 * S(170 + 420 * (t / d) ** 1.5 + 16 * S(17)) * fade + 0.03 * lo(3) * fade
    if kind == "pour": return 0.07 * lo(4) * fade * (0.7 + 0.3 * S(11)) + 0.03 * S(260 + 200 * t / d) * fade
    if kind == "monitor": return 0.08 * S(988) * ((t % 0.42) < 0.09) * np.minimum(1, (d - t) * 10)
    if kind == "okd": return 0.08 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 8) for i, f in enumerate((784, 1047)))
    if kind == "octo": return 0.13 * S(300 + 500 * np.sin(np.pi * t / d) + 30 * S(13)) * fade
    if kind == "party": return 0.06 * np.sign(S(440 + 10 * S(24))) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 8)
    if kind == "deflate": return 0.09 * S(560 - 340 * t / d + 14 * S(19)) * fade + 0.03 * lo(3) * fade
    if kind == "siren2": return 0.045 * S(760 + 210 * S(1.6)) * fade
    if kind == "soft": return 0.07 * (S(659) + 0.6 * S(988)) * np.exp(-t * 7)
    return 0.25 * S(60) * np.exp(-t * 12)
