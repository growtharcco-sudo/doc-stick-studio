"""202 "Trial": a puff of air is on trial for being a fart. Judge: Doc Stick."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.sniff import adult
from films.brakes import her, him, block, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2
from films.preheat import face, mix
from films.dash import cross

# beats (briefs/202_queef_on_trial.json)
HOOK, ACCUSED, SMELL, ALIBI, WITNESS, BLAME, EXCEPT, VERDICT = range(8)
SHOTS = [HOOK, ACCUSED, SMELL, ALIBI, WITNESS, BLAME, EXCEPT, VERDICT]
WALLC, WALLP, AIR, STINK, STINK2, GUTC, TUBE = (0.93, 0.84, 0.70), (0.84, 0.70, 0.52), (0.82, 0.93, 1.0), (0.68, 0.76, 0.34), (0.44, 0.52, 0.18), (0.94, 0.62, 0.58), (0.98, 0.76, 0.82)


# ------------------------------------------------------------------ props
def air(c, x, y, s, t, mood="flat", col=AIR, cuffs=False, stink=False, legs=True):
    """Puff: a little cloud person. (x, y) = bottom centre, about 300 wide."""
    if s < 0.03: return
    c.save(); c.translate(x, y - 7 * s * abs(math.sin(t * 4))); c.scale(s, s)
    if legs: [(c.move_to(d * 40, -60), c.line_to(d * 42, -4), c.line_to(d * 66, -4)) for d in (-1, 1)]; stroke(c, INK, 11)
    P = [(-92, -130, 62), (92, -130, 62), (-52, -214, 70), (54, -210, 74), (0, -110, 74), (0, -176, 84)]; w = 4 * math.sin(t * 5)
    for q, z, r in P: c.new_sub_path(); c.arc(q, z, r + 8 + w * 0.5, 0, 7)
    c.set_source_rgb(*INK); c.fill()
    for q, z, r in P: c.new_sub_path(); c.arc(q, z, r - 4 + w * 0.5, 0, 7)
    c.set_source_rgb(*col); c.fill(); face(c, 0, -176, 1.0, mood, t)
    if cuffs: [(c.move_to(d * 120, -120), c.line_to(d * 40, -78)) for d in (-1, 1)]; stroke(c, INK, 12); [(c.arc(d * 40, -78, 21, 0, 7), stroke(c, INK, 17), c.arc(d * 40, -78, 21, 0, 7), stroke(c, STEEL, 8)) for d in (-1, 1)]; c.move_to(-19, -78); c.line_to(19, -78); stroke(c, INK, 9)
    if stink: [(c.move_to(q, -300), [c.line_to(q + 15 * math.sin(k * 0.9 + t * 6 + q), -300 - 13 * k) for k in range(1, 9)], stroke(c, STINK2, 11)) for q in (-80, 0, 80)]
    c.restore()


def court(c): bg(c, WALLC, WALLP); [(rrect(c, x, 890, 170, 620, 14), c.set_source_rgba(0.80, 0.64, 0.44, 0.40), c.fill()) for x in (-60, 150, 360, 570, 780, 990)]


def bench(c, x, y, s, t, lips=None, pose="deadpan", hit=-9.0, lab="JUDGE"):
    """Doc Stick behind the judge's bench. (x, y) = bottom centre, 460 wide. hit = time the gavel lands."""
    m = lips.level(t) if lips else 0; character(c, "doc", x, y - 210 * s, 2.15 * s, pose, t, 1, t % 3 < 0.1, m); c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -240, -390, 480, 390, 14); fillstroke(c, WOOD, INK, 15); rrect(c, -268, -430, 536, 66, 14); fillstroke(c, WOOD2, INK, 14); rrect(c, -150, -270, 300, 104, 12); fillstroke(c, GOLD, INK, 11); text(c, lab, 0, -194, 70, INK)
    dt = t - hit; a = -1.0 + (1.0 * clamp((dt + 0.14) / 0.14) if dt < 0 else 1.0 - 0.8 * clamp((dt - 0.25) / 0.4)); c.save(); c.translate(262, -452); c.rotate(-0.15 + (1 - a) * -0.9 if False else -0.9 * (1 - clamp(a + 0.0)) if a < 1 else 0); c.move_to(0, 0); c.line_to(-120, -14); stroke(c, INK, 24); c.move_to(0, 0); c.line_to(-120, -14); stroke(c, WOOD, 11); rrect(c, -176, -66, 74, 104, 14); fillstroke(c, WOOD2, INK, 12); c.restore(); c.restore()


def exhibit(c, let, y, k): block(c, 540, y, k, "EXHIBIT " + let, (0.24, 0.32, 0.50), -0.015, 430)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.62); d = at(ck, HOOK, 0.92)
    if t < m: bg(c, NIGHT, (0.30, 0.24, 0.42)); cam(c, z=1.02, shake=kick(t, 0.25, 34, 0.5), t=t); her(c, 300, 1880, 2.8, t, "shock"); him(c, 790, 1880, 2.8, t, "shock"); burst(c, 540, 1130, clamp((t - 0.2) / 0.45), 120, 300) if t > 0.2 else None; tag(c, "PFFFFT!", 540, 1000, pop(t, 0.16, 0.2) * (1 + 0.02 * math.sin(t * 40)) if t > 0.16 else 0.9, 170, INK, YEL, -0.04); return
    court(c); cam(c, z=1.03, shake=kick(t, m + 0.35, 24), t=t); bench(c, 310, 1890, 1.05, t, lips, "point", m + 0.35); air(c, 810, 1890, 1.45, t, "cold", cuffs=True); speech(c, 780, 1180, "I'M INNOCENT!", pop(t, d), (20, 170), 58) if t > d else None; tag(c, "NOW ON TRIAL", 540, 780, pop(t, m + 0.1), 112, WHITE, RED, -0.02)


def s_accused(c, ck, lips, t):
    t0 = ck.scene_t[ACCUSED][0]; m = at(ck, ACCUSED, 0.44)
    if t < m:
        bg(c, (0.80, 0.86, 0.92), (0.58, 0.64, 0.74)); cam(c, z=1.03, shake=kick(t, t0 + 0.4, 12), t=t); [(c.move_to(-60, y), c.line_to(1140, y), stroke(c, (0.62, 0.70, 0.80), 8)) for y in range(960, 1560, 120)]; air(c, 540, 1800, 2.2, t, "flat"); rrect(c, 300, 1650, 480, 170, 14); fillstroke(c, INK, INK, 8); text(c, "QUEEF", 540, 1728, 84, WHITE); text(c, "JUST AIR", 540, 1796, 52, YEL); k = t - (t0 + 0.4); (c.rectangle(-300, 600, 1700, 1500), c.set_source_rgba(1, 1, 1, 0.8 * (1 - k / 0.35)), c.fill()) if 0 < k < 0.35 else None; tag(c, "THE ACCUSED", 540, 770, pop(t, t0 + 0.12), 112, INK, WHITE, -0.02); return
    bg(c, (1.0, 0.94, 0.90), (0.93, 0.78, 0.74)); cam(c, z=1.03, t=t); rrect(c, 560, 1060, 640, 700, 90); fillstroke(c, TUBE, INK, 18); rrect(c, 280, 1290, 520, 240, 0); c.set_source_rgb(*TUBE); c.fill(); [(c.move_to(270, y), c.line_to(566, y), stroke(c, INK, 18)) for y in (1290, 1530)]; z = at(ck, ACCUSED, 0.86); q = 0.5 * clamp((t - m) / (z - m)) if t < z else 0.5 + 0.001 + 0.5 * clamp((t - z) / 1.5); X = -140 + 960 * ease_inout(q / 0.42) if q < 0.5 else 820 - 1060 * ease_in((q - 0.5) / 0.4); air(c, X, 1560, 0.98, t, "happy" if q < 0.5 else "love", legs=False); block(c, 800, 1160, 1, "DEAD END", (0.78, 0.34, 0.48), 0.02, 380); arrow = -1 if q > 0.5 else 1; tag(c, "AIR GOES IN" if q < 0.5 else "AIR COMES OUT", 540, 770, 1, 104, WHITE, (0.28, 0.54, 0.80) if q < 0.5 else GO2, -0.02)


def s_smell(c, ck, lips, t):
    t0 = ck.scene_t[SMELL][0]; a, m = at(ck, SMELL, 0.24), at(ck, SMELL, 0.50); court(c); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, m, 14), t=t); exhibit(c, "A", 930, pop(t, t0 + 0.1))
    if t < m: air(c, 330, 1880, 1.6, t, "happy"); him(c, 810, 1880, 2.9, t, "flat" if t < a else "happy", ((-70, -150), (44, -98)), lean=-0.10 + 0.04 * math.sin(t * 9)); speech(c, 770, 1130, "SNIFF SNIFF" if t < a else "NOTHING.", pop(t, t0 + 0.4 if t < a else a), (20, 130), 62); tag(c, "THE SMELL TEST" if t < a else "NO SMELL", 540, 770, pop(t, t0 + 0.12 if t < a else a), 98 if t < a else 126, INK if t < a else WHITE, WHITE if t < a else GO2, -0.02); return
    air(c, 280, 1700, 1.35, t, "sick" if False else "flat", STINK, stink=True); air(c, 800, 1700, 1.35, t, "happy"); block(c, 280, 1790, 1, "GUT GAS", STINK2, -0.015, 360); block(c, 800, 1790, 1, "JUST AIR", (0.28, 0.54, 0.80), 0.015, 360); c.move_to(540, 1080); c.line_to(540, 1850); c.set_dash([30, 26]); stroke(c, INK, 11); c.set_dash([]); tag(c, "TWO DIFFERENT THINGS", 540, 770, pop(t, m), 78, INK, YEL, -0.02)


def s_alibi(c, ck, lips, t):
    t0 = ck.scene_t[ALIBI][0]; T_ = [at(ck, ALIBI, f) for f in (0.46, 0.60, 0.74)]; bg(c, (0.86, 0.96, 0.90), (0.56, 0.76, 0.66)); cam(c, z=1.03, shake=sum(kick(t, q, 10) for q in T_), t=t); exhibit(c, "B", 930, pop(t, t0 + 0.1)); rrect(c, 120, 1840, 840, 46, 20); fillstroke(c, PURPLE, INK, 12); i = sum(t > q for q in T_)
    b = 60 * abs(math.sin(t * 7)) if i == 1 else 0; H = {0: ((-44, -98), (44, -98)), 1: ((-70, -200), (70, -200)), 2: ((-96, -164), (96, -164)), 3: ((-86, -120), (86, -204))}[i]; her(c, 540, 1850 - b, 2.7, t, "happy" if i else "flat", H, lean={0: 0, 1: 0, 2: 0.04 * math.sin(t * 2), 3: 0.20 * math.sin(t * 6)}[i])
    if i: q = T_[i - 1]; block(c, 540, 1070, pop(t, q), ("EXERCISE", "YOGA", "JUST MOVING")[i - 1], ((0.86, 0.42, 0.22), (0.46, 0.34, 0.70), (0.24, 0.52, 0.72))[i - 1], 0.02, 500); u = clamp((t - q - 0.15) / 0.9); air(c, 800 + 160 * u, 1720 - 240 * u, 0.62 * (1 - 0.3 * u), t, "happy", legs=False) if 0 < u < 1 else None; speech(c, 230, 1330, "PFT!", pop(t, q + 0.12), (110, 90), 66)
    tag(c, "NOT JUST IN BED", 540, 770, pop(t, t0 + 0.12), 96, WHITE, GO2, -0.02)


PURPLE = (0.56, 0.44, 0.80)


def s_witness(c, ck, lips, t):
    t0 = ck.scene_t[WITNESS][0]; m = at(ck, WITNESS, 0.52); court(c); cam(c, z=1.03, shake=kick(t, m, 16), t=t); n = 7 * clamp((t - m) / 0.7)
    for i in range(10): r, k = divmod(i, 5); X, Y = 140 + 200 * k, (1490, 1890)[r]; up = clamp(n - i); adult(c, X, Y, 1.62, t, "lab", "happy" if up > 0.5 else "flat", ((-44, -98), (44 + 26 * up, -98 - 150 * up)), i % 4)
    rrect(c, -60, 1500, 1200, 26, 6) if False else None; speech(c, 620, 990, "ME TOO.", pop(t, m + 0.5), (-60, 130), 74) if t > m + 0.5 else None; tag(c, "THE WITNESSES" if t < m else "ABOUT 7 IN 10", 540, 770, pop(t, t0 + 0.12 if t < m else m), 106 if t < m else 116, INK if t < m else WHITE, WHITE if t < m else (0.24, 0.50, 0.74), -0.02)


def s_blame(c, ck, lips, t):
    t0 = ck.scene_t[BLAME][0]; T_ = [at(ck, BLAME, f) for f in (0.06, 0.40, 0.72)]; court(c); cam(c, z=1.03, shake=sum(kick(t, q, 14) for q in T_), t=t); bench(c, 300, 1890, 0.98, t, lips, "point", T_[2]); air(c, 830, 1890, 1.35, t, "flat" if t < T_[2] else "happy", cuffs=t < T_[2])
    for i, (q, l, w) in enumerate(zip(T_, ("CONTROLLABLE", "BAD HYGIENE", "HER FAULT"), (590, 540, 440))):
        y = 960 + 0 * i; 
        if q < t < (T_ + [9e9])[i + 1]: block(c, 540, 975, pop(t, q), l, (0.40, 0.42, 0.50), -0.015, w); k = clamp((t - q - 0.35) / 0.15); (c.move_to(540 - w * 0.45, 1010), c.line_to(540 - w * 0.45 + w * 0.9 * k, 1010 - 70 * k), stroke(c, RED, 26)) if k > 0 else None
    tag(c, "CHARGES DROPPED", 540, 770, pop(t, t0 + 0.12), 94, WHITE, RED, -0.02)


def s_except(c, ck, lips, t):
    t0 = ck.scene_t[EXCEPT][0]; T_ = [at(ck, EXCEPT, f) for f in (0.14, 0.32, 0.50)]; m = at(ck, EXCEPT, 0.60); bg(c, (0.90, 0.97, 0.96), (0.68, 0.84, 0.82)); cam(c, z=1.03, shake=sum(kick(t, q, 9) for q in T_) + kick(t, m, 16), t=t)
    [block(c, 540, 960 + 128 * i, pop(t, q), l, col, (-0.015, 0.015, -0.01)[i], w) for i, (q, l, col, w) in enumerate(zip(T_, ("SMELLS LIKE POOP", "STOOL COMES OUT", "IT HURTS"), (STINK2, (0.52, 0.36, 0.22), (0.76, 0.24, 0.30)), (690, 660, 400)))]; adult(c, 300, 1885, 2.5, t, "lab", "happy", ((-44, -98), (64, -130)), 0); her(c, 780, 1885, 2.5, t, "flat" if t < m else "happy"); cross(c, 540, 1480, 0.8 * pop(t, m)); tag(c, "ONE EXCEPTION" if t < m else "SEE A DOCTOR", 540, 770, pop(t, t0 + 0.1 if t < m else m), 108, INK if t < m else WHITE, YEL if t < m else GO2, -0.02)


def s_verdict(c, ck, lips, t):
    t0 = ck.scene_t[VERDICT][0]; m = at(ck, VERDICT, 0.16); d = at(ck, VERDICT, 0.46); e = ck.times[VERDICT][1] + 0.5
    if t < d: court(c); cam(c, z=1.03, shake=kick(t, m, 40, 0.5), t=t); bench(c, 310, 1890, 1.05, t, lips, "point", m); o = t > m; air(c, 810, 1890 - (90 * abs(math.sin(t * 7)) if o else 0), 1.45, t, "love" if o else "cold", cuffs=not o); confetti(c, t, 50) if o else None; tag(c, "NOT GUILTY!" if o else "THE VERDICT", 540, 780, pop(t, m if o else t0 + 0.1, 0.18), 132 if o else 116, WHITE if o else INK, GO2 if o else WHITE, -0.04 if o else -0.02); return
    bg(c, NIGHT, (0.30, 0.24, 0.42)); cam(c, z=1.03, shake=kick(t, d + 0.35, 14) + kick(t, e, 20), t=t); L = 0.05 * math.sin(t * 13); her(c, 300, 1880, 2.8, t, "happy", lean=L); him(c, 790, 1880, 2.8, t, "happy", lean=-L); speech(c, 330, 1090, "HAHAHA!", pop(t, d + 0.9), (-30, 160), 70); speech(c, 800, 1130, "HAHA!", pop(t, d + 1.2), (10, 130), 66) if t > d + 1.2 else None
    if t > e: air(c, 545, 1890, 1.0 * pop(t, e), t, "love"); hearts(c, 545, 1500, t, 6, 150, 200)
    tag(c, "PFFFFT!" if t < d + 0.9 else ("LAUGH. CARRY ON." if t < e else "CASE CLOSED"), 540, 780, pop(t, d + 0.3 if t < d + 0.9 else (d + 0.9 if t < e else e)), 150 if t < d + 0.9 else (94 if t < e else 116), INK, YEL, -0.03)


DRAW = [s_hook, s_accused, s_smell, s_alibi, s_witness, s_blame, s_except, s_verdict]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"pfft": 0.8, "pft": 0.32, "gavel": 0.5, "gasp7": 0.7, "flash7": 0.5, "suck7": 1.0, "sniff7": 0.8, "clear7": 0.8, "clunk7": 0.4, "murmur": 1.8, "hands7": 0.9, "swipe7": 0.4, "doc7": 0.9, "cheer7": 1.8, "laugh7": 1.5, "drum7": 1.0, "end7": 1.4}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; m = A(HOOK, 0.62); d = A(VERDICT, 0.46); e = ck.times[VERDICT][1] + 0.5
    ev = [(0.14, "pfft"), (0.75, "gasp7"), (m + 0.35, "gavel"), (S(ACCUSED) + 0.4, "flash7"), (A(ACCUSED, 0.44) + 0.1, "suck7"), (A(ACCUSED, 0.86) + 0.1, "pfft"), (S(SMELL) + 0.4, "sniff7"), (A(SMELL, 0.24), "clear7"), (A(SMELL, 0.50), "clunk7")] + [(A(ALIBI, f) + 0.12, "pft") for f in (0.46, 0.60, 0.74)] + [(S(WITNESS) + 0.1, "murmur"), (A(WITNESS, 0.52), "hands7")] + [(A(BLAME, f) + 0.35, "swipe7") for f in (0.06, 0.40)] + [(A(BLAME, 0.72), "gavel")] + [(A(EXCEPT, f), "clunk7") for f in (0.14, 0.32, 0.50)] + [(A(EXCEPT, 0.60), "doc7"), (A(VERDICT, 0.16) - 0.05 if False else S(VERDICT) + 0.0, "drum7"), (A(VERDICT, 0.16), "gavel"), (A(VERDICT, 0.16) + 0.1, "cheer7"), (d + 0.3, "pfft"), (d + 0.95, "laugh7"), (e, "pft"), (e + 0.2, "end7")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind in ("pfft", "pft"): f = 150 - 60 * t / d + 14 * np.sin(2 * np.pi * 9 * t); b = np.maximum(0, S(f)) ** 2; return (0.24 * b * lo(5) * 1.6 + 0.09 * b * S(3 * f) + 0.05 * lo(3)) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 10)
    if kind == "gavel": return (0.30 * S(190) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 48)) + (t > 0.2) * 0.24 * S(180) * np.exp(-np.maximum(0, t - 0.2) * 24)
    if kind == "gasp7": return 0.13 * (nz - lo(6)) * 0.5 * np.minimum(1, t * 3) * end
    if kind == "flash7": return 0.12 * (nz - lo(3)) * np.exp(-t * 20) + 0.05 * S(2400 + 1500 * t) * np.exp(-t * 6)
    if kind == "suck7": return 0.13 * lo(7) * np.minimum(1, t * 1.4) * end + 0.04 * S(220 + 300 * t) * fade
    if kind == "sniff7": return 0.15 * (nz - lo(5)) * 0.6 * ((t < 0.2) | ((t > 0.35) & (t < 0.6)))
    if kind == "clear7": return arp((784, 1047, 1319), 0.09, 0.06, 5)
    if kind == "clunk7": return 0.21 * S(112) * np.exp(-t * 17) + 0.06 * lo(6) * np.exp(-t * 30)
    if kind == "murmur": return 0.12 * lo(20) * (0.6 + 0.4 * np.sin(2 * np.pi * 3.3 * t)) * fade * 1.6
    if kind == "hands7": return arp((523, 587, 659, 698, 784, 880, 988), 0.10, 0.045, 7)
    if kind == "swipe7": return 0.13 * lo(4) * np.sin(np.pi * np.minimum(1, t / 0.25))
    if kind == "doc7": return arp((659, 784, 988), 0.12, 0.06, 5)
    if kind == "drum7": return 0.17 * lo(10) * (0.55 + 0.45 * np.sin(2 * np.pi * 21 * t)) * np.minimum(1, t * 1.6) * end * 1.5
    if kind == "cheer7": return arp((523, 659, 784, 1047, 1319), 0.09, 0.05, 2.6) + 0.07 * lo(5) * fade
    if kind == "laugh7": return sum(0.055 * (S(f) + 0.5 * S(2 * f)) * (t > a) * np.exp(-np.maximum(0, t - a) * 14) for f, a in ((523, 0), (494, .15), (466, .3), (440, .45), (587, .7), (554, .85), (523, 1.0), (494, 1.15))) * end
    return arp((392, 523, 659, 784), 0.12, 0.06, 3)
