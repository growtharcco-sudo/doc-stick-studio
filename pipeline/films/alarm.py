"""199 "Alarm" (series "Nobody Explained This", episode 4: body and mind): a smoke alarm that beeps at toast and sleeps through romance."""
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
from films.preheat import face, mix

# beats (briefs/199_body_vs_mind.json)
HOOK, TOAST, SLEEP, STUDY, QUIET, REFLEX, FAULT, END = range(8)
SHOTS = [HOOK, TOAST, SLEEP, STUDY, QUIET, REFLEX, FAULT, END]
WALL, FLO, PURP, BREAD, BREAD2, TEALB, ROSE = (0.98, 0.92, 0.82), (0.78, 0.60, 0.46), (0.52, 0.38, 0.80), (0.80, 0.54, 0.30), (0.34, 0.22, 0.16), (0.40, 0.66, 0.90), (1.0, 0.66, 0.78)


# ------------------------------------------------------------------ props
def alarm(c, x, y, s, t, on=0.0, mood=None, cap=False, batt=False):
    """Smoke alarm person, a wide disc with a face, radius about 230. (x, y) = centre. on = beeping 0..1."""
    if s < 0.03: return
    p = (t * 1.7) % 1; b = on * (p < 0.55); c.save(); c.translate(x + b * 6 * math.sin(t * 60), y); c.scale(s, s)
    if on: [(c.new_sub_path(), c.arc(0, 0, 275 + 62 * i, *((-0.5, 0.5) if d > 0 else (math.pi - 0.5, math.pi + 0.5))), stroke(c, (*RED,), 17)) for d in (-1, 1) for i in range(2) if b and p > 0.10 * i]
    oval(c, 0, 0, 232, 190); fillstroke(c, WHITE, INK, 15); oval(c, 0, 0, 192, 152); stroke(c, (0.80, 0.82, 0.88), 9); [(c.move_to(q, 98), c.line_to(q, 128)) for q in (-72, -36, 0, 36, 72)]; stroke(c, (0.62, 0.65, 0.74), 10)
    c.arc(0, -112, 24, 0, 7); fillstroke(c, (1.0, 0.24, 0.20) if b else (0.52, 0.30, 0.32), INK, 8); mood = mood or ("scream" if on else "sleep")
    if mood == "sleep": [(c.new_sub_path(), c.arc(d * 58, -14, 26, 0.12 * math.pi, 0.88 * math.pi), stroke(c, INK, 10)) for d in (-1, 1)]; oval(c, 0, 46, 13, 11); c.set_source_rgb(*INK); c.fill()
    elif mood == "scream": [(c.arc(d * 58, -14, 34, 0, 7), fillstroke(c, WHITE, INK, 9), c.arc(d * 58, -12, 13, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; oval(c, 0, 58, 38, 14 + 24 * b); fillstroke(c, (0.60, 0.12, 0.16), INK, 9)
    else: face(c, 0, 0, 1.55, mood, t)
    if cap: c.move_to(-120, -150); c.curve_to(-60, -330, 130, -330, 230, -150); c.curve_to(150, -210, 120, -190, 112, -140); c.close_path(); fillstroke(c, TEALB, INK, 12); c.arc(232, -140, 30, 0, 7); fillstroke(c, WHITE, INK, 10); rrect(c, -136, -172, 262, 48, 22); fillstroke(c, WHITE, INK, 10)
    if batt: c.save(); c.translate(150, 214); c.rotate(0.3 + 0.08 * math.sin(t * 3)); rrect(c, -34, -54, 68, 108, 10); fillstroke(c, GOLD, INK, 10); rrect(c, -14, -70, 28, 20, 5); fillstroke(c, STEEL, INK, 7); c.restore()
    c.restore()


def smoke(c, x, y, t, n=7, h=520): [(c.arc(x + 60 * math.sin(i * 2 + 3 * q), y - h * q, 26 + 52 * q, 0, 7), c.set_source_rgba(0.52, 0.52, 0.58, 0.55 * (1 - q)), c.fill()) for i, q in enumerate(((t * 0.55 + i / n) % 1) for i in range(n))]


def toaster(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); j = 5 * math.sin(t * 30)
    for d in (-1, 1): c.save(); c.translate(d * 92 + j * 0.4, -330); rrect(c, -78, -110, 156, 220, 40); fillstroke(c, BREAD2, INK, 12); rrect(c, -52, -84, 104, 170, 24); c.set_source_rgb(0.46, 0.30, 0.20); c.fill(); face(c, 0, -26, 0.72, "cold" if d < 0 else "flat", t); c.restore()
    rrect(c, -230, -290, 460, 276, 60); fillstroke(c, STEEL, INK, 15); [(c.move_to(q, -206), c.line_to(q, -90)) for q in (-110, -40, 30, 100)]; stroke(c, (0.62, 0.67, 0.76), 12); rrect(c, 218, -220, 52, 44, 10); fillstroke(c, RED, INK, 10); [(rrect(c, q - 30, -18, 60, 24, 6), fillstroke(c, INK, INK, 4)) for q in (-150, 150)]; c.restore()


def gauge(c, x, y, r, v, lab, col):
    c.new_sub_path(); c.arc(x, y, r, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, WHITE, INK, 13); [(c.new_sub_path(), c.arc(x, y, r * 0.78, math.pi * (1 + i / 3) + 0.03, math.pi * (1 + (i + 1) / 3) - 0.03), stroke(c, q, r * 0.17)) for i, q in enumerate(((0.80, 0.84, 0.90), mix(WHITE, col, 0.55), col))]
    a = math.pi * (1 + clamp(v)); c.move_to(x, y); c.line_to(x + r * 0.84 * math.cos(a), y + r * 0.84 * math.sin(a)); stroke(c, INK, 14); c.arc(x, y, 19, 0, 7); c.set_source_rgb(*INK); c.fill(); text(c, lab, x, y + 64, 56, INK)


def room(c, t, wall=WALL, floor=FLO): bg(c, wall, floor)


def badge(c): tag(c, "NOBODY EXPLAINED THIS", 540, 720, 1, 66, WHITE, INK, -0.015); tag(c, "EPISODE 4: BODY VS MIND", 540, 830, 1, 63, INK, YEL, 0.012)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.46); d = at(ck, HOOK, 0.78); room(c, t); cam(c, z=1.02, shake=kick(t, m, 14), t=t)
    if t < m: alarm(c, 540, 1095, 0.88, t, 1.0); him(c, 540, 1890, 2.5, t, "flat", ((-66, -132), (66, -132))); speech(c, 850, 1330, "I'M BORED.", pop(t, 0.7), (-200, 80), 52)
    else: alarm(c, 540, 1095, 0.88, t, 0.0); her(c, 310, 1890, 2.5, t, "love", ((-44, -98), (62, -136))); him(c, 770, 1890, 2.5, t, "love", ((-62, -136), (44, -98))); hearts(c, 540, 1500, t, 7, 130, 160); [text(c, "Z", 800 + 50 * i, 1040 - 46 * i - 10 * math.sin(t * 3 + i), 60 + 18 * i, INK) for i in range(3)] if t < d else None
    badge(c)


def s_toast(c, ck, lips, t):
    t0 = ck.scene_t[TOAST][0]; a, m = at(ck, TOAST, 0.32), at(ck, TOAST, 0.66); room(c, t, (0.88, 0.95, 0.92), (0.62, 0.74, 0.68)); cam(c, z=1.03, shake=(5 if t > a else 0) + kick(t, m, 16), t=t); toaster(c, 400, 1860, 1.25, t); smoke(c, 400, 1400, t); alarm(c, 700, 1090, 0.90, t, 1.0 if t > a else 0.0, None if t > a else "flat"); her(c, 890, 1890, 2.2, t, "flat", ((-44, -98), (66, -120))) if t > m else None
    tag(c, "SMOKE ALARM" if t < a else ("BEEP! BEEP!" if t < m else "IT'S JUST TOAST"), 540, 770, pop(t, t0 + 0.12 if t < a else (a if t < m else m)), 108 if t < m else 94, INK if t < a or t > m else WHITE, WHITE if t < a else (RED if t < m else YEL), -0.02)


def s_sleep(c, ck, lips, t):
    t0 = ck.scene_t[SLEEP][0]; m = at(ck, SLEEP, 0.28); d = at(ck, SLEEP, 0.76); bg(c, NIGHT, (0.26, 0.22, 0.42)); cam(c, z=1.03, shake=0, t=t); random.seed(5); [(c.arc(1080 * random.random(), 900 + 560 * random.random(), 4 + 3 * abs(math.sin(t * 2 + i)), 0, 7), c.set_source_rgba(1, 1, 0.85, 0.9), c.fill()) for i in range(26)]; c.arc(880, 1010, 88, 0, 7); fillstroke(c, CREAM, INK, 12)
    n = clamp((t - m) / 2.4); alarm(c, 500, 1370, 1.22, t, 1.0 if m < t < d else 0.0, "sleep", True); [text(c, "Z", 800 + 60 * i, 1260 - 66 * i - 10 * math.sin(t * 3 + i), 72 + 22 * i, WHITE) for i in range(3)]
    [(c.arc(300 + 120 * i, 1735, 38, 0, 7), fillstroke(c, YEL if n * 5 > i + 0.5 else (0.34, 0.30, 0.52), INK, 11)) for i in range(5)]; text(c, "EVERY NIGHT", 540, 1862, 62, WHITE); tag(c, "BODIES DO IT TOO" if t < m else ("DREAM SLEEP" if t < d else "NO SEXY THOUGHTS"), 540, 770, pop(t, t0 + 0.12 if t < m else (m if t < d else d)), 88 if t < m or t > d else 112, INK, WHITE if t < m else YEL, -0.02)


def s_study(c, ck, lips, t):
    t0 = ck.scene_t[STUDY][0]; a, b = at(ck, STUDY, 0.36), at(ck, STUDY, 0.78); bg(c, (0.92, 0.94, 1.0), (0.72, 0.76, 0.90)); cam(c, z=1.02, shake=kick(t, a, 10) + kick(t, b, 14), t=t); v = 0.5 + 0.38 * math.sin(t * 2.1)
    for i, (y, col, lab, q) in enumerate(((1200, TEALB, "MEN", a), (1660, ROSE, "WOMEN", b - 0.4))):
        k = pop(t, t0 + 0.2 + 0.2 * i)
        if k < 0.03: continue
        c.save(); c.translate(540, y); SC(c, k); rrect(c, -500, -245, 1000, 400, 34); fillstroke(c, mix(WHITE, col, 0.42), INK, 14); rrect(c, -150, -285, 300, 84, 16); fillstroke(c, col, INK, 11); text(c, lab, 0, -222, 62, INK); w = v + (0.07 * math.sin(t * 5.1) if i == 0 else 0); w2 = w if i == 0 else 0.5 + 0.40 * math.sin(t * 1.3 + 2.4); gauge(c, -240, 60, 175, v, "BODY", col); gauge(c, 240, 60, 175, w2, "MIND", col); c.restore()
    tag(c, "130+ LAB STUDIES" if t < a else ("MOSTLY IN SYNC" if t < b else "OFTEN OUT OF SYNC"), 540, 770, pop(t, t0 + 0.12 if t < a else (a if t < b else b)), 90 if t < b else 82, INK if t < a else WHITE, WHITE if t < a else (GO2 if t < b else RED), -0.02)


def s_quiet(c, ck, lips, t):
    t0 = ck.scene_t[QUIET][0]; T_ = [at(ck, QUIET, f) for f in (0.60, 0.70, 0.82)]; m = T_[0] - 0.15; room(c, t, (1.0, 0.90, 0.90), (0.88, 0.66, 0.68)); cam(c, z=1.03, shake=sum(kick(t, q, 9) for q in T_), t=t); her(c, 260, 1890, 2.9, t, "love", ((-44, -98), (62, -150))); hearts(c, 250, 1270, t, 6, 170, 220)
    if t < m: alarm(c, 730, 1340, 1.0, t, 0.0, "sleep", False, True); speech(c, 700, 1030, "HELLO? BEEP?", pop(t, t0 + 1.6), (-250, 130), 64) if t > t0 + 1.6 else None
    else: alarm(c, 760, 1090, 0.66, t, 0.0, "sleep"); [block(c, 735, 1350 + 150 * i, pop(t, q), lab, col, (-0.02, 0.02, -0.015)[i], w) for i, (q, lab, col, w) in enumerate(zip(T_, ("HORMONES", "MEDICINES", "BREASTFEEDING"), (PURP, (0.24, 0.50, 0.70), (0.80, 0.34, 0.48)), (420, 440, 590)))]
    tag(c, "NO BEEP, STILL REAL" if t < m else "COMMON REASONS", 540, 770, pop(t, t0 + 0.12 if t < m else m), 80 if t < m else 92, WHITE if t < m else INK, (0.86, 0.34, 0.50) if t < m else WHITE, -0.02)


def s_reflex(c, ck, lips, t):
    t0 = ck.scene_t[REFLEX][0]; a, m = at(ck, REFLEX, 0.42), at(ck, REFLEX, 0.80); bg(c, (1.0, 0.94, 0.80), (0.92, 0.74, 0.48)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 30), t=t); alarm(c, 540, 1180, 1.0, t, 1.0 if t < m else 0.0, None if t < m else "flat")
    k = pop(t, a)
    if k > 0.03: c.save(); c.translate(540, 1630); SC(c, k); rrect(c, -440, -130, 880, 250, 26); fillstroke(c, WHITE, INK, 15); text(c, "BEEP", -230, 52, 140, INK); text(c, "YES", 265, 52, 140, GO2); [(c.move_to(-14, q), c.line_to(94, q)) for q in (-28, 22)]; stroke(c, INK, 20); c.move_to(74, -78); c.line_to(6, 72); stroke(c, RED, 24); c.restore()
    tag(c, "JUST A REFLEX" if t < m else "NOT CONSENT", 540, 770, pop(t, t0 + 0.12 if t < m else m, 0.28 if t < m else 0.18), 104 if t < m else 122, INK if t < m else WHITE, YEL if t < m else RED, -0.02)


def s_fault(c, ck, lips, t):
    t0 = ck.scene_t[FAULT][0]; m = at(ck, FAULT, 0.78); bg(c, (0.86, 0.90, 0.98), (0.70, 0.76, 0.88)); cam(c, z=1.03, t=t); heart(c, 540, 1420, 5.4 + 0.10 * math.sin(t * 2), (1.0, 0.80, 0.84)); her(c, 350, 1880, 2.9, t, "flat" if t < m else "happy"); him(c, 730, 1880, 2.9, t, "flat" if t < m else "happy"); tag(c, "NOT YOUR FAULT", 540, 790, pop(t, m, 0.45), 104, WHITE, (0.30, 0.46, 0.72), 0) if t > m else None


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.58); e = ck.times[END][1] + 1.7
    if t > e:
        bg(c, NIGHT, (0.26, 0.22, 0.42)); cam(c, z=1.02, shake=kick(t, e, 16), t=t); c.save(); c.translate(540, 1300); q = 1 + 0.03 * math.sin(t * 5); c.scale(q, q); [(tag(c, s, 0, y, pop(t, e + d), z, f, b, r)) for s, y, d, z, f, b, r in (("WHY SEX", -190, 0.15, 150, INK, WHITE, -0.02), ("SOMETIMES", 0, 0.35, 124, WHITE, RED, 0.015), ("HURTS", 195, 0.55, 150, INK, YEL, -0.03))]; c.restore(); tag(c, "NEXT: EPISODE 5", 540, 770, pop(t, e), 96, WHITE, PURP, -0.02); return
    room(c, t); cam(c, z=1.03, shake=kick(t, m, 14), t=t)
    if t < m: alarm(c, 750, 1330, 0.95, t, 0.0, "flat"); him(c, 270, 1890, 2.8, t, "flat", ((-44, -98), (70, -160))); speech(c, 360, 1010, "WANT TO?", pop(t, t0 + 0.2), (-60, 200), 76); speech(c, 800, 1060, "BEEP?", pop(t, t0 + 0.75), (-20, 100), 70) if t > t0 + 0.75 else None; tag(c, "WRONG ONE", 540, 770, pop(t, t0 + 0.12), 110, WHITE, RED, -0.02); return
    him(c, 300, 1890, 2.8, t, "happy", ((-44, -98), (66, -140))); her(c, 780, 1890, 2.8, t, "happy" if t < m + 0.9 else "love", ((-60, -136), (44, -98))); speech(c, 330, 960, "DO YOU WANT TO?", pop(t, m), (-40, 260), 56); (speech(c, 790, 1130, "YES!", pop(t, m + 0.9), (0, 100), 88), hearts(c, 540, 1500, t, 6, 120, 180)) if t > m + 0.9 else None; tag(c, "ASK THE PERSON", 540, 770, pop(t, m), 98, WHITE, GO2, -0.02)


DRAW = [s_hook, s_toast, s_sleep, s_study, s_quiet, s_reflex, s_fault, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"beeps": 1.7, "beepq": 0.9, "snore4": 1.4, "love4": 1.2, "toastpop": 0.6, "night4": 2.2, "blips5": 2.4, "data4": 1.4, "sync": 0.6, "offsync": 0.8, "lowbat": 1.0, "stamp4": 0.6, "warm4": 3.4, "thunk4": 0.4, "nope4": 0.6, "yes4": 1.0, "tease4": 1.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 1.7
    ev = [(0.05, "beeps"), (A(HOOK, 0.46), "snore4"), (A(HOOK, 0.60), "love4"), (S(TOAST) + 0.1, "toastpop"), (A(TOAST, 0.32), "beeps"), (A(TOAST, 0.66), "nope4"), (S(SLEEP) + 0.05, "night4"), (A(SLEEP, 0.28), "blips5"), (S(STUDY) + 0.15, "data4"), (A(STUDY, 0.36), "sync"), (A(STUDY, 0.78), "offsync"), (S(QUIET) + 0.1, "love4"), (S(QUIET) + 1.6, "lowbat")] + [(A(QUIET, f), "thunk4") for f in (0.60, 0.70, 0.82)] + [(S(REFLEX) + 0.05, "beepq"), (A(REFLEX, 0.42), "thunk4"), (A(REFLEX, 0.80), "stamp4"), (S(FAULT) + 0.2, "warm4"), (S(END) + 0.75, "beepq"), (A(END, 0.58), "sync"), (A(END, 0.58) + 0.9, "yes4"), (e, "tease4")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT and i != FAULT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "beeps": g = np.clip(np.sin(2 * np.pi * 1.7 * t) * 9, 0, 1); return 0.045 * (S(1760) + 0.3 * S(3520)) * g * end * np.minimum(1, t * 30)
    if kind == "beepq": return 0.045 * S(1568) * ((t < 0.16) | ((t > 0.36) & (t < 0.52))) * np.minimum(1, t * 40)
    if kind == "snore4": return 0.17 * lo(26) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * t)) * fade * 1.6
    if kind == "love4": return arp((523, 659, 784, 988), 0.13, 0.045, 3.5)
    if kind == "toastpop": return 0.14 * S(260 + 900 * t) * np.exp(-t * 13) + 0.09 * lo(4) * np.exp(-t * 30)
    if kind == "night4": return arp((659, 523, 587, 440, 494), 0.36, 0.04, 2.6)
    if kind == "blips5": return arp((880, 880, 880, 880, 988), 0.46, 0.05, 11)
    if kind == "data4": return arp((523, 784, 587, 880, 659, 988), 0.15, 0.035, 9)
    if kind == "sync": return arp((659, 988), 0.10, 0.07, 6)
    if kind == "offsync": return arp((622, 440, 554), 0.16, 0.06, 6)
    if kind == "lowbat": return 0.06 * S(1300 * np.exp(-t * 1.2)) * (np.sin(2 * np.pi * 5 * t) > -0.2) * fade
    if kind == "stamp4": return 0.30 * S(78) * np.exp(-t * 12) + 0.12 * lo(5) * np.exp(-t * 24)
    if kind == "warm4": return 0.030 * (S(262) + S(330) + S(392) + 0.6 * S(523)) * fade
    if kind == "thunk4": return 0.20 * S(120) * np.exp(-t * 17) + 0.06 * lo(6) * np.exp(-t * 30)
    if kind == "nope4": return arp((392, 311), 0.16, 0.08, 6)
    if kind == "yes4": return arp((659, 784, 1047, 1319), 0.09, 0.06, 3.5)
    return arp((220, 262, 330, 392, 523), 0.16, 0.06, 2.5) + 0.02 * lo(12) * fade
