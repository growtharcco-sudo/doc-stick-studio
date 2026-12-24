"""147 "Not the mom": hand-animated Reel. A maternity mystery: mugshot, a court officer at the birth, a line-up, and a twin who was never born."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.guest import baby
from films.space import oval, heart, hearts

# beats (briefs/147_not_the_mom.json)
BIRTH, NOTMOM, FRAUD, JUDGE, AGAIN, WHO, TWIN, MERGE, PARTS, HUNDRED, YOU = range(11)
SHOTS = [BIRTH, FRAUD, JUDGE, WHO, MERGE, HUNDRED, YOU]
TEAL, TEAL2, NIGHT, NIGHT2, MINT, MINTF, GREENOK = (0.30, 0.74, 0.74), (0.72, 0.93, 0.92), (0.40, 0.42, 0.62), (0.30, 0.31, 0.48), (0.80, 0.93, 0.90), (0.56, 0.76, 0.74), (0.20, 0.66, 0.34)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def twin(c, x, y, s, t, pose="deadpan", face=1, a=1.0):
    """The same woman in teal: the twin who was never born. a = opacity."""
    c.push_group(); character(c, "girl", x, y, s, pose, t, face, t % 3.1 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b)
    c.move_to(0, -150); c.line_to(-30, -78); c.line_to(30, -78); c.close_path(); fillstroke(c, TEAL, INK, 4); c.arc(-26, -226, 7, 0, 7); fillstroke(c, TEAL, INK, 2.5); c.arc(0, -210, 25, 0, 7); c.set_source_rgba(*TEAL, 0.26); c.fill(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(clamp(a))


def both(c, x, y, s, t, pose="deadpan", k=1.0):
    """Half her, half her twin, split down the middle. k = how far the teal half has filled up from the feet."""
    character(c, "girl", x, y, s, pose, t, 1, t % 3.1 < 0.1); c.save(); c.rectangle(x, y - 270 * s * k, 200 * s, 280 * s * k); c.clip(); twin(c, x, y, s, t, pose); c.restore()


def blob(c, x, y, s, t, col, mood="happy", r=0.0, half=None):
    """An embryo: a ball of cells with a face. half: second colour for the right side."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); w = 5 * math.sin(t * 5); c.arc(0, 0, 138, 0, 7); c.set_source_rgba(1, 1, 1, 0.55); c.fill_preserve(); stroke(c, INK, 8); L = lambda q: tuple(v + (1 - v) * q for v in q_col)
    for q_col, clipx in ((col, None), (half, 0)) if half else ((col, None),):
        c.save()
        if clipx is not None: c.rectangle(0, -200, 200, 400); c.clip()
        for i in range(8): a = i * math.pi / 4 + 0.2; c.arc((70 + w) * math.cos(a), (70 + w) * math.sin(a), 46, 0, 7); fillstroke(c, L(0.35 if i % 2 else 0.55), INK, 7)
        c.arc(0, 0, 68, 0, 7); fillstroke(c, L(0.65), INK, 7); c.restore()
    for d in (-1, 1):
        if mood == "happy": c.arc(d * 26, -4, 13, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 6)
        else: c.arc(d * 26, -8, 18, 0, 7); fillstroke(c, WHITE, INK, 5); c.arc(d * 26 + 6 * (mood == "right") - 6 * (mood == "left"), -8, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.arc(0, 16, 18, 0.1 * math.pi, 0.9 * math.pi) if mood != "shock" else c.arc(0, 30, 11, 0, 7); stroke(c, INK, 6); c.restore()


def fedora(c, x, y, s):
    """Detective hat on a character whose feet are at (x, y)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(0, -232); c.move_to(-28, 0); c.curve_to(-30, -44, -14, -46, 0, -36); c.curve_to(14, -46, 30, -44, 28, 0); c.close_path(); fillstroke(c, (0.52, 0.40, 0.30), INK, 5); c.rectangle(-28, -12, 56, 11); fillstroke(c, INK, INK, 2); c.save(); c.scale(1, 0.2); c.arc(0, 6, 50, 0, 7); c.restore(); fillstroke(c, (0.52, 0.40, 0.30), INK, 5); c.restore()


def dna_card(c, x, y, k, rows, r=-0.03, w=620, title="DNA TEST"):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(r); SC(c, k); h = 130 + 104 * len(rows); rrect(c, -w / 2, -h / 2, w, h, 18); fillstroke(c, PAPER, INK, 12); text(c, title, 0, -h / 2 + 80, 66, INK); c.move_to(-w / 2 + 40, -h / 2 + 104); c.line_to(w / 2 - 40, -h / 2 + 104); stroke(c, INK, 6)
    for i, (a, b, col) in enumerate(rows): yy = -h / 2 + 184 + 100 * i; text(c, a, -w / 4 + 6, yy, 58, INK); text(c, b, w / 4 - 10, yy, 60, col)
    c.restore()


# ------------------------------------------------------------------ shots
def s_birth(c, ck, lips, t):
    d0 = ck.at([NOTMOM, 0]); hit = ck.times[NOTMOM][1] - 0.62; w = ease_inout((t - d0) / 0.3); M = lambda a, b: tuple(p + (q - p) * w for p, q in zip(a, b)); bg(c, M((1.0, 0.88, 0.84), (0.62, 0.64, 0.80)), M((0.94, 0.68, 0.62), (0.44, 0.45, 0.62))); cam(c, z=1.02 + 0.03 * clamp(t / 3) + 0.03 * w, shake=kick(t, 0.05, 12) + kick(t, hit, 28), t=t)
    character(c, "girl", 540, 1800, 2.75, "wave" if t < d0 else "shocked", t, 1, t % 3 < 0.1); character(c, "boy", 215, 1800, 1.45, "wave" if t < d0 else "shocked", t + 1, 1, t % 2.3 < 0.1); character(c, "girl", 880, 1800, 1.25, "wave" if t < d0 else "shocked", t + 2, -1, t % 2.7 < 0.1)
    if t < d0: hearts(c, 540, 1130, t, 8, 380, 260); tag(c, "MOM", 540, 1030 if False else 1055, 1, 74, WHITE, RED, -0.04)
    else: k = ease_back((t - d0) / 0.25); dna_card(c, 540, 830, k, [("HER KIDS?", "NO" if t > hit else "...", RED if t > hit else (0.6, 0.6, 0.6))], 0.02, 760)
    slam(c, "NOT THE MOM", 540, 1062, 104, t, hit, r=-0.06)


def s_fraud(c, ck, lips, t):
    d0, d1 = ck.times[FRAUD]; t0 = ck.scene_t[SHOTS.index(FRAUD)][0]; hit = d1 - 0.38; fl = max(math.exp(-max(0, t - x) * 9) * (t > x) for x in (t0 + 0.35, t0 + 0.95)); bg(c, (0.86, 0.87, 0.90), (0.66, 0.67, 0.72)); cam(c, z=1.03, shake=kick(t, hit, 28), t=t)
    for i in range(9): y = 800 + 95 * i; c.move_to(-200, y); c.line_to(1300, y); text(c, f"{190 - 10 * i}", 90, y - 12, 40, (0.45, 0.46, 0.52))
    stroke(c, (0.62, 0.63, 0.68), 6); character(c, "girl", 560, 1860, 3.4, "deadpan", t, 1, t % 1.3 < 0.1)
    for i in range(3): v = (t * 1.0 + i / 3) % 1; oval(c, 560 + (-1 if i == 1 else 1) * (110 + 30 * v), 1080 + 130 * v * v + 24 * i, 10, 16); c.set_source_rgba(0.35, 0.65, 0.92, 1 - v); c.fill()
    c.save(); c.translate(560, 1500); c.rotate(0.02 * math.sin(t * 3)); [(c.move_to(d * 14, -110), c.line_to(d * 170, -86)) for d in (-1, 1)]; stroke(c, INK, 18); rrect(c, -290, -86, 580, 240, 14); fillstroke(c, (0.14, 0.14, 0.18), INK, 11); text(c, "SAYS SHE'S", 0, -6, 62, WHITE); text(c, "THEIR MOM", 0, 100, 88, GOLD); [c.arc(d * 262, -40, 20, 0, 7) or fillstroke(c, WHITE, INK, 6) for d in (-1, 1)]; c.restore()
    slam(c, "FRAUD?", 640, 850, 150, t, hit, r=0.10); (c.set_source_rgba(1, 1, 1, 0.85 * fl), c.paint()) if fl > 0.03 else None


def s_judge(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(JUDGE)][0]; d0, d1 = ck.times[JUDGE]; pop = d1 - 0.35; a0, a1 = ck.times[AGAIN]; hit = a1 - 0.45; bg(c, MINT, MINTF); cam(c, z=1.03 + 0.03 * ease_inout((t - a0) / 0.4), shake=kick(t, pop, 12) + kick(t, hit, 28), t=t)
    c.move_to(480, 700); c.line_to(1200, 700); stroke(c, INK, 16)                # the curtain: nothing is shown
    for i in range(7): x = 500 + 92 * i; q = 10 * math.sin(t * (9 if t < pop else 2) + i); c.move_to(x, 706); c.line_to(x + 92, 706); c.curve_to(x + 92 + q, 1100, x + 84, 1400, x + 92, 1650); c.line_to(x, 1650); c.curve_to(x + q, 1400, x - 8, 1100, x, 706); c.close_path(); fillstroke(c, (0.62, 0.84, 0.92) if i % 2 else (0.72, 0.90, 0.96), INK, 8)
    if t > pop: k = ease_back((t - pop) / 0.3); baby(c, 760, 1800 + 260 * (1 - k), 1.75, t, "bliss" if t < hit else "shock", 0, "up"); (burst(c, 760, 1500, (t - pop) / 0.4, 180, 330, 14, GOLD, 13) if t < hit else None)
    else: speech(c, 800, 1000, "PUSH!", ease_back((t - t0 - 0.5) / 0.3) if t > t0 + 0.5 else 0, (60, 130), 74)
    bl = 0 if t < pop else 1; character(c, "boy", 250, 1810, 2.55, "point" if not bl else "shocked", t, 1, t % 4 < 0.06); c.save(); c.translate(250, 1810); c.scale(2.55, 2.55); c.translate(0, 1.6 * math.sin(t * 2.2 + 1.7))
    c.arc(0, -214, 31, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, (0.24, 0.27, 0.42), INK, 4); c.move_to(14, -214); c.line_to(48, -211); stroke(c, INK, 9); c.arc(4, -231, 6, 0, 7); fillstroke(c, GOLD, INK, 2.5); c.arc(-13, -150, 9, 0, 7); fillstroke(c, GOLD, INK, 3)
    if not bl: [(c.save(), c.translate(14 + 18 * q, -206), rrect(c, -9, -11, 18, 22, 5), fillstroke(c, (0.2, 0.2, 0.26), INK, 3), c.arc(6, 0, 8, 0, 7), fillstroke(c, (0.70, 0.90, 1.0), INK, 3), c.restore()) for q in (0, 1)]
    c.restore(); tag(c, "SENT BY THE JUDGE", 300, 1130, ease_back((t - t0 - 0.9) / 0.3) if t0 + 0.9 < t < a0 else 0, 48, INK, GOLD, -0.04)
    dna_card(c, 520, 880, ease_back((t - a0) / 0.25) if t > a0 else 0, [("HER BABY?", "NO" if t > hit else "...", RED if t > hit else (0.6, 0.6, 0.6))], -0.03, 760, "DNA TEST #2")


def s_who(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(WHO)][0]; w0, w1 = ck.times[TWIN]; rev = w0 + (w1 - w0) * 0.12; gh = w0 + (w1 - w0) * 0.55; q = ease_inout((t - rev) / 0.3); bg(c, NIGHT, NIGHT2); cam(c, z=1.03 + 0.06 * q, shake=kick(t, rev, 24) + kick(t, gh, 12), t=t)
    c.move_to(330 - 260 * (1 - q), -100); c.line_to(750 + 260 * (1 - q), -100); c.line_to(860 + 200 * (1 - q), 1950); c.line_to(220 - 200 * (1 - q), 1950); c.close_path(); c.set_source_rgba(1, 0.95, 0.70, 0.22); c.fill()
    if q < 1:
        for i, (x, s) in enumerate(((190, 2.5), (540, 2.75), (890, 2.4))):
            c.push_group(); character(c, "girl", x, 1810, s, "deadpan", t, 1, False); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgb(0.13, 0.13, 0.20); c.paint(); c.pop_group_to_source(); c.paint_with_alpha(1 - q if i != 1 else 1 - q); (text(c, "?", x, 1810 - 184 * s, 130, GOLD) if t < rev else None)
        tag(c, "CASE UNSOLVED", 540, 830, 1, 84, WHITE, RED, -0.03) if t < rev else None
    if q > 0:
        a = q * (1 if t < gh else 0.55 + 0.15 * math.sin(t * 5)); fl = 0 if t < gh else 46 * ease_out((t - gh) / 0.7) + 10 * math.sin(t * 2.4); twin(c, 540, 1800 - fl, 3.0, t, "wave", 1, a); tag(c, "HER TWIN", 540, 850, ease_back((t - rev) / 0.3), 100, WHITE, TEAL, -0.03)
        if t > gh: c.save(); c.translate(540, 1800 - 252 * 3.0 - fl); c.scale(1, 0.30); c.arc(0, 0, 96, 0, 7); c.restore(); stroke(c, INK, 26); c.save(); c.translate(540, 1800 - 252 * 3.0 - fl); c.scale(1, 0.30); c.arc(0, 0, 96, 0, 7); c.restore(); stroke(c, GOLD, 14); slam(c, "NEVER BORN", 540, 1610, 112, t, gh, r=0.05)


def s_merge(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(MERGE)][0]; d0, d1 = ck.times[MERGE]; m = d0 + (d1 - d0) * 0.60; p0, p1 = ck.times[PARTS]; sw = p0 - 0.05; a, b = p0 + (p1 - p0) * 0.36, p0 + (p1 - p0) * 0.72
    if t < sw:
        bg(c, (1.0, 0.80, 0.80), (1.0, 0.80, 0.80), False); cam(c, z=1.03 + 0.06 * ease_inout((t - m) / 0.4), shake=kick(t, m, 24), t=t)
        for i in range(5): c.arc(540, 1230, 330 + 130 * i + 10 * math.sin(t * 2 + i), 0, 7); c.set_source_rgba(1, 1, 1, 0.22); c.set_line_width(30); c.stroke()
        q = ease_in((t - t0 - 0.35) / max(0.4, m - t0 - 0.35)); g = 235 * (1 - q)
        if t < m: blob(c, 540 - g - 45, 1230 + 14 * math.sin(t * 2.6), 1.35, t, PINK, "right" if q < 0.75 else "shock", 0.05 * math.sin(t * 3)); blob(c, 540 + g + 45, 1230 + 14 * math.cos(t * 2.6), 1.35, t, TEAL, "left" if q < 0.75 else "shock", -0.05 * math.sin(t * 3)); tag(c, "HER", 540 - g - 45, 960, 1, 58, WHITE, PINK, -0.04); tag(c, "TWIN", 540 + g + 45, 960, 1, 58, WHITE, TEAL, 0.04)
        else: v = t - m; sq = 1 + 0.22 * math.exp(-v * 6) * math.cos(v * 24); c.save(); c.translate(540, 1230); c.scale(sq, 1 / sq); blob(c, 0, 0, 1.75, t, PINK, "happy", 0.04 * math.sin(t * 3), TEAL); c.restore(); burst(c, 540, 1230, v / 0.45, 260, 500, 18, WHITE, 16); tag(c, "ONE PERSON", 540, 860, ease_back((v - 0.15) / 0.25) if v > 0.15 else 0, 80, INK, GOLD, -0.03)
        return
    bg(c, MINT, MINTF); cam(c, z=1.03, shake=kick(t, sw, 10) + kick(t, a, 12) + kick(t, b, 12), t=t); both(c, 540, 1810, 3.7, t, "deadpan" if t < b else "wave", ease_inout((t - b + 0.12) / 0.35)); c.move_to(540, 690); c.line_to(540, 1850); c.set_dash([22, 18]); (stroke(c, WHITE, 8) if t > b else c.new_path()); c.set_dash([])
    tag(c, "HER", 220, 1180, ease_back((t - a) / 0.25) if t > a else 0, 92, WHITE, PINK, -0.05); tag(c, "TWIN", 865, 1180, ease_back((t - b) / 0.25) if t > b else 0, 88, WHITE, TEAL, 0.05); (text(c, "SKIN, HAIR", 215, 1310, 50, INK), ) if t > a + 0.2 else None; (text(c, "CERVIX", 865, 1310, 50, INK),) if t > b + 0.2 else None


def s_hundred(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(HUNDRED)][0]; d0, d1 = ck.times[HUNDRED]; hit = d0 + (d1 - d0) * 0.55; bg(c, (1.0, 0.92, 0.72), (1.0, 0.92, 0.72), False); cam(c, z=1.03, shake=kick(t, hit, 18), t=t); n = int(100 * ease_out((t - t0 - 0.15) / max(0.4, hit - t0 - 0.15)))
    for i in range(n):
        x, y = 135 + 90 * (i % 10), 905 + 96 * (i // 10) + 5 * math.sin(t * 5 + i * 0.7); c.arc(x, y, 34, 0, 7); fillstroke(c, tuple(v + (1 - v) * 0.55 for v in PINK), INK, 6); c.arc(x, y, 34, -math.pi / 2, math.pi / 2); c.close_path(); c.set_source_rgb(*(v + (1 - v) * 0.45 for v in TEAL)); c.fill(); c.arc(x, y, 34, 0, 7); stroke(c, INK, 6)
        for e in (-1, 1): c.arc(x + e * 12, y - 4, 4.5, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.arc(x, y + 6, 10, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 4)
    p = 1 + 0.5 * math.exp(-max(0, t - hit) * 8) * (t > hit); c.save(); c.translate(540, 755); c.scale(p, p); rrect(c, -350, -76, 700, 146, 24); fillstroke(c, WHITE, INK, 11); text(c, "ABOUT 100" if t > hit else f"{n}", 0, 42, 118, RED); c.restore()


def s_you(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(YOU)][0]; d0, d1 = ck.times[YOU]; w = d0 + (d1 - d0) * 0.52; bg(c, (0.66, 0.64, 0.82), (0.46, 0.42, 0.62)); cam(c, z=1.03 + 0.07 * ease_inout((t - w) / 1.2), x=CX + 40 * ease_inout((t - w) / 1.2), shake=kick(t, w + 0.1, 14), t=t)
    rrect(c, 520, 720, 500, 960, 60); fillstroke(c, GOLD, INK, 14); rrect(c, 562, 762, 416, 876, 40); fillstroke(c, (0.86, 0.95, 1.0) if t < w else (0.70, 0.90, 0.92), INK, 9); c.save(); rrect(c, 562, 762, 416, 876, 40); c.clip(); c.rectangle(500, GROUND - 20, 600, 300); c.set_source_rgb(0.56, 0.54, 0.74); c.fill()
    c.save(); c.translate(0, 0); character(c, "boy", 770, 1700, 2.75, "deadpan" if t < w else "wave", t, -1, t < w and t % 3 < 0.1); (c.arc(770, 1700 - 210 * 2.75 + 2.75 * 1.6 * math.sin(t * 2.2 + 1.7), 25 * 2.75, 0, 7), c.set_source_rgba(*TEAL, 0.32), c.fill()) if t > w else None; c.restore(); c.move_to(600, 1000); c.line_to(760, 800); c.move_to(610, 1110); c.line_to(860, 800); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
    character(c, "boy", 270, 1810, 2.75, "deadpan" if t < w + 0.35 else "shocked", t, 1, t % 3 < 0.1); tag(c, "YOU", 250, 1040, ease_back((t - t0 - 0.35) / 0.3) if t > t0 + 0.35 else 0, 84, INK, WHITE, -0.05); speech(c, 700, 880, "HI.", ease_back((t - w - 0.15) / 0.25) if t > w + 0.15 else 0, (50, 170), 90)


DRAW = [s_birth, s_fraud, s_judge, s_who, s_merge, s_hundred, s_you]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"sweet": 0.7, "stampr": 0.3, "flashk": 0.35, "babyp": 0.35, "reveal": 1.0, "ghost": 0.9, "fuse": 0.7, "blipa": 0.2, "count": 0.8, "eerie": 1.1}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "sweet"), (E(NOTMOM) - 0.60, "stampr"), (S(FRAUD) + 0.35, "flashk"), (S(FRAUD) + 0.95, "flashk"), (E(FRAUD) - 0.36, "stampr"), (E(JUDGE) - 0.33, "babyp"), (E(AGAIN) - 0.43, "stampr"), (F(TWIN, 0.12), "reveal"), (F(TWIN, 0.55), "ghost"), (F(MERGE, 0.60), "fuse"), (F(PARTS, 0.36), "blipa"), (F(PARTS, 0.72), "blipa"), (S(HUNDRED) + 0.15, "count"), (F(YOU, 0.52), "eerie")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "sweet": return 0.05 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 6) for i, f in enumerate((784, 988, 1175)))
    if kind == "stampr": return 0.28 * S(110) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 40)
    if kind == "flashk": return 0.14 * lo(2) * np.exp(-t * 55) + 0.04 * S(5200 + 3000 * t) * fade
    if kind == "babyp": return 0.12 * S(420 + 900 * t / d) * fade
    if kind == "reveal": return 0.07 * (S(98) + S(147) + 0.7 * S(233) + 0.6 * S(277)) * np.exp(-t * 3)
    if kind == "ghost": return 0.07 * S(520 + 180 * np.sin(np.pi * t / d) + 9 * S(6)) * fade
    if kind == "fuse": return 0.14 * S(700 - 520 * t / d + 60 * S(11)) * fade
    if kind == "blipa": return 0.11 * S(620 + 500 * t / d) * fade
    if kind == "count": return 0.07 * S(500 + 700 * t / d) * (0.5 + 0.5 * np.sign(S(22))) * fade
    return 0.05 * (S(311) + S(330) + 0.6 * S(622 + 8 * S(5))) * fade
