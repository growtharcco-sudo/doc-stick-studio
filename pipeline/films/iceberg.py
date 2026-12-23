"""137 "Moon before the clitoris": hand-animated Reel. A moon landing, a dive under an iceberg, a deleted page. Nothing anatomical is drawn: the iceberg stands in."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.allergy import ball

# beats (briefs/137_moon_before_clitoris.json)
MOON, WRONG, TINY, BERG, NINETY, TEN, CRAZY, DREW, DELETE, BACK, FAR, FIRST = range(12)
SHOTS = [MOON, TINY, CRAZY, BACK, FAR]
SPACE, DUST, SKY, SEA, DEEP, WOOD, DWOOD = (0.06, 0.06, 0.15), (0.74, 0.74, 0.79), (0.72, 0.87, 0.96), (0.20, 0.52, 0.74), (0.03, 0.12, 0.30), (0.62, 0.40, 0.26), (0.42, 0.26, 0.17)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


def _berg():
    r = random.Random(4); m = T.Mesh(); n = 11
    L = [(-0.62, 0.02), (-0.40, 0.13), (-0.16, 0.25), (0.04, 0.34), (0.22, 0.66), (0.62, 1.02), (1.15, 1.18), (1.70, 1.02), (2.25, 0.70), (2.75, 0.34), (3.05, 0.03)]
    R = [[(q * r.uniform(0.80, 1.18) * math.cos(2 * math.pi * (i + 0.5 * (j % 2)) / n), y + r.uniform(-0.05, 0.05) * (0 < j < 10), q * r.uniform(0.80, 1.18) * math.sin(2 * math.pi * (i + 0.5 * (j % 2)) / n)) for i in range(n)] for j, (y, q) in enumerate(L)]
    for j in range(len(R) - 1):
        for i in range(n):
            k = (i + 1) % n; a, b, d, e = R[j][i], R[j][k], R[j + 1][k], R[j + 1][i]; mid = (0, (L[j][0] + L[j + 1][0]) / 2, 0); col = (0.95, 0.98, 1.0) if j < 3 else (0.66, 0.88, 0.97)
            tris = ((a, b, e), (b, d, e)) if j % 2 == 0 else ((a, b, d), (a, d, e))
            for p in tris: m.add([p[0], p[1], p[2], p[2]], tuple(v * r.uniform(0.94, 1.0) for v in col), mid)
    return m


ICE, EARTH = _berg(), ball(1.0, (0.30, 0.58, 0.88), nu=32, nv=18)
_s = random.Random(2); STARS = [(_s.uniform(-500, 1600), _s.uniform(-300, 1900), _s.uniform(1.5, 5), _s.uniform(0, 6)) for _ in range(150)]


def stars(c, t):
    for x, y, r, p in STARS: c.arc(x, y, r * (0.75 + 0.25 * math.sin(t * 3 + p)), 0, 7); c.set_source_rgba(1, 1, 0.92, 0.85); c.fill()


def earth(c, x, y, s, t):
    T.draw(c, EARTH, x, y, s, T.rot(0.3, 0.2), outline=max(6, s * 0.08)); c.save(); c.arc(x, y, s * 0.97, 0, 7); c.clip(); c.translate(x - 0.25 * s * math.sin(t * 0.3), y)
    for px, py, rx, ry in ((-0.45, -0.35, 0.42, 0.28), (-0.25, 0.35, 0.22, 0.36), (0.45, -0.10, 0.30, 0.46), (0.30, 0.65, 0.30, 0.13)): c.save(); c.translate(px * s, py * s); c.rotate(0.3); c.scale(rx * s, ry * s); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(0.42, 0.72, 0.38); c.fill()
    c.restore()


def moon_ground(c, y, craters=True):
    c.move_to(-900, 2600); c.line_to(-900, y + 60); c.curve_to(-200, y - 46, 1200, y - 46, 2000, y + 60); c.line_to(2000, 2600); c.close_path(); fillstroke(c, DUST, INK, 11)
    for x, yy, r in ((130, 90, 70), (420, 190, 46), (930, 130, 84), (700, 280, 60), (240, 330, 90), (1010, 340, 50)): c.save(); c.translate(x, y + yy); c.scale(r, r * 0.34); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(0.62, 0.62, 0.68); c.fill_preserve(); c.set_source_rgba(*INK, 0.55); c.set_line_width(6); c.stroke()


def flag(c, x, y, t, k=1.0, h=430, lab="1969"):
    c.move_to(x, y); c.line_to(x, y - h * k); stroke(c, INK, 18); c.move_to(x, y); c.line_to(x, y - h * k); stroke(c, (0.80, 0.82, 0.86), 8)
    if k > 0.6:
        w = lambda q: 9 * math.sin(q * 5 - t * 6); T0 = y - h * k; c.move_to(x, T0); [c.line_to(x + 250 * i / 10, T0 + w(i / 10)) for i in range(1, 11)]; [c.line_to(x + 250 * i / 10, T0 + 150 + w(i / 10)) for i in range(10, -1, -1)]; c.close_path(); fillstroke(c, RED, INK, 9); text(c, lab, x + 126, T0 + 104 + w(0.5), 84, WHITE)


def astronaut(c, x, y, s, t, pose, lips=None, kind="doc", face=1):
    character(c, kind, x, y, s, pose, t, face, t % 3.4 < 0.1, lips.level(t) if lips and pose != "shocked" else 0)
    hx, hy = x, y - 206 * s; rrect(c, x - 22 * s - (30 * s if face > 0 else -30 * s) , y - 166 * s, 26 * s, 62 * s, 8 * s); fillstroke(c, WHITE, INK, 4 * s)
    c.arc(hx, hy, 45 * s, 0, 7); c.set_source_rgba(0.75, 0.90, 1, 0.20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9 * s); c.stroke_preserve(); c.set_source_rgb(0.96, 0.97, 1); c.set_line_width(4.5 * s); c.stroke()
    c.arc(hx, hy, 36 * s, -2.6, -1.9); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def lander(c, x, y, s, fire, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    if fire > 0:
        for col, k in (((0.96, 0.45, 0.16), 1), ((1, 0.85, 0.35), 0.55)): h = 190 * k * fire * (1 + 0.15 * math.sin(t * 40)); c.move_to(-42 * k, -70); c.line_to(42 * k, -70); c.line_to(0, -70 + h); c.close_path(); c.set_source_rgb(*col); c.fill()
    for d in (-1, 1): c.move_to(d * 70, -130); c.line_to(d * 150, -6); stroke(c, INK, 20); c.move_to(d * 70, -130); c.line_to(d * 150, -6); stroke(c, GOLD, 9); c.move_to(d * 115, 0); c.line_to(d * 185, 0); stroke(c, INK, 20)
    c.move_to(-50, -90); c.line_to(50, -90); c.line_to(66, -58); c.line_to(-66, -58); c.close_path(); fillstroke(c, (0.4, 0.4, 0.45), INK, 7); rrect(c, -120, -190, 240, 104, 18); fillstroke(c, GOLD, INK, 9)
    c.move_to(-86, -190); c.line_to(-104, -270); c.line_to(-60, -340); c.line_to(60, -340); c.line_to(104, -270); c.line_to(86, -190); c.close_path(); fillstroke(c, (0.86, 0.88, 0.92), INK, 9); c.arc(0, -262, 30, 0, 7); fillstroke(c, (0.45, 0.75, 0.92), INK, 8); c.move_to(50, -340); c.line_to(78, -400); stroke(c, INK, 9); c.arc(80, -408, 12, 0, 7); fillstroke(c, RED, INK, 6); c.restore()


def speech(c, x, y, s, k, tail, size=62, col=INK):
    if k <= 0: return
    c.save(); c.translate(x, y); SC(c, k); w = text_w(c, s, size) + 70; c.move_to(tail[0] * 0.25 - 20, 34); c.line_to(tail[0], tail[1]); c.line_to(tail[0] * 0.25 + 30, 34); c.close_path(); fillstroke(c, WHITE, INK, 9); rrect(c, -w / 2, -58, w, 116, 38); fillstroke(c, WHITE, INK, 9); c.move_to(tail[0] * 0.25 - 14, 44); c.line_to(tail[0] * 0.25 + 24, 44); c.set_source_rgb(1, 1, 1); c.set_line_width(24); c.stroke(); text(c, s, 0, size * 0.36, size, col); c.restore()


# ------------------------------------------------------------------ shots
def s_moon(c, ck, lips, t):
    w0 = ck.at([WRONG, 0]); land = 0.55; q = ease_inout((t - w0) / 0.6); bg(c, SPACE, SPACE, False); cam(c, z=1.02 + 0.10 * q, y=CY - 40 * q, shake=kick(t, land, 26) + 5 * (t < land), t=t); stars(c, t); earth(c, 250, 800, 108, t); moon_ground(c, 1340)
    y = 1590 - 260 * (1 - ease_out((t + 0.25) / (land + 0.25))); lander(c, 860, y, 1.15, clamp((land + 0.1 - t) / 0.2), t); puff(c, 860, 1600, (t - land) / 0.7, 1.7, 11, 3)
    k = ease_back((t - land - 0.05) / 0.3) if t > land + 0.05 else 0
    if k > 0: flag(c, 545, 1700, t, k)
    astronaut(c, 330, 1700 - 26 * abs(math.sin(t * 4)) * (t < w0), 2.0, t, "point" if t < w0 else "shrug", None if False else lips) if t > land - 0.1 else None
    speech(c, 660, 850, "FOUND IT YET?", ease_back((t - w0 - 0.15) / 0.25) if t > w0 + 0.15 else 0, (-235, -10), 58); speech(c, 330, 1130, "NOPE.", ease_back((t - w0 - 1.35) / 0.25) if t > w0 + 1.35 else 0, (0, 110), 62, RED)


WL = 1180                                                                  # waterline


def sub(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 2)); c.scale(s, s); g = cairo.LinearGradient(130, 0, 640, 60); g.add_color_stop_rgba(0, 1, 0.97, 0.70, 0.55); g.add_color_stop_rgba(1, 1, 0.97, 0.70, 0); c.move_to(140, 10); c.line_to(660, -160); c.line_to(660, 230); c.close_path(); c.set_source(g); c.fill()
    c.save(); c.translate(-172, 0); c.scale(max(0.2, abs(math.cos(t * 22))), 1); c.rectangle(-9, -58, 18, 116); c.restore(); fillstroke(c, (0.5, 0.5, 0.55), INK, 6); rrect(c, -40, -150, 90, 80, 14); fillstroke(c, GOLD, INK, 8); c.move_to(20, -150); c.line_to(20, -200); c.line_to(56, -200); stroke(c, INK, 15)
    c.save(); c.scale(1.65, 1); c.arc(0, 0, 96, 0, 7); c.restore(); fillstroke(c, GOLD, INK, 10); c.arc(46, -4, 62, 0, 7); fillstroke(c, (0.80, 0.93, 1.0), INK, 9); c.save(); c.arc(46, -4, 57, 0, 7); c.clip(); character(c, "doc", 46, 262, 1.27, "deadpan", t, 1, t % 3.1 < 0.1, 0); c.restore(); c.arc(140, 10, 16, 0, 7); fillstroke(c, WHITE, INK, 6); c.restore()


def s_berg(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(TINY)]; b0, n0, m0 = ck.at([BERG, 0]), ck.at([NINETY, 0]), ck.at([TEN, 0]); d = ease_inout((t - b0 + 0.25) / 1.0); u = t - t0
    c.set_source_rgb(*SKY); c.rectangle(-900, -900, 3000, 4200); c.fill(); cy = 719 + 563 * d + 120 * math.sin(math.pi * d) * d; z = 1.28 - 0.42 * d; c.translate(CX + kick(t, b0 + 0.6, 24) * math.sin(t * 97), CY); c.scale(z, z); c.translate(-(CX + 25 - 60 * (1 - d)), -cy)
    c.arc(880, 800, 72, 0, 7); fillstroke(c, GOLD, INK, 8)
    for i in range(3): x = (i * 470 + t * 26) % 1700 - 300; [c.arc(x + a, 790 + 60 * i + b, r, 0, 7) or c.set_source_rgba(1, 1, 1, 0.85) or c.fill() for a, b, r in ((-52, 8, 34), (0, -8, 48), (54, 8, 36))]
    g = cairo.LinearGradient(0, WL, 0, WL + 1650); g.add_color_stop_rgb(0, *SEA); g.add_color_stop_rgb(1, *DEEP); c.rectangle(-900, WL, 3000, 3000); c.set_source(g); c.fill()
    for i in range(5): x = 60 + 240 * i + 40 * math.sin(t * 0.8 + i); c.move_to(x, WL); c.line_to(x + 90, WL); c.line_to(x - 60, WL + 1200); c.line_to(x - 260, WL + 1200); c.close_path(); c.set_source_rgba(1, 1, 1, 0.05); c.fill()
    r = random.Random(6)
    for i in range(26): q = (t * r.uniform(0.10, 0.28) + r.random()) % 1; c.arc(r.uniform(-60, 1140) + 12 * math.sin(t * 3 + i), WL + 1500 * (1 - q), r.uniform(5, 15), 0, 7); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); c.stroke()
    bob = 8 * math.sin(t * 1.6); bx = 610; T.draw(c, ICE, bx, WL + bob, 335, T.rot(-0.04, 0.25 * t, 0.015 * math.sin(t)), persp=14, outline=16)
    c.save(); c.rectangle(-900, WL, 3000, 3000); c.clip(); c.rectangle(-900, WL, 3000, 3000); c.set_source_rgba(0.12, 0.42, 0.66, 0.20 + 0.78 * (1 - clamp(d * 1.6))); c.fill(); c.restore()
    c.move_to(-900, WL + 34)
    for x in range(-900, 2100, 30): c.line_to(x, WL + 9 * math.sin(x * 0.02 + t * 3))
    c.line_to(2100, WL + 34); c.close_path(); c.set_source_rgba(0.85, 0.96, 1, 0.85); c.fill()
    c.move_to(bx, WL - 190 + bob); c.line_to(bx, WL - 268 + bob); stroke(c, INK, 13); rrect(c, bx - 138, WL - 340 + bob, 276, 84, 12); fillstroke(c, WHITE, INK, 8); text(c, "CLITORIS", bx, WL - 280 + bob, 58, RED)
    if d < 0.98:                                                           # explorers, unimpressed
        x, y = 285, WL + 26 + 9 * math.sin(t * 2.2); character(c, "boy", x - 10, y - 20, 1.15, "think" if t < b0 else "shocked", t, 1, t % 2.6 < 0.1); c.move_to(x - 150, y - 56); c.line_to(x + 160, y - 56); c.curve_to(x + 130, y + 26, x - 110, y + 26, x - 150, y - 56); c.close_path(); fillstroke(c, WOOD, INK, 9); k = ease_back((u - 0.5) / 0.25) if u > 0.5 else 0; speech(c, x - 12, WL - 385, "THAT'S IT?", k, (-20, 100), 46)
    if d > 0.02: k = ease_out((t - b0) / 1.5); sub(c, 170 - 420 * (1 - k) + 14 * math.sin(t * 1.3), WL + 900 - 330 * (1 - k) + 24 * math.sin(t * 1.7), 0.80, t)
    if t > n0 + 0.1:
        k = ease_back((t - n0 - 0.1) / 0.3); n = int(90 * ease_out((t - n0 - 0.1) / 0.8)); c.save(); c.translate(bx + 10, WL + 420); SC(c, k); text(c, f"{n}%", 0, 0, 210, INK, outline=26); text(c, "HIDDEN", 0, 92, 84, RED, outline=20); c.restore()
    if t > m0:                                                             # ruler
        k = ease_out((t - m0) / 0.5); x = 1010; y0, y1 = WL - 190, WL + 1000; ye = y0 + (y1 - y0) * k; rrect(c, x - 34, y0, 80, ye - y0, 8); fillstroke(c, (1, 0.84, 0.36), INK, 9)
        for i in range(1, 11): yy = y0 + (y1 - y0) * i / 10; yy < ye - 6 and (c.move_to(x - 34, yy), c.line_to(x + (10 if i % 5 else 30), yy), stroke(c, INK, 6))
        p = ease_back((t - m0 - 0.55) / 0.3) if t > m0 + 0.55 else 0; c.save(); c.translate(800, WL + 1010); c.rotate(-0.05); SC(c, p); rrect(c, -190, -74, 380, 148, 20); fillstroke(c, GOLD, INK, 11); text(c, "10 CM", 0, 42, 116, INK); c.restore()


def sketch(c, k, w=9, col=(0.22, 0.24, 0.40)):
    """The full iceberg, drawn in ink, k = how much is drawn."""
    P = [(-30, -150), (4, -196), (36, -148), (62, -92), (128, -30), (150, 60), (112, 150), (50, 214), (0, 236), (-60, 206), (-122, 140), (-148, 50), (-118, -40), (-60, -94), (-30, -150)]; n = k * (len(P) - 1)
    c.move_to(*P[0])
    for i in range(1, len(P)):
        if i <= n: c.line_to(*P[i])
        else: f = n - (i - 1); f > 0 and c.line_to(P[i - 1][0] + (P[i][0] - P[i - 1][0]) * f, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * f); break
    c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, col, w)
    if k > 0.99:
        for a, b in (((4, -196), (10, -70)), ((10, -70), (62, -92)), ((10, -70), (-20, 70)), ((-20, 70), (150, 60)), ((-20, 70), (0, 236)), ((-20, 70), (-118, -40))): c.move_to(*a); c.line_to(*b)
        stroke(c, col, w * 0.55); c.move_to(-190, -92); [c.line_to(x, -92 + 6 * math.sin(x * 0.09)) for x in range(-185, 195, 10)]; stroke(c, BLUE, w * 0.7)


def s_book(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(CRAZY)]; w0, x0 = ck.at([DREW, 0]), ck.at([DELETE, 0]); hit = ck.times[DELETE][1] - 0.50; night = ease_inout((t - x0 + 0.1) / 0.3); bg(c, tuple(a + (b - a) * night for a, b in zip((0.80, 0.66, 0.46), (0.52, 0.56, 0.66))), DWOOD, False); cam(c, z=1.0 + 0.10 * ease_inout((t - w0) / 1.0) * (1 - night) + 0.04 * night, y=CY + 30, shake=kick(t, hit, 28) + 5 * (x0 + 0.9 < t < hit), t=t)
    for sy in (690, 960):                                                  # shelves
        r = random.Random(sy); x = -60
        while x < 1140: w, h = r.uniform(34, 66), r.uniform(130, 200); c.rectangle(x, sy + 210 - h, w, h); fillstroke(c, r.choice([(0.55, 0.22, 0.20), (0.22, 0.36, 0.46), (0.36, 0.44, 0.26), (0.68, 0.52, 0.24)]), INK, 5); x += w + 3
        c.rectangle(-300, sy + 210, 1700, 26); fillstroke(c, WOOD, INK, 7)
    rrect(c, -100, 1660, 1300, 60, 10); fillstroke(c, WOOD, INK, 10); op = ease_back((t - t0 - 0.35) / 0.45) if t > t0 + 0.35 else 0; op = min(op, 1.03); bx, by = 620, 1375
    c.save(); c.translate(bx, by); rrect(c, -10 - 385 * op, -290, 395 + 385 * op - 10, 590, 18); fillstroke(c, (0.50, 0.18, 0.16), INK, 11)
    if op > 0.1: rrect(c, -372 * op, -268, 372 * op, 546, 8); fillstroke(c, PAPER, INK, 7)
    rrect(c, 0, -268, 362, 546, 8); fillstroke(c, PAPER, INK, 7)
    if op < 0.6: rrect(c, 0, -280, 374, 570, 12); fillstroke(c, (0.50, 0.18, 0.16), INK, 8); text(c, "ANATOMY", 187, -20, 66, GOLD)
    else:
        for i in range(8): c.move_to(-330 * op, -200 + 52 * i); c.line_to(-330 * op + (270 if i % 3 else 210), -200 + 52 * i)
        stroke(c, (0.70, 0.66, 0.58), 9); er = clamp((t - x0 - 0.9) / max(0.2, hit - x0 - 1.0)); c.save(); c.rectangle(4, -262 + 540 * er, 354, 540 * (1 - er)); c.clip(); c.translate(181, 10); sketch(c, clamp((t - w0 - 0.1) / 1.1), 11); c.restore()
        if er > 0: c.save(); c.rectangle(4, -262, 354, 540 * er); c.clip(); c.translate(181, 10); sketch(c, 1.0, 11, (0.90, 0.87, 0.80)); c.restore()
        if x0 + 0.45 < t < hit + 0.5:                                      # the eraser
            y = -262 + 540 * er; ex = 181 + 130 * math.sin(t * 34) * (er > 0); c.save(); c.translate(ex, y); c.rotate(-0.35); rrect(c, -78, -44, 156, 88, 16); fillstroke(c, PINK, INK, 9); c.rectangle(-78, -44, 62, 88); fillstroke(c, BLUE, INK, 8); c.restore()
            for i in range(7): q = (t * 3 + i * 0.3) % 1; er > 0 and (c.arc(ex + 70 * math.cos(i * 2.1) * q, y + 40 + 90 * q, 7, 0, 7), c.set_source_rgba(*PINK, 1 - q), c.fill())
    c.restore()
    if t > w0 - 0.05 and op > 0.6:
        lab = "1844" if t < x0 else "1940s"; k = ease_back((t - (w0 if t < x0 else x0)) / 0.3); c.save(); c.translate(270, 1040); c.rotate(-0.06); SC(c, k); rrect(c, -190, -76, 380, 152, 18); fillstroke(c, GOLD, INK, 11); text(c, lab, 0, 42, 124 if len(lab) < 5 else 108, INK); c.restore()
    doc(c, 150, 1.62, "shocked" if t > hit else "point" if t > w0 else "deadpan", t, lips, y=1800); slam(c, "DELETED", 715, 1330, 104, t, hit, r=-0.14)


def s_back(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(BACK)]; u = t - t0; hit = ck.times[BACK][1] - 0.45; bg(c, (0.60, 0.74, 0.74), (0.46, 0.60, 0.61), False); cam(c, z=1 + 0.06 * ease_inout(u / 3), shake=kick(t, hit, 24), t=t); rx, ry, R = 600, 1240, 372; G = (0.35, 0.95, 0.55)
    c.arc(rx, ry, R + 34, 0, 7); fillstroke(c, (0.55, 0.58, 0.62), INK, 13); c.arc(rx, ry, R, 0, 7); fillstroke(c, (0.03, 0.16, 0.12), INK, 9)
    for q in (0.33, 0.66): c.arc(rx, ry, R * q, 0, 7); c.set_source_rgba(*G, 0.35); c.set_line_width(4); c.stroke()
    c.move_to(rx - R, ry); c.line_to(rx + R, ry); c.move_to(rx, ry - R); c.line_to(rx, ry + R); c.set_source_rgba(*G, 0.30); c.set_line_width(4); c.stroke(); a = -math.pi / 2 + u * 3.4
    c.save(); c.arc(rx, ry, R - 5, 0, 7); c.clip()
    for i in range(24): c.move_to(rx, ry); c.arc(rx, ry, R, a - 0.05 * (i + 1), a - 0.05 * i); c.close_path(); c.set_source_rgba(*G, 0.45 * (1 - i / 24)); c.fill()
    k = clamp((u - 0.6) / max(0.5, hit - t0 - 0.9)); c.translate(rx, ry - 26); c.scale(1.28, 1.28); sketch(c, k, 13, G if t < hit else WHITE); c.restore()
    if t > hit: burst(c, rx, ry, (t - hit) / 0.5, 390, 560, 18, GOLD, 13)
    k2 = ease_back((u - 0.15) / 0.3) if u > 0.15 else 0; c.save(); c.translate(255, 860); c.rotate(-0.06); SC(c, k2); rrect(c, -165, -74, 330, 148, 18); fillstroke(c, GOLD, INK, 11); text(c, "1998", 0, 43, 120, INK); c.restore()
    doc(c, 150, 1.75, "point", t, lips, y=1810); rrect(c, 330, 1700, 690, 96, 16); fillstroke(c, WHITE, INK, 9); text(c, "DR. HELEN O'CONNELL", 675, 1766, 56, INK); slam(c, "FOUND", rx + 90, ry + 215, 140, t, hit, r=-0.09, col=(0.16, 0.52, 0.28))


def s_far(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(FAR)]; f0 = ck.at([FIRST, 0]); u = t - t0; hit = ck.times[FIRST][1] - 0.15; q = ease_inout((t - f0 + 0.2) / 0.6); bg(c, SPACE, SPACE, False); cam(c, z=1 + 0.10 * q, y=CY + 90 * q, shake=kick(t, hit, 26), t=t); stars(c, t); earth(c, 215, 880, 125, t); moon_ground(c, 1380)
    k = ease_inout(u / 2.1); x1, y1, x2, y2 = 340, 960, 770, 1400; n = 15                          # the distance
    for i in range(n):
        if i / n < k: p = i / (n - 1); c.arc(x1 + (x2 - x1) * p, y1 + (y2 - y1) * p - 70 * math.sin(math.pi * p), 10, 0, 7); c.set_source_rgb(*GOLD); c.fill()
    if t < f0 + 0.1 or True: a = 1 - q * 0; c.save(); c.translate(700, 940); rrect(c, -285, -62, 570, 124, 18); fillstroke(c, (0.07, 0.07, 0.13), WHITE, 7); text(c, f"{int(384000 * k):,} KM", 0, 32, 88, GOLD); c.restore()
    flag(c, 300, 1735, t, 1.0, 400, "1969"); astronaut(c, 770, 1740 - 30 * abs(math.sin(t * 5)) * (t < f0), 1.85, t, "wave" if t < f0 else "shocked" if t > hit else "deadpan", None, "boy", -1)
    if t > f0: p = ease_back((t - f0) / 0.3); speech(c, 720, 1190, "OOPS.", p, (40, 118), 62, RED)
    slam(c, "PRIORITIES", 540, 1310 + 250, 116, t, hit, r=-0.07)


DRAW = [s_moon, s_berg, s_book, s_back, s_far]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"thrust": 0.7, "radio": 0.35, "splash": 0.9, "sonar": 1.3, "scribble": 1.0, "rub": 0.9, "deep": 1.6, "sweep": 0.8, "pageturn": 0.4}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]
    ev = [(0.0, "thrust"), (0.55, "thud"), (at(WRONG, 0.12), "radio"), (at(WRONG, 1.35), "pop"), (S(TINY) + 0.5, "pop"), (at(BERG, -0.1), "splash"), (at(BERG, 0.7), "deep"), (at(NINETY, 0.0), "sonar"), (at(TEN, 0.0), "sweep"), (at(TEN, 0.6), "ding")]
    ev += [(S(CRAZY) + 0.35, "pageturn"), (at(DREW, 0.1), "scribble"), (at(DELETE, 0.9), "rub"), (E(DELETE) - 0.50, "thud"), (S(BACK) + 0.6, "sonar"), (E(BACK) - 0.45, "ding"), (S(FAR) + 0.1, "sweep"), (at(FIRST, 0.0), "pop"), (E(FIRST) - 0.10, "thud")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW))]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "thrust": return 0.45 * lo(30) * np.minimum(1, (d - t) * 5)
    if kind == "radio": return 0.05 * S(2525) * (t < 0.22) * np.minimum(1, t * 200) + 0.03 * nz * (t > 0.24) * np.exp(-(t - 0.24) * 30) * (t > 0.24)
    if kind == "splash": return 0.30 * lo(6) * np.minimum(1, t * 30) * np.exp(-t * 6) + 0.10 * S(300 - 200 * t) * np.exp(-t * 5)
    if kind == "sonar": return 0.13 * S(1050) * np.exp(-t * 4) * np.minimum(1, t * 200) + 0.04 * S(1050) * np.exp(-np.maximum(0, t - 0.45) * 5) * (t > 0.45)
    if kind == "scribble": return 0.09 * (nz - lo(5)) * (0.3 + 0.7 * np.abs(S(6.5))) * fade
    if kind == "rub": return 0.16 * lo(4) * np.abs(S(5.4)) * np.minimum(1, (d - t) * 8)
    if kind == "deep": return 0.14 * S(70 + 6 * S(3)) * fade + 0.08 * lo(60) * fade
    if kind == "pageturn": return 0.16 * (nz - lo(7)) * fade ** 2
    return 0.06 * S(300 + 700 * t / d) * fade
