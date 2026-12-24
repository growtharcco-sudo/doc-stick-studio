"""168 "Drunk on zero drinks": hand-animated Reel. A cowboy, a breath test, and a pub nobody knew he was running."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti

# beats (briefs/168_drunk_on_zero_drinks.json)
HOOK, CHURCH, ROOM, RISE, PUB, PASTA, COURT, END = range(8)
SHOTS = [HOOK, CHURCH, ROOM, RISE, PUB, PASTA, COURT, END]
HAT, HAT2, WOOD, WOOD2, DARKW, GUT, GUT2, YEAST, FOAM, BEER, GREEN, SCRUB, STEEL = (0.78, 0.58, 0.36), (0.50, 0.32, 0.20), (0.62, 0.42, 0.28), (0.46, 0.30, 0.20), (0.30, 0.18, 0.14), (0.96, 0.62, 0.62), (0.80, 0.40, 0.44), (0.98, 0.90, 0.70), (1.0, 0.98, 0.92), (0.96, 0.68, 0.18), (0.26, 0.62, 0.40), (0.36, 0.72, 0.72), (0.78, 0.82, 0.86)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def cowboy(c, x, y, s, t, mood="drunk", pose="deadpan", face=1, sway=1.0):
    """The Texas man: cowboy hat, moustache. mood: drunk | shock | plain."""
    c.save(); c.translate(x, y); c.scale(s * face, s); c.rotate(0.10 * math.sin(t * 2.1) * sway); [(c.move_to(0, -82), c.line_to(d * 22 + 5 * math.sin(t * 2.1) * sway, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5); c.move_to(0, -182); c.line_to(0, -82); stroke(c, INK, 5.5); _limbs(c, pose, t, 5.5, "boy")
    c.translate(0, -214); c.rotate(0.14 * math.sin(t * 2.1 + 0.9) * sway); c.scale(1.18, 1.18); c.arc(0, 0, 28, 0, 7); fillstroke(c, WHITE, INK, 5)
    if mood == "drunk":
        for d in (-1, 1):
            c.new_sub_path(); [c.line_to(d * 11 + (0.9 * i / 2.6) * math.cos(i * 0.5 + t * 7 * d), -3 + (0.9 * i / 2.6) * math.sin(i * 0.5 + t * 7 * d)) for i in range(26)]; stroke(c, INK, 2.2); oval(c, d * 19, 9, 6, 4); c.set_source_rgba(0.96, 0.36, 0.40, 0.75); c.fill()
        c.arc(4, 9, 10, 0.12 * math.pi, 0.8 * math.pi); stroke(c, INK, 3)
    else:
        for d in (-1, 1): c.arc(d * 10, -4, 7 if mood == "shock" else 3.4, 0, 7); (fillstroke(c, WHITE, INK, 2.4), c.arc(d * 10, -4, 2.6, 0, 7)) if mood == "shock" else None; c.set_source_rgb(*INK); c.fill()
        if mood == "shock": oval(c, 0, 17, 5, 6); fillstroke(c, INK, INK, 1)
    for d in (-1, 1): c.move_to(0, 5); c.curve_to(d * 6, 1, d * 14, 3, d * 20, 9); c.curve_to(d * 12, 12, d * 5, 12, 0, 9); c.close_path(); fillstroke(c, HAT2, INK, 1.8)
    c.translate(0, -17); c.rotate(-0.06); c.move_to(-22, 0); c.curve_to(-24, -26, -16, -34, 0, -26); c.curve_to(16, -34, 24, -26, 22, 0); c.close_path(); fillstroke(c, HAT, INK, 4); c.rectangle(-22, -8, 44, 7); c.set_source_rgb(*RED); c.fill(); c.move_to(-50, -10); c.curve_to(-30, 6, 30, 6, 50, -10); c.curve_to(34, 14, -34, 14, -50, -10); c.close_path(); fillstroke(c, HAT, INK, 4); c.restore()


def hic(c, x, y, t, n=5):
    for i in range(n): k = (t * 0.6 + i / n) % 1; c.arc(x + 34 * math.sin(k * 7 + i * 2), y - 230 * k, 9 + 12 * k, 0, 7); c.set_source_rgba(1, 1, 1, 0.8 * (1 - k)); c.fill_preserve(); c.set_source_rgba(*INK, 1 - k); c.set_line_width(5); c.stroke()


def meter(c, x, y, s, val, r=0.0, col=RED, shake=0.0):
    """Breath tester."""
    c.save(); c.translate(x + shake * math.sin(x + val * 900), y); c.rotate(r); c.scale(s, s); rrect(c, -26, -250, 52, 80, 14); fillstroke(c, WHITE, INK, 10); rrect(c, -140, -190, 280, 400, 40); fillstroke(c, (0.24, 0.28, 0.36), INK, 13); rrect(c, -112, -156, 224, 134, 16); fillstroke(c, (0.80, 0.92, 0.72), INK, 9); text(c, f"{val:.2f}", 0, -60, 92, col); [(c.arc(-70 + 70 * i, 40, 23, 0, 7), fillstroke(c, (RED, GOLD, GREEN)[i], INK, 7)) for i in range(3)]; text(c, "BREATH TEST", 0, 140, 34, WHITE); c.restore()


def mug(c, x, y, s, fill=1.0, r=0.0, t=0):
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, 40, -80, 50, 74, 22); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*WHITE); c.set_line_width(9); c.stroke(); rrect(c, -54, -110, 108, 126, 12); fillstroke(c, (0.92, 0.96, 1.0), INK, 9); h = 108 * clamp(fill)
    if h > 6: rrect(c, -46, 8 - h, 92, h, 8); c.set_source_rgb(*BEER); c.fill(); [(c.arc(-26 + 26 * i, 0 - (t * 40 + 30 * i) % max(h - 8, 1), 4, 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for i in range(3)]
    if fill > 0.95: [(c.arc(-40 + 27 * i, -112 - 7 * (i % 2), 21, 0, 7), fillstroke(c, FOAM, INK, 7)) for i in range(4)]; c.rectangle(-46, -110, 92, 18); c.set_source_rgb(*FOAM); c.fill()
    c.restore()


def yeast(c, x, y, s, t, mood="happy", hat="", seed=0, r=0.0):
    """A yeast cell with a bud on its shoulder."""
    if s < 0.03: return
    c.save(); c.translate(x, y - 10 * abs(math.sin(t * 6 + seed)) * s); c.rotate(r + 0.07 * math.sin(t * 5 + seed)); c.scale(s, s); [(c.move_to(d * 58, 10), c.curve_to(d * 90, 0, d * 92, -30, d * 100, -48 - 14 * math.sin(t * 8 + seed + d))) for d in (-1, 1)]; stroke(c, INK, 10); [(c.move_to(d * 22, 60), c.line_to(d * 26, 96), c.line_to(d * 42, 96)) for d in (-1, 1)]; stroke(c, INK, 10); c.arc(50, -50, 26, 0, 7); fillstroke(c, YEAST, INK, 9); oval(c, 0, 0, 68, 72); fillstroke(c, YEAST, INK, 11)
    for d in (-1, 1): c.arc(d * 24, -12, 14, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(d * 24 + 3, -10, 6, 0, 7); c.set_source_rgb(*INK); c.fill(); oval(c, d * 42, 14, 10, 7); c.set_source_rgba(0.96, 0.46, 0.46, 0.6); c.fill()
    c.move_to(-20, 16); c.curve_to(-14, 44, 14, 44, 20, 16); c.close_path(); fillstroke(c, RED, INK, 6)
    if hat == "bar": c.move_to(-34, 34); c.line_to(34, 34); c.line_to(40, 62); c.line_to(-40, 62); c.close_path(); fillstroke(c, WHITE, INK, 6); [(c.move_to(0, 46), c.line_to(d * 22, 36), c.line_to(d * 22, 56), c.close_path(), fillstroke(c, RED, INK, 4)) for d in (-1, 1)]
    if hat == "party": c.save(); c.translate(-14, -66); c.rotate(-0.2); c.move_to(-26, 0); c.line_to(0, -62); c.line_to(26, 0); c.close_path(); fillstroke(c, BLUE, INK, 7); c.arc(0, -64, 9, 0, 7); fillstroke(c, GOLD, INK, 5); c.restore()
    c.restore()


def pretzel(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for col, w_ in ((INK, 34), ((0.80, 0.50, 0.24), 18)): c.move_to(-34, 40); c.curve_to(30, -10, 74, -60, 34, -62); c.curve_to(10, -62, 0, -36, 0, -30); c.curve_to(0, -36, -10, -62, -34, -62); c.curve_to(-74, -60, -30, -10, 34, 40); stroke(c, col, w_)
    c.restore()


def loaf(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-60, 50); c.line_to(-60, -16); c.curve_to(-92, -70, -20, -74, 0, -62); c.curve_to(20, -74, 92, -70, 60, -16); c.line_to(60, 50); c.close_path(); fillstroke(c, (0.98, 0.86, 0.62), INK, 20); c.set_source_rgb(0.72, 0.46, 0.24); c.set_line_width(8); c.move_to(-58, 46); c.line_to(-58, -16); c.stroke(); c.restore()


def spaghetti(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(7):
        for col, w_ in ((INK, 17), ((0.98, 0.84, 0.44), 9)): c.move_to(-84 + 8 * i, 0); c.curve_to(-60 + 10 * i, -90 + 6 * i, 40 - 6 * i, -84 + 8 * i, 78 - 7 * i, 0); stroke(c, col, w_)
    oval(c, 0, -58, 44, 24); fillstroke(c, RED, INK, 8); c.move_to(-130, -6); c.line_to(130, -6); c.curve_to(110, 60, -110, 60, -130, -6); c.close_path(); fillstroke(c, WHITE, INK, 10); c.restore()


def barrel(c, x, y, s, lab="", r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(-80, -100); c.curve_to(-116, -40, -116, 40, -80, 100); c.line_to(80, 100); c.curve_to(116, 40, 116, -40, 80, -100); c.close_path(); fillstroke(c, WOOD, INK, 11); [(c.move_to(q, -98), c.curve_to(q * 1.35, -40, q * 1.35, 40, q, 98)) for q in (-28, 28)]; stroke(c, WOOD2, 6); [(c.move_to(-98, yy), c.curve_to(-40, yy + 10, 40, yy + 10, 98, yy), stroke(c, INK, 19), c.move_to(-98, yy), c.curve_to(-40, yy + 10, 40, yy + 10, 98, yy), stroke(c, STEEL, 8)) for yy in (-62, 58)]; (text(c, lab, 0, 16, 50, WHITE) if lab else None); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.50); v = 0.37 * ease_out((t - 0.25) / (m - 0.35)) if t > 0.25 else 0; bg(c, (0.80, 0.92, 0.94), (0.60, 0.76, 0.80)); cam(c, z=1.02 + 0.03 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 12) + kick(t, m, 24), t=t); [(c.move_to(0, q), c.line_to(W, q)) for q in (1180, 1370)]; c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(8); c.stroke(); rrect(c, 60, 700, 330, 150, 18); fillstroke(c, RED, INK, 12); text(c, "ER", 225, 815, 110, WHITE)
    cowboy(c, 340, 1810, 3.1, t, "drunk" if t < m + 0.25 else "shock"); hic(c, 470, 1110, t); meter(c, 800, 1150, 1.28, v, 0.05, RED, 5 if v < 0.369 else 0)
    if t > 0.25 and v > 0.3: burst(c, 800, 1150, (t - m + 0.12) / 0.5, 230, 440, 16, RED, 14)
    if t > m: slam(c, "DRINKS: 0", 700, 1600, 116, t, m + 0.1, -0.05)


def s_church(c, ck, lips, t):
    t0 = ck.scene_t[CHURCH][0]; m = at(ck, CHURCH, 0.58); bg(c, (0.94, 0.88, 0.78), (0.66, 0.46, 0.36)); cam(c, z=1.03, shake=kick(t, m, 18), t=t)
    for i, x in enumerate((230, 850)):
        c.move_to(x - 120, 1240); c.line_to(x - 120, 860); c.curve_to(x - 120, 720, x + 120, 720, x + 120, 860); c.line_to(x + 120, 1240); c.close_path(); c.save(); c.clip_preserve(); [(c.rectangle(x - 120 + 80 * a, 720 + 87 * b, 80, 87), c.set_source_rgb(*((0.98, 0.78, 0.36), (0.50, 0.76, 0.92), (0.94, 0.52, 0.52), (0.60, 0.82, 0.58))[(a * 2 + b + i) % 4]), c.fill()) for a in range(3) for b in range(6)]; [(c.move_to(x - 120 + 80 * a, 700), c.line_to(x - 120 + 80 * a, 1240)) for a in (1, 2)]; [(c.move_to(x - 120, 720 + 87 * b), c.line_to(x + 120, 720 + 87 * b)) for b in range(1, 6)]; stroke(c, INK, 7); c.restore(); stroke(c, INK, 14)
    character(c, "girl", 850, 1790, 2.6, "deadpan" if t < m else "shocked", t, -1, t % 3 < 0.1); cowboy(c, 390, 1790, 2.7, t, "plain" if t < t0 + 0.7 else "drunk", sway=0.2 + clamp((t - t0 - 0.6) / 0.8) * (1 if t < m else 1.6)); (hic(c, 480, 1180, t) if t > t0 + 0.8 else None)
    for yy, xx in ((1700, 0),): rrect(c, 60 + xx, yy, 960, 60, 16); fillstroke(c, WOOD, INK, 12); c.rectangle(90, yy + 60, 900, 170); fillstroke(c, WOOD2, INK, 12); [(c.rectangle(130 + 220 * i, yy + 86, 160, 120), fillstroke(c, WOOD, INK, 7)) for i in range(4)]
    tag(c, "SUNDAY, 11 AM", 540, 760, pop(t, t0 + 0.25), 70, INK, GOLD, -0.03); tag(c, "HIC!", 560, 1330, pop(t, m), 110, WHITE, RED, 0.08)


def s_room(c, ck, lips, t):
    t0 = ck.scene_t[ROOM][0]; a, m = at(ck, ROOM, 0.26), at(ck, ROOM, 0.52); f = at(ck, ROOM, 0.80)
    if t < m:
        bg(c, (0.86, 0.94, 0.92), (0.62, 0.78, 0.78)); cam(c, z=1.03, shake=kick(t, a, 12), t=t); character(c, "doc", 260, 1790, 2.7, "deadpan" if t < a else "think", t, 1, t % 3 < 0.1); speech(c, 520, 860, "SURE, BUDDY.", pop(t, t0 + 0.3) if t < a else 0, (-160, 250), 82)
        c.save(); c.translate(730, 1700); c.save(); c.translate(0, -230); c.rotate(-0.05); rrect(c, -270, -240, 540, 250, 30); fillstroke(c, HAT2, INK, 13); rrect(c, -236, -210, 472, 200, 18); fillstroke(c, (0.90, 0.80, 0.66), INK, 7); c.restore(); rrect(c, -270, -220, 540, 240, 30); fillstroke(c, HAT, INK, 13); c.rectangle(-270, -120, 540, 20); c.set_source_rgb(*HAT2); c.fill(); c.restore()
        for i in range(9): q = clamp((t - a - 0.09 * i) / 0.75); c.save(); c.translate(730 + (i - 4) * 74 * q, 1470 - 620 * math.sin(math.pi * 0.62 * q) + 60 * (i % 3) * q); c.rotate(q * (i - 4) * 0.5); (((rrect(c, -34, -44, 68, 40, 16), fillstroke(c, (BLUE, PINK, GOLD)[i % 3], INK, 7), rrect(c, -34, -20, 100, 36, 16), fillstroke(c, (BLUE, PINK, GOLD)[i % 3], INK, 7)) if i % 2 else (c.move_to(-50, -40), c.line_to(50, -40), c.line_to(44, 40), c.line_to(6, 40), c.line_to(0, -4), c.line_to(-6, 40), c.line_to(-44, 40), c.close_path(), fillstroke(c, (WHITE, RED, GREEN)[i % 3], INK, 7))) if 0 < q else None); c.restore()
        tag(c, "BOTTLES FOUND: 0", 540, 790, pop(t, a + 0.35), 72, WHITE, BLUE, -0.02)
    else:
        bg(c, (0.72, 0.80, 0.84), (0.54, 0.62, 0.66)); cam(c, z=1.03, shake=kick(t, m, 20), t=t); rrect(c, 130, 700, 820, 1010, 26); fillstroke(c, (0.90, 0.94, 0.94), INK, 16); c.rectangle(138, 1460, 804, 242); c.set_source_rgb(0.66, 0.74, 0.76); c.fill(); cowboy(c, 400, 1660, 2.35, t, "plain", sway=0.2)
        n = int(clamp((t - f + 0.35) / 0.9) * 3 + 0.99) if t > f - 0.35 else 0; rrect(c, 580, 1450, 310, 34, 10); fillstroke(c, WOOD, INK, 10); [(c.rectangle(x, 1484, 22, 180), fillstroke(c, WOOD2, INK, 8)) for x in (610, 838)]; (pretzel(c, 640, 1395, 0.8) if n > 0 else None); (spaghetti(c, 770, 1415, 0.62) if n > 1 else None); (loaf(c, 735, 1290, 0.75, 0.1) if n > 2 else None)
        c.save(); c.translate(740, 880); c.arc(0, 0, 98, 0, 7); fillstroke(c, WHITE, INK, 12); q = (t - m) * 5; c.move_to(0, 0); c.line_to(70 * math.sin(q), -70 * math.cos(q)); c.move_to(0, 0); c.line_to(44 * math.sin(q / 12), -44 * math.cos(q / 12)); stroke(c, INK, 11); c.restore(); [(c.move_to(x, 700), c.line_to(x, 700 + 1010 * ease_out((t - m) / 0.2))) for x in (190, 330, 470, 610, 750, 890)]; stroke(c, INK, 14); [(c.move_to(x, 700), c.line_to(x, 700 + 1010 * ease_out((t - m) / 0.2))) for x in (190, 330, 470, 610, 750, 890)]; c.set_source_rgba(0.62, 0.68, 0.74, 1); c.set_line_width(5); c.stroke()
        tag(c, "24 HOURS", 740, 1070, 1, 60, WHITE, BLUE); tag(c, "NO BOOZE. ONLY SNACKS.", 540, 1790, pop(t, f), 66, INK, GOLD, -0.02); c.arc(180, 660, 0.1, 0, 7); c.new_path()


def s_rise(c, ck, lips, t):
    t0 = ck.scene_t[RISE][0]; m = at(ck, RISE, 0.72); k = ease_inout((t - t0 - 0.15) / (m - t0 - 0.05)); bg(c, (0.99, 0.93, 0.80), (0.84, 0.70, 0.54)); cam(c, z=1.03 + 0.04 * ease_inout((t - m) / 0.3), shake=kick(t, m, 24), t=t); rrect(c, 90, 700, 900, 640, 26); fillstroke(c, WHITE, INK, 14); text(c, "ALCOHOL IN HIS BLOOD", 540, 790, 62, INK); c.move_to(170, 850); c.line_to(170, 1270); c.line_to(930, 1270); stroke(c, INK, 11); [(c.move_to(180, q), c.line_to(925, q)) for q in (1160, 1050, 940)]; c.set_source_rgba(0, 0, 0, 0.10); c.set_line_width(6); c.stroke()
    F = lambda q: 1262 - 360 * (3 * q * q - 2 * q ** 3) - 14 * math.sin(q * 19) * q; c.new_path(); [c.line_to(175 + 720 * (i / 60) * k, F(i / 60 * k)) for i in range(61)]; stroke(c, RED, 20); hx, hy = 175 + 720 * k, F(k); mug(c, hx, hy + 30, 0.8, 1, 0.1 * math.sin(t * 6), t); text(c, "BREAKFAST", 270, 1325, 40, INK); text(c, "LATER", 860, 1325, 40, INK)
    cowboy(c, 300, 1840, 1.6, t, "plain" if k < 0.4 else "drunk", sway=0.2 + 1.3 * k); (hic(c, 400, 1560, t, 3) if k > 0.5 else None); character(c, "doc", 820, 1830, 1.95, "think" if t < m else "shocked", t, -1, t % 3 < 0.1); (slam(c, "0.12%", 380, 1000, 118, t, m, -0.06), text(c, "?!", 660, 1560, 130, RED)) if t > m else None


def s_pub(c, ck, lips, t):
    t0 = ck.scene_t[PUB][0]; a, m = at(ck, PUB, 0.32), at(ck, PUB, 0.60)
    if t < a:
        q = ease_in((t - a + 0.5) / 0.5) if t > a - 0.5 else 0; z = 1.03; bg(c, (0.99, 0.93, 0.80), (0.84, 0.70, 0.54)); cam(c, z=z, shake=kick(t, t0 + 0.1, 8), t=t); cowboy(c, 540, 1840, 3.3, t, "plain", sway=0.0); p = 1 + 0.06 * math.sin(t * 12) + 14 * q; c.save(); c.translate(540, 1420); c.scale(p, p); c.arc(0, 0, 130, 0, 7); fillstroke(c, GUT, INK, 13); (mug(c, -8, 50, 1.0, 1, 0, t) if q < 0.3 else None); c.restore(); (tag(c, "SECRET BAR FOUND", 540, 790, pop(t, t0 + 0.25), 78, WHITE, RED, -0.02) if q < 0.05 else None); return
    bg(c, GUT, GUT2); cam(c, z=1.03, shake=kick(t, a, 18) + kick(t, m, 14), t=t); [(c.move_to(-20, 700 + 170 * i), c.curve_to(240, 640 + 170 * i + 14 * math.sin(t * 2 + i), 380, 780 + 170 * i, 540, 710 + 170 * i), c.curve_to(700, 640 + 170 * i, 860, 780 + 170 * i, 1100, 700 + 170 * i)) for i in range(5)]; c.set_source_rgba(*GUT2, 0.55); c.set_line_width(22); c.stroke()
    [(c.move_to(x, 630), c.line_to(x, 720)) for x in (280, 800)]; stroke(c, INK, 12); c.save(); c.translate(540, 800); c.rotate(0.03 * math.sin(t * 3)); rrect(c, -350, -100, 700, 210, 30); fillstroke(c, DARKW, INK, 14); text(c, "THE GUT PUB", 0, 0, 102, GOLD); text(c, "OPEN 24 HOURS", 0, 76, 54, WHITE); c.restore()
    [yeast(c, x, y, s, t, hat=h, seed=i) for i, (x, y, s, h) in enumerate(((180, 1130, 0.95, "party"), (900, 1120, 0.95, ""), (330, 1330, 1.05, "bar"), (560, 1290, 1.15, "bar"), (780, 1340, 1.0, "")))]
    rrect(c, 40, 1410, 1000, 66, 18); fillstroke(c, WOOD, INK, 13); c.rectangle(70, 1476, 940, 390); fillstroke(c, WOOD2, INK, 13); [barrel(c, 220 + 320 * i, 1670, 1.15) for i in range(3)]; [mug(c, 150 + 195 * i, 1398, 0.72, clamp((t - a - 0.12 * i) / 0.5), 0, t) for i in range(5)]
    if t > m: tag(c, "BREWER'S YEAST", 540, 1670, pop(t, m), 96, INK, WHITE, -0.03)


def s_pasta(c, ck, lips, t):
    t0 = ck.scene_t[PASTA][0]; m = at(ck, PASTA, 0.52); bg(c, GUT, GUT2); cam(c, z=1.03, shake=kick(t, m, 14) + 2 * (t > m), t=t); T = t - t0
    rrect(c, -20, 1290, 480, 44, 12); fillstroke(c, INK, INK, 6); rrect(c, 640, 1290, 480, 44, 12); fillstroke(c, INK, INK, 6); [(c.arc(x, 1312, 14, 0, 7), c.set_source_rgb(*STEEL), c.fill()) for x in [40 + 80 * i for i in range(5)] + [700 + 80 * i for i in range(5)]]
    for i in range(6):
        x = -140 + 330 * (T * 1.15 - i * 0.62) + 150
        if -100 < x < 430: (loaf(c, x, 1236, 0.95), pretzel(c, x, 1240, 1.0), spaghetti(c, x, 1262, 0.75))[0:0]; (loaf if i % 3 == 0 else spaghetti if i % 3 == 1 else pretzel)(c, x, 1262 if i % 3 == 1 else 1240, 0.9 if i % 3 != 1 else 0.72)
        X = 640 + 330 * (T * 1.15 - i * 0.62 - 1.0)
        if 640 < X < 1160: mug(c, X, 1274, 0.92, 1, 0, t)
    j = 6 * math.sin(t * 34); c.save(); c.translate(540 + j * 0.4, 1130); c.scale(1.05, 1.05); rrect(c, -150, -220, 300, 440, 34); fillstroke(c, STEEL, INK, 14); c.arc(0, -90, 82, 0, 7); fillstroke(c, (0.94, 0.80, 0.44), INK, 11); c.save(); c.arc(0, -90, 76, 0, 7); c.clip(); yeast(c, 0, -70, 0.86, t); c.restore(); [(c.arc(-60 + 60 * i, 60, 18, 0, 7), fillstroke(c, (RED, GOLD, GREEN)[(i + int(t * 6)) % 3], INK, 7)) for i in range(3)]; text(c, "YEAST", 0, 160, 78, INK); c.rectangle(-36, -300, 72, 82); fillstroke(c, STEEL, INK, 12); c.restore(); [puff(c, 540, 800, ((t * 1.3 + i / 3) % 1), 0.8, 6, i) for i in range(3)]
    tag(c, "IN: CARBS", 215, 1090, pop(t, t0 + 0.2), 62, INK, WHITE, -0.04); tag(c, "OUT: ALCOHOL", 852, 1040, pop(t, m), 44, WHITE, RED, 0.03); [yeast(c, 180 + 240 * i, 1640 + 60 * (i % 2), 1.1, t, hat=("party", "", "bar", "party")[i], seed=i * 1.7) for i in range(4)]; (confetti(c, t, 36, 1400) if t > m else None)


def s_court(c, ck, lips, t):
    t0 = ck.scene_t[COURT][0]; a, m = at(ck, COURT, 0.44), at(ck, COURT, 0.76); bg(c, (0.88, 0.80, 0.68), (0.62, 0.44, 0.32)); cam(c, z=1.03, shake=kick(t, a, 24) + kick(t, m, 24), t=t); tag(c, "BELGIUM, 2024", 540, 740, pop(t, t0 + 0.2) if t < a else 0, 74, INK, GOLD, -0.02)
    character(c, "doc", 290, 1500, 2.0, "deadpan", t, 1, t % 3 < 0.1); c.save(); c.translate(290, 1080); [(c.arc(d * 62 + 0, 0 + 24 * i, 24, 0, 7), fillstroke(c, WHITE, INK, 7)) for d in (-1, 1) for i in range(4)]; [(c.arc(-46 + 23 * i, -44 - 14 * math.sin(math.pi * i / 4), 25, 0, 7), fillstroke(c, WHITE, INK, 7)) for i in range(5)]; c.restore(); rrect(c, 60, 1330, 460, 60, 14); fillstroke(c, WOOD, INK, 13); c.rectangle(90, 1390, 400, 420); fillstroke(c, WOOD2, INK, 13); text(c, "JUDGE", 290, 1560, 88, GOLD)
    q = math.sin(math.pi * clamp((t - a + 0.18) / 0.36)); c.save(); c.translate(560, 1300); c.rotate(0.1 - 0.9 * q); c.rectangle(-9, -150, 18, 150); fillstroke(c, WOOD, INK, 8); rrect(c, -62, -200, 124, 66, 14); fillstroke(c, WOOD2, INK, 10); c.restore()
    k = pop(t, m, 0.3); x = 800; character(c, "boy", x, 1800, 2.5, "shrug" if t > m else "deadpan", t, -1, t % 3 < 0.1)
    if t > m: b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, 1800); c.scale(2.5, 2.5); c.translate(0, b); c.move_to(-24, -168); c.line_to(24, -168); c.line_to(30, -80); c.line_to(-30, -80); c.close_path(); fillstroke(c, BEER, INK, 4.5); text(c, "BREWERY", 0, -128, 9.5, INK); text(c, "STAFF", 0, -106, 14, INK); c.restore(); mug(c, 990, 1420, 0.9 * k, 1, 0.1, t); tag(c, "WHERE DO YOU WORK?", 540, 960, 0, 60); tag(c, "WORKS AT A BREWERY", 570, 930, k, 62, INK, GOLD, 0.0)
    if t > a: slam(c, "NOT GUILTY", 540, 780, 124, t, a, -0.03, GREEN)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.42); e = ck.times[END][1] + 0.35; bg(c, (0.98, 0.86, 0.84), (0.78, 0.58, 0.56)); cam(c, z=1.03 + 0.05 * ease_inout((t - e) / 0.3), shake=kick(t, m, 14) + kick(t, e, 24), t=t); character(c, "girl", 830, 1790, 2.7, "deadpan" if t < e else "point", t, -1, t % 3 < 0.1)
    c.save(); c.translate(290, 1790); c.rotate(0.07 * math.sin(t * 2)); character(c, "boy", 0, 0, 2.7, "shrug", t, 1, t % 1.4 < 0.7); c.restore(); rrect(c, 60, 1560, 520, 40, 12); fillstroke(c, WOOD, INK, 12); [(c.rectangle(x, 1600, 26, 230), fillstroke(c, WOOD2, INK, 9)) for x in (96, 518)]; spaghetti(c, 190, 1540, 0.8); [mug(c, 350 + 95 * i, 1550, 0.72, 0.12) for i in range(3)]
    if t < e: speech(c, 470, 900, "IT WAS THE PASTA.", pop(t, t0 + 0.3), (-120, 240), 78); tag(c, "SUPER RARE", 760, 1080, pop(t, m) if t > m else 0, 66, WHITE, BLUE, 0.04)
    else: slam(c, "NICE TRY.", 540, 860, 150, t, e, -0.04)


DRAW = [s_hook, s_church, s_room, s_rise, s_pub, s_pasta, s_court, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"beepup": 1.4, "wronga": 0.6, "organ": 2.0, "hicc": 0.3, "rummage": 0.7, "clang": 0.7, "riser": 1.8, "sting": 0.7, "pubby": 2.6, "machine": 2.8, "pourr": 0.8, "gavel": 0.5, "wah": 1.0, "clinkm": 0.4, "nopeb": 0.6}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35
    ev = [(0.2, "beepup"), (A(HOOK, 0.5) + 0.05, "wronga"), (S(CHURCH) + 0.05, "organ"), (A(CHURCH, 0.58), "hicc"), (A(ROOM, 0.26), "rummage"), (A(ROOM, 0.52), "clang"), (S(RISE) + 0.15, "riser"), (A(RISE, 0.72), "sting"), (A(PUB, 0.32), "pubby"), (A(PUB, 0.60), "clinkm"), (S(PASTA) + 0.1, "machine"), (A(PASTA, 0.52), "pourr"), (A(COURT, 0.44), "gavel"), (A(COURT, 0.76), "wah"), (A(END, 0.42), "clinkm"), (e, "nopeb"), (A(HOOK, 0.9), "hicc")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "beepup": q = t % 0.14; return 0.06 * S(700 + 90 * np.floor(t / 0.14)) * (q < 0.07)
    if kind == "wronga": return 0.08 * np.sign(S(np.where(t < 0.25, 180, 130))) * 0.6 * np.minimum(1, (d - t) * 7)
    if kind == "organ": return 0.030 * sum(S(f) + 0.4 * S(2 * f) for f in (262, 330, 392)) * np.minimum(1, t * 8) * np.minimum(1, (d - t) * 2)
    if kind == "hicc": return 0.16 * S(320 + 2600 * t) * np.exp(-t * 14) * np.minimum(1, t * 90)
    if kind == "rummage": return 0.10 * lo(4) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * t))) * fade
    if kind == "clang": return 0.09 * (S(420) + 0.7 * S(1130) + 0.4 * S(1870)) * np.exp(-t * 7)
    if kind == "riser": return 0.07 * S(240 + 620 * (t / d) ** 2) * np.minimum(1, t * 5) * np.minimum(1, (d - t) * 12)
    if kind == "sting": return 0.07 * sum(S(f) for f in (311, 440, 622)) * np.exp(-t * 5)
    if kind == "pubby": q = t % 0.26; i = np.floor(t / 0.26).astype(int); return (0.08 * S(np.array([392, 494, 587, 494, 440, 523, 659, 523, 392, 494, 587])[np.minimum(i, 10)]) * np.exp(-q * 9) + 0.025 * lo(14)) * np.minimum(1, (d - t) * 3)
    if kind == "machine": q = t % 0.31; return (0.14 * S(85) * np.exp(-q * 16) + 0.05 * nz * np.exp(-((t + 0.15) % 0.31) * 45)) * np.minimum(1, (d - t) * 3)
    if kind == "pourr": return 0.09 * lo(7) * fade + 0.05 * S(400 + 700 * t / d + 60 * np.sin(2 * np.pi * 13 * t)) * fade
    if kind == "gavel": return 0.24 * (S(190) + 0.4 * S(520)) * (np.exp(-t * 34) + (t > 0.2) * np.exp(-np.maximum(0, t - 0.2) * 34))
    if kind == "wah": return 0.08 * S(np.where(t < 0.28, 392, np.where(t < 0.56, 370, 349)) + 6 * np.sin(2 * np.pi * 6 * t)) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 4)
    if kind == "clinkm": return 0.08 * (S(2300) + 0.6 * S(3450)) * np.exp(-t * 15)
    return 0.09 * np.sign(S(150)) * 0.6 * ((t % 0.28) < 0.2) * np.minimum(1, (d - t) * 8)
