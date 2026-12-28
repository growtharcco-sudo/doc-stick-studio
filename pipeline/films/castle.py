"""194 "Castle" (series "Nobody Explained This", episode 3: erections and stress): a bouncy castle, a plug and a stress gremlin."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.brakes import her, him, block, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2
from films.preheat import face, mix, cell

# beats (briefs/194_bouncy_castle.json)
HOOK, FILL, TRAP, TIGER, LOOP, NORMAL, HEART, END = range(8)
SHOTS = [HOOK, FILL, TRAP, TIGER, LOOP, NORMAL, HEART, END]
CAS, CAS2, CASY, GREM, GREM2, TIG, PURP, GUNK, PIPE, DUSK = (0.36, 0.64, 0.95), (0.22, 0.44, 0.78), (1.0, 0.80, 0.30), (0.62, 0.48, 0.86), (0.42, 0.30, 0.64), (0.98, 0.62, 0.22), (0.52, 0.38, 0.80), (0.92, 0.80, 0.46), (0.96, 0.52, 0.54), (0.36, 0.34, 0.56)


# ------------------------------------------------------------------ props
def castle(c, x, y, s, t, u=1.0, mood="happy", door=True, glow=0.0):
    """Bouncy castle person. (x, y) = bottom centre, 860 wide, 560 tall when full. u = air 0..1."""
    if s < 0.03: return
    u = max(0.10, u); w = 1 + 0.10 * (1 - u); b = 6 * math.sin(t * 5) * u; c.save(); c.translate(x, y); c.scale(s * w, s)
    for d in (-1, 1):
        c.save(); c.translate(d * 330, -40); c.rotate(d * (1 - u) * 1.05); h = 470 * (0.40 + 0.60 * u) + b; rrect(c, -100, -h, 200, h, 50); fillstroke(c, CASY, INK, 14); [(c.move_to(-94, -h * q), c.curve_to(-40, -h * q + 16, 40, -h * q + 16, 94, -h * q), stroke(c, INK, 7)) for q in (0.32, 0.62)]
        for k in (-1, 0, 1): rrect(c, k * 66 - 30, -h - 46, 60, 72, 20); fillstroke(c, CAS, INK, 11)
        c.move_to(0, -h - 46); c.line_to(0, -h - 128); stroke(c, INK, 9); q = 8 * math.sin(t * 8 + d); c.move_to(2, -h - 128); c.line_to(76, -h - 106 + q); c.line_to(2, -h - 80); c.close_path(); fillstroke(c, RED, INK, 8); c.restore()
    H = 350 * (0.22 + 0.78 * u) + b; c.move_to(-300, 0); c.line_to(-300, -H + 40 * (1 - u)); c.curve_to(-150, -H - 60 * u + 70 * (1 - u), 150, -H - 60 * u + 70 * (1 - u), 300, -H + 40 * (1 - u)); c.line_to(300, 0); c.close_path(); fillstroke(c, CAS, INK, 14); [(c.move_to(q, -8), c.line_to(q * 0.98, -H * 0.86), stroke(c, CAS2, 9)) for q in (-215, 215)]; face(c, 0, -H * 0.62 + 6, 1.5 * (0.5 + 0.5 * u), mood, t)
    rrect(c, -440, -66, 880, 84, 40); fillstroke(c, RED, INK, 14); c.restore()


def gremlin(c, x, y, s, t, mood="happy", arm=0.0, r=0.0):
    """Stress: purple office gremlin with a tie. (x, y) = feet, about 330 tall. arm = raised 0..1."""
    if s < 0.03: return
    j = 5 * math.sin(t * 40); c.save(); c.translate(x + j * 0.5, y); c.rotate(r); c.scale(s, s); [(c.move_to(d * 34, -50), c.line_to(d * 38, -4), c.line_to(d * 66, -4)) for d in (-1, 1)]; stroke(c, INK, 13)
    for d in (-1, 1): c.move_to(d * 84, -130); c.line_to(d * 134, -110 - 90 * arm); c.line_to(d * 150, -70 - 190 * arm); stroke(c, INK, 14)
    for d in (-1, 1): c.move_to(d * 40, -262); c.line_to(d * 108, -338); c.line_to(d * 88, -218); c.close_path(); fillstroke(c, GREM2, INK, 11)
    c.move_to(-94, -50); c.curve_to(-120, -190, -100, -290, 0, -290); c.curve_to(100, -290, 120, -190, 94, -50); c.close_path(); fillstroke(c, GREM, INK, 13)
    [(c.arc(d * 38, -210, 32, 0, 7), fillstroke(c, WHITE, INK, 8), c.arc(d * 38 + 5 * math.sin(t * 9), -210, 10, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; [(c.move_to(d * 12, -248), c.line_to(d * 66, -262 if mood == "happy" else -240)) for d in (-1, 1)]; stroke(c, INK, 11)
    c.move_to(-46, -152); [c.line_to(-46 + 13 * q, -152 + (16 if q % 2 else 0)) for q in range(8)]; stroke(c, INK, 8); c.move_to(-16, -122); c.line_to(16, -122); c.line_to(24, -66); c.line_to(0, -40); c.line_to(-24, -66); c.close_path(); fillstroke(c, RED, INK, 8); c.restore()


def plug(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -44, -40, 88, 80, 14); fillstroke(c, INK, INK, 6); [(rrect(c, 40, q - 8, 46, 16, 5), fillstroke(c, STEEL, INK, 6)) for q in (-20, 20)]; c.restore()


def tiger(c, x, y, s, t):
    """Tiger head and paws, jumping in. (x, y) = chin."""
    c.save(); c.translate(x, y - 16 * abs(math.sin(t * 9))); c.scale(s, s); [(c.arc(d * 150, -300, 56, 0, 7), fillstroke(c, TIG, INK, 13), c.arc(d * 150, -300, 26, 0, 7), c.set_source_rgb(*CREAM), c.fill()) for d in (-1, 1)]; oval(c, 0, -170, 210, 180); fillstroke(c, TIG, INK, 15)
    for d in (-1, 1): [(c.move_to(d * 202, q), c.line_to(d * 128, q + 12), c.line_to(d * 200, q + 30), c.close_path(), c.set_source_rgb(*INK), c.fill()) for q in (-220, -160)]
    [(c.move_to(q - 16, -346), c.line_to(q, -276), c.line_to(q + 16, -346), c.close_path(), c.set_source_rgb(*INK), c.fill()) for q in (-54, 0, 54)]; oval(c, 0, -90, 116, 82); fillstroke(c, CREAM, INK, 10)
    for d in (-1, 1): c.arc(d * 78, -210, 34, 0, 7); fillstroke(c, WHITE, INK, 9); c.arc(d * 70, -206, 13, 0, 7); c.set_source_rgb(*INK); c.fill(); c.move_to(d * 30, -238); c.line_to(d * 122, -268); stroke(c, INK, 14)
    oval(c, 0, -138, 30, 20); c.set_source_rgb(*INK); c.fill(); oval(c, 0, -72, 72, 44); fillstroke(c, (0.60, 0.12, 0.16), INK, 9); [(c.move_to(q - 13, -106), c.line_to(q, -72), c.line_to(q + 13, -106), c.close_path(), fillstroke(c, WHITE, INK, 5)) for q in (-34, 34)]; c.restore()


def badge(c): tag(c, "NOBODY EXPLAINED THIS", 540, 720, 1, 66, WHITE, INK, -0.015); tag(c, "EPISODE 3: ERECTIONS", 540, 830, 1, 70, INK, YEL, 0.012)


def sky(c, t):
    bg(c, SKYB, GRASS); [(c.arc((q + t * 14) % 1300 - 110 + 48 * i, 1010 + (i % 2) * -26 + e, 48, 0, 7), c.set_source_rgba(1, 1, 1, 0.9), c.fill()) for q, e in ((140, 0), (840, 60)) for i in range(4)]


def hiss(c, x, y, t, d=1, n=7): [(c.arc(x + d * 330 * q, y - 90 * q * math.sin(i * 2.3), 18 + 44 * q, 0, 7), c.set_source_rgba(1, 1, 1, 0.85 * (1 - q)), c.fill()) for i, q in enumerate(((t * 1.6 + i / n) % 1) for i in range(n))]


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.66); sky(c, t); cam(c, z=1.02, shake=kick(t, m, 30), t=t); u = 1 - 0.62 * ease_in((t - m) / 1.0) if t > m else 1; castle(c, 480, 1760, 0.98, t, u, "happy" if t < m else "shock"); g = ease_out((t - at(ck, HOOK, 0.48)) / 0.3); hiss(c, 880, 1720, t) if t > m else None; gremlin(c, 1420 - 480 * g, 1870, 1.25, t, "happy", 0.0 if t < m else 1.0)
    c.move_to(830, 1735); c.curve_to(880, 1830, 860, 1850, 900 if t < m else 1000, 1790 if t < m else 1640); stroke(c, INK, 13) if g > 0.5 else c.new_path(); plug(c, *((880, 1735, 0.8, math.pi) if t < m else (770, 1540 - 20 * math.sin(t * 12), 0.95, -0.5))); badge(c)


def s_fill(c, ck, lips, t):
    t0 = ck.scene_t[FILL][0]; m = at(ck, FILL, 0.36); sky(c, t); cam(c, z=1.03, shake=(4 if t > m else 0), t=t); u = 0.18 + 0.82 * ease_inout((t - m) / (ck.times[FILL][1] - m)); castle(c, 600, 1760, 0.98, t, u, "flat" if t < m else "happy")
    if t < m: speech(c, 470, 1090, "BRAIN HERE. RELAX.", pop(t, t0 + 0.15), (-40, 100), 62)
    else: [cell(c, -120 + ((t - m) * 420 + i * 200) % 900, 1880, 0.86, t, None, i) for i in range(5) if -120 + ((t - m) * 420 + i * 200) % 900 < 640]
    tag(c, "THE SIGNAL" if t < m else "BLOOD RUSHES IN", 540, 770, pop(t, t0 + 0.12 if t < m else m), 108 if t < m else 94, INK if t < m else WHITE, WHITE if t < m else (0.86, 0.24, 0.28), -0.02)


def s_trap(c, ck, lips, t):
    t0 = ck.scene_t[TRAP][0]; m = at(ck, TRAP, 0.42); e = at(ck, TRAP, 0.74); bg(c, (0.99, 0.82, 0.80), (0.86, 0.46, 0.46)); cam(c, z=1.03, shake=kick(t, m, 30), t=t)
    if t < e:
        k = clamp((t - m + 0.12) / 0.12) if t > m - 0.12 else 0; rrect(c, 250, 980, 580, 700, 30); fillstroke(c, NIGHT, INK, 16); c.save(); rrect(c, 260, 990, 560, 680, 24); c.clip(); g = 200 * (1 - k); [(rrect(c, 540 + (d * g if d > 0 else -d * -g - 290), 984, 290, 700, 10), fillstroke(c, RED, INK, 13)) for d in (-1, 1)]; c.restore(); rrect(c, 360, 900, 360, 116, 16); fillstroke(c, GO2 if t < m else INK, INK, 13); text(c, "EXIT", 540, 988, 88, WHITE)
        [cell(c, x, 1880, 1.05, t if t < m else t * 0.4, None, i) for i, x in enumerate((190, 540, 890))]; speech(c, 800, 1420, "HEY!", pop(t, m + 0.2), (60, 130), 84) if t > m else None; tag(c, "EXIT VEINS" if t < m else "SQUEEZED SHUT", 540, 770, pop(t, t0 + 0.12 if t < m else m), 104, INK if t < m else WHITE, WHITE if t < m else RED, -0.02); return
    sky(c, t); cam(c, z=1.03, shake=0, t=t); castle(c, 540, 1800 - 24 * abs(math.sin(t * 6)), 1.12, t, 1.0, "love"); hearts(c, 540, 1200, t, 6, 380, 200); tag(c, "STAYS UP!", 540, 770, pop(t, e), 130, WHITE, GO2, -0.02)


def s_tiger(c, ck, lips, t):
    t0 = ck.scene_t[TIGER][0]; m = at(ck, TIGER, 0.36); d = at(ck, TIGER, 0.76)
    if t < m: bg(c, (1.0, 0.86, 0.62), (0.80, 0.62, 0.36)); cam(c, z=1.03, shake=14, t=t); [(c.move_to((q - t * 1500) % 1500 - 200, y), c.rel_line_to(150, 0), stroke(c, (0.90, 0.72, 0.44), 11)) for q, y in ((0, 1000), (500, 1130), (900, 1480), (300, 1640))]; tiger(c, 290, 1800, 1.25, t); him(c, 830, 1860 - 40 * abs(math.sin(t * 14)), 2.3, t, "shock", ((-74, -196 + 20 * math.sin(t * 22)), (74, -196 - 20 * math.sin(t * 22))), lean=0.16); tag(c, "TIGER ALARM!", 540, 770, pop(t, t0 + 0.12), 118, WHITE, (0.94, 0.42, 0.12), -0.02); return
    sky(c, t); cam(c, z=1.03, shake=kick(t, m, 18) + kick(t, d, 24), t=t); u = 1 - 0.86 * ease_inout((t - d + 0.3) / 1.5); castle(c, 450, 1780, 0.96, t, u, "shock" if t < d + 0.8 else "flat"); hiss(c, 850, 1740, t) if t > d - 0.2 else None; gremlin(c, 930, 1880, 1.15, t, "happy", 1.0); k = pop(t, m)
    if t < d and k > 0.03: c.save(); c.translate(930, 1330); SC(c, k); rrect(c, -140, -76, 280, 150, 18); fillstroke(c, YEL, INK, 13); text(c, "ADRENA", 0, -6, 58, INK); text(c, "LINE", 0, 52, 58, INK); c.restore()
    tag(c, "MUSCLES CLAMP" if t < d else "BLOOD DRAINS OUT", 540, 770, pop(t, m if t < d else d), 102 if t < d else 88, WHITE, PURP if t < d else RED, -0.02)


def s_loop(c, ck, lips, t):
    t0 = ck.scene_t[LOOP][0]; m = at(ck, LOOP, 0.54); bg(c, (0.90, 0.86, 1.0), (0.68, 0.60, 0.86)); cam(c, z=1.03, shake=kick(t, m, 14), t=t)
    if t < m: him(c, 330, 1880, 3.0, t, "flat", ((-44, -98), (58, -206))); gremlin(c, 790, 1880, 1.7, t, "happy", 0.8); speech(c, 650, 1060, "WHAT IF IT HAPPENS AGAIN?", pop(t, t0 + 0.5), (110, 150), 46); tag(c, "WORRY = STRESS", 540, 770, pop(t, t0 + 0.12), 98, INK, WHITE, -0.02); return
    X, Y, R = 540, 1400, 330; a0 = t * 1.5
    for i in range(3): a = -math.pi / 2 + i * 2 * math.pi / 3; b0, b1 = a + 0.50, a + 1.60; c.new_sub_path(); c.arc(X, Y, R, b0, b1); stroke(c, INK, 42); c.new_sub_path(); c.arc(X, Y, R, b0, b1); stroke(c, RED, 22); hx, hy = X + R * math.cos(b1 + 0.03), Y + R * math.sin(b1 + 0.03); c.save(); c.translate(hx, hy); c.rotate(b1 + math.pi / 2); c.move_to(-14, -50); c.line_to(62, 0); c.line_to(-14, 50); c.close_path(); fillstroke(c, RED, INK, 12); c.restore()
    for i, (lab, w, col) in enumerate((("WORRY", 300, GREM2), ("IT DROPS", 350, CAS2), ("MORE WORRY", 480, (0.66, 0.24, 0.50)))): a = -math.pi / 2 + i * 2 * math.pi / 3; block(c, X + (0, -10, 10)[i] + R * math.cos(a), Y + (0, 40, 40)[i] + R * math.sin(a), pop(t, m + 0.18 * i), lab, col, 0, w)
    gremlin(c, X, Y + 130, 0.85, t, "happy", 0.5 + 0.5 * math.sin(t * 8), 0.2 * math.sin(t * 5)); tag(c, "THE LOOP", 540, 790, pop(t, m), 124, WHITE, RED, -0.02)


def s_normal(c, ck, lips, t):
    t0 = ck.scene_t[NORMAL][0]; T_ = [at(ck, NORMAL, f) for f in (0.36, 0.48, 0.64)]; bg(c, DUSK, (0.30, 0.26, 0.42)); cam(c, z=1.03, shake=sum(kick(t, q, 10) for q in T_), t=t); c.arc(910, 960, 66, 0, 7); fillstroke(c, CREAM, INK, 11); castle(c, 410, 1850, 0.80, t, 0.24, "flat"); him(c, 900, 1880, 2.6, t, "happy", ((-78, -86 + 8 * math.sin(t * 6)), (44, -98)))
    for i, (q, lab, col, w) in enumerate(zip(T_, ("STRESS", "TIREDNESS", "TOO MUCH ALCOHOL"), (GREM2, (0.24, 0.46, 0.66), (0.74, 0.44, 0.14)), (340, 460, 700))): block(c, 410 + (0, 0, 0)[i], 985 + 134 * i, pop(t, q), lab, col, (-0.02, 0.015, -0.01)[i], w)
    speech(c, 380, 1500, "ROUGH DAY.", pop(t, T_[2] + 0.9), (20, 90), 62) if t > T_[2] + 0.9 else None; tag(c, "NOW AND THEN: NORMAL", 540, 780, pop(t, t0 + 0.12), 74, WHITE, GO2, -0.02)


def s_heart(c, ck, lips, t):
    t0 = ck.scene_t[HEART][0]; m = at(ck, HEART, 0.42); d = at(ck, HEART, 0.68); bg(c, (1.0, 0.93, 0.92), (0.94, 0.72, 0.72)); cam(c, z=1.03, shake=kick(t, d, 18), t=t)
    if t < m: her(c, 750, 1880, 3.0, t, "happy", ((-60, -128), (44, -98))); him(c, 310, 1880, 3.0, t, "happy"); c.save(); c.translate(540, 1050); SC(c, pop(t, t0 + 0.5)); rrect(c, -90, -90, 180, 180, 30); fillstroke(c, WHITE, INK, 13); [(rrect(c, *q, 8), c.set_source_rgb(*RED), c.fill()) for q in ((-22, -62, 44, 124), (-62, -22, 124, 44))]; c.restore(); tag(c, "KEEPS HAPPENING?", 540, 770, pop(t, t0 + 0.12), 90, INK, WHITE, -0.02) if t < t0 + 1.3 else tag(c, "SEE A DOCTOR", 540, 770, pop(t, t0 + 1.3), 112, WHITE, GO2, -0.02); return
    for y, h, lab, g in ((1090, 56, "TINY ARTERY", 1), (1520, 150, "HEART ARTERY", 0)):
        c.rectangle(-100, y - h, 1300, 2 * h); fillstroke(c, PIPE, INK, 16); c.rectangle(-100, y - h + 16, 1300, 2 * h - 32); c.set_source_rgb(1.0, 0.84, 0.84); c.fill(); k = 46 * clamp((t - m) / 1.2)
        for e in (-1, 1): c.move_to(500, y + e * (h - 8)); c.curve_to(570, y + e * (h - 8 - k * 1.35), 710, y + e * (h - 8 - k * 1.35), 780, y + e * (h - 8)); c.close_path(); fillstroke(c, GUNK, INK, 9)
        stop = g and t > m + 0.9; [(oval(c, (min(440 - 100 * i, 1e9) if stop else ((t * 380 + i * 230) % 1500) - 200), y + (0 if g else 40 * math.sin(i * 2)), 40 if g else 48, 26 if g else 34), fillstroke(c, (0.92, 0.28, 0.30), INK, 8)) for i in range(5)]; block(c, 310, y + h + 72, 1, lab, (0.70, 0.20, 0.28), 0, 540)
    if t > d: heart(c, 860, 1750, 1.0 + 0.08 * math.sin(t * 9), RED); speech(c, 820, 1225, "BLOCKED FIRST!", pop(t, d), (-150, -100), 47)
    tag(c, "SAME GUNK" if t < d else "AN EARLY WARNING", 540, 770, pop(t, m if t < d else d), 118 if t < d else 90, INK if t < d else WHITE, YEL if t < d else RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.56); e = ck.times[END][1] + 1.5
    if t > e:
        bg(c, NIGHT, (0.26, 0.22, 0.42)); cam(c, z=1.02, shake=kick(t, e, 16), t=t); c.save(); c.translate(540, 1300); q = 1 + 0.03 * math.sin(t * 5); c.scale(q, q); [(tag(c, s, 0, y, pop(t, e + d), z, f, b, r)) for s, y, d, z, f, b, r in (("WHY YOUR BODY", -190, 0.15, 106, INK, WHITE, -0.02), ("AND YOUR MIND", 0, 0.35, 104, WHITE, RED, 0.015), ("DON'T AGREE", 195, 0.55, 124, INK, YEL, -0.03))]; c.restore(); tag(c, "NEXT: EPISODE 4", 540, 770, pop(t, e), 96, WHITE, PURP, -0.02); return
    p = ck.times[END][1] + 0.1; sky(c, t); cam(c, z=1.03, shake=kick(t, m, 16) + kick(t, p, 24), t=t); u = 0.24 if t < p else 0.24 + 0.76 * ease_back((t - p) / 0.8); castle(c, 440, 1770, 0.96, t, u, "flat" if t < p else "love")
    if t < p: hiss(c, 850, 1740, t, 1, 4); gremlin(c, 920, 1880, 1.35, t, "happy", 1.0); plug(c, 740, 1530 - 12 * math.sin(t * 12), 0.95, -0.5)
    else: v = (t - p); gremlin(c, 920 + 700 * v, 1700 - 900 * v + 700 * v * v, 1.2, t, "sad", 1.0, 5 * v); plug(c, 845, 1735, 0.8, math.pi); confetti(c, t, 40)
    tag(c, "DON'T PANIC" if t < m else ("PANIC HOLDS THE PLUG" if t < p else "BYE, STRESS!"), 540, 770, pop(t, t0 + 0.12 if t < m else (m if t < p else p)), 118 if t < m else (78 if t < p else 116), INK if t < m else WHITE, WHITE if t < m else (PURP if t < p else GO2), -0.02)


DRAW = [s_hook, s_fill, s_trap, s_tiger, s_loop, s_normal, s_heart, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"bounce": 1.3, "unplug": 0.4, "deflate": 1.6, "signal": 0.7, "inflate": 2.4, "doorslam": 0.7, "yay3": 1.2, "roar": 1.3, "clamp3": 0.6, "nag": 0.9, "loopy": 2.0, "thud3": 0.4, "docding": 0.7, "clog": 0.8, "warn3": 1.0, "calm3": 0.8, "boing": 0.9, "tease3": 1.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1]
    ev = [(0.05, "bounce"), (A(HOOK, 0.66), "unplug"), (A(HOOK, 0.66) + 0.15, "deflate"), (S(FILL) + 0.15, "signal"), (A(FILL, 0.36), "inflate"), (S(TRAP) + 0.1, "signal"), (A(TRAP, 0.42) - 0.08, "doorslam"), (A(TRAP, 0.74), "yay3"), (S(TIGER) + 0.05, "roar"), (A(TIGER, 0.36), "clamp3"), (A(TIGER, 0.76) - 0.2, "deflate"), (S(LOOP) + 0.4, "nag"), (A(LOOP, 0.54), "loopy")] + [(A(NORMAL, f), "thud3") for f in (0.36, 0.48, 0.64)] + [(S(NORMAL) + 0.1, "calm3"), (S(HEART) + 1.3, "docding"), (A(HEART, 0.42), "clog"), (A(HEART, 0.68), "warn3"), (S(END) + 0.1, "calm3"), (A(END, 0.56), "nag"), (e + 0.1, "boing"), (e + 0.25, "yay3"), (e + 1.5, "tease3")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "bounce": return sum(0.12 * S(170 + 160 * np.clip(t - a, 0, 0.3)) * (t > a) * np.exp(-np.maximum(0, t - a) * 9) for a in (0, 0.42, 0.84)) * end
    if kind == "unplug": return 0.17 * S(300 + 1300 * t) * np.exp(-t * 16)
    if kind == "deflate": return 0.09 * (nz - lo(5)) * 0.6 * np.exp(-t * 1.4) * end + 0.05 * S(430 * np.exp(-t * 0.9) + 25 * np.sin(2 * np.pi * 13 * t)) * fade
    if kind == "signal": return arp((880, 1175, 880), 0.11, 0.05, 9)
    if kind == "inflate": return 0.12 * lo(9) * fade * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * t)) + 0.06 * S(130 + 130 * t) * fade
    if kind == "doorslam": return 0.28 * S(75) * np.exp(-t * 11) + 0.14 * lo(5) * np.exp(-t * 22)
    if kind == "yay3": return arp((523, 659, 784, 1047), 0.09, 0.06, 3)
    if kind == "roar": return (0.10 * np.sign(S(88 + 28 * np.sin(2 * np.pi * 1.1 * t))) * 0.5 + 0.15 * lo(18)) * (0.65 + 0.35 * np.sin(2 * np.pi * 27 * t)) * fade
    if kind == "clamp3": return 0.20 * S(140) * np.exp(-t * 15) + 0.05 * S(1700) * np.exp(-t * 24)
    if kind == "nag": return 0.045 * np.sign(S(np.where((t * 9).astype(int) % 2, 330, 392))) * (np.sin(2 * np.pi * 4.5 * t) > -0.3) * 0.6 * fade
    if kind == "loopy": return arp((440, 392, 349, 440, 392, 349, 440, 392), 0.22, 0.055, 7)
    if kind == "thud3": return 0.24 * S(92) * np.exp(-t * 17) + 0.08 * lo(6) * np.exp(-t * 30)
    if kind == "docding": return arp((784, 1047), 0.14, 0.08, 6)
    if kind == "clog": return 0.12 * S(230 * np.exp(-t * 2.4) + 50) * end * (0.7 + 0.3 * np.sin(2 * np.pi * 15 * t))
    if kind == "warn3": return 0.055 * S(np.where((t * 4).astype(int) % 2, 659, 880)) * end * np.minimum(1, t * 20)
    if kind == "calm3": return arp((392, 494, 587), 0.12, 0.05, 4)
    if kind == "boing": return 0.14 * S(150 + 230 * t + 55 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 3)) * np.exp(-t * 3.2) * end
    return arp((220, 262, 330, 392, 523), 0.16, 0.06, 2.5) + 0.02 * lo(12) * fade
