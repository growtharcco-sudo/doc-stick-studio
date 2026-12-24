"""150 "The disappearing panic of 1967": hand-animated Reel. Nothing is shown: every man carries a nervous pet turtle that stands in for it."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts

# beats (briefs/150_disappearing_panic_1967.json)
PANIC, RUMOUR, PORK, HOLD, DAY, ZERO, TRAP, LOOP, TV, HALVED, RELAX = range(11)
SHOTS = [PANIC, RUMOUR, PORK, HOLD, DAY, ZERO, TRAP, TV, HALVED, RELAX]
SHELL, SHELL2, SKIN, SKY, STREET, HOSP, PIG = (0.52, 0.40, 0.26), (0.68, 0.54, 0.34), (0.56, 0.80, 0.46), (0.99, 0.88, 0.70), (0.80, 0.66, 0.54), (0.80, 0.93, 0.93), (1.0, 0.74, 0.76)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def turtle(c, x, y, s, t, out=1.0, mood="happy", face=1, seed=0, shades=False, scarf=RED, walk=False):
    """(x, y) = ground under the middle. out: 1 = head fully out, 0 = hidden inside the shell."""
    c.save(); c.translate(x, y); c.scale(s * face, s); w = 10 * math.sin(t * 9 + seed) * walk; c.move_to(-92, -34); c.line_to(-128, -22); c.line_to(-90, -16); c.close_path(); fillstroke(c, SKIN, INK, 7)
    for i, lx in enumerate((-54, 50)): rrect(c, lx - 21 + (w if i else -w), -40, 42, 42, 14); fillstroke(c, SKIN, INK, 8)
    hx, hy = 58 + 76 * out, -66 - 26 * out + 3 * math.sin(t * 3 + seed)
    c.save()
    if out < 0.98: c.rectangle(62, -300, 400, 400); c.clip()
    for lw, col in ((52, INK), (36, SKIN)): c.move_to(40, -46); c.curve_to(76, -46, hx - 30, hy + 34, hx - 6, hy + 12); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.stroke()
    if out > 0.35: c.move_to(hx - 44, hy + 38); c.line_to(hx + 2, hy + 48); stroke(c, INK, 29); c.move_to(hx - 44, hy + 38); c.line_to(hx + 2, hy + 48); stroke(c, scarf, 15)
    oval(c, hx, hy, 52, 46); fillstroke(c, SKIN, INK, 8)
    if shades: [(rrect(c, hx + 4 + d * 21 - 19, hy - 20, 38, 26, 8), c.set_source_rgb(0.08, 0.08, 0.11), c.fill()) for d in (-1, 1)]; c.move_to(hx - 38, hy - 14); c.line_to(hx + 44, hy - 14); stroke(c, (0.08, 0.08, 0.11), 6)
    else:
        for d in (-1, 1):
            ex = hx + 8 + d * 19
            if mood == "happy": c.arc(ex, hy - 6, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
            else: c.arc(ex, hy - 9, 14, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(ex, hy - 9, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
        oval(c, hx - 24, hy + 12, 10, 7); c.set_source_rgba(*PINK, 0.6); c.fill()
    if mood == "happy" or shades: c.arc(hx + 12, hy + 8, 14, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 5)
    else: c.arc(hx + 12, hy + 20, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.restore(); c.move_to(-104, -34); c.curve_to(-100, -150, -46, -172, 0, -172); c.curve_to(50, -172, 98, -146, 100, -34); c.close_path(); fillstroke(c, SHELL, INK, 9)
    for q in ((-46, -84, 26), (6, -112, 30), (52, -78, 23)): c.new_path(); [c.line_to(q[0] + q[2] * math.cos(a * math.pi / 3 + 0.5), q[1] + q[2] * math.sin(a * math.pi / 3 + 0.5)) for a in range(6)]; c.close_path(); fillstroke(c, SHELL2, INK, 5)
    rrect(c, -112, -48, 222, 24, 12); fillstroke(c, SHELL2, INK, 7)
    if out < 0.2: [(c.arc(84 + d * 11 * 0.6, -62 + 0 * d, 7, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for d in ()]
    c.restore()


def man(c, x, y, s, t, pose="deadpan", face=1, cap=BLUE, seed=0, carry=None, mood="shock", out=1.0):
    """A man, with a recoloured cap, and maybe a turtle in his arms."""
    character(c, "boy", x, y, s, pose, t + seed, face, (t + seed) % 2.7 < 0.1); b = 1.6 * math.sin((t + seed) * 2.2 + 1.7)
    if cap != BLUE: c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b); c.arc(0, -214, 30, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, cap, INK, 3.5); c.move_to(20, -214); c.line_to(52, -212); stroke(c, INK, 8); c.move_to(20, -214); c.line_to(50, -212); stroke(c, cap, 4); c.restore()
    if carry: turtle(c, x + 6 * s * face, y - (122 - b) * s, 0.42 * s * carry, t, out, mood, face, seed); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b); [(c.move_to(0, -160), c.line_to(-34, -140), c.line_to(-14, -118)), (c.move_to(0, -160), c.line_to(38, -142), c.line_to(28, -119))]; stroke(c, INK, 5.5); c.restore()


CAPS = [BLUE, RED, (0.36, 0.70, 0.42), GOLD, (0.66, 0.46, 0.80), (0.95, 0.56, 0.26)]


def hospital(c, x, y, s, glow=0):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -230, -620, 460, 620, 16); fillstroke(c, WHITE, INK, 13); rrect(c, -170, -590, 340, 90, 12); fillstroke(c, RED, INK, 9); text(c, "HOSPITAL", 0, -522, 62, WHITE)
    for i in range(6): c.rectangle(-180 + 132 * (i % 3), -460 + 130 * (i // 3), 96, 84); fillstroke(c, (1, 0.92, 0.60), INK, 8)
    c.rectangle(-80, -190, 160, 190); fillstroke(c, (0.40, 0.62, 0.80), INK, 10); c.move_to(0, -190); c.line_to(0, 0); stroke(c, INK, 7); c.restore()


# ------------------------------------------------------------------ shots
def s_panic(c, ck, lips, t):
    d0, d1 = ck.times[PANIC]; hit = d0 + (d1 - d0) * 0.78; bg(c, SKY, STREET); cam(c, z=1.02 + 0.03 * clamp(t / 4), shake=5 + kick(t, 0.03, 14) + kick(t, hit, 24), t=t); hospital(c, 838, GROUND + 10, 1.0)
    for i in range(6): c.save(); c.translate(80 + 180 * i, 690); c.restore()
    for i in range(9):
        lane = i % 3; x = -260 + ((i * 178 + 420 * t) % 1320); y = 1640 + 95 * lane; x < 790 and man(c, x, y - 26 * abs(math.sin(t * 9 + i)), 1.55 + 0.16 * lane, t * 1.6, "shocked", 1, CAPS[i % 6], i * 0.8, 1.15, "shock", 0.75 + 0.25 * math.sin(t * 4 + i))
    rrect(c, 60, 700, 330, 150, 22); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "1967", 225, 816, 128, GOLD); slam(c, "GOING... GOING...", 430, 1090, 84, t, hit, r=-0.05)


def s_rumour(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(RUMOUR)][0]; d0, d1 = ck.times[RUMOUR]; T = [t0 + 0.35 + (d1 - t0 - 0.6) * i / 3 for i in range(4)]; bg(c, (0.80, 0.90, 0.98), (0.62, 0.72, 0.82)); cam(c, z=1.03, shake=sum(kick(t, x, 10, 0.2) for x in T), t=t); rrect(c, 250, 690, 580, 130, 20); fillstroke(c, WHITE, INK, 11); text(c, "SINGAPORE", 540, 786, 92, RED)
    for i, x in enumerate((140, 405, 675, 940)):
        on = t > T[i]; man(c, x, 1810, 2.05, t, "shocked" if on else "deadpan", 1 if i < 3 else -1, CAPS[i], i)
        if on: k = ease_back((t - T[i]) / 0.25); q = 0.78 + 0.13 * i; c.save(); c.translate(x + (30 if i < 3 else -60), 1235 - 34 * i - 95 * (i == 3)); SC(c, k * q); c.move_to(-16, 40); c.line_to(-30, 118); c.line_to(34, 44); c.close_path(); fillstroke(c, WHITE, INK, 9); rrect(c, -112, -74, 224, 134, 44); fillstroke(c, WHITE, INK, 10); text(c, "PSST" if i < 1 else "WHAT" if i == 1 else "NO!" if i == 2 else "RUN!", 0, 14, 66, INK if i < 2 else RED); c.restore()


def s_pork(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(PORK)][0]; d0, d1 = ck.times[PORK]; a, b = d0 + (d1 - d0) * 0.52, d0 + (d1 - d0) * 0.82; hit = d1 + 0.10; bg(c, (1.0, 0.86, 0.86), (0.93, 0.68, 0.70)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, hit, 30), t=t)
    c.save(); c.translate(290, 1040 + 6 * math.sin(t * 3)); [(rrect(c, q, 100, 44, 80, 14), fillstroke(c, PIG, INK, 9)) for q in (-110, -44, 30, 92)]; oval(c, 0, 30, 176, 122); fillstroke(c, PIG, INK, 11); c.move_to(-170, 10); c.curve_to(-220, -10, -200, -60, -230, -50); stroke(c, INK, 11)
    c.translate(140, -46); [(c.move_to(d * 50 - 10, -58), c.line_to(d * 66, -118), c.line_to(d * 10 + 20, -80), c.close_path()) for d in (-1, 1)]; fillstroke(c, PIG, INK, 9); oval(c, 0, 0, 94, 82); fillstroke(c, PIG, INK, 11); oval(c, 14, 20, 40, 28); fillstroke(c, (0.96, 0.58, 0.62), INK, 8); [(c.arc(14 + d * 15, 20, 6, 0, 7), c.set_source_rgb(*INK), c.fill(), c.arc(4 + d * 34, -22, 8, 0, 7), c.fill()) for d in (-1, 1)]; c.restore()
    c.save(); c.translate(180, 1040); c.rotate(-0.4); [(rrect(c, -56, -20, 112, 40, 18), fillstroke(c, (0.98, 0.86, 0.66), INK, 8), rrect(c, -18, -20, 36, 40, 2), fillstroke(c, (0.92, 0.74, 0.52), INK, 5))]; c.restore()
    c.save(); c.translate(780, 1010); c.move_to(-130, 60); c.curve_to(-140, -90, 140, -90, 130, 60); c.curve_to(110, 100, -110, 100, -130, 60); c.close_path(); fillstroke(c, WHITE, INK, 11); [(c.move_to(0, -48), c.curve_to(q * 0.5, -30, q, -10, q, 14)) for q in (-60, -22, 22, 60)]; stroke(c, (0.80, 0.78, 0.74), 7); [(c.move_to(q, -80 - 10 * math.sin(t * 3 + q)), c.curve_to(q + 20, -110, q - 20, -135, q, -165)) for q in (-40, 40)]; c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(11); c.stroke(); text(c, "PORK BUN", 0, 176, 54, INK); c.restore()
    out = 1 - ease_inout((t - a) / 0.5); turtle(c, 510, 1770, 2.0, t, out, "happy" if t < a else "shock")
    if t > b and t < hit: c.save(); k = ease_back((t - b) / 0.25); c.translate(510, 1360); SC(c, k); oval(c, 0, 0, 92, 24); stroke(c, INK, 26); oval(c, 0, 0, 92, 24); stroke(c, GOLD, 14); c.restore()
    slam(c, "FALSE", 540, 1290, 210, t, hit, r=-0.08)


def s_hold(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HOLD)][0]; d0, d1 = ck.times[HOLD]; m = d0 + (d1 - d0) * 0.55; bg(c, (0.96, 0.90, 0.72), (0.78, 0.66, 0.48)); cam(c, z=1.03, shake=3 + kick(t, m, 16), t=t); pull = 0.55 + 0.35 * math.sin(t * 5); turtle(c, 340, 1290, 1.5, t, pull, "shock"); hx = 340 + 1.5 * (58 + 76 * pull) - 20; hy = 1290 + 1.5 * (-66 - 26 * pull + 42); lean = 0.10 * math.sin(t * 5)
    c.save(); c.translate(860, 1310); c.rotate(0.22 + lean); man(c, 0, 0, 2.0, t, "shocked", -1, RED); c.restore(); c.move_to(hx, hy); c.curve_to(hx + 100, hy + 12, 700, 1010, 770, 1000 + 30 * lean); stroke(c, INK, 15); c.move_to(hx, hy); c.curve_to(hx + 100, hy + 12, 700, 1010, 770, 1000 + 30 * lean); stroke(c, (0.92, 0.80, 0.58), 6); tag(c, "HOLD ON!", 560, 790, ease_back((t - t0 - 0.3) / 0.3) if t > t0 + 0.3 else 0, 92, WHITE, RED, -0.03)
    if t > m:                                                              # the peg
        k = ease_back((t - m) / 0.3); man(c, 180, 1840, 1.75, t, "shocked", 1, BLUE, 2); turtle(c, 590, 1830, 1.45, t, 1.0, "shock"); c.save(); c.translate(590 + 1.45 * 112, 1830 - 1.45 * 44); c.rotate(0.35); SC(c, k); [(c.move_to(d * 6, -10), c.line_to(d * 40, 110), c.line_to(d * 12, 116), c.line_to(d * 2, 20), c.close_path(), fillstroke(c, (0.90, 0.70, 0.42), INK, 8)) for d in (-1, 1)]; c.arc(0, 32, 15, 0, 7); stroke(c, INK, 9); c.restore(); tag(c, "CLAMPS", 640, 1500, k, 70, INK, GOLD, 0.06)


def s_day(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(DAY)][0]; d0, d1 = ck.times[DAY]; hit = d0 + (d1 - d0) * 0.62; n = int(97 * ease_out((t - t0 - 0.2) / max(0.5, hit - t0 - 0.2))); bg(c, HOSP, (0.60, 0.78, 0.80)); cam(c, z=1.03, shake=kick(t, hit, 24), t=t); rrect(c, 250, 690, 580, 210, 28); fillstroke(c, WHITE, INK, 12); p = 1 + 0.5 * math.exp(-max(0, t - hit) * 8) * (t > hit); c.save(); c.translate(540, 780); c.scale(p, p); text(c, f"{n} MEN", 0, 38, 124, RED); c.restore(); text(c, "3 NOVEMBER 1967", 540, 876, 46, INK)
    for row, (y, s, v) in enumerate(((1330, 1.35, 210), (1590, 1.65, -250), (1860, 1.95, 300))):
        for i in range(8): x = (i * 190 + v * t) % 1520 - 220; man(c, x, y - 12 * abs(math.sin(t * 7 + i)), s, t, "shocked", 1 if v > 0 else -1, CAPS[(i + row) % 6], i + row, 1.15, "shock", 0.7 + 0.3 * math.sin(t * 5 + i))


def s_zero(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(ZERO)][0]; d0, d1 = ck.times[ZERO]; hit = d1 - 0.40; bg(c, HOSP, (0.60, 0.78, 0.80)); cam(c, z=1.03, shake=kick(t, hit, 28), t=t); character(c, "doc", 230, 1810, 2.6, "point" if t < hit else "shrug", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 440, 1560, 700, 70, 18); fillstroke(c, WHITE, INK, 11); [c.rectangle(x, 1630, 30, 190) or fillstroke(c, (0.7, 0.75, 0.82), INK, 8) for x in (500, 980)]
    turtle(c, 690, 1555, 1.75, t, 0.35 + 0.65 * ease_inout((t - t0 - 0.5) / 0.5), "shock" if t < hit else "happy"); mx, my = 800 + 70 * math.sin(t * 2.2), 1330 + 20 * math.cos(t * 1.7); (c.move_to(mx - 70, my + 70), c.line_to(mx - 150, my + 150), stroke(c, INK, 34), c.arc(mx, my, 104, 0, 7), c.set_source_rgba(0.85, 0.96, 1, 0.30), c.fill_preserve(), stroke(c, INK, 20)) if t < hit else None
    rrect(c, 180, 690, 720, 120, 20); fillstroke(c, WHITE, INK, 11); text(c, "ACTUALLY VANISHING:", 540, 770, 54, INK)
    if t > hit: k = 1 + 1.4 * math.exp(-(t - hit) * 12); c.save(); c.translate(540, 1010); c.scale(k, k); text(c, "0", 0, 110, 330, RED, outline=30); c.restore()


def s_trap(c, ck, lips, t):
    d0, d1 = ck.times[TRAP]; l0, l1 = ck.times[LOOP]; f = lambda a, b, q: a + (b - a) * q; T = [f(d0, d1, 0.42), f(d0, d1, 0.62), l0 + (l1 - l0) * 0.25, l0 + (l1 - l0) * 0.60]; bg(c, (0.92, 0.84, 0.98), (0.92, 0.84, 0.98), False); cam(c, z=1.03, shake=sum(kick(t, x, 12, 0.2) for x in T) + 6 * (t > T[3]), t=t); X, Y, R = 540, 1290, 370; sp = 1.2 if t < T[3] else 5.0
    c.arc(X, Y, R, 0, 7); stroke(c, WHITE, 60); c.arc(X, Y, R, 0, 7); c.set_dash([60, 34], -t * 160 * sp); stroke(c, (0.62, 0.46, 0.80), 16); c.set_dash([])
    for i, (a, lab, col) in enumerate(((-90, "FEAR", RED), (0, "SHRINKS A BIT", (0.58, 0.40, 0.76)), (90, "HE CHECKS", BLUE), (180, "MORE FEAR", RED))):
        k = ease_back((t - T[i]) / 0.25) if t > T[i] else 0; px, py = ((540, 915), (775, 1080), (540, 1665), (255, 1505))[i]; tag(c, lab, px, py, k, 60, WHITE, col, 0.03 * (-1) ** i)
    turtle(c, 505, 1405, 1.35, t, 1 - 0.38 * (t > T[1]) * ease_out((t - T[1]) / 0.3) - 0.14 * (t > T[3]) * (0.5 + 0.5 * math.sin(t * 12)), "shock" if t > T[0] else "happy")


def s_tv(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(TV)][0]; d0, d1 = ck.times[TV]; m = d0 + (d1 - d0) * 0.66; bg(c, (0.62, 0.52, 0.44), (0.44, 0.34, 0.30)); cam(c, z=1.03 + 0.04 * ease_inout((t - m) / 0.4), y=CY - 20, shake=kick(t, m, 14), t=t); c.move_to(470, 760); c.line_to(400, 640); c.move_to(610, 760); c.line_to(690, 630); stroke(c, INK, 13); rrect(c, 150, 750, 780, 660, 50); fillstroke(c, (0.60, 0.38, 0.24), INK, 14); rrect(c, 196, 796, 560, 560, 60); fillstroke(c, (0.78, 0.92, 0.94), INK, 12); [(c.arc(842, 880 + 110 * i, 38, 0, 7), fillstroke(c, GOLD, INK, 9), c.move_to(842, 880 + 110 * i), c.line_to(842 + 24 * math.cos(i + 1), 880 + 110 * i + 24 * math.sin(i + 1)), stroke(c, INK, 8)) for i in range(2)]; [(c.move_to(806, 1120 + 34 * i), c.line_to(880, 1120 + 34 * i)) for i in range(6)]; stroke(c, INK, 9)
    c.save(); rrect(c, 202, 802, 548, 548, 56); c.clip(); character(c, "doc", 390, 1640, 2.5, "point", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 210, 1230, 540, 100, 0); fillstroke(c, RED if t > m else INK, INK, 6); text(c, "IT'S ONLY FEAR" if t > m else "SPECIAL REPORT", 478, 1300, 60, WHITE); [(c.move_to(200, 800 + (90 * i + 60 * t) % 560), c.line_to(752, 800 + (90 * i + 60 * t) % 560)) for i in range(7)]; c.set_source_rgba(1, 1, 1, 0.20); c.set_line_width(8); c.stroke(); c.restore()
    for i, x in enumerate((180, 520, 860)): turtle(c, x - 20, 1830, 1.12, t, 0.15 + 0.85 * ease_back((t - m - 0.12 * i) / 0.4) if t > m + 0.12 * i else 0.15, "happy" if t > m + 0.2 else "shock", 1, i, False, CAPS[i + 1])


def s_halved(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HALVED)][0]; d0, d1 = ck.times[HALVED]; m = d0 + (d1 - d0) * 0.70; q = ease_out((t - t0 - 0.15) / 0.5); q2 = ease_out((t - m + 0.1) / 0.35); bg(c, (0.82, 0.95, 0.84), (0.60, 0.80, 0.62)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); h1, h2 = 760 * q, 350 * q2
    for x, h, col, lab in ((290, h1, RED, "BEFORE"), (790, h2, (0.30, 0.72, 0.42), "NEXT DAY")): rrect(c, x - 150, 1690 - h, 300, h + 4, 14); fillstroke(c, col, INK, 12); text(c, lab, x, 1780, 66, INK)
    if t > m: turtle(c, 780, 1690 - h2 - 4, 1.25, t, 1, "happy", 1, 0, True); tag(c, "38 CASES", 790, 1040, ease_back((t - m) / 0.25), 78, INK, WHITE, 0.03); hearts(c, 790, 1000, t, 5, 200, 170)
    turtle(c, 280, 1690 - h1 - 4, 1.15, t, 0.3 + 0.3 * math.sin(t * 6), "shock")


def s_relax(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(RELAX)][0]; d0, d1 = ck.times[RELAX]; m = d1 - 0.42; bg(c, (0.78, 0.90, 1.0), (0.98, 0.88, 0.64)); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, m, 12), t=t); c.arc(900, 770, 82, 0, 7); fillstroke(c, GOLD, INK, 10)
    k = ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0; c.save(); c.translate(270, 1010); c.rotate(-0.06 + 0.03 * math.sin(t * 40) * (t < m)); SC(c, k); rrect(c, -180, -300, 360, 600, 46); fillstroke(c, (0.14, 0.14, 0.18), INK, 12); rrect(c, -154, -264, 308, 528, 26); fillstroke(c, WHITE, INK, 6); rrect(c, -136, -200, 272, 260, 20); fillstroke(c, (1.0, 0.86, 0.40), INK, 7); text(c, "YOURS IS", 0, -122, 50, INK); text(c, "VANISHING", 0, -58, 46, RED); text(c, "SHARE NOW!", 0, 18, 38, INK); [rrect(c, -120, 92 + 48 * i, 240 - 60 * i, 26, 12) or fillstroke(c, (0.86, 0.88, 0.92), (0.86, 0.88, 0.92), 1) for i in range(3)]; c.restore()
    man(c, 300, 1810, 1.95, t, "deadpan", 1, BLUE); c.save(); c.translate(730, 1700); [(c.move_to(d * 210, 70), c.line_to(d * 150, -10)) for d in (-1, 1)]; stroke(c, INK, 18); rrect(c, -250, -40, 500, 44, 18); fillstroke(c, RED, INK, 11); c.restore(); turtle(c, 700, 1662, 1.75, t, 1, "happy", 1, 0, True); speech(c, 760, 1140, "STILL HERE.", ease_back((t - m) / 0.25) if t > m else 0, (120, 170), 76)


DRAW = [s_panic, s_rumour, s_pork, s_hold, s_day, s_zero, s_trap, s_tv, s_halved, s_relax]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"feet": 1.8, "psst": 0.22, "slurpin": 0.5, "buzzer": 0.55, "rope": 0.7, "peg": 0.15, "count": 0.9, "zerod": 0.5, "blipa": 0.2, "tvon": 0.5, "popout": 0.3, "downs": 0.5, "chill": 0.8, "stampr": 0.3}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f; r0, r1 = S(RUMOUR), E(RUMOUR)
    ev = [(0.0, "feet"), (F(PANIC, 0.78), "stampr"), (F(PORK, 0.52), "slurpin"), (E(PORK) + 0.10, "buzzer"), (S(HOLD) + 0.2, "rope"), (F(HOLD, 0.55) + 0.05, "peg"), (S(DAY) + 0.2, "count"), (E(ZERO) - 0.38, "zerod"), (F(TRAP, 0.42), "blipa"), (F(TRAP, 0.62), "blipa"), (F(LOOP, 0.25), "blipa"), (F(LOOP, 0.60), "blipa"), (S(TV) + 0.15, "tvon"), (F(TV, 0.66), "popout"), (F(HALVED, 0.70) - 0.1, "downs"), (E(RELAX) - 0.40, "chill")]
    ev += [(r0 + 0.35 + (r1 - r0 - 0.6) * i / 3, "psst") for i in range(4)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "feet": return 0.10 * S(120) * np.exp(-(t % 0.11) * 45) * fade + 0.03 * lo(5) * fade
    if kind == "psst": return 0.08 * (nz - lo(3)) * fade
    if kind == "slurpin": return 0.11 * S(720 - 520 * t / d + 18 * S(20)) * fade
    if kind == "buzzer": return 0.08 * np.sign(S(146)) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 10)
    if kind == "rope": return 0.06 * S(230 + 60 * S(4)) * (0.6 + 0.4 * np.sign(S(33))) * fade
    if kind == "peg": return 0.24 * lo(2) * np.exp(-t * 70) + 0.12 * S(900) * np.exp(-t * 50)
    if kind == "count": return 0.07 * S(500 + 700 * t / d) * (0.5 + 0.5 * np.sign(S(22))) * fade
    if kind == "zerod": return 0.08 * (S(659) * (t < 0.18) + S(523) * (t >= 0.18)) * np.exp(-(t % 0.18) * 6)
    if kind == "blipa": return 0.11 * S(620 + 500 * t / d) * fade
    if kind == "tvon": return 0.06 * lo(2) * np.exp(-t * 7) + 0.04 * S(1200 - 900 * np.exp(-t * 14)) * fade
    if kind == "popout": return 0.14 * S(320 + 1500 * t) * fade
    if kind == "downs": return 0.09 * S(820 - 560 * t / d) * fade
    if kind == "stampr": return 0.28 * S(110) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 40)
    return 0.06 * sum(S(f) * (t > i * 0.1) * np.exp(-np.maximum(0, t - i * 0.1) * 5) for i, f in enumerate((587, 740, 880)))
