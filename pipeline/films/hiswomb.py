"""159 "They found his womb": hand-animated Reel. A dad, a hernia, and a womb that never got the delete email."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, _limbs, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.guest import baby
from films.space import oval, heart, hearts
from films.soy import ball
from films.octoheart import confetti

# beats (briefs/159_they_found_his_womb.json)
HOOK, KIDS, KITS, MSG, FAIL, TINY, LATIN, END = range(8)
SHOTS = [HOOK, KIDS, KITS, MSG, FAIL, TINY, LATIN, END]
WOMB, WOMB2, SCRUB, SKY, SCREEN, BAR, GREEN, GREY = (0.98, 0.56, 0.64), (0.86, 0.36, 0.48), (0.36, 0.72, 0.72), (0.80, 0.93, 0.92), (0.62, 0.84, 0.96), (0.26, 0.42, 0.72), (0.24, 0.62, 0.40), (0.78, 0.80, 0.84)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def womb(c, x, y, s, t, mood="happy", arms="wave", r=0.0, laurel=False):
    """A cheerful womb. (x, y) = centre. The tubes are its arms, with little frilly hands."""
    if s < 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.translate(0, 4 * math.sin(t * 3))
    for d in (-1, 1):
        w = 14 * math.sin(t * 9 + d); hx, hy = {"wave": (d * 178, -112 + w), "down": (d * 166, 34 + w * 0.3), "hug": (d * 60, 34)}[arms]; mx, my = (d * 150, -30) if arms != "wave" else (d * 158, -44)
        for col, wd in ((INK, 34), (WOMB, 18)): c.move_to(d * 66, -72); c.curve_to(d * 110, -96, mx, my, hx, hy); stroke(c, col, wd)
        for j in range(5): a = (-math.pi / 2 if arms == "wave" else math.pi / 2) + (j - 2) * 0.5; c.move_to(hx, hy); c.line_to(hx + 34 * math.cos(a), hy + 34 * math.sin(a)); stroke(c, INK, 17); c.move_to(hx, hy); c.line_to(hx + 32 * math.cos(a), hy + 32 * math.sin(a)); stroke(c, WOMB2, 8)
    c.move_to(-34, 118); c.curve_to(-40, 60, -112, 20, -104, -56); c.curve_to(-96, -128, -34, -122, 0, -106); c.curve_to(34, -122, 96, -128, 104, -56); c.curve_to(112, 20, 40, 60, 34, 118); c.close_path(); fillstroke(c, WOMB, INK, 11); c.arc(-56, -78, 15, 0, 7); c.set_source_rgba(1, 1, 1, 0.65); c.fill()
    for d in (-1, 1):
        ex = d * 34
        if mood == "shock": c.arc(ex, -42, 20, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(ex, -40, 7, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif mood == "sleep": c.arc(ex, -44, 14, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 7)
        elif mood == "happy" and t % 2.7 > 0.12: c.arc(ex, -42, 11, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(ex + 4, -46, 4, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
        else: c.arc(ex, -36, 14, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        oval(c, d * 62, -18, 14, 9); c.set_source_rgba(0.90, 0.24, 0.40, 0.45); c.fill()
    if mood == "shock": c.arc(0, 0, 10, 0, 7); c.set_source_rgb(*INK); c.fill()
    elif mood != "sleep": c.move_to(-20, -16); c.curve_to(-14, 14, 14, 14, 20, -16); c.close_path(); fillstroke(c, (0.55, 0.12, 0.20), INK, 6)
    if laurel: [(c.save(), c.translate(d * (30 + 24 * i), -128 + 9 * i * i * 0.6), c.rotate(d * (0.9 + 0.3 * i)), oval(c, 0, 0, 12, 25), fillstroke(c, GOLD, INK, 5), c.restore()) for d in (-1, 1) for i in range(3)]
    c.restore()


def oldhead(c, x, y, s, t, mood="sleep", r=0.0):
    """The seventy year old dad, head only (x, y = centre): grey sides, big grey moustache."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); G = (0.80, 0.80, 0.86)
    for d in (-1, 1): c.arc(d * 27, 0, 10, 0, 7); fillstroke(c, G, INK, 4)
    c.arc(0, 0, 28, 0, 7); fillstroke(c, WHITE, INK, 5.5)
    for d in (-1, 1):
        if mood == "sleep": c.arc(d * 10, -3, 5, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3)
        elif mood == "shock": c.arc(d * 10, -5, 8, 0, 7); fillstroke(c, WHITE, INK, 2.6); c.arc(d * 10, -4, 3, 0, 7); c.set_source_rgb(*INK); c.fill()
        else: c.arc(d * 10, -3, 3.6, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.move_to(d * 5, -16); c.line_to(d * 16, -17 + (-4 if mood == "shock" else 0)); stroke(c, G, 5)
        c.move_to(0, 7); c.curve_to(d * 7, 1, d * 17, 4, d * 23, 1); c.curve_to(d * 20, 15, d * 8, 16, 0, 10); c.close_path(); fillstroke(c, G, INK, 2.5)
    c.restore()


def oldman(c, x, y, s, t, pose="deadpan", face=1, mood="open"):
    b = math.sin(t * 2.2 + 1.7) * 1.6; c.save(); c.translate(x, y); c.scale(s * face, s); [(c.move_to(0, -82 + b), c.line_to(d * 22, 0)) for d in (-1, 1)]; stroke(c, INK, 5.5); c.translate(0, b); c.move_to(0, -182); c.line_to(0, -82); stroke(c, INK, 5.5); _limbs(c, pose, t, 5.5, "boy"); c.restore(); oldhead(c, x, y + (-210 + b) * s, s * 1.18, t, mood)


def folder(c, x, y, s, lab, col, k=1.0):
    c.save(); c.translate(x, y); SC(c, s * k); rrect(c, -150, -128, 130, 60, 14); fillstroke(c, col, INK, 11); rrect(c, -150, -100, 300, 210, 16); fillstroke(c, col, INK, 11); rrect(c, -150, -66, 300, 176, 16); fillstroke(c, tuple(min(1, q + 0.12) for q in col), INK, 11); text(c, lab, 0, 164, 50, INK, outline=12); c.restore()


def sperm_icon(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(20, 0); [c.line_to(20 + 9 * i, 8 * math.sin(i * 0.9 - t * 9)) for i in range(10)]; stroke(c, INK, 15); c.move_to(20, 0); [c.line_to(20 + 9 * i, 8 * math.sin(i * 0.9 - t * 9)) for i in range(10)]; stroke(c, WHITE, 6); oval(c, 0, 0, 34, 26); fillstroke(c, WHITE, INK, 8); [(c.arc(-12 + 14 * j, -4, 4, 0, 7), c.set_source_rgb(*INK), c.fill()) for j in (0, 1)]; c.restore()


def desktop(c, t, title):
    """A 1990s computer that happens to be a baby being installed."""
    rrect(c, 60, 690, 960, 900, 40); fillstroke(c, (0.88, 0.86, 0.80), INK, 14); rrect(c, 110, 740, 860, 770, 18); fillstroke(c, SCREEN, INK, 10); c.rectangle(115, 745, 850, 76); fillstroke(c, BAR, INK, 7); text(c, title, 540, 802, 50, WHITE); c.arc(930, 1550, 12, 0, 7); fillstroke(c, (0.40, 0.90, 0.45), INK, 5); c.rectangle(430, 1590, 220, 90); fillstroke(c, (0.78, 0.76, 0.70), INK, 11); rrect(c, 300, 1676, 480, 50, 14); fillstroke(c, (0.88, 0.86, 0.80), INK, 11)


def envelope(c, x, y, s, r=0.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -100, -66, 200, 132, 10); fillstroke(c, WHITE, INK, 9); c.move_to(-96, -60); c.line_to(0, 16); c.line_to(96, -60); stroke(c, INK, 8); c.arc(0, 20, 20, 0, 7); fillstroke(c, RED, INK, 6); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.74); k = ease_back((t - m) / 0.35) if t > m else 0; bg(c, SKY, (0.58, 0.77, 0.77)); cam(c, z=1.02 + 0.03 * clamp(t / 3) + 0.05 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 12) + kick(t, m, 28), t=t)
    c.move_to(540, 668); c.line_to(540, 700); stroke(c, INK, 26); c.save(); c.translate(540, 740); c.scale(1, 0.4); c.arc(0, 0, 190, 0, 7); c.restore(); fillstroke(c, GREY, INK, 11); c.move_to(400, 770); c.line_to(680, 770); c.line_to(1000, 1560); c.line_to(80, 1560); c.close_path(); c.set_source_rgba(1, 1, 0.80, 0.40); c.fill()
    for x, f, p in ((215, 1, "point"), (880, -1, "point")):
        po = "shocked" if t > m else p; character(c, "girl" if x < 500 else "boy", x, 1800, 2.7, po, t, f, t % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, 1800); c.scale(2.7 * f, 2.7); c.translate(0, b); c.arc(0, -214, 31, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, SCRUB, INK, 4); (rrect(c, -20, -204, 40, 22, 8), fillstroke(c, SCRUB, INK, 3.5)) if t < m else None; c.restore()
    c.rectangle(150, 1590, 780, 60); fillstroke(c, GREY, INK, 12); [(c.rectangle(x, 1650, 36, 200), fillstroke(c, GREY, INK, 10)) for x in (230, 820)]; c.move_to(300, 1590); c.curve_to(330, 1420, 480, 1400, 560, 1410); c.curve_to(700, 1400, 860, 1470, 900, 1590); c.close_path(); fillstroke(c, (0.52, 0.82, 0.80), INK, 12); rrect(c, 160, 1520, 170, 72, 28); fillstroke(c, WHITE, INK, 10); oldhead(c, 262, 1470, 2.7, t, "sleep", -0.25)
    text(c, "Z", 330 + 10 * math.sin(t * 2), 1350, 70, INK) if t < m else None; rrect(c, 520, 1392, 130, 34, 14); fillstroke(c, (0.16, 0.20, 0.26), INK, 7)
    if k > 0.02: burst(c, 585, 1180, (t - m) / 0.45, 210, 420, 16, GOLD, 15); womb(c, 585, 1390 - 230 * k, 1.35 * k, t, "happy", "wave"); tag(c, "HI!", 830, 960, ease_back((t - m - 0.25) / 0.25) if t > m + 0.25 else 0, 110, WHITE, RED, 0.08)
    else: tag(c, "HERNIA SURGERY", 540, 900, ease_back((t - 0.5) / 0.3) if t > 0.5 else 0, 78, INK, WHITE, -0.02)


def s_kids(c, ck, lips, t):
    t0 = ck.scene_t[KIDS][0]; m = at(ck, KIDS, 0.62); bg(c, (1.0, 0.90, 0.78), (0.86, 0.68, 0.52)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); womb(c, 540, 960, 1.15, t, "happy", "wave"); tag(c, "70 YEARS OLD", 540, 1842, 1 if t > t0 + 0.2 else 0, 0, INK, GOLD) if False else None; oldman(c, 540, 1810, 2.7, t, "deadpan" if t < m else "shrug", 1, "open" if t < m else "shock"); tag(c, "70 YEARS OLD", 540, 1838, 1 if t > t0 + 0.2 else 0, 52, INK, GOLD, -0.02)
    for i, (x, kd, s) in enumerate(((120, "girl", 1.9), (300, "boy", 1.6), (780, "girl", 1.6), (965, "boy", 1.9))):
        k = ease_back((t - t0 - 0.35 - 0.22 * i) / 0.25); T_ = t0 + 0.35 + 0.22 * i
        if t > T_: c.save(); c.translate(x, 1820); SC(c, k); character(c, kd, 0, 0, s, "shocked" if t > m else "deadpan", t + i, 1 if x < 540 else -1); c.restore(); tag(c, str(i + 1), x, 1820 - 285 * s, k * (t < m), 70, WHITE, BLUE)
    speech(c, 800, 1230, "DAD?!", ease_back((t - m - 0.1) / 0.25) if t > m + 0.1 else 0, (90, 170), 92)


def s_kits(c, ck, lips, t):
    t0 = ck.scene_t[KITS][0]; a, b = at(ck, KITS, 0.56), at(ck, KITS, 0.80); bg(c, (0.96, 0.90, 0.80), (0.80, 0.66, 0.52)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, b, 12), t=t); desktop(c, t, "INSTALLING BABY..."); u = clamp((t - t0) / (ck.times[KITS][1] - t0)); rrect(c, 180, 1420, 720, 52, 20); fillstroke(c, WHITE, INK, 9); rrect(c, 188, 1428, 20 + 380 * u, 36, 14); c.set_source_rgb(0.40, 0.82, 0.48); c.fill(); text(c, "WEEK 6", 540, 1396, 52, INK, outline=12)
    baby(c, 540, 1350 if t < a - 0.1 else 1350, 1.35 - 0.45 * ease_inout((t - a + 0.2) / 0.3), t, "bliss", 0, "chill")
    if t > a: k = ease_back((t - a) / 0.25); folder(c, 285, 1060, 1.0, "WOMB KIT", (0.96, 0.62, 0.72), k); womb(c, 285, 1080, 0.55 * k, t, "happy", "wave")
    if t > b: k = ease_back((t - b) / 0.25); folder(c, 795, 1060, 1.0, "SPERM KIT", (0.52, 0.72, 0.94), k); sperm_icon(c, 770, 1080, 1.35 * k, t)
    tag(c, "BOTH. EVERY TIME.", 540, 1790, ease_back((t - b - 0.3) / 0.25) if t > b + 0.3 else 0, 80, WHITE, RED, -0.02)


def s_msg(c, ck, lips, t):
    t0 = ck.scene_t[MSG][0]; m = at(ck, MSG, 0.70); fly = clamp((t - m) / 0.45); hit = m + 0.45; bg(c, (0.90, 0.86, 1.0), (0.70, 0.64, 0.86)); cam(c, z=1.03, shake=kick(t, hit, 24), t=t); q = ease_in((t - hit) / 0.4) if t > hit else 0
    folder(c, 800, 930, 1.05, "WOMB KIT", (0.96, 0.62, 0.72), 1 - q); womb(c, 800, 950 + 520 * q, 0.62 * (1 - 0.55 * q), t, "happy" if t < m else "shock", "wave", 5 * q); c.move_to(700, 1590); c.line_to(900, 1590); c.line_to(880, 1800); c.line_to(720, 1800); c.close_path(); fillstroke(c, GREY, INK, 12); [(c.move_to(750 + 50 * i, 1620), c.line_to(753 + 47 * i, 1775), stroke(c, INK, 7)) for i in range(3)]; rrect(c, 685, 1566, 230, 34, 12); fillstroke(c, GREY, INK, 10)
    ball(c, 300, 1800, 1.75, t, 0, "deadpan" if t < m else "happy", "tache", "hold" if t < m else "up"); rrect(c, 150, 1762, 300, 28, 10); fillstroke(c, (0.30, 0.34, 0.42), INK, 9); rrect(c, 195, 1640, 210, 126, 14); fillstroke(c, (0.36, 0.40, 0.50), INK, 10); heart(c, 300, 1702, 0.40, RED)
    if t0 + 0.5 < t < m + 0.05: k = ease_back((t - t0 - 0.5) / 0.3); c.save(); c.translate(330, 960); c.rotate(-0.02); SC(c, k); rrect(c, -240, -200, 480, 370, 22); fillstroke(c, WHITE, INK, 12); rrect(c, -240, -200, 480, 84, 22); fillstroke(c, BAR, INK, 11); text(c, "NEW MESSAGE", 0, -140, 54, WHITE); text(c, "DELETE WOMB.", 0, -18, 54, RED); p = 1 + 0.1 * math.sin(t * 10); c.translate(0, 90); c.scale(p, p); rrect(c, -110, -48, 220, 96, 24); fillstroke(c, GREEN, INK, 9); text(c, "SEND", 0, 22, 62, WHITE); c.restore()
    if 0 < fly < 1: envelope(c, 330 + 470 * fly, 1000 - 60 * fly - 200 * math.sin(math.pi * fly), 1.0, 0.4 * fly)
    burst(c, 800, 940, (t - hit) / 0.4, 160, 320, 14, RED, 14); tag(c, "DELETED", 740, 960, ease_back((t - hit - 0.35) / 0.25) if t > hit + 0.35 else 0, 84, WHITE, GREEN, 0.05); tag(c, "TESTICLE HQ", 300, 1310, ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0, 54, WHITE, BLUE)


def s_fail(c, ck, lips, t):
    t0 = ck.scene_t[FAIL][0]; m, g = at(ck, FAIL, 0.37), at(ck, FAIL, 0.72); bg(c, (0.99, 0.86, 0.84), (0.86, 0.62, 0.62)); cam(c, z=1.03, shake=kick(t, m, 24) + 4 * (g < t < g + 0.8), t=t); q = ease_inout((t - g) / 0.6); f = clamp((t - t0 - 0.4) / (m - t0 - 0.4))
    womb(c, 640 - 100 * q, 1500 - 160 * q, 0.75 + 1.45 * ease_back((t - g) / 0.7) * (t > g), t, "sleep" if t < m else "happy", "down" if t < g else "wave")
    if t < g: k = 1 if t < m else 1 - 0; envelope(c, 160 + 300 * ease_in(f), 1080 + 260 * ease_in(f) if t < m else 1340 + 700 * ease_in((t - m) / 0.5), 1.15, 0.3 * f if t < m else 3 * (t - m)); burst(c, 480, 1340, (t - m) / 0.35, 60, 220, 12, RED, 14)
    k = ease_back((t - m) / 0.22) if t > m else 0; c.save(); c.translate(540, 830); c.rotate(-0.02); SC(c, k); rrect(c, -420, -120, 840, 240, 26); fillstroke(c, WHITE, INK, 13); c.arc(-320, 0, 62, 0, 7); fillstroke(c, RED, INK, 10); [(c.move_to(-320 - 26 * d, -26), c.line_to(-320 + 26 * d, 26)) for d in (-1, 1)]; stroke(c, WHITE, 15); text(c, "MESSAGE", 85, -12, 88, INK); text(c, "NOT DELIVERED", 85, 74, 70, RED); c.restore()
    if t > g + 0.5: confetti(c, t, 34); tag(c, "STILL HERE!", 540, 1770, ease_back((t - g - 0.5) / 0.25), 104, WHITE, BLUE, 0.03)


def s_tiny(c, ck, lips, t):
    t0 = ck.scene_t[TINY][0]; m = at(ck, TINY, 0.34); r1 = at(ck, TINY, 0.66); bg(c, (0.80, 0.90, 1.0), (0.62, 0.72, 0.86)); cam(c, z=1.03, shake=kick(t, m, 12) + kick(t, r1, 14), t=t); character(c, "boy", 230, 1820, 3.6, "deadpan" if t < m + 0.2 else "shocked", t, 1, t % 3 < 0.1); k = ease_back((t - m) / 0.35) if t > m else 0
    if k > 0.02:
        c.arc(230, 1470, 15, 0, 7); fillstroke(c, WOMB, INK, 7); c.move_to(250, 1462); c.line_to(480, 1320); c.set_dash([18, 14]); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.set_dash([]); c.save(); c.translate(710, 1200); SC(c, k); c.move_to(170, 190); c.line_to(300, 350); stroke(c, INK, 72); c.move_to(170, 190); c.line_to(300, 350); stroke(c, (0.62, 0.42, 0.28), 46); c.arc(0, 0, 270, 0, 7); fillstroke(c, (1.0, 0.92, 0.90), INK, 26); c.arc(0, 0, 252, 0, 7); stroke(c, GREY, 12); womb(c, 0, 0, 0.95, t, "happy", "wave"); c.restore()
    if t > r1: k = ease_back((t - r1) / 0.25); c.save(); c.translate(710, 1395); SC(c, k); rrect(c, -190, -46, 380, 92, 10); fillstroke(c, GOLD, INK, 10); [(c.move_to(-160 + 32 * i, -46), c.line_to(-160 + 32 * i, -46 + (34 if i % 5 == 0 else 20)), stroke(c, INK, 6)) for i in range(11)]; text(c, "1 CM", 0, 34, 58, INK); c.restore()
    tag(c, "INSIDE THE PROSTATE", 540, 780, ease_back((t - at(ck, TINY, 0.84)) / 0.25) if t > at(ck, TINY, 0.84) else 0, 70, WHITE, RED, -0.02)


def s_latin(c, ck, lips, t):
    t0 = ck.scene_t[LATIN][0]; a, b = at(ck, LATIN, 0.36), at(ck, LATIN, 0.74); bg(c, (0.98, 0.92, 0.78), (0.84, 0.74, 0.58)); cam(c, z=1.03, shake=kick(t, a, 20) + kick(t, b, 20), t=t); M = (0.94, 0.93, 0.92)
    for x in (105, 975): c.rectangle(x - 62, 860, 124, 960); fillstroke(c, M, INK, 11); [(c.move_to(x - 32 + 32 * i, 900), c.line_to(x - 32 + 32 * i, 1780), stroke(c, (0.76, 0.75, 0.74), 9)) for i in range(3)]; rrect(c, x - 92, 800, 184, 66, 12); fillstroke(c, M, INK, 11); rrect(c, x - 92, 1790, 184, 66, 12); fillstroke(c, M, INK, 11)
    c.move_to(20, 800); c.line_to(540, 640); c.line_to(1060, 800); c.close_path(); fillstroke(c, M, INK, 12); womb(c, 540, 1040, 1.30, t, "happy", "wave", 0, True); rrect(c, 330, 1190, 420, 80, 10); fillstroke(c, M, INK, 11); rrect(c, 190, 1270, 700, 480, 14); fillstroke(c, M, INK, 13)
    if t > a: k = clamp((t - a) / 0.5); c.save(); c.rectangle(200, 1290, 680 * k, 240); c.clip(); text(c, "UTERUS", 540, 1390, 118, INK); text(c, "MASCULINUS", 540, 1500, 92, INK); c.restore()
    slam(c, "MALE WOMB", 540, 1640, 98, t, b, -0.04)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.60); bg(c, (1.0, 0.88, 0.88), (0.92, 0.72, 0.70)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); [(c.arc(90 + 180 * i, 690 + 14 * math.sin(i), 46, 0, 7), fillstroke(c, (RED, GOLD, BLUE, PINK)[i % 4], INK, 8), c.move_to(90 + 180 * i, 736 + 14 * math.sin(i)), c.curve_to(80 + 180 * i, 790, 104 + 180 * i, 830, 90 + 180 * i, 880), stroke(c, INK, 5)) for i in range(6)]
    character(c, "doc", 250, 1810, 2.7, "deadpan", t, 1, t % 3 < 0.1, lips.level(t)); character(c, "boy", 830, 1810, 2.7, "deadpan" if t < m + 0.4 else "shrug", t, -1, t % 3.1 < 0.1); q = ease_inout((t - t0 - 0.3) / 0.5); fx, fy = 400 + 90 * q, 1440 - 20 * q
    for i, col in enumerate((RED, GOLD, PINK, WHITE, PINK)): a = -0.7 + 0.35 * i; X, Y = fx + 130 * math.sin(a), fy - 130 * math.cos(a); c.move_to(fx, fy + 70); c.line_to(X, Y); stroke(c, GREEN, 10); [(c.arc(X + 20 * math.cos(j * 1.257), Y + 20 * math.sin(j * 1.257), 17, 0, 7), fillstroke(c, col, INK, 4)) for j in range(5)]; c.arc(X, Y, 13, 0, 7); fillstroke(c, GOLD if col != GOLD else RED, INK, 4)
    c.move_to(fx - 62, fy - 24); c.line_to(fx + 62, fy - 24); c.line_to(fx + 12, fy + 110); c.line_to(fx - 12, fy + 110); c.close_path(); fillstroke(c, BLUE, INK, 9); c.move_to(310, 1470); c.line_to(fx - 8, fy + 40); stroke(c, INK, 14)
    womb(c, 830, 1078 - 8 * abs(math.sin(t * 6)), 0.62, t, "happy", "wave"); tag(c, "HAPPY MOTHER'S DAY", 540, 890, ease_back((t - t0 - 0.35) / 0.3) if t > t0 + 0.35 else 0, 80, WHITE, RED, -0.02); tag(c, "KIND OF", 400, 1040, ease_back((t - m) / 0.25) if t > m else 0, 72, INK, GOLD, 0.04); (hearts(c, 830, 1180, t, 7, 200, 150) if t > m else None)


DRAW = [s_hook, s_kids, s_kits, s_msg, s_fail, s_tiny, s_latin, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"beeps": 1.8, "tadaw": 0.8, "popk": 0.2, "gasp": 0.5, "dial": 0.7, "clickf": 0.2, "send": 0.45, "crumple": 0.5, "errorb": 0.5, "growb": 0.8, "zipm": 0.4, "ding1": 0.5, "chisel": 0.6, "slamr": 0.35, "horn": 0.8, "aww": 1.0}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "beeps"), (A(HOOK, 0.74), "tadaw"), (A(KIDS, 0.62), "gasp"), (S(KITS) + 0.1, "dial"), (A(KITS, 0.56), "clickf"), (A(KITS, 0.80), "clickf"), (A(MSG, 0.70), "send"), (A(MSG, 0.70) + 0.45, "crumple"), (A(FAIL, 0.37), "errorb"), (A(FAIL, 0.72), "growb"), (A(TINY, 0.34), "zipm"), (A(TINY, 0.66), "ding1"), (A(LATIN, 0.36), "chisel"), (A(LATIN, 0.74), "slamr"), (S(END) + 0.3, "horn"), (A(END, 0.60), "aww")]
    ev += [(S(KIDS) + 0.35 + 0.22 * i, "popk") for i in range(4)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * 5) for i, f in enumerate(fs))
    if kind == "beeps": return 0.05 * S(980) * ((t % 0.6) < 0.10)
    if kind == "tadaw": return arp((659, 831, 988, 1319), 0.07, 0.05)
    if kind == "popk": return 0.11 * S(520 + 1600 * t) * np.exp(-t * 24)
    if kind == "gasp": return 0.10 * (nz - lo(6)) * fade * np.linspace(0.2, 1, n) * 0.8
    if kind == "dial": return 0.035 * (S(1200 + 500 * np.sign(S(11))) + 0.5 * nz) * fade
    if kind == "clickf": return 0.14 * S(1400) * np.exp(-t * 60) + 0.09 * S(700) * np.exp(-t * 40)
    if kind == "send": return 0.10 * S(500 + 1100 * t / d) * fade + 0.03 * lo(3) * fade
    if kind == "crumple": return 0.11 * (nz - lo(4)) * (rng.random(n // 400 + 1).repeat(400)[:n] > 0.45) * np.exp(-t * 5)
    if kind == "errorb": return 0.08 * np.sign(S(196)) * 0.6 * ((t < 0.16) | (t > 0.24)) * np.exp(-t * 2)
    if kind == "growb": return 0.10 * S(180 + 520 * (t / d) ** 2 + 20 * np.sin(2 * np.pi * 9 * t)) * fade
    if kind == "zipm": return 0.10 * S(400 + 900 * t / d) * fade
    if kind == "ding1": return 0.08 * (S(1568) + 0.4 * S(3136)) * np.exp(-t * 8)
    if kind == "chisel": return 0.13 * S(2100) * np.exp(-(t % 0.15) * 70) + 0.05 * nz * np.exp(-(t % 0.15) * 90)
    if kind == "slamr": return 0.22 * S(95) * np.exp(-t * 16) + 0.07 * lo(6) * np.exp(-t * 30)
    if kind == "horn": return arp((523, 659, 784, 659, 784), 0.11, 0.05)
    return 0.05 * (S(392 + 60 * fade) + S(494 + 60 * fade)) * fade
