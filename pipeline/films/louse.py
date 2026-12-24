"""160 "An animal is losing its home": hand-animated Reel. A wildlife documentary about the pubic louse, his curly forest and your razor."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti

# beats (briefs/160_losing_his_home.json)
HOOK, WHO, APE, DROP, MUSEUM, MAIL, CARE, BYE = range(8)
SHOTS = [HOOK, WHO, APE, DROP, MUSEUM, MAIL, CARE, BYE]
SKIN, SKIN2, CURL, LOU, LOU2, SKYC, GREEN, STEEL, NIGHT = (0.97, 0.80, 0.68), (0.90, 0.66, 0.54), (0.30, 0.18, 0.14), (0.93, 0.74, 0.44), (0.80, 0.55, 0.30), (0.72, 0.90, 0.98), (0.26, 0.62, 0.40), (0.78, 0.82, 0.88), (0.42, 0.44, 0.72)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def louse(c, x, y, s, t, mood="happy", arms="rest", r=0.0, hat=None, face=1, walk=False):
    """Larry the louse. (x, y) = feet. Six legs, two big claws, one tiny dream."""
    if s < 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s); b = 4 * math.sin(t * (14 if walk else 3)); c.translate(0, b)
    for d in (-1, 1):
        for i, (lx, ly) in enumerate(((104, -26), (76, 0))):
            sw = 12 * math.sin(t * 16 + i * 2 + d) * walk; c.move_to(d * 50, -70); c.line_to(d * lx + sw, -64 + 14 * i); c.line_to(d * lx + d * 8 + sw, ly - b); stroke(c, INK, 13); c.arc(d * lx + d * 8 + sw, ly - b, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
        ex, ey = {"rest": (d * 124, -96), "up": (d * 126, -214 + 8 * math.sin(t * 12 + d)), "carry": (d * 118, -66)}[arms]
        c.move_to(d * 66, -112); c.line_to(d * 112, -120 if arms != "up" else -140); c.line_to(ex, ey); stroke(c, INK, 15); c.save(); c.translate(ex, ey - (18 if arms != "carry" else -14)); c.rotate(d * 0.25 + (math.pi if arms == "carry" else 0)); c.arc(0, 0, 27, -0.25 * math.pi, 1.25 * math.pi); c.line_to(0, -4); c.close_path(); fillstroke(c, LOU2, INK, 7); c.restore()
    c.save(); c.translate(0, -100); c.scale(1.18, 1); c.arc(0, 0, 78, 0, 7); c.restore(); fillstroke(c, LOU, INK, 10); [(c.move_to(-52 + 10 * i, -50 + 14 * i), c.curve_to(-20, -36 + 14 * i, 20, -36 + 14 * i, 52 - 10 * i, -50 + 14 * i), stroke(c, LOU2, 6)) for i in range(2)]
    for d in (-1, 1): c.move_to(d * 26, -172); c.curve_to(d * 30, -200, d * 44, -206, d * 52 + 3 * math.sin(t * 5), -212); stroke(c, INK, 7); c.arc(d * 53 + 3 * math.sin(t * 5), -214, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
    for d in (-1, 1):
        ex, ey = d * 30, -122
        if mood == "bliss" or (mood == "happy" and t % 2.8 < 0.1): c.arc(ex, ey + 5, 14, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        else:
            c.arc(ex, ey, 22, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(ex + 4, ey + (3 if mood != "sad" else 6), 6 if mood == "shock" else 10, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "sad": c.move_to(ex - d * 20, ey - 32); c.line_to(ex + d * 18, ey - 20); stroke(c, INK, 7)
        oval(c, d * 58, -96, 13, 8); c.set_source_rgba(*PINK, 0.6); c.fill()
    if mood == "shock": oval(c, 0, -78, 12, 16); c.set_source_rgb(*INK); c.fill()
    elif mood == "sad": c.arc(0, -66, 18, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 6); q = (t * 0.7) % 1; oval(c, 52, -104 + 60 * q, 7, 11); c.set_source_rgba(0.40, 0.70, 0.95, 1 - q); c.fill()
    else: c.arc(0, -92, 20, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 6)
    if hat == "trilby": c.save(); c.translate(0, -176); c.rotate(-0.08); rrect(c, -64, -10, 128, 18, 9); fillstroke(c, (0.46, 0.34, 0.28), INK, 7); c.move_to(-40, -10); c.line_to(-34, -56); c.line_to(34, -56); c.line_to(40, -10); c.close_path(); fillstroke(c, (0.46, 0.34, 0.28), INK, 7); c.rectangle(-40, -24, 80, 13); c.set_source_rgb(*RED); c.fill(); c.restore()
    c.restore()


def curl(c, x, y, h, t, seed=0, cut=0.0, col=CURL):
    """One hair, tree sized. cut 0..1: tips over from the ground."""
    c.save(); c.translate(x, y); c.arc(0, 4, 20, math.pi, 0); c.close_path(); fillstroke(c, SKIN2, INK, 6)
    if cut > 0: c.move_to(0, 0); c.line_to(3, -34); stroke(c, INK, 26); c.move_to(0, 0); c.line_to(3, -32); stroke(c, col, 14); c.translate(-240 * cut, -36 - 260 * math.sin(math.pi * min(1, cut)) + 200 * cut); c.rotate(-3.4 * cut)
    if cut < 1:
        sw = 9 * math.sin(t * 1.8 + seed)
        for w_, k in ((32, INK), (18, col)):
            c.move_to(0, 0); n = 26
            for i in range(1, n + 1): u = i / n; a = u * 11 + seed; c.line_to(sw * u * u * 3 + (12 + 34 * u) * math.sin(a), -h * u - 26 * u * math.cos(a))
            stroke(c, k, w_)
    c.restore()


def land(c, t, xs, y=1560, hs=(560, 700, 480, 640, 760, 520, 600), cuts=None):
    """Rolling skin hills with a curly forest on top."""
    c.save(); c.translate(540, 2500); c.scale(1.6, 1); c.arc(0, 0, 1010, 0, 7); c.restore(); fillstroke(c, SKIN, INK, 10)
    for i, x in enumerate(xs): curl(c, x, 2500 - math.sqrt(max(0, 1010 ** 2 - ((x - 540) / 1.6) ** 2)) + 6, hs[i % len(hs)], t, i * 1.7, cuts[i] if cuts else 0)


def razor(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.rotate(0.42); rrect(c, -46, -900, 92, 860, 40); fillstroke(c, BLUE, INK, 13); [(rrect(c, -30, -800 + 60 * i, 60, 26, 12), fillstroke(c, WHITE, INK, 6)) for i in range(7)]; c.restore(); rrect(c, -230, -110, 360, 130, 24); fillstroke(c, STEEL, INK, 13); [(c.move_to(-214, -80 + 36 * i), c.line_to(114, -80 + 36 * i), stroke(c, (0.55, 0.60, 0.68), 8)) for i in range(3)]; rrect(c, -248, -8, 396, 34, 14); fillstroke(c, PINK, INK, 10); c.restore()


def lower(c, t, t0, a, b_):
    """Nature documentary lower third."""
    if t < t0: return
    k = ease_out((t - t0) / 0.3); c.save(); c.translate(-900 * (1 - k), 0); c.rectangle(60, 1700, 26, 150); c.set_source_rgb(*GOLD); c.fill(); rrect(c, 86, 1700, max(text_w(c, a, 62), text_w(c, b_, 42)) + 70, 150, 6); c.set_source_rgba(0.10, 0.10, 0.14, 0.88); c.fill(); text(c, a, 120, 1768, 62, WHITE, "left"); text(c, b_, 120, 1826, 42, GOLD, "left"); c.restore()


def gorilla(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); F, G = (0.28, 0.28, 0.34), (0.62, 0.60, 0.64); b = 3 * math.sin(t * 2)
    for d in (-1, 1): c.move_to(d * 120, -250 + b); c.curve_to(d * 220, -200, d * 210, -80, d * 150, -30); stroke(c, INK, 92); c.move_to(d * 120, -250 + b); c.curve_to(d * 220, -200, d * 210, -80, d * 150, -30); stroke(c, F, 70)
    c.move_to(-150, 0); c.curve_to(-190, -200, -130, -320 + b, 0, -320 + b); c.curve_to(130, -320 + b, 190, -200, 150, 0); c.close_path(); fillstroke(c, F, INK, 12); oval(c, 0, -170 + b, 86, 96); fillstroke(c, G, INK, 8); c.save(); c.translate(0, -400 + b); c.arc(0, -10, 104, 0, 7); fillstroke(c, F, INK, 12); oval(c, 0, 14, 76, 66); fillstroke(c, G, INK, 8); rrect(c, -72, -50, 144, 32, 16); fillstroke(c, F, INK, 7)
    for d in (-1, 1): (c.arc(d * 30, 0, 9, 0, 7), c.set_source_rgb(*INK), c.fill()) if t % 3 > 0.12 else (c.move_to(d * 30 - 10, 0), c.line_to(d * 30 + 10, 0), stroke(c, INK, 6)); c.arc(d * 11, 26, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.arc(0, 32, 30, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 7); c.restore(); c.restore()


def envelope(c, x, y, s, r=0.0, lab=True):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -120, -76, 240, 152, 10); fillstroke(c, WHITE, INK, 9); c.move_to(-114, -70); c.line_to(0, 6); c.line_to(114, -70); stroke(c, INK, 7); (text(c, "FROM: ???", 0, 56, 38, RED) if lab else None); c.restore()


def case(c, x, y, k, t, full=False):
    """A museum display case, 420 wide."""
    c.save(); c.translate(x, y); rrect(c, -200, -230, 400, 230, 10); fillstroke(c, (0.56, 0.38, 0.28), INK, 12); rrect(c, -170, -190, 340, 130, 8); fillstroke(c, PAPER, INK, 8); text(c, "PUBIC LOUSE", 0, -138, 46, INK); text(c, "FOUND!" if full else "MISSING", 0, -80, 50, GREEN if full else RED); rrect(c, -180, -620, 360, 390, 16); c.set_source_rgba(0.84, 0.95, 1.0, 0.55); c.fill_preserve(); stroke(c, INK, 11); rrect(c, -110, -282, 220, 52, 20); fillstroke(c, WINE, INK, 8); c.restore()


WINE = (0.66, 0.16, 0.28)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.62); u = t - m; rx = 1500 - 880 * ease_inout(u / 1.5) if t > m - 0.1 else 1500; xs = (70, 230, 400, 580, 760, 910, 1040); bg(c, SKYC, SKIN); cam(c, z=1.03, shake=kick(t, 0.03, 10) + (9 if 0 < u < 1.5 else 0), t=t); c.arc(880, 780, 80, 0, 7); fillstroke(c, (1.0, 0.86, 0.40), INK, 9); land(c, t, xs, cuts=[clamp((x - rx + 230) / 170) for x in xs])
    if t < m + 0.1: louse(c, 490, 1575, 1.45, t, "bliss" if t < m - 0.25 else "shock", "rest" if t < m - 0.25 else "up"); (tag(c, "HOME SWEET HOME", 490, 1800, 1 if t > 0.3 else 0, 66, INK, WHITE, -0.02))
    else: louse(c, 490 - 290 * ease_inout(u / 1.3), 1575 + 60 * clamp(u), 1.45, t, "shock", "up", 0.1 * math.sin(t * 20), None, 1, True)
    if t > m - 0.1: razor(c, rx, 1570, 1.0, t); tag(c, "TIMBER!", 540, 790, ease_back((u - 0.5) / 0.25) if u > 0.5 else 0, 116, WHITE, RED, 0.05)


def s_who(c, ck, lips, t):
    t0 = ck.scene_t[WHO][0]; m = at(ck, WHO, 0.60); bg(c, (0.86, 0.94, 0.84), SKIN); cam(c, z=1.03 + 0.05 * ease_inout((t - m) / 0.5), shake=kick(t, m, 12), t=t); land(c, t, (40, 190, 640, 1000, 1080), hs=(760, 620, 700, 820, 560))
    c.save(); c.translate(850, 1560); c.scale(1.25, 1.25); rrect(c, -16, -170, 32, 190, 6); fillstroke(c, (0.56, 0.38, 0.28), INK, 9); rrect(c, -110, -260, 220, 110, 40); fillstroke(c, RED, INK, 10); text(c, "LARRY", 0, -186, 54, WHITE); c.restore(); louse(c, 390, 1575, 1.9, t, "happy", "up" if t < m else "rest"); lower(c, t, t0 + 0.35, "THE PUBIC LOUSE", "ALSO KNOWN AS: CRABS"); tag(c, "HABITAT: DOWN THERE", 540, 780, ease_back((t - m) / 0.28) if t > m else 0, 66, WHITE, GREEN, -0.02)


def s_ape(c, ck, lips, t):
    t0 = ck.scene_t[APE][0]; m = at(ck, APE, 0.66); u = clamp((t - m + 0.4) / 0.9); bg(c, NIGHT, (0.30, 0.44, 0.40)); cam(c, z=1.03, t=t); c.arc(860, 800, 78, 0, 7); fillstroke(c, (1, 0.95, 0.76), INK, 9); r = random.Random(5); [(c.arc(r.uniform(20, 1060), r.uniform(690, 1150), r.uniform(3, 7), 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for _ in range(24)]
    for x, h, d in ((30, 800, 1), (1050, 720, -1)): c.move_to(x, 1600); c.curve_to(x + d * 20, 1300, x - d * 10, 1100, x + d * 40, 1600 - h + 40); stroke(c, INK, 56); c.move_to(x, 1600); c.curve_to(x + d * 20, 1300, x - d * 10, 1100, x + d * 40, 1600 - h + 40); stroke(c, (0.46, 0.34, 0.26), 34); [(c.save(), c.translate(x + d * 40, 1600 - h + 40), c.rotate(a), oval(c, 90, 0, 100, 30), fillstroke(c, GREEN, INK, 9), c.restore()) for a in (-0.3, 0.5, 2.6, 3.6, -1.4)]
    gorilla(c, 270, 1690, 1.35, t); c.save(); c.translate(745, 1760); c.scale(1, 0.34); c.arc(0, 0, 300, 0, 7); c.restore(); fillstroke(c, (0.52, 0.44, 0.24), INK, 12); [(c.save(), c.translate(745 + 285 * math.cos(a), 1760 + 95 * math.sin(a)), c.rotate(a + 1), oval(c, 0, 0, 58, 19), fillstroke(c, GREEN if i % 2 else (0.60, 0.66, 0.30), INK, 7), c.restore()) for i, a in enumerate([j * math.pi / 9 for j in range(18)])]
    c.save(); c.translate(890, 1735); c.rotate(-math.pi / 2 - 0.05); character(c, "boy", 0, -120, 1.9, "deadpan", 0, 1, True); c.restore(); text(c, "Z z z", 640 + 8 * math.sin(t * 2), 1560, 66, WHITE)
    louse(c, 330 + 400 * u, 1500 + 200 * u - 330 * math.sin(math.pi * u), 0.62, t, "happy", "up", 3 * math.sin(math.pi * u) * 0.2); (speech(c, 640, 1090, "NICE BED!", ease_back((t - m - 0.5) / 0.25), (90, 230), 78) if t > m + 0.5 else None); tag(c, "3 MILLION YEARS AGO", 540, 770, ease_back((t - t0 - 0.2) / 0.3) if t0 + 0.2 < t < m + 0.45 else 0, 72, INK, GOLD, -0.02)


def s_drop(c, ck, lips, t):
    t0 = ck.scene_t[DROP][0]; rip = at(ck, DROP, 0.14); a, b = at(ck, DROP, 0.52), at(ck, DROP, 0.82); bg(c, (1.0, 0.88, 0.90), (0.94, 0.70, 0.76)); cam(c, z=1.03, shake=kick(t, rip, 26) + kick(t, a, 12) + kick(t, b, 18), t=t); q = ease_inout((t - rip - 1.35) / 0.4)
    if q < 1:
        c.save(); c.translate(0, 1500 * q); c.move_to(-60, 1500); c.curve_to(300, 1420, 780, 1420, 1140, 1500); c.line_to(1140, 2300); c.line_to(-60, 2300); c.close_path(); fillstroke(c, SKIN, INK, 11); p = clamp((t - rip) / 0.28); up = 620 * ease_out(p); [curl(c, 230 + 125 * i, 1462, 200, t, i) for i in range(6) if p <= 0]; c.save(); c.translate(540, 1400 - up); c.rotate(-0.35 * p); rrect(c, -400, -60, 800, 130, 18); fillstroke(c, WHITE, INK, 12); text(c, "WAX", 0, 42, 100, PINK); [(c.move_to(-320 + 125 * i, 70), c.curve_to(-300 + 125 * i, 110, -350 + 125 * i, 130, -318 + 125 * i, 170), stroke(c, CURL, 14)) for i in range(6)] if p > 0 else None; louse(c, 100, 300, 0.9, t, "shock", "up") if p > 0 else None; c.restore(); c.restore(); slam(c, "RRRIP!", 540, 760, 150, t, rip, -0.06) if q < 0.1 else None
    if q > 0:
        c.save(); c.translate(0, 1300 * (1 - q)); rrect(c, 70, 700, 940, 1080, 34); fillstroke(c, WHITE, INK, 13); text(c, "PATIENTS WITH LICE", 540, 800, 66, INK); c.move_to(150, 1620); c.line_to(930, 1620); stroke(c, INK, 11); h1 = 640 * ease_out((t - a + 0.3) / 0.5); rrect(c, 200, 1620 - h1, 250, max(2, h1), 10); fillstroke(c, RED, INK, 11)
        text(c, "2003", 325, 1720, 74, INK); text(c, "2013", 755, 1720, 74, INK)
        if t > a: text(c, "1.8%", 325, 1620 - h1 - 34, 100, RED)
        for i in range(5): louse(c, 325 + (-60 if i % 2 else 60), 1600 - 118 * i, 0.42, t + i, "happy", "up") if h1 > 90 + 118 * i else None
        if t > b: rrect(c, 630, 1595, 250, 25, 6); fillstroke(c, GREEN, INK, 9); louse(c, 755, 1592, 0.62, t, "sad"); k = ease_back((t - b) / 0.25); c.save(); c.translate(755, 1390); SC(c, k); text(c, "0.07%", 0, 0, 108, GREEN); c.restore()
        c.restore()


def s_museum(c, ck, lips, t):
    t0 = ck.scene_t[MUSEUM][0]; m = at(ck, MUSEUM, 0.62); bg(c, (0.93, 0.89, 0.80), (0.72, 0.58, 0.46)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); B = (0.97, 0.95, 0.88)
    c.move_to(70, 1000); c.curve_to(260, 860, 560, 900, 700, 860); stroke(c, INK, 34); c.move_to(70, 1000); c.curve_to(260, 860, 560, 900, 700, 860); stroke(c, B, 18); [(c.move_to(230 + 62 * i, 905 - 4 * i), c.curve_to(200 + 62 * i, 980, 210 + 62 * i, 1040, 250 + 62 * i, 1070), stroke(c, INK, 22), c.move_to(230 + 62 * i, 905 - 4 * i), c.curve_to(200 + 62 * i, 980, 210 + 62 * i, 1040, 250 + 62 * i, 1070), stroke(c, B, 10)) for i in range(5)]; rrect(c, 680, 770, 270, 120, 40); fillstroke(c, B, INK, 10); c.arc(770, 815, 20, 0, 7); fillstroke(c, INK, INK, 4); [(c.move_to(840 + 26 * i, 886), c.line_to(850 + 26 * i, 912), c.line_to(862 + 26 * i, 886), fillstroke(c, B, INK, 5)) for i in range(4)]
    case(c, 760, 1800, 1, t); text(c, "?", 760, 1460, 190, RED) if (t * 2) % 1 < 0.7 else None; character(c, "girl", 300, 1810, 2.6, "think" if t < m else "point", t, 1, t % 3 < 0.1); g = 1.6 * math.sin(t * 2.2 + 1.7); [(c.arc(300 + d * 27, 1810 + (-210 + g) * 2.6, 24, 0, 7), stroke(c, INK, 7)) for d in (-1, 1)]
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(740, 1130); c.rotate(0.03); SC(c, k); rrect(c, -230, -170, 460, 340, 12); fillstroke(c, PAPER, INK, 12); text(c, "WANTED", 0, -84, 92, RED); louse(c, 0, 62, 0.58, t, "happy"); text(c, "ALIVE OR DEAD", 0, 130, 50, INK); c.restore()


def s_mail(c, ck, lips, t):
    t0 = ck.scene_t[MAIL][0]; m = at(ck, MAIL, 0.50); bg(c, (0.93, 0.89, 0.80), (0.72, 0.58, 0.46)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); r = random.Random(9); case(c, 540, 1800, 1, t, True); louse(c, 540, 1520, 1.0, t, "bliss" if t < m else "happy", "up"); [(c.move_to(540 + d * 20, 640), c.line_to(540 + d * 260, 1560)) for d in ()]
    for i in range(12): v = ((t - t0) * 0.42 + r.random()) % 1; x = r.choice((r.uniform(90, 260), r.uniform(820, 990))); envelope(c, x + 30 * math.sin(t * 2 + i), 640 + 1260 * v, 0.82, 0.4 * math.sin(t * 1.5 + i))
    q = t % 0.7; [(burst(c, x, y, ((t + o) % 0.8) / 0.35, 20, 110, 8, WHITE, 11)) for x, y, o in ((300, 1240, 0), (790, 1140, 0.4))]
    slam(c, "ANONYMOUSLY", 540, 860, 98, t, m, -0.03); (hearts(c, 540, 1230, t, 7, 200, 180) if t > m else None)


def s_care(c, ck, lips, t):
    t0 = ck.scene_t[CARE][0]; m = at(ck, CARE, 0.56); bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, m, 14), t=t); character(c, "doc", 230, 1810, 2.7, "point", t, 1, t % 3 < 0.1, lips.level(t)); rrect(c, 390, 760, 620, 660, 24); fillstroke(c, WHITE, INK, 13); k = ease_back((t - t0 - 0.25) / 0.3) if t > t0 + 0.25 else 0; tag(c, "EXTINCT?", 700, 880, k, 92, WHITE, BLUE, -0.02); text(c, "NOT PROVEN", 700, 1040, 80, INK) if t > t0 + 0.8 else None
    if t > m: k = ease_back((t - m) / 0.25); tag(c, "ITCHY?", 700, 1190, k, 92, WHITE, RED, 0.02); text(c, "SEE A DOCTOR", 700, 1345, 76, INK)
    louse(c, 740, 1810, 1.35, t, "happy" if t < m else "shock", "up" if t > m else "rest")


def s_bye(c, ck, lips, t):
    t0 = ck.scene_t[BYE][0]; m = at(ck, BYE, 0.55); u = clamp((t - t0) / (ck.times[BYE][1] + 1.0 - t0)); bg(c, (1.0, 0.74, 0.52), SKIN); cam(c, z=1.03 + 0.05 * u, t=t); c.arc(540, 1420, 250, 0, 7); c.set_source_rgb(1.0, 0.88, 0.46); c.fill(); [(c.arc(540, 1420, 250 + 60 * i, 0, 7), c.set_source_rgba(1, 0.92, 0.6, 0.18), c.fill()) for i in (1, 2, 3)]; land(c, t, (90, 220, 350, 730, 850, 980), cuts=[1] * 6)
    x = 420 + 170 * u; louse(c, x, 1570, 1.5, t, "sad", "carry", 0, "trilby", 1, t < m); c.save(); c.translate(x + 190, 1560); c.rotate(0.05 * math.sin(t * 14) * (t < m)); rrect(c, -78, -100, 156, 104, 14); fillstroke(c, (0.62, 0.40, 0.26), INK, 10); c.move_to(-28, -100); c.curve_to(-28, -134, 28, -134, 28, -100); stroke(c, INK, 11); rrect(c, -56, -76, 58, 34, 6); fillstroke(c, WHITE, INK, 5); heart(c, 40, -46, 0.26, RED); c.restore()
    tag(c, "GOODBYE, CURLY WORLD", 540, 830, ease_back((t - m) / 0.3) if t > m else 0, 68, WHITE, INK, -0.02)


DRAW = [s_hook, s_who, s_ape, s_drop, s_museum, s_mail, s_care, s_bye]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"birds": 1.8, "engine": 1.6, "docu": 0.9, "crickq": 1.4, "hopb": 0.6, "ripp": 0.45, "barup": 0.5, "tinyp": 0.4, "poster": 0.3, "letters": 1.4, "stampl": 0.3, "dingw": 0.4, "violin": 2.2}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "birds"), (A(HOOK, 0.62) - 0.05, "engine"), (S(WHO) + 0.35, "docu"), (S(APE) + 0.1, "crickq"), (A(APE, 0.66) - 0.35, "hopb"), (A(DROP, 0.14), "ripp"), (A(DROP, 0.52) - 0.3, "barup"), (A(DROP, 0.82), "tinyp"), (A(MUSEUM, 0.62), "poster"), (S(MAIL) + 0.1, "letters"), (A(MAIL, 0.50), "stampl"), (A(CARE, 0.56), "dingw"), (S(BYE) + 0.2, "violin")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "birds": return 0.05 * S(2600 + 700 * np.sin(2 * np.pi * 11 * t)) * ((t % 0.6) < 0.22) * fade
    if kind == "engine": return (0.06 * np.sign(S(70 + 25 * t)) * 0.6 + 0.05 * lo(8)) * np.minimum(1, t * 6) * np.minimum(1, (d - t) * 4)
    if kind == "docu": return 0.045 * sum(S(f) * (t > i * 0.13) * np.exp(-np.maximum(0, t - i * 0.13) * 3.5) for i, f in enumerate((294, 440, 587)))
    if kind == "crickq": return 0.035 * S(4200) * (np.sin(2 * np.pi * 26 * t) > 0) * ((t % 0.5) < 0.28)
    if kind == "hopb": return 0.11 * S(300 + 700 * np.sin(np.pi * t / d)) * fade
    if kind == "ripp": return 0.20 * (nz - lo(3)) * np.minimum(1, t * 12) * np.exp(-np.maximum(0, t - 0.2) * 16) * 0.8
    if kind == "barup": return 0.09 * S(260 + 700 * t / d) * fade
    if kind == "tinyp": return 0.10 * S(1500 - 700 * t / d) * np.exp(-t * 9)
    if kind == "poster": return 0.13 * lo(4) * np.exp(-t * 18) + 0.09 * S(600) * np.exp(-t * 28)
    if kind == "letters": return 0.09 * lo(3) * np.exp(-(t % 0.2) * 26) * fade
    if kind == "stampl": return 0.21 * S(110) * np.exp(-t * 24) + 0.07 * lo(5) * np.exp(-t * 40)
    if kind == "dingw": return 0.08 * (S(1175) + 0.4 * S(2350)) * np.exp(-t * 9)
    f = np.interp(t, [0, 0.5, 0.55, 1.1, 1.15, 2.2], [587, 587, 523, 523, 440, 440]) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t)); return 0.045 * (S(f) + 0.5 * S(2 * f) + 0.3 * S(3 * f)) * fade
