"""209 "Snooze": a nature documentary about falling asleep after sex, with a tiny bedtime crew of hormones."""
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

# beats (briefs/209_he_is_asleep.json)
HOOK, CREW, MORE, OBVIOUS, TWIST, SHETOO, CUDDLE, END = range(8)
SHOTS = [HOOK, CREW, MORE, OBVIOUS, TWIST, SHETOO, CUDDLE, END]
JUNG, JUNG2, LEAF, LEAF2, ROOM, ROOMF, QUILT, QUILT2, MOONC, CAPC = (0.78, 0.90, 0.62), (0.46, 0.66, 0.40), (0.30, 0.58, 0.30), (0.18, 0.42, 0.24), (0.34, 0.32, 0.56), (0.24, 0.20, 0.38), (0.46, 0.62, 0.90), (0.30, 0.44, 0.74), (0.84, 0.80, 1.0), (0.40, 0.66, 0.90)


# ------------------------------------------------------------------ props
def zs(c, x, y, t, col=WHITE, n=3, s=1.0):
    for i in range(n): q = (t * 0.45 + i / n) % 1; c.save(); c.translate(x + 90 * q * s + 12 * math.sin(t * 3 + i), y - 190 * q * s); k = (0.5 + 0.9 * q) * s * min(1, (1 - q) * 4); SC(c, k); text(c, "Z", 0, 0, 92, INK); text(c, "Z", -4, -5, 84, col); c.restore()


def bed(c, t, hm="flat", wm="flat", hl=0.0, wl=0.0, dy=0):
    """Two people tucked in up to the shoulders, seen from the foot of the bed. hm / wm: his and her mood."""
    rrect(c, 70, 1130 + dy, 940, 560, 60); fillstroke(c, WOOD, INK, 16); rrect(c, 110, 1172 + dy, 860, 420, 40); stroke(c, WOOD2, 12)
    for x in (320, 760): rrect(c, x - 190, 1290 + dy, 380, 260, 70); fillstroke(c, WHITE, INK, 13)
    her(c, 320, 1926 + dy, 2.6, t, wm, lean=wl); him(c, 760, 1926 + dy, 2.6, t, hm, lean=hl); b = 5 * math.sin(t * 2)
    c.move_to(40, 1990 + dy); c.line_to(52, 1560 + dy + b); c.curve_to(300, 1524 + dy + b, 780, 1524 + dy - b, 1028, 1560 + dy - b); c.line_to(1040, 1990 + dy); c.close_path(); fillstroke(c, QUILT, INK, 16); c.move_to(50, 1640 + dy + b); c.curve_to(300, 1606 + dy + b, 780, 1606 + dy - b, 1030, 1640 + dy - b); stroke(c, WHITE, 24)
    [(heart(c, 170 + 185 * i, 1760 + dy + 60 * (i % 2), 0.5, QUILT2)) for i in range(5)]


def jungle(c, t, k=1.0):
    """Leaves round the edges, like a hidden camera."""
    for i, (x, y, a, s) in enumerate(((-20, 1180, 0.5, 1.2), (-50, 1620, 0.1, 1.3), (-30, 1880, -0.4, 1.3), (1100, 1160, 2.7, 1.2), (1130, 1640, 3.1, 1.3), (1110, 1870, 3.6, 1.3), (200, 1960, -1.2, 1.1), (880, 1960, -1.9, 1.1))):
        c.save(); c.translate(x, y); c.rotate(a + 0.05 * math.sin(t * 2 + i)); c.scale(s * k, s * k); c.move_to(0, 0); c.curve_to(70, -90, 190, -70, 250, 0); c.curve_to(190, 70, 70, 90, 0, 0); c.close_path(); fillstroke(c, (LEAF, LEAF2)[i % 2], INK, 12); c.move_to(14, 0); c.line_to(210, 0); stroke(c, INK, 6); c.restore()


def rec(c, t):
    for x, y, dx, dy in ((60, 890, 1, 1), (1020, 890, -1, 1), (60, 1860, 1, -1), (1020, 1860, -1, -1)): c.move_to(x + 80 * dx, y); c.line_to(x, y); c.line_to(x, y + 80 * dy)
    stroke(c, WHITE, 12)
    if t % 1 < 0.6: c.arc(112, 948, 19, 0, 7); fillstroke(c, RED, INK, 6)
    text(c, "REC", 196, 966, 52, WHITE)


def sleepy(c, x, y, s, t, i=0, mood="happy", arm=0.0):
    """Prolactin: a little moon coloured blob in a nightcap. (x, y) = feet, about 300 tall."""
    if s < 0.03: return
    c.save(); c.translate(x, y - 10 * s * abs(math.sin(t * 6 + i))); c.scale(s, s); [(c.move_to(d * 32, -50), c.line_to(d * 34, -4), c.line_to(d * 58, -4)) for d in (-1, 1)]; stroke(c, INK, 12); [(c.move_to(d * 78, -120), c.line_to(d * 120, -104 - 90 * arm), c.line_to(d * 132, -76 - 170 * arm)) for d in (-1, 1)]; stroke(c, INK, 12)
    oval(c, 0, -134, 96, 100); fillstroke(c, MOONC, INK, 13); face(c, 0, -142, 0.92, mood, t); c.move_to(-84, -196); c.curve_to(-50, -318, 80, -330, 152, -214); c.curve_to(110, -232, 96, -216, 84, -192); c.close_path(); fillstroke(c, CAPC, INK, 11); rrect(c, -94, -212, 188, 38, 18); fillstroke(c, WHITE, INK, 10); c.arc(154, -204, 22, 0, 7); fillstroke(c, WHITE, INK, 9); c.restore()


def night(c, t):
    random.seed(3); rrect(c, 700, 850, 300, 250, 18); fillstroke(c, NIGHT, INK, 14); c.arc(880, 950, 46, 0, 7); c.set_source_rgb(*CREAM); c.fill(); [(c.arc(720 + 260 * random.random(), 870 + 200 * random.random(), 5, 0, 7), c.set_source_rgba(1, 1, 0.85, 0.5 + 0.5 * math.sin(t * 2 + i)), c.fill()) for i in range(9)]; c.move_to(850, 850); c.line_to(850, 1100); stroke(c, INK, 9)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    T_ = [at(ck, HOOK, f) for f in (0.70, 0.765, 0.83)]; m = at(ck, HOOK, 0.91); bg(c, JUNG, JUNG2); cam(c, z=1.02, shake=sum(kick(t, q, 10) for q in T_) + kick(t, m, 26), t=t); o = t > m; bed(c, t, "happy" if o else "love", "flat" if o else "happy", 0.10 if o else 0); jungle(c, t); rec(c, t)
    if o: zs(c, 820, 1260, t)
    i = sum(t > q for q in T_); tag(c, "THE MALE, IN THE WILD" if not i else ("3", "2", "1")[i - 1] if not o else "ASLEEP.", 540, 760 if not i else 800, pop(t, 0.01 if not i else (T_[i - 1] if not o else m), 0.18) if i else 1, 74 if not i else (210 if not o else 150), INK if not o else WHITE, WHITE if not i else (YEL if not o else RED), -0.015)


def s_crew(c, ck, lips, t):
    t0 = ck.scene_t[CREW][0]; a, m = at(ck, CREW, 0.36), at(ck, CREW, 0.84); off = t > m; bg(c, *(((1.0, 0.93, 0.74), (0.90, 0.72, 0.50)) if not off else (ROOM, ROOMF))); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 22), t=t)
    c.save(); c.translate(800, 1330); rrect(c, -150, -220, 300, 440, 30); fillstroke(c, WHITE, INK, 15); rrect(c, -62, -120, 124, 240, 20); fillstroke(c, (0.86, 0.88, 0.92), INK, 12); rrect(c, -46, -104 if not off else 6, 92, 100, 14); fillstroke(c, YEL if not off else STEEL, INK, 11); text(c, "ON", 0, -152, 50, INK); text(c, "OFF", 0, 180, 50, INK); c.restore(); u = ease_out((t - t0) / 0.7); sleepy(c, -200 + 560 * u, 1850, 2.0, t, 0, "happy", clamp((t - m + 0.35) / 0.3)); c.move_to(620, 1560) if 0 else None
    block(c, 360, 1120, pop(t, a), "PROLACTIN", (0.46, 0.36, 0.74), -0.02, 480); zs(c, 560, 1380, t) if off else None; tag(c, "MEET THE BEDTIME CREW" if not off else "LIGHTS OUT", 540, 770, pop(t, t0 + 0.12 if not off else m), 70 if not off else 118, INK if not off else WHITE, WHITE if not off else (0.46, 0.36, 0.74), -0.02)


def s_more(c, ck, lips, t):
    t0 = ck.scene_t[MORE][0]; a, m = at(ck, MORE, 0.34), at(ck, MORE, 0.74); bg(c, (0.90, 0.88, 1.0), (0.70, 0.66, 0.90)); cam(c, z=1.02, shake=kick(t, a, 14), t=t); c.move_to(370, 960); c.line_to(370, 1880); c.set_dash([30, 26]); stroke(c, INK, 11); c.set_dash([])
    block(c, 185, 1000, pop(t, t0 + 0.1), "SOLO", (0.50, 0.54, 0.64), -0.02, 270); block(c, 720, 1000, pop(t, t0 + 0.2), "WITH A PARTNER", (0.86, 0.34, 0.50), 0.015, 620); sleepy(c, 185, 1800, 1.0 * pop(t, t0 + 0.3), t, 0); [sleepy(c, x, y, 1.0 * pop(t, a + 0.13 * i), t, i, "love" if i == 2 else "happy", 0.5 + 0.5 * math.sin(t * 7 + i)) for i, (x, y) in enumerate(((560, 1450), (860, 1450), (500, 1830), (720, 1850), (945, 1830)))]; tag(c, "THE WHOLE CREW" if t < m else "FAR MORE PROLACTIN", 540, 770, pop(t, a if t < m else m) if t > a else 0, 104 if t < m else 80, WHITE, (0.46, 0.36, 0.74), -0.02)


def s_obvious(c, ck, lips, t):
    t0 = ck.scene_t[OBVIOUS][0]; T_ = [at(ck, OBVIOUS, f) for f in (0.38, 0.54, 0.68)]; d = clamp((t - T_[1]) / 0.25); bg(c, ROOM, ROOMF); cam(c, z=1.03, shake=sum(kick(t, q, 12) for q in T_), t=t); night(c, t); bed(c, t, "flat", "flat", dy=110); rrect(c, 80, 900, 420, 160, 24); fillstroke(c, INK, INK, 8); text(c, "11:47", 290, 1018, 130, (1.0, 0.36, 0.30))
    (c.rectangle(-300, -300, 1700, 2600), c.set_source_rgba(0.06, 0.05, 0.16, 0.45 * d), c.fill()); i = sum(t > q for q in T_); tag(c, ("LET'S BE HONEST", "IT'S LATE", "IT'S DARK", "YOU'RE IN A BED")[i], 540, 770, pop(t, t0 + 0.12 if not i else T_[i - 1]), (98, 130, 130, 98)[i], INK, (WHITE, YEL, YEL, YEL)[i], (-0.02, 0.015, -0.015, 0.02)[i])


def s_twist(c, ck, lips, t):
    t0 = ck.scene_t[TWIST][0]; a, m = at(ck, TWIST, 0.20), at(ck, TWIST, 0.72); bg(c, (1.0, 0.94, 0.80), (0.92, 0.76, 0.56)); cam(c, z=1.03, shake=kick(t, m, 26), t=t); w = (0.15 * math.sin(t * 3.2)) * (1 - clamp((t - m + 0.5) / 0.5)); c.move_to(540, 1620); c.line_to(440, 1880); c.line_to(640, 1880); c.close_path(); fillstroke(c, RED, INK, 15); c.save(); c.translate(540, 1620); c.rotate(w); rrect(c, -470, -24, 940, 48, 20); fillstroke(c, WOOD, INK, 14); her(c, -330, -22, 2.3, t, "happy"); him(c, 330, -22, 2.3, t, "happy"); c.restore(); zs(c, 270, 1090, t, s=0.8); zs(c, 830, 1090, t + 0.5, s=0.8)
    tag(c, "PLOT TWIST" if t < a else ("WHO'S OUT FIRST?" if t < m else "NO DIFFERENCE!"), 540, 770, pop(t, t0 + 0.1 if t < a else (a if t < m else m)), 124 if t < a else 98, INK if t < m else WHITE, YEL if t < a else (WHITE if t < m else RED), -0.02)


def s_shetoo(c, ck, lips, t):
    t0 = ck.scene_t[SHETOO][0]; m = at(ck, SHETOO, 0.30); bg(c, ROOM, ROOMF); cam(c, z=1.03, shake=kick(t, t0 + 0.3, 20), t=t); night(c, t); bed(c, t, "shock", "happy", 0, -0.10); zs(c, 380, 1260, t); speech(c, 700, 1130, "HELLO?", pop(t, t0 + 0.9), (30, 110), 72) if t > t0 + 0.9 else None; tag(c, "SHE'S GONE TOO" if t < m else "778 PEOPLE: ABOUT EQUAL", 540, 770, pop(t, t0 + 0.15 if t < m else m), 100 if t < m else 66, WHITE if t < m else INK, RED if t < m else WHITE, -0.02)


def s_cuddle(c, ck, lips, t):
    t0 = ck.scene_t[CUDDLE][0]; a, m = at(ck, CUDDLE, 0.50), at(ck, CUDDLE, 0.82); bg(c, ROOM, ROOMF); cam(c, z=1.03, shake=kick(t, m, 16), t=t); night(c, t); w = t < a; bed(c, t, "happy" if w else "flat", "flat" if w else "happy"); zs(c, 820 if w else 380, 1260, t); speech(c, 300 if w else 760, 1110, "CUDDLE?" if w else "CHAT?", pop(t, t0 + 0.5 if w else a), (10, 130), 72) if t > (t0 + 0.5 if w else a) else None; tag(c, "THE ONE LEFT AWAKE" if t < m else "MEN INCLUDED", 540, 770, pop(t, t0 + 0.12 if t < m else m), 82 if t < m else 112, INK if t < m else WHITE, WHITE if t < m else (0.24, 0.50, 0.74), -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a, m = at(ck, END, 0.20), at(ck, END, 0.50); e = ck.times[END][1] + 1.3; o = t > e; jg = t > e; bg(c, *((JUNG, JUNG2) if jg else (ROOM, ROOMF))); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, m, 10) + kick(t, e, 26), t=t); mood = "flat" if t < a else "love"; bed(c, t, "happy" if o else mood, "flat" if o else mood, 0.10 if o else (0.06 if t > m else 0), 0 if o else (-0.06 if t > m else 0)); hearts(c, 540, 1230, t, 7, 260, 160) if m < t < e else None
    if t > m: L = 300 - int(min(t, e) - m); rrect(c, 360, 930, 360, 150, 24); fillstroke(c, INK, INK, 8); text(c, f"{L // 60}:{L % 60:02d}", 540, 1042, 124, (0.46, 1.0, 0.56) if not o else (1.0, 0.36, 0.30))
    if o: jungle(c, t); rec(c, t); zs(c, 820, 1260, t)
    tag(c, "NOT AN INSULT" if t < a else ("IT'S CHEMISTRY" if t < m else ("CUDDLE CHALLENGE" if not o else "SO CLOSE.")), 540, 780, pop(t, t0 + 0.08 if t < a else (a if t < m else (m if not o else e))), 110 if t < m else (90 if not o else 150), INK if t < m else WHITE, WHITE if t < a else (YEL if t < m else ((0.86, 0.34, 0.50) if not o else RED)), -0.02)


DRAW = [s_hook, s_crew, s_more, s_obvious, s_twist, s_shetoo, s_cuddle, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"wild9": 3.6, "count0": 0.35, "snore9": 1.6, "flop9": 0.6, "patter9": 1.1, "sleigh": 1.0, "switch9": 0.35, "crowd9": 1.3, "tock9": 0.4, "twist9": 1.0, "creak9": 2.4, "even9": 0.9, "huh9": 0.5, "warm9": 1.3, "bip9": 0.3, "sad9": 1.2}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 1.3; m = A(HOOK, 0.91)
    ev = [(0.05, "wild9")] + [(A(HOOK, f), "count0") for f in (0.70, 0.765, 0.83)] + [(m, "flop9"), (m + 0.3, "snore9"), (S(CREW) + 0.05, "patter9"), (A(CREW, 0.36), "sleigh"), (A(CREW, 0.84), "switch9"), (A(CREW, 0.84) + 0.1, "sleigh"), (A(MORE, 0.34), "crowd9"), (A(MORE, 0.74), "sleigh")] + [(A(OBVIOUS, f), "tock9") for f in (0.38, 0.54, 0.68)] + [(S(TWIST) + 0.1, "twist9"), (A(TWIST, 0.20), "creak9"), (A(TWIST, 0.72), "even9"), (S(SHETOO) + 0.25, "flop9"), (S(SHETOO) + 0.9, "huh9"), (A(SHETOO, 0.55), "snore9"), (S(CUDDLE) + 0.5, "huh9"), (A(CUDDLE, 0.50), "huh9"), (A(CUDDLE, 0.82), "even9"), (A(END, 0.20), "sleigh"), (A(END, 0.50), "warm9"), (e, "flop9"), (e + 0.25, "snore9"), (e + 0.5, "sad9")]; q = A(END, 0.50) + 1
    while q < e: ev.append((q, "bip9")); q += 1
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "wild9": return (0.018 * S(4200 + 260 * np.sin(2 * np.pi * 31 * t)) * (np.sin(2 * np.pi * 2.3 * t) > 0.2) + 0.03 * S(2300 + 700 * np.sin(2 * np.pi * 6 * t)) * (np.sin(2 * np.pi * 0.9 * t + 1) > 0.8) + 0.028 * lo(16)) * fade
    if kind == "count0": return 0.11 * S(880) * np.exp(-t * 12)
    if kind == "snore9": return 0.17 * lo(26) * (0.5 + 0.5 * np.sin(2 * np.pi * 25 * t)) * fade * 1.6 + 0.03 * S(1300 - 500 * t) * (t > 0.9) * fade
    if kind == "flop9": return 0.24 * S(86) * np.exp(-t * 11) + 0.12 * lo(12) * np.exp(-t * 9)
    if kind == "patter9": return sum(0.11 * S(240 if i % 2 else 200) * (t > i * 0.13) * np.exp(-np.maximum(0, t - i * 0.13) * 40) for i in range(7)) * end
    if kind == "sleigh": return arp((784, 988, 1175, 1568), 0.10, 0.04, 4.5)
    if kind == "switch9": return 0.19 * lo(3) * np.exp(-t * 48) + 0.13 * S(320) * np.exp(-t * 30)
    if kind == "crowd9": return arp((523, 587, 659, 784, 988), 0.13, 0.055, 7)
    if kind == "tock9": return 0.19 * S(700) * np.exp(-t * 38) + 0.16 * S(130) * np.exp(-t * 16)
    if kind == "twist9": return 0.05 * np.sign(S(np.where((t * 20).astype(int) % 2, 440, 466))) * 0.5 * np.exp(-t * 3) + arp((233, 311, 466), 0.0, 0.05, 3.5)
    if kind == "creak9": return 0.032 * S(300 + 90 * np.sin(2 * np.pi * 0.5 * t)) * np.maximum(0, np.sin(2 * np.pi * 34 * t)) * fade
    if kind == "even9": return arp((659, 659, 988), 0.14, 0.065, 5)
    if kind == "huh9": return 0.10 * S(np.where(t < 0.2, 392, 523)) * np.exp(-t * 4) * end
    if kind == "warm9": return arp((523, 659, 784, 988), 0.14, 0.045, 3)
    if kind == "bip9": return 0.05 * S(1320) * np.exp(-t * 22)
    return arp((392, 370, 349, 311), 0.24, 0.065, 4)
