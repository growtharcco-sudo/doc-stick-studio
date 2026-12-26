"""189 "Podium" (series "Nobody Explained This", episode 2: positions and pregnancy): a game show where every contestant ties."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.guest import baby
from films.brakes import her, him, block, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2
from films.preheat import face, mix

# beats (briefs/189_fastest_position.json)
HOOK, TIE, WAVES, LEGS, STAND, SIX, MOVES, END = range(8)
SHOTS = [HOOK, TIE, WAVES, LEGS, STAND, SIX, MOVES, END]
STAGE, STAGE2, CURT, CURT2, SPERM, WOMB, WOMB2, BATC, EGG, PURP = (0.36, 0.22, 0.52), (0.24, 0.14, 0.36), (0.88, 0.22, 0.32), (0.66, 0.12, 0.22), (0.93, 0.97, 1.0), (0.99, 0.80, 0.80), (0.90, 0.52, 0.56), (0.34, 0.28, 0.46), (1.0, 0.88, 0.62), (0.52, 0.38, 0.80)
XS = (195, 540, 885)


# ------------------------------------------------------------------ props
def swimmer(c, x, y, s, t, mood="happy", r=0.0, i=0, medal=False):
    """Cartoon sperm: round head up, wavy tail down. (x, y) = head centre."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); P = lambda: (c.move_to(0, 60), [c.line_to(26 * math.sin(t * 9 + i + q * 0.55) * q / 9, 60 + q * 13) for q in range(1, 13)]); P(); stroke(c, INK, 30); P(); stroke(c, SPERM, 13); oval(c, 0, 0, 66, 78); fillstroke(c, SPERM, INK, 11); face(c, 0, -10, 0.78, mood, t)
    if medal: c.move_to(-40, 50); c.line_to(0, 96); c.line_to(40, 50); stroke(c, RED, 13); c.arc(0, 112, 30, 0, 7); fillstroke(c, GOLD, INK, 8); text(c, "1", 0, 127, 42, INK)
    c.restore()


def cal(c, x, y, s, t, lit=0.0, start=9, body=True, mood="happy", egg=None):
    """Calendar person, 28 days. (x, y) = bottom centre, 640 wide, 640 tall. lit = how many fertile days are coloured from start."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if body: [(c.move_to(d * 120, -60), c.line_to(d * 124, 0), c.line_to(d * 170, 0)) for d in (-1, 1)]; stroke(c, INK, 18)
    rrect(c, -320, -680, 640, 640, 34); fillstroke(c, WHITE, INK, 15); rrect(c, -320, -680, 640, 160, 34); fillstroke(c, RED, INK, 15); [(c.move_to(q, -725), c.line_to(q, -650), stroke(c, INK, 30), c.move_to(q, -722), c.line_to(q, -653), stroke(c, STEEL, 14)) for q in (-200, 200)]; face(c, 0, -606, 0.98, mood, t)
    for d in range(28):
        px, py = -258 + (d % 7) * 86, -455 + (d // 7) * 108; k = clamp(lit - (d - start)) if start <= d < start + 6 else 0; w = 37 * (1 + 0.10 * math.sin(math.pi * k)); rrect(c, px - w, py - w - 3, 2 * w, 2 * w + 6, 12); fillstroke(c, mix((0.93, 0.93, 0.95), (1.0, 0.62, 0.74) if d < start + 5 else YEL, k), INK, 6); text(c, str(d + 1), px, py + 14, 38, INK)
    if egg is not None: d = egg; px, py = -258 + (d % 7) * 86, -455 + (d // 7) * 108; h = 24 * abs(math.sin(t * 7)); oval(c, px, py - 18 - h, 50, 56); fillstroke(c, EGG, INK, 9); face(c, px, py - 26 - h, 0.55, "happy", t)
    c.restore()


def booth(c, x, y, k, lab, n, t, o=0.0):
    """Game show booth, 310 wide. (x, y) = bottom centre. o = curtain opening 0..1."""
    rrect(c, x - 155, y - 520, 310, 520, 20); fillstroke(c, (0.99, 0.90, 0.62), INK, 13)
    if o > 0.02: swimmer(c, x, y - 300, 1.15 * min(1, o * 1.4), t, "happy", 0.08 * math.sin(t * 4 + n), n, True)
    c.save(); rrect(c, x - 148, y - 513, 296, 506, 16); c.clip()
    for d in (-1, 1):
        w = 150 * (1 - 0.80 * o); c.rectangle(x + (d * 150 if d < 0 else 150 - w), y - 520, w, 520); fillstroke(c, CURT, INK, 9); [(c.move_to(x + d * (150 - w * q), y - 520), c.line_to(x + d * (150 - w * q), y), stroke(c, CURT2, 10)) for q in (0.3, 0.65)]
    c.restore(); rrect(c, x - 155, y - 520, 310, 520, 20); stroke(c, INK, 13); rrect(c, x - 165, y, 330, 190, 12); fillstroke(c, YEL, INK, 13); text(c, str(n + 1), x, y + 138, 130, INK)
    if k > 0.03: c.save(); c.translate(x, y - 585); SC(c, k); rrect(c, -168, -58, 336, 116, 18); fillstroke(c, WHITE, INK, 11); text(c, lab, 0, 16, 43, INK); c.restore()


def stage(c, t):
    bg(c, STAGE, STAGE2); random.seed(9); [(c.move_to(q, 830), c.line_to(q + 260 * math.sin(t * 0.9 + q) - 180, 1800), c.line_to(q + 260 * math.sin(t * 0.9 + q) + 180, 1800), c.close_path(), c.set_source_rgba(1, 0.95, 0.7, 0.10), c.fill()) for q in (120, 540, 960)]; [(c.arc(40 + 100 * i, 868, 17, 0, 7), fillstroke(c, YEL if (i + int(t * 3)) % 2 else (0.70, 0.50, 0.20), INK, 6)) for i in range(11)]


def bat(c, x, y, s, t):
    """Hangs from (x, y)."""
    c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(t * 2)); c.scale(s, s); [(c.move_to(d * 26, 0), c.line_to(d * 22, 70)) for d in (-1, 1)]; stroke(c, INK, 12)
    for d in (-1, 1): c.move_to(d * 40, 110); c.curve_to(d * 170, 90, d * 190, 220, d * 150, 330); c.line_to(d * 118, 290); c.line_to(d * 92, 336); c.line_to(d * 62, 290); c.close_path(); fillstroke(c, (0.46, 0.38, 0.60), INK, 11)
    oval(c, 0, 180, 74, 118); fillstroke(c, BATC, INK, 12); [(c.move_to(d * 66, 380), c.line_to(d * 58, 456), c.line_to(d * 14, 420), c.close_path(), fillstroke(c, BATC, INK, 10)) for d in (-1, 1)]; c.arc(0, 340, 76, 0, 7); fillstroke(c, BATC, INK, 12); c.save(); c.translate(0, 340); c.rotate(math.pi); oval(c, 0, 4, 56, 48); c.set_source_rgb(0.80, 0.74, 0.90); c.fill(); face(c, 0, -8, 0.72, "flat", t); c.restore(); c.restore()


# ------------------------------------------------------------------ shots
LAB = ("ON TOP", "FROM BEHIND", "STANDING")


def s_hook(c, ck, lips, t):
    T_ = [at(ck, HOOK, f) for f in (0.41, 0.53, 0.66)]; stage(c, t); cam(c, z=1.02, shake=sum(kick(t, q, 12) for q in T_), t=t); [booth(c, x, 1690, pop(t, T_[i]), LAB[i], i, t, 0.0) for i, x in enumerate(XS)]; m = at(ck, HOOK, 0.80)
    tag(c, "NOBODY EXPLAINED THIS", 540, 720, 1, 66, WHITE, INK, -0.015); tag(c, "EPISODE 2: POSITIONS", 540, 830, 1, 70, INK, YEL, 0.012)
    if t < T_[0]: [(c.save(), c.translate(x, 1420), c.rotate(0.12 * math.sin(t * 4 + i)), text(c, "?", 0, 80, 250, WHITE), c.restore()) for i, x in enumerate(XS)]
    if t > m: [(c.arc(q, 1420, 22 + 6 * math.sin(t * 16 + q), 0, 7), c.set_source_rgba(1, 1, 1, 0.9), c.fill()) for q in XS]


def s_tie(c, ck, lips, t):
    t0 = ck.scene_t[TIE][0]; m = t0 + 0.55; b = at(ck, TIE, 0.42); stage(c, t); cam(c, z=1.02, shake=kick(t, m, 28), t=t); o = ease_out((t - t0 - 0.2) / 0.5); [booth(c, x, 1690, 1, LAB[i], i, t, o) for i, x in enumerate(XS)]; confetti(c, t, 46) if t > m else None
    tag(c, "EVERYBODY TIES!" if t < b else "NO EVIDENCE IT MATTERS", 540, 760, pop(t, t0 + 0.3 if t < b else b), 104 if t < b else 72, WHITE if t < b else INK, RED if t < b else WHITE, -0.02)


def s_waves(c, ck, lips, t):
    t0 = ck.scene_t[WAVES][0]; m = at(ck, WAVES, 0.34); f = at(ck, WAVES, 0.80)
    if t < m:
        bg(c, SKYB, GRASS); cam(c, z=1.03, shake=kick(t, t0 + 0.5, 22), t=t); y = 1450 - 640 * 0 ; [swimmer(c, 540, y, 2.3, t, "happy")]; c.save(); c.translate(540, 1080); SC(c, pop(t, t0 + 0.1)); rrect(c, -290, -80, 580, 150, 20); fillstroke(c, STEEL, INK, 14); text(c, "GRAVITY", 0, 36, 112, INK); c.restore(); k = clamp((t - t0 - 0.6) / 0.18); (c.move_to(270, 970), c.line_to(270 + 540 * k, 970 + 200 * k), stroke(c, RED, 36), c.move_to(810, 970), c.line_to(810 - 540 * k, 970 + 200 * k), stroke(c, RED, 36)) if k > 0 else None; tag(c, "DON'T NEED IT", 540, 770, pop(t, t0 + 0.6), 108, WHITE, RED, -0.02); return
    bg(c, WOMB, WOMB2); cam(c, z=1.03, shake=4, t=t); [(c.move_to(-60, y), [c.line_to(-60 + 40 * q, y + 20 * math.sin(q * 0.55 - t * 6 + j)) for q in range(32)], stroke(c, (0.96, 0.66, 0.68), 16)) for j, y in enumerate((930, 1010, 1090))]
    c.move_to(-80, 1980); c.line_to(1160, 1130); c.line_to(1160, 1330); c.line_to(120, 2050); c.close_path(); fillstroke(c, STEEL, INK, 15); L = math.atan2(-850, 1240); v = (t - m) * 210
    for i in range(12): q = (i * 120 + v) % 1480; x, y = -80 + q * math.cos(L), 1980 + q * math.sin(L); c.rectangle(x - 48, y - 16, 96, 34); fillstroke(c, (0.60, 0.65, 0.74), INK, 8)
    c.move_to(-80, 1760); c.line_to(1160, 910 + 40); stroke(c, INK, 34); c.move_to(-80, 1760); c.line_to(1160, 950); stroke(c, RED, 17)
    for i in range(4): q = (i * 360 + 100 + v) % 1480; x, y = -80 + q * math.cos(L), 1980 + q * math.sin(L); swimmer(c, x, y - 226, 1.0, t, "happy", 0, i)
    tag(c, "WOMB EXPRESS" if t < f else "WITHIN MINUTES", 540, 770, pop(t, m if t < f else f), 104, WHITE if t < f else INK, (0.86, 0.34, 0.44) if t < f else YEL, -0.02)


def s_legs(c, ck, lips, t):
    t0 = ck.scene_t[LEGS][0]; m = at(ck, LEGS, 0.40); d = at(ck, LEGS, 0.84); bg(c, (0.84, 0.86, 0.98), (0.62, 0.62, 0.80)); cam(c, z=1.03, shake=kick(t, d, 22), t=t); c.move_to(-60, 905); c.line_to(1140, 905); stroke(c, INK, 46); c.move_to(-60, 905); c.line_to(1140, 905); stroke(c, WOOD, 26); bat(c, 330, 915, 1.35, t); her(c, 820, 1880, 2.4, t, "flat"); speech(c, 700, 1130, "PREGNANT YET?", pop(t, t0 + 0.6), (-190, 190), 58) if t < m else None
    if t > m: c.save(); c.translate(790, 1130); SC(c, pop(t, m)); c.arc(0, 0, 150, 0, 7); fillstroke(c, WHITE, INK, 15); c.move_to(0, 0); c.arc(0, 0, 128, -math.pi / 2, -math.pi / 2 + 0.5 * math.pi * clamp((t - m) / 1.6) + 1e-3); c.close_path(); c.set_source_rgb(*YEL); c.fill(); c.move_to(0, 0); a = -math.pi / 2 + 0.5 * math.pi * clamp((t - m) / 1.6); c.line_to(104 * math.cos(a), 104 * math.sin(a)); c.move_to(0, 0); c.line_to(0, -104); stroke(c, INK, 13); c.restore()
    tag(c, "LEGS UP?" if t < m else ("15 MINUTES FLAT" if t < d else "NO BENEFIT"), 540, 770, pop(t, t0 + 0.12 if t < m else (m if t < d else d)), 120 if t < m else (92 if t < d else 124), WHITE if t > d else INK, RED if t > d else WHITE, -0.02)


def s_stand(c, ck, lips, t):
    t0 = ck.scene_t[STAND][0]; m = at(ck, STAND, 0.56); bg(c, (1.0, 0.92, 0.80), WOOD); cam(c, z=1.03, shake=kick(t, m, 26), t=t); o = t > m; her(c, 210, 1880, 2.8, t, "shock" if o else "happy"); him(c, 870, 1880, 2.8, t, "shock" if o else "happy"); c.save(); c.translate(540, 1060); SC(c, pop(t, t0 + 0.25)); rrect(c, -330, -95, 660, 180, 20); fillstroke(c, PAPER, INK, 14); text(c, "WE STOOD UP!", 0, 28, 80, INK); c.restore()
    if o: burst(c, 540, 1560, clamp((t - m) / 0.5), 150, 330); baby(c, 540, 1800, 1.5 * pop(t, m), t)
    tag(c, "GENIUS PLAN" if not o else "NOT BIRTH CONTROL", 540, 770, pop(t, t0 + 0.12 if not o else m), 104 if not o else 84, WHITE, GO2 if not o else RED, -0.02)


def s_six(c, ck, lips, t):
    t0 = ck.scene_t[SIX][0]; m = at(ck, SIX, 0.42); bg(c, SKYB, GRASS); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 14), t=t); cal(c, 540, 1870, 1.38 * pop(t, t0), t, max(0, (t - m) / 0.30), 9); tag(c, "TIMING" if t < m else "ABOUT 6 DAYS", 540, 770, pop(t, t0 + 0.15 if t < m else m), 130 if t < m else 112, INK if t < m else WHITE, YEL if t < m else (0.90, 0.36, 0.54), -0.02)


def s_moves(c, ck, lips, t):
    t0 = ck.scene_t[MOVES][0]; m = at(ck, MOVES, 0.48); d = at(ck, MOVES, 0.72); bg(c, SKYB, GRASS); st = (9, 6, 13, 4, 11)[int((t - m) / 0.62) % 5] if t > m else 9; cam(c, z=1.03, shake=(3 if t > m else 0), t=t); cal(c, 540, 1870, 1.38, t, 6, st, True, "happy" if t < m else "flat", st + 5); tag(c, "EGG DAY + 5 BEFORE" if t < m else ("IT MOVES!" if t < d else "NOT BIRTH CONTROL"), 540, 770, pop(t, t0 + 0.12 if t < m else (m if t < d else d)), 82 if t < m or t > d else 124, INK if t < m else WHITE, YEL if t < m else RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.80); e = ck.times[END][1] + 1.0
    if t > e:
        bg(c, NIGHT, (0.26, 0.22, 0.42)); cam(c, z=1.02, shake=kick(t, e, 16), t=t); c.save(); c.translate(540, 1300); q = 1 + 0.03 * math.sin(t * 5); c.scale(q, q); [(tag(c, s, 0, y, pop(t, e + d), z, f, b, r)) for s, y, d, z, f, b, r in (("WHY STRESS", -190, 0.15, 124, INK, WHITE, -0.02), ("CAN SWITCH OFF", 0, 0.35, 98, WHITE, RED, 0.015), ("AN ERECTION", 195, 0.55, 116, INK, YEL, -0.03))]; c.restore(); tag(c, "NEXT: EPISODE 3", 540, 770, pop(t, e), 96, WHITE, PURP, -0.02); return
    stage(c, t); cam(c, z=1.03, shake=kick(t, m, 28), t=t)
    for x, h, n in ((185, 200, "2"), (895, 140, "3"), (540, 300, "1")): rrect(c, x - 175, 1870 - h, 350, h + 60, 12); fillstroke(c, YEL if n == "1" else STEEL, INK, 14); text(c, n, x, 1870 - h + 118, 120, INK)
    swimmer(c, 185, 1470, 1.0, t, "flat" if t < m else "happy", 0, 1); swimmer(c, 895, 1530, 1.0, t, "flat" if t < m else "happy", 0, 2)
    if t < m: text(c, "?", 540, 1520 + 10 * math.sin(t * 6), 330, WHITE); tag(c, "AND THE WINNER IS", 540, 770, pop(t, t0 + 0.12), 88, INK, WHITE, -0.02)
    else: cal(c, 540, 1570 - 500 * (1 - ease_out((t - m) / 0.18)), 0.88, t, 6, 9); confetti(c, t, 60); tag(c, "THE CALENDAR!", 540, 770, pop(t, m), 108, WHITE, RED, -0.03)


DRAW = [s_hook, s_tie, s_waves, s_legs, s_stand, s_six, s_moves, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"fanfare": 1.6, "reveal": 0.4, "drumr": 1.4, "tada9": 1.6, "buzz9": 0.6, "escal": 2.8, "ding9": 0.6, "batty": 0.8, "ticks9": 1.8, "womp9": 0.9, "pop9": 0.4, "waah": 0.9, "flip9": 0.4, "count9": 1.9, "hop9": 0.3, "winner": 1.8, "tease9": 1.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 1.0
    ev = [(0.05, "fanfare")] + [(A(HOOK, f), "reveal") for f in (0.41, 0.53, 0.66)] + [(A(HOOK, 0.80), "drumr"), (S(TIE) + 0.45, "tada9"), (A(TIE, 0.42), "pop9"), (S(WAVES) + 0.6, "buzz9"), (A(WAVES, 0.34), "escal"), (A(WAVES, 0.80), "ding9"), (S(LEGS) + 0.5, "batty"), (A(LEGS, 0.40), "ticks9"), (A(LEGS, 0.84), "womp9"), (S(STAND) + 0.25, "ding9"), (A(STAND, 0.56), "waah"), (S(SIX) + 0.1, "flip9"), (A(SIX, 0.42), "count9"), (S(MOVES) + 0.1, "pop9"), (A(MOVES, 0.72), "buzz9"), (S(END) + 0.15, "drumr"), (A(END, 0.80), "winner"), (e, "tease9")]
    t = A(MOVES, 0.48)
    while t < ck.times[MOVES][1]: ev.append((t, "hop9")); t += 0.62
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "fanfare": return arp((523, 523, 659, 784, 1047), 0.13, 0.05, 3.5)
    if kind == "reveal": return arp((698, 1047), 0.06, 0.07, 9)
    if kind == "drumr": return 0.16 * lo(10) * (0.55 + 0.45 * np.sin(2 * np.pi * 21 * t)) * np.minimum(1, t * 1.2) * end * 1.6
    if kind == "tada9": return arp((523, 659, 784), 0.02, 0.05, 2.4) + arp((698, 880, 1047), 0.0, 0.04, 9)
    if kind == "buzz9": return 0.09 * (S(147) + 0.5 * S(294) + 0.3 * S(441)) * ((t < 0.2) | (t > 0.28)) * end
    if kind == "escal": return (0.05 * S(98) + 0.03 * S(196) + 0.05 * lo(14) * (0.6 + 0.4 * np.sin(2 * np.pi * 4 * t))) * fade + 0.5 * arp((523, 587, 659, 698, 784, 880, 988, 1047), 0.28, 0.05, 6)
    if kind == "ding9": return 0.11 * S(1319) * np.exp(-t * 7) * end
    if kind == "batty": return 0.05 * S(2300 + 420 * np.sin(2 * np.pi * 8 * t)) * (np.sin(2 * np.pi * 5 * t) > 0) * fade
    if kind == "ticks9": return sum(0.09 * S(1500 if i % 2 else 1180) * (t > i * 0.22) * np.exp(-np.maximum(0, t - i * 0.22) * 60) for i in range(8)) * end
    if kind == "womp9": return 0.12 * (S(311 - 110 * t) + 0.4 * S(622 - 220 * t)) * np.exp(-t * 2.6) * end
    if kind == "pop9": return 0.13 * S(420 + 900 * t) * np.exp(-t * 14)
    if kind == "waah": f = 520 + 130 * np.sin(2 * np.pi * 2.4 * t); return 0.06 * (S(f) + 0.5 * S(2 * f) + 0.25 * S(3 * f)) * fade
    if kind == "flip9": return 0.13 * lo(4) * np.exp(-t * 13)
    if kind == "count9": return arp((523, 587, 659, 698, 784, 1047), 0.30, 0.07, 6)
    if kind == "hop9": return 0.11 * S(340 + 1100 * t) * np.exp(-t * 12) * end
    if kind == "winner": return arp((523, 659, 784, 1047, 1319), 0.09, 0.05, 2.2)
    return arp((220, 262, 330, 392, 523), 0.16, 0.06, 2.5) + 0.02 * lo(12) * fade
