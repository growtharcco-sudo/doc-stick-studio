"""200 "Dash" (series "Nobody Explained This", episode 5: painful sex): pain is a warning light on the dashboard, and people turn up the radio."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.sniff import adult
from films.brakes import her, him, block, car, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2
from films.preheat import face, mix

# beats (briefs/200_warning_light.json)
HOOK, COUNT, HALF, SIMPLE, GERMS, BLINK, DEEP, END = range(8)
SHOTS = [HOOK, COUNT, HALF, SIMPLE, GERMS, BLINK, DEEP, END]
DASH, DASH2, AMBER, PURP, GAR, GARF, GERM1, GERM2, BLOOD = (0.26, 0.28, 0.38), (0.18, 0.19, 0.27), (1.0, 0.64, 0.14), (0.52, 0.38, 0.80), (0.80, 0.86, 0.90), (0.56, 0.60, 0.66), (0.60, 0.80, 0.36), (0.86, 0.50, 0.74), (0.96, 0.60, 0.62)


# ------------------------------------------------------------------ props
def light(c, x, y, s, t, on=1.0, mood="scream", col=AMBER):
    """Warning light person: rounded triangle with a face. (x, y) = centre, about 320 wide."""
    if s < 0.03: return
    b = 0.5 + 0.5 * math.sin(t * 9) if on else 0; c.save(); c.translate(x, y); c.scale(s * (1 + 0.04 * b), s * (1 + 0.04 * b))
    if on: g = cairo.RadialGradient(0, 0, 60, 0, 0, 300); g.add_color_stop_rgba(0, *col, 0.55 * b); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(0, 0, 300, 0, 7); c.fill()
    c.move_to(0, -150); c.line_to(165, 120); c.line_to(-165, 120); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fc = mix((0.46, 0.42, 0.40), col, 0.86 + 0.14 * b if on else 0.0) if col == AMBER else col; c.set_source_rgb(*INK); c.set_line_width(66); c.stroke_preserve(); c.set_source_rgb(*fc); c.set_line_width(38); c.stroke_preserve(); c.fill()
    if mood == "scream": [(c.arc(d * 44, 4, 27, 0, 7), fillstroke(c, WHITE, INK, 8), c.arc(d * 44, 6, 10, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; oval(c, 0, 76, 30, 14 + 16 * b); fillstroke(c, (0.60, 0.12, 0.16), INK, 8)
    else: face(c, 0, 10, 1.15, mood, t)
    c.restore()


def dashboard(c, t, on=1.0, vol=0.2, mood="scream", col=AMBER, y=1290):
    """Inside the car: windscreen above, dash below, warning light in the middle, radio knob on the right."""
    c.rectangle(-200, y, 1500, 1100); fillstroke(c, DASH, INK, 16); c.rectangle(-200, y, 1500, 60); c.set_source_rgb(*DASH2); c.fill(); c.arc(300, y + 330, 236, 0, 7); fillstroke(c, DASH2, INK, 14)
    for i in range(9): a = math.pi * (0.8 + 1.4 * i / 8); c.move_to(300 + 176 * math.cos(a), y + 330 + 176 * math.sin(a)); c.line_to(300 + 206 * math.cos(a), y + 330 + 206 * math.sin(a))
    stroke(c, WHITE, 10); light(c, 300, y + 336, 0.74, t, on, mood, col); rrect(c, 590, y + 130, 430, 400, 28); fillstroke(c, DASH2, INK, 14); rrect(c, 625, y + 165, 360, 120, 14); fillstroke(c, (0.60, 0.86, 0.72), INK, 10)
    for i in range(9): h = 12 + 78 * vol * abs(math.sin(t * (6 + i) + i * 2)); c.rectangle(645 + 36 * i, y + 272 - h, 24, h); c.set_source_rgb(*INK); c.fill()
    a = -2.3 + 4.6 * vol; c.arc(805, y + 410, 74, 0, 7); fillstroke(c, STEEL, INK, 13); c.move_to(805 + 20 * math.sin(a), y + 410 - 20 * math.cos(a)); c.line_to(805 + 62 * math.sin(a), y + 410 - 62 * math.cos(a)); stroke(c, RED, 15)


def view(c, t, v=1.0):
    c.rectangle(-200, 1000, 1500, 400); c.set_source_rgb(*GRASS); c.fill(); c.move_to(480, 1000); c.line_to(600, 1000); c.line_to(980, 1400); c.line_to(100, 1400); c.close_path(); fillstroke(c, (0.42, 0.43, 0.50), INK, 11)
    for i in range(4): q = ((t * 1.6 * v + i / 4) % 1) ** 2; c.rectangle(540 - 5 - 14 * q, 1000 + 330 * q, 10 + 28 * q, 12 + 40 * q); c.set_source_rgb(*WHITE); c.fill()


def music(c, x, y, t, n=5):
    for i in range(n): q = (t * 0.8 + i / n) % 1; X, Y = x + 90 * math.sin(i * 2.2) + 26 * math.sin(t * 5 + i), y - 300 * q; c.save(); c.translate(X, Y); c.scale(0.8, 0.8); oval(c, 0, 0, 24, 18); c.set_source_rgb(*INK); c.fill(); c.move_to(20, -4); c.line_to(20, -86); c.line_to(56, -70); stroke(c, INK, 10); c.restore()


def germ(c, x, y, s, t, col, i=0, mood="flat"):
    if s < 0.03: return
    c.save(); c.translate(x, y + 9 * math.sin(t * 5 + i)); c.rotate(0.12 * math.sin(t * 3 + i)); c.scale(s, s)
    for k in range(10): a = k * math.pi / 5 + 0.2 * math.sin(t * 4 + k); c.move_to(96 * math.cos(a), 96 * math.sin(a)); c.line_to(138 * math.cos(a), 138 * math.sin(a))
    stroke(c, INK, 18); c.arc(0, 0, 104, 0, 7); fillstroke(c, col, INK, 13); face(c, 0, -8, 1.0, mood, t); c.restore()


def cross(c, x, y, k):
    if k < 0.03: return
    c.save(); c.translate(x, y); SC(c, k); rrect(c, -90, -90, 180, 180, 30); fillstroke(c, WHITE, INK, 13); [(rrect(c, *q, 8), c.set_source_rgb(*RED), c.fill()) for q in ((-22, -62, 44, 124), (-62, -22, 124, 44))]; c.restore()


def badge(c): tag(c, "NOBODY EXPLAINED THIS", 540, 720, 1, 66, WHITE, INK, -0.015); tag(c, "EPISODE 5: PAIN", 540, 830, 1, 72, INK, YEL, 0.012)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.62); bg(c, SKYB, GRASS); cam(c, z=1.02, shake=5 + kick(t, m, 16), t=t); view(c, t); dashboard(c, t, 1.0, 0.25 + 0.75 * ease_inout((t - 1.2) / 1.0) * (1 if t < m else 0.9)); music(c, 800, 1400, t) if t < m + 0.2 else None; speech(c, 560, 1090, "HELLO?! DOWN HERE!", pop(t, m), (-190, 330), 62) if t > m else None; badge(c)


def s_count(c, ck, lips, t):
    t0 = ck.scene_t[COUNT][0]; T_ = [t0 + 0.5 + 0.35 * i for i in range(3)]; m = at(ck, COUNT, 0.74); bg(c, (0.94, 0.90, 1.0), (0.76, 0.68, 0.88)); cam(c, z=1.03, shake=sum(kick(t, q, 9) for q in T_) + kick(t, m, 14), t=t)
    if t < m:
        for i, x in enumerate((150, 410, 670, 930)): on = i < 3 and t > T_[i]; adult(c, x, 1870, 2.3, t, "lab", "sick" if on else "flat", ((-44, -98), (44, -98)), i); light(c, x, 1180, 0.46 * pop(t, T_[i]), t, 1.0) if on else None
        tag(c, "NEARLY 3 IN 4", 540, 770, pop(t, t0 + 0.15), 118, WHITE, PURP, -0.02)
    else: him(c, 540, 1880, 3.2, t, "sick"); light(c, 540, 1080, 0.56 * pop(t, m + 0.15), t, 1.0); tag(c, "MEN TOO", 540, 770, pop(t, m), 136, WHITE, (0.24, 0.50, 0.74), -0.02)


def s_half(c, ck, lips, t):
    t0 = ck.scene_t[HALF][0]; m = at(ck, HALF, 0.62); bg(c, (1.0, 0.92, 0.88), (0.90, 0.70, 0.64)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); her(c, 300, 1880, 2.9, t, "sick" if t < m else "flat"); him(c, 800, 1880, 2.9, t, "happy"); light(c, 270, 1095, 0.50 * pop(t, t0 + 0.4), t, 1.0) if t < m else light(c, 130, 1130, 0.36, t, 1.0); speech(c, 790, 1130, "ALL GOOD?", pop(t, t0 + 1.0), (10, 110), 66) if t < m else speech(c, 470, 1090, "I'M FINE.", pop(t, m), (-120, 130), 78); tag(c, "ONE US STUDY" if t < m else "ABOUT HALF SAID NOTHING", 540, 770, pop(t, t0 + 0.12 if t < m else m), 104 if t < m else 64, INK if t < m else WHITE, WHITE if t < m else RED, -0.02)


def garage(c): bg(c, GAR, GARF); [(c.move_to(-60, y), c.line_to(1140, y)) for y in range(960, 1560, 120)]; c.set_source_rgba(0.50, 0.58, 0.66, 0.35); c.set_line_width(7); c.stroke(); [(c.rectangle(x, 1560, 30, 340), fillstroke(c, STEEL, INK, 11)) for x in (180, 870)]


def s_simple(c, ck, lips, t):
    t0 = ck.scene_t[SIMPLE][0]; T_ = [at(ck, SIMPLE, f) for f in (0.24, 0.46, 0.62)]; garage(c); cam(c, z=1.03, shake=sum(kick(t, q, 10) for q in T_), t=t); rrect(c, 90, 1700, 900, 44, 12); fillstroke(c, RED, INK, 13); car(c, 540, 1700, 0.98, t, 0.0); light(c, 890, 1520, 0.40, t, 1.0)
    for i, (q, lab, col, w) in enumerate(zip(T_, ("NOT ENOUGH LUBE", "RUSHING", "IRRITATED SKIN"), ((0.30, 0.54, 0.80), (0.86, 0.40, 0.22), (0.80, 0.34, 0.50)), (680, 400, 610))): block(c, 540, 985 + 134 * i, pop(t, q), lab, col, (-0.015, 0.02, -0.01)[i], w)
    tag(c, "SOMETIMES: SIMPLE", 540, 780, pop(t, t0 + 0.12), 86, WHITE, GO2, -0.02)


def s_germs(c, ck, lips, t):
    t0 = ck.scene_t[GERMS][0]; a, b, m = at(ck, GERMS, 0.38), at(ck, GERMS, 0.50), at(ck, GERMS, 0.80); bg(c, (0.90, 0.97, 0.84), (0.66, 0.80, 0.56)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, b, 12) + kick(t, m, 26), t=t); o = t > m
    for i, (x, y, s, col) in enumerate(((290, 1260, 1.25, GERM1), (790, 1330, 1.25, GERM2), (210, 1700, 0.62, GERM2), (890, 1760, 0.62, GERM1), (540, 1790, 0.55, GERM1))): germ(c, x, y, s * pop(t, t0 + 0.08 * i), t, col, i, "flat" if not o else "cold")
    block(c, 290, 1500, pop(t, a), "THRUSH", (0.36, 0.56, 0.20), -0.02, 390); block(c, 790, 1570, pop(t, b), "AN STI", (0.62, 0.26, 0.50), 0.02, 360); tag(c, "SOMETIMES: GERMS" if not o else "TREATABLE!", 540, 770, pop(t, t0 + 0.12 if not o else m, 0.28 if not o else 0.18), 88 if not o else 134, INK if not o else WHITE, WHITE if not o else GO2, -0.02 if not o else -0.05)


def s_blink(c, ck, lips, t):
    t0 = ck.scene_t[BLINK][0]; m = at(ck, BLINK, 0.42); d = at(ck, BLINK, 0.66); bg(c, (0.86, 0.93, 1.0), (0.62, 0.72, 0.88)); cam(c, z=1.03, t=t); q = ((t - t0) % 1.7) / 1.7; near = clamp((q - 0.30) / 0.12) * (1 - clamp((q - 0.72) / 0.14)); her(c, 440, 2790, 7.0, t, "sick" if near > 0.4 else "flat")
    x, y = 1180 - 420 * clamp(q / 0.40) + (900 * clamp((q - 0.40) / 0.3)), 1200 + 90 * clamp(q / 0.40) - 320 * clamp((q - 0.40) / 0.3); c.save(); c.translate(x, y); c.rotate(t * 9); c.arc(0, 0, 62, 0, 7); fillstroke(c, (0.84, 0.92, 0.30), INK, 12); [(c.new_sub_path(), c.arc(e * 80, 0, 56, (0.72 if e > 0 else -0.28) * math.pi, (1.28 if e > 0 else 0.28) * math.pi), stroke(c, WHITE, 8)) for e in (-1, 1)]; c.restore()
    block(c, 540, 1790, pop(t, m), "VAGINISMUS", (0.30, 0.44, 0.74), -0.01, 560); tag(c, "LIKE A BLINK" if t < d else "AUTOMATIC. TREATABLE.", 540, 770, pop(t, t0 + 0.12 if t < d else d), 118 if t < d else 67, INK if t < d else WHITE, YEL if t < d else GO2, -0.02)


def s_deep(c, ck, lips, t):
    t0 = ck.scene_t[DEEP][0]; a, m = at(ck, DEEP, 0.40), at(ck, DEEP, 0.66)
    if t < m:
        bg(c, (0.20, 0.26, 0.42), (0.13, 0.17, 0.30)); cam(c, z=1.03, shake=kick(t, a, 16), t=t); X = 540 + 26 * math.sin(t * 2); c.save(); c.translate(X, 1330); c.rotate(0.7); c.rectangle(-32, 330, 64, 330); fillstroke(c, WOOD2, INK, 14); c.restore(); c.arc(X, 1330, 350, 0, 7); fillstroke(c, (0.78, 0.92, 0.98), INK, 34); c.arc(X, 1330, 350, 0, 7); stroke(c, STEEL, 14); light(c, X, 1290 if t < a else 1220, 1.0 if t < a else 0.74, t, 1.0); block(c, X, 1460, pop(t, a), "ENDOMETRIOSIS", (0.72, 0.22, 0.34), 0, 600); tag(c, "DEEP PAIN?", 540, 770, pop(t, t0 + 0.12), 124, INK, WHITE, -0.02); return
    bg(c, (0.90, 0.97, 0.96), (0.68, 0.84, 0.82)); cam(c, z=1.03, shake=kick(t, m, 18), t=t); her(c, 310, 1880, 3.0, t, "happy", ((-44, -98), (64, -130))); adult(c, 780, 1880, 3.0, t, "lab", "happy", ((-64, -130), (44, -98)), 0); cross(c, 540, 1080, pop(t, m + 0.15)); tag(c, "SEE A DOCTOR", 540, 770, pop(t, m), 112, WHITE, GO2, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.42); e = ck.times[END][1] + 1.5; p = ck.times[END][1] - 0.1
    if t > e:
        bg(c, NIGHT, (0.26, 0.22, 0.42)); cam(c, z=1.02, shake=kick(t, e, 16), t=t); c.save(); c.translate(540, 1300); q = 1 + 0.03 * math.sin(t * 5); c.scale(q, q); [(tag(c, s, 0, y, pop(t, e + d), z, f, b, r)) for s, y, d, z, f, b, r in (("WHAT CONSENT", -190, 0.15, 112, INK, WHITE, -0.02), ("ACTUALLY", 0, 0.35, 136, WHITE, RED, 0.015), ("SOUNDS LIKE", 195, 0.55, 122, INK, YEL, -0.03))]; c.restore(); tag(c, "FINALE: EPISODE 6", 540, 770, pop(t, e), 90, WHITE, PURP, -0.02); return
    bg(c, SKYB, GRASS); cam(c, z=1.03, shake=(5 if t < m else 0) + kick(t, m, 20) + kick(t, p, 14), t=t); view(c, t, 1.0 if t < m else 0.0); ok = t > p; vol = 0.95 if t < m - 0.5 else 0.95 - 0.95 * clamp((t - m + 0.5) / 0.4); dashboard(c, t, 0.0 if ok else 1.0, vol, "love" if ok else "scream", (0.42, 0.82, 0.46) if ok else AMBER); music(c, 800, 1400, t) if t < m - 0.4 else None; hearts(c, 300, 1440, t, 6, 170, 200) if ok else None; tag(c, "RADIO DOWN" if t < m else ("STOP. SPEAK UP." if not ok else "THANK YOU!"), 540, 770, pop(t, t0 + 0.12 if t < m else (m if not ok else p)), 112 if t < m or ok else 98, INK if t < m else WHITE, WHITE if t < m else (RED if not ok else GO2), -0.02)


DRAW = [s_hook, s_count, s_half, s_simple, s_germs, s_blink, s_deep, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"drive5": 2.4, "ding5": 0.9, "radio5": 1.6, "pip5": 0.4, "mentoo": 0.6, "fine5": 0.7, "ratchet": 0.8, "clunk5": 0.4, "goo5": 1.2, "stamp5": 0.6, "swat5": 0.5, "sonar5": 1.6, "doc5": 0.9, "brake5": 0.9, "click5": 0.3, "happy5": 1.3, "tease5": 1.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1]
    ev = [(0.05, "drive5"), (0.1, "ding5"), (1.2, "radio5"), (A(HOOK, 0.62), "ding5")] + [(S(COUNT) + 0.5 + 0.35 * i, "pip5") for i in range(3)] + [(A(COUNT, 0.74), "mentoo"), (S(HALF) + 0.4, "ding5"), (A(HALF, 0.62), "fine5"), (S(SIMPLE) + 0.1, "ratchet")] + [(A(SIMPLE, f), "clunk5") for f in (0.24, 0.46, 0.62)] + [(S(GERMS) + 0.05, "goo5"), (A(GERMS, 0.38), "clunk5"), (A(GERMS, 0.50), "clunk5"), (A(GERMS, 0.80), "stamp5"), (A(BLINK, 0.42), "clunk5"), (A(BLINK, 0.66), "doc5"), (S(DEEP) + 0.1, "sonar5"), (A(DEEP, 0.40), "clunk5"), (A(DEEP, 0.66), "doc5"), (S(END) + 0.05, "radio5"), (A(END, 0.42) - 0.4, "click5"), (A(END, 0.42), "brake5"), (e - 0.1, "happy5"), (e + 1.5, "tease5")]
    t = S(BLINK) + 0.60
    while t < ck.times[BLINK][1]: ev.append((t, "swat5")); t += 1.7
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "drive5": return (0.045 * S(74 + 5 * np.sin(2 * np.pi * 1.2 * t)) + 0.025 * S(148) + 0.05 * lo(22)) * fade
    if kind == "ding5": return arp((1175, 1175, 1175), 0.26, 0.055, 9)
    if kind == "radio5": return arp((392, 523, 659, 523, 440, 587, 698, 587), 0.18, 0.045, 7) + 0.03 * lo(3) * (np.sin(2 * np.pi * 5.5 * t) > 0.6) * end
    if kind == "pip5": return arp((988,), 0.1, 0.08, 10)
    if kind == "mentoo": return arp((330, 494), 0.13, 0.08, 6)
    if kind == "fine5": return arp((440, 415, 330), 0.16, 0.07, 6)
    if kind == "ratchet": return 0.09 * lo(3) * (np.sin(2 * np.pi * 17 * t) > 0.55) * end
    if kind == "clunk5": return 0.21 * S(108) * np.exp(-t * 17) + 0.05 * S(1240) * np.exp(-t * 26)
    if kind == "goo5": return 0.08 * S(210 + 90 * np.sin(2 * np.pi * 5 * t)) * fade * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t))
    if kind == "stamp5": return 0.28 * S(82) * np.exp(-t * 12) + 0.11 * lo(5) * np.exp(-t * 24)
    if kind == "swat5": return 0.15 * S(420 - 380 * t) * np.exp(-t * 15) + 0.07 * lo(4) * np.exp(-t * 28)
    if kind == "sonar5": return 0.08 * S(740) * np.exp(-(t % 0.8) * 5) * end
    if kind == "doc5": return arp((659, 784, 988), 0.12, 0.06, 5)
    if kind == "brake5": return 0.05 * S(1100 - 420 * t) * np.exp(-t * 2) * end + 0.05 * (nz - lo(3)) * 0.4 * np.exp(-t * 3)
    if kind == "click5": return 0.16 * lo(3) * np.exp(-t * 40)
    if kind == "happy5": return arp((523, 659, 784, 1047, 1319), 0.09, 0.05, 3)
    return arp((220, 262, 330, 392, 523), 0.16, 0.06, 2.5) + 0.02 * lo(12) * fade
