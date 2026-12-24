"""148 "550 kids": hand-animated Reel. One donor, one ridiculous teal mohawk, and 550 children who all have it. Fictional look on purpose."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.frozen import cake

# beats (briefs/148_550_kids.json)
KIDS, LIMIT, PARTY, WHERE, LIED, WEB, MATCH, BAN, NEXT, DATE = range(10)
SHOTS = [KIDS, LIMIT, PARTY, WHERE, LIED, WEB, MATCH, BAN, NEXT, DATE]
TEAL, TEALD, SKY, SKYF, WOOD, DWOOD, LILAC, LILACF = (0.20, 0.72, 0.68), (0.12, 0.54, 0.52), (0.78, 0.90, 0.98), (0.60, 0.80, 0.56), (0.66, 0.44, 0.28), (0.50, 0.32, 0.20), (0.90, 0.84, 0.96), (0.70, 0.60, 0.80)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def head(c, x, y, r, t, mood="happy", seed=0, bow=False, look=0.0, blink=True):
    """A face with THE hair. r = radius."""
    if r < 1: return
    c.save(); c.translate(x, y); c.scale(r / 30, r / 30); w = 2.5 * math.sin(t * 5 + seed)
    c.move_to(-16, -20); [c.line_to(*p) for p in ((-22 + w, -44), (-8, -34), (-4 + w, -62), (6, -36), (18 + w, -52), (17, -20))]; c.close_path(); fillstroke(c, TEAL, INK, 5); c.arc(0, 0, 29, 0, 7); fillstroke(c, WHITE, INK, 5.5); q = blink and (t + seed * 0.7) % 2.9 < 0.1
    for d in (-1, 1):
        if mood == "happy" and not q: c.arc(d * 10 + 3 * look, -3, 4, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif q or mood == "tired": c.move_to(d * 10 - 5, -3); c.line_to(d * 10 + 5, -3); stroke(c, INK, 3.5)
        elif mood == "shock": c.arc(d * 10, -5, 8, 0, 7); fillstroke(c, WHITE, INK, 3); c.arc(d * 10, -5, 3.4, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif mood == "love": c.save(); c.restore(); heart(c, d * 10, -4, 0.11)
    if mood == "shock": c.arc(0, 13, 5, 0, 7); c.set_source_rgb(*INK); c.fill()
    elif mood == "tired": c.move_to(-7, 13); c.line_to(7, 13); stroke(c, INK, 4)
    else: c.arc(0, 5, 10, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 4)
    if bow: [(c.move_to(20, -20), c.line_to(20 + d * 12, -29), c.line_to(20 + d * 12, -11), c.close_path()) for d in (-1, 1)]; fillstroke(c, PINK, INK, 2.5)
    c.restore()


ARMS = {"hips": ((-34, -118, -10, -98), (34, -118, 10, -98)), "wave": ((-24, -120, -30, -92), (34, -160, 46, -206)), "up": ((-36, -170, -48, -214), (36, -170, 48, -214)), "shrug": ((-34, -128, -54, -154), (34, -128, 54, -154)), "down": ((-18, -120, -22, -88), (18, -120, 22, -88)), "hold": ((-6, -126, 30, -130), (22, -128, 42, -136))}


def fig(c, x, y, s, t, pose="hips", mood="happy", face=1, dress=None, seed=0, look=0.0):
    """Stick person with THE hair. (x, y) = feet. dress: colour, for the girls."""
    c.save(); c.translate(x, y); c.scale(s * face, s); b = 1.6 * math.sin(t * 2.2 + seed); c.move_to(0, -82 + b); c.line_to(-22, 0); c.move_to(0, -82 + b); c.line_to(22, 0); stroke(c, INK, 5.5); c.translate(0, b); c.move_to(0, -182); c.line_to(0, -82); stroke(c, INK, 5.5)
    if dress: c.move_to(0, -154); c.line_to(-30, -76); c.line_to(30, -76); c.close_path(); fillstroke(c, dress, INK, 4)
    for ax, ay, bx, by in ARMS[pose]: v = 8 * math.sin(t * 9 + seed) if by < -200 else 0; c.move_to(0, -160); c.line_to(ax, ay); c.line_to(bx + v, by)
    stroke(c, INK, 5.5); head(c, 0, -210, 29, t, mood, seed, bool(dress), look); c.restore()


def tube(c, x, y, s, r=0.0):
    """A sealed frozen sample vial."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -22, -50, 44, 104, 20); fillstroke(c, (0.86, 0.95, 1.0), INK, 7); c.rectangle(-22, 0, 44, 22); fillstroke(c, TEAL, INK, 5); rrect(c, -28, -72, 56, 28, 8); fillstroke(c, BLUE, INK, 7); c.restore()


# ------------------------------------------------------------------ shots
def s_kids(c, ck, lips, t):
    d0, d1 = ck.times[KIDS]; hit = d1 - 0.75; q = ease_inout((t - 0.45) / max(0.8, hit - 0.45)); bg(c, SKY, SKYF, False); cam(c, z=1.0, shake=kick(t, 0.05, 12) + kick(t, hit, 26), t=t); c.save(); c.rectangle(-200, 735, 1500, 1500); c.clip(); z = 1.9 - 0.95 * q; c.translate(540, 1290); c.scale(z, z); c.translate(-540, -1290); n = 0
    for j in range(17):
        y = 890 + 58 * j; off = 30 * (j % 2)
        for i in range(19):
            x = -40 + 62 * i + off
            if math.hypot(x - 540, (y - 1290) * 0.62) < 92: continue
            sd = (i * 7 + j * 13) % 17; head(c, x, y + 7 * abs(math.sin(t * 5 + sd)), 27, t, "happy", sd, sd % 3 == 0)
    c.restore(); s = 2.1 - 0.35 * q; c.save(); c.translate(540, 1290 + 30); oval(c, 0, 40, 150 * z ** 0.4, 240); c.set_source_rgba(*SKY, 0.0); c.new_path(); c.restore(); fig(c, 540, 1290 + 210 * s * 0.62, s, t, "wave", "happy")
    rrect(c, 250, 690, 580, 150, 26); fillstroke(c, WHITE, INK, 12); v = 87 + int(463 * ease_out((t - 0.2) / max(0.6, hit - 0.2))); p = 1 + 0.5 * math.exp(-max(0, t - hit) * 8) * (t > hit); c.save(); c.translate(540, 765); c.scale(p, p); text(c, f"{v} KIDS" if t < hit else "550+ KIDS", 0, 38, 106, RED); c.restore()


def s_limit(c, ck, lips, t):
    d0, d1 = ck.times[LIMIT]; t0 = ck.scene_t[SHOTS.index(LIMIT)][0]; a = d0 + (d1 - d0) * 0.72; bg(c, (1.0, 0.92, 0.76), (0.90, 0.72, 0.50)); cam(c, z=1.03, shake=kick(t, a + 0.18, 26) + 4 * (a < t < a + 0.6), t=t); g = ease_in((t - a) / 0.3)
    base, ly = 1780, 1590; h0 = 150 * ease_out((t - t0 - 0.2) / 0.5); h = min(1090, h0 + g * 1500); c.save(); c.rectangle(560, base - h, 300, h); c.set_source_rgb(*TEAL); c.fill_preserve(); c.clip()
    for j in range(int(h // 92) + 1):
        for i in range(3): head(c, 612 + 98 * i, base - 42 - 92 * j, 30, t, "happy", i + j * 3)
    c.restore(); c.rectangle(560, base - h, 300, h + 4); stroke(c, INK, 12); c.move_to(480, ly); c.line_to(1000, ly); c.set_dash([34, 20]); stroke(c, RED, 14); c.set_dash([])
    fly = max(0, t - a - 0.1); c.save(); c.translate(860 + 260 * fly, ly - 66 - 900 * fly + 1100 * fly * fly); c.rotate(7 * fly); rrect(c, -170, -56, 340, 112, 16); fillstroke(c, WHITE, INK, 10); text(c, "LIMIT: 25", 0, 24, 66, RED); c.restore()
    fig(c, 250, 1800, 2.7, t, "hold" if t < a else "shrug", "happy", 1, None, 0, 1); (tube(c, 250 + 46 * 2.7, 1800 - 146 * 2.7, 1.0, 0.1) if t < a else None); tag(c, "SPERM DONOR", 270, 1010, ease_back((t - t0 - 0.3) / 0.3) if t > t0 + 0.3 else 0, 56, INK, GOLD, -0.04)
    if t > a + 0.25: tag(c, "550+", 710, 760, ease_back((t - a - 0.25) / 0.25), 130, RED, WHITE, 0.03)


def s_party(c, ck, lips, t):
    d0, d1 = ck.times[PARTY]; t0 = ck.scene_t[SHOTS.index(PARTY)][0]; m = d0 + (d1 - d0) * 0.58; u = t - t0; bg(c, (1.0, 0.86, 0.90), (0.94, 0.66, 0.74)); cam(c, z=1.03, shake=kick(t, m, 16), t=t)
    for i in range(5): c.save(); c.translate(100 + 220 * i, 690); c.rotate(0.12 * math.sin(t * 2 + i)); c.move_to(-60, 0); c.line_to(60, 0); c.line_to(0, 96); c.close_path(); fillstroke(c, (RED, BLUE, GOLD, PINK, TEAL)[i], INK, 8); c.restore()
    fig(c, 540, 1660, 3.0, t, "up" if t < m else "down", "happy" if t < m else "tired"); c.save(); c.translate(540 + 26, 1660 - 246 * 3.0); c.rotate(0.12); c.move_to(-46, 20); c.line_to(0, -110); c.line_to(46, 20); c.close_path(); fillstroke(c, GOLD, INK, 9); c.arc(0, -112, 17, 0, 7); fillstroke(c, RED, INK, 7); c.restore()
    rrect(c, -100, 1740, 1400, 60, 12); fillstroke(c, (0.36, 0.36, 0.44), INK, 11); sp = 320 + 420 * ease_in((t - m) / 0.4); off = 320 * u + 420 * max(0, t - m)
    for i in range(16): x = 1400 + 330 * i - off - 300; -250 < x < 1350 and cake(c, x, 1742, 0.70, t, str((i * 5) % 14 + 1))
    for i in range(13): x = (i * 100 - off) % 1300 - 100; c.move_to(x, 1748); c.line_to(x - 26, 1792)
    stroke(c, INK, 7)
    if t > m: k = ease_back((t - m) / 0.25); c.save(); c.translate(540, 1290); c.rotate(-0.03); SC(c, k); rrect(c, -420, -100, 840, 200, 24); fillstroke(c, WHITE, INK, 12); text(c, "3 PARTIES", 0, -8, 96, RED); text(c, "EVERY 2 DAYS", 0, 76, 74, INK); c.restore()


def s_where(c, ck, lips, t):
    d0, d1 = ck.times[WHERE]; t0 = ck.scene_t[SHOTS.index(WHERE)][0]; T = [d0 + (d1 - d0) * f for f in (0.16, 0.44, 0.74)]; bg(c, (0.76, 0.92, 0.94), (0.76, 0.92, 0.94), False); cam(c, z=1.03, shake=sum(kick(t, x, 12, 0.2) for x in T), t=t); P = [(260, 900), (820, 1000), (540, 1640)]; O = (300, 1330)
    O = (540, 1290)
    for i, (x, y) in enumerate(P):
        if t < T[i]: continue
        c.move_to(*O); c.line_to(x, y); c.set_dash([24, 20]); stroke(c, WHITE, 13); c.set_dash([])
        for j in range(3): v = ((t - T[i]) * 1.1 + j / 3) % 1; tube(c, O[0] + (x - O[0]) * v, O[1] + (y - O[1]) * v - 60 * math.sin(math.pi * v), 0.62, 5 * v + j)
    c.arc(*O, 150, 0, 7); fillstroke(c, GOLD, INK, 12); head(c, O[0], O[1] + 24, 78, t, "happy")
    for i, (x, y) in enumerate(P):
        k = ease_back((t - T[i]) / 0.25) if t > T[i] else 0
        if k <= 0.02: continue
        c.save(); c.translate(x, y); SC(c, k)
        if i == 0: rrect(c, -140, -130, 280, 240, 12); fillstroke(c, WHITE, INK, 11); c.rectangle(-26, -100, 52, 110); c.rectangle(-55, -71, 110, 52); c.set_source_rgb(*RED); c.fill(); c.rectangle(-34, 40, 68, 70); fillstroke(c, BLUE, INK, 7)
        elif i == 1: c.move_to(-160, -60); c.line_to(0, -150); c.line_to(160, -60); c.close_path(); fillstroke(c, (0.88, 0.88, 0.94), INK, 11); c.rectangle(-140, -60, 280, 160); fillstroke(c, (0.96, 0.96, 1.0), INK, 11); [tube(c, -90 + 60 * q, 26, 0.70) for q in range(4)]
        else: rrect(c, -150, -120, 300, 190, 16); fillstroke(c, (0.24, 0.24, 0.30), INK, 11); c.rectangle(-128, -98, 256, 146); fillstroke(c, (0.86, 0.95, 1.0), INK, 6); head(c, -66, -12, 34, t, "happy"); [(c.move_to(-14, -60 + 32 * q), c.line_to(100 - 20 * q, -60 + 32 * q)) for q in range(3)]; stroke(c, INK, 8); c.move_to(-190, 74); c.line_to(190, 74); c.line_to(160, 110); c.line_to(-160, 110); c.close_path(); fillstroke(c, (0.62, 0.62, 0.70), INK, 10)
        c.restore(); tag(c, ("CLINICS", "SPERM BANKS", "ONLINE")[i], x, y + (165 if i < 2 else 170), k, 54, INK, WHITE, 0.03 * (-1) ** i)


def s_lied(c, ck, lips, t):
    d0, d1 = ck.times[LIED]; t0 = ck.scene_t[SHOTS.index(LIED)][0]; hit = d1 - 0.42; bg(c, LILAC, LILACF); cam(c, z=1.03, shake=kick(t, hit, 28), t=t); character(c, "girl", 175, 1800, 2.35, "think", t, 1, t % 2.8 < 0.1); character(c, "boy", 390, 1800, 2.35, "deadpan", t, 1, t % 3.3 < 0.1); fig(c, 850, 1800, 2.6, t, "shrug", "happy", -1, None, 0, 1)
    speech(c, 375, 830, "HOW MANY SO FAR?", ease_back((t - t0 - 0.25) / 0.25) if t > t0 + 0.25 else 0, (-60, 300), 54); speech(c, 780, 1010, "JUST A FEW.", ease_back((t - t0 - 0.95) / 0.25) if t > t0 + 0.95 else 0, (60, 170), 56)
    for i in range(7): x = 610 + 66 * i; head(c, x, 1760 + 24 * (i % 2) + 4 * math.sin(t * 6 + i), 34 * clamp((t - t0 - 1.2) / 0.3 - i * 0.06), t, "happy", i, i % 2 == 0)
    slam(c, "NOT TRUE", 540, 1545, 140, t, hit, r=-0.07)


_r = random.Random(7); NODES = [(540, 1240, 0)] + [(540 + (120 + 95 * k) * math.cos(a), 1240 + (120 + 95 * k) * 1.12 * math.sin(a), k + 1) for k in range(4) for a in [i * 2 * math.pi / (7 + 5 * k) + 0.3 * k for i in range(7 + 5 * k)]]


def s_web(c, ck, lips, t):
    d0, d1 = ck.times[WEB]; t0 = ck.scene_t[SHOTS.index(WEB)][0]; g = (t - t0 - 0.15) / max(0.6, (d1 - t0) * 0.75) * 4.6; bg(c, (0.99, 0.90, 0.70), (0.99, 0.90, 0.70), False); cam(c, z=1.10 - 0.08 * ease_inout(g / 4), r=0.02 * math.sin(t), t=t)
    for i, (x, y, k) in enumerate(NODES):
        if k and g > k - 0.5: x0, y0 = min(((px, py) for px, py, q in NODES if q == k - 1), key=lambda p: math.hypot(p[0] - x, p[1] - y)); v = clamp((g - k + 0.5) * 2); c.move_to(x0, y0); c.line_to(x0 + (x - x0) * v, y0 + (y - y0) * v)
    stroke(c, INK, 7)
    for i, (x, y, k) in enumerate(NODES): v = 1 if k == 0 else ease_back((g - k) / 0.4) if g > k else 0; v > 0.02 and head(c, x, y + 4 * math.sin(t * 4 + i), (62 if k == 0 else 36) * v, t, "happy", i, i % 2 == 0 and k > 0)
    tag(c, "HALF SIBLINGS", 540, 745, ease_back((t - t0 - 0.6) / 0.3) if t > t0 + 0.6 else 0, 88, INK, WHITE, -0.02)


def s_match(c, ck, lips, t):
    d0, d1 = ck.times[MATCH]; t0 = ck.scene_t[SHOTS.index(MATCH)][0]; m = d0 + (d1 - d0) * 0.62; oh = d1 + 0.12; bg(c, (1.0, 0.76, 0.80), (0.96, 0.60, 0.68)); cam(c, z=1.03 + 0.05 * ease_inout((t - oh) / 0.3), shake=kick(t, m, 16) + kick(t, oh, 24), t=t); sw = ease_inout((t - t0 - 0.3) / 0.4)
    for i, x in enumerate((285, 795)):
        c.save(); c.translate(x, 1280 + 8 * math.sin(t * 2 + i)); c.rotate(0.05 * (-1 if i == 0 else 1)); rrect(c, -205, -430, 410, 860, 56); fillstroke(c, (0.14, 0.14, 0.18), INK, 12); rrect(c, -178, -390, 356, 780, 34); fillstroke(c, WHITE, INK, 6); rrect(c, -158, -370, 316, 480, 24); fillstroke(c, (0.80, 0.92, 0.98) if i else (0.98, 0.88, 0.78), INK, 7); mood = "happy" if t < m else "love" if t < oh else "shock"
        c.save(); rrect(c, -158, -370, 316, 480, 24); c.clip(); c.move_to(0, 40); c.line_to(0, 200); stroke(c, INK, 22); (c.move_to(0, 50), c.line_to(-90, 220), c.line_to(90, 220), c.close_path(), fillstroke(c, PINK, INK, 9)) if i == 0 else None; head(c, 0, -70, 118, t, mood, i, i == 0, 0, False); c.restore()
        text(c, ("SHE, 24", "HE, 24")[i], 0, 190, 58, INK); [(c.arc(d * 76, 300, 50, 0, 7), fillstroke(c, WHITE, INK, 8)) for d in (-1, 1)]; [(c.move_to(-76 - 18 * q, 282), c.line_to(-76 + 18 * q, 318)) for q in (-1, 1)]; stroke(c, RED, 11); heart(c, 76, 302, 0.36, (0.20, 0.72, 0.42)); c.restore()
    if m < t < oh: k = ease_back((t - m) / 0.25); hearts(c, 540, 1500, t, 9, 460, 700); tag(c, "IT'S A MATCH!", 540, 1330, k, 100, WHITE, RED, -0.05)
    if t > oh: tag(c, "WAIT. SAME HAIR?", 540, 1330, ease_back((t - oh) / 0.22), 80, INK, GOLD, 0.04)


def s_ban(c, ck, lips, t):
    d0, d1 = ck.times[BAN]; t0 = ck.scene_t[SHOTS.index(BAN)][0]; g = d0 + (d1 - d0) * 0.30; m = d0 + (d1 - d0) * 0.52; bg(c, (0.82, 0.74, 0.62), (0.62, 0.46, 0.34)); cam(c, z=1.03, shake=kick(t, g, 30) + kick(t, m, 16), t=t)
    character(c, "doc", 330, 1640, 2.7, "point", t, 1, t % 3 < 0.1, lips.level(t)); c.save(); c.translate(330, 1640 - 210 * 2.7 + 2.7 * 1.6 * math.sin(t * 2.2)); [(c.arc(d * 84, -34 + 44 * q, 32, 0, 7), fillstroke(c, (0.94, 0.94, 0.90), INK, 8)) for d in (-1, 1) for q in range(3)]; [(c.arc(-56 + 37 * q, -80, 30, 0, 7), fillstroke(c, (0.94, 0.94, 0.90), INK, 8)) for q in range(4)]; c.restore()
    rrect(c, -60, 1390, 740, 90, 16); fillstroke(c, WOOD, INK, 12); c.rectangle(-30, 1480, 680, 480); fillstroke(c, DWOOD, INK, 12); a = -1.0 + 1.1 * ease_in((t - g + 0.16) / 0.16) - 0.5 * ease_out((t - g - 0.1) / 0.3) * (t > g + 0.1); c.save(); c.translate(690, 1420); c.rotate(a); c.move_to(0, 0); c.line_to(-160, 0); stroke(c, INK, 34); c.move_to(0, 0); c.line_to(-160, 0); stroke(c, WOOD, 16); rrect(c, -230, -66, 86, 132, 14); fillstroke(c, WOOD, INK, 11); c.restore()
    fig(c, 890, 1810, 2.35, t, "hips" if t < g else "up", "happy" if t < g else "shock", -1); slam(c, "BANNED", 640, 800, 150, t, g, r=0.05)
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(330, 1640); c.rotate(-0.03); SC(c, 0.80 * k); rrect(c, -390, -90, 780, 180, 20); fillstroke(c, PAPER, INK, 12); text(c, "€100,000", 0, 8, 110, RED); text(c, "FOR EVERY BREACH", 0, 68, 48, INK); c.restore()


def s_next(c, ck, lips, t):
    d0, d1 = ck.times[NEXT]; t0 = ck.scene_t[SHOTS.index(NEXT)][0]; hit = d1 - 0.55; op = ease_inout((t - t0 - 0.35) / 0.4); bg(c, (0.70, 0.72, 0.88), (0.50, 0.50, 0.68)); cam(c, z=1.03 + 0.04 * op, shake=kick(t, hit, 24), t=t); c.rectangle(330, 960, 420, 780); fillstroke(c, (1.0, 0.95, 0.72), INK, 14); c.save(); c.rectangle(337, 967, 406, 768); c.clip(); fig(c, 540, 1720, 2.75, t, "wave", "happy", -1, None, 2); c.save(); c.translate(540, 1720 - 212 * 2.75); c.scale(2.6, 2.6)
    for d in (-1, 1): rrect(c, d * 11 - 10, -9, 20, 13, 4); c.set_source_rgb(0.08, 0.08, 0.11); c.fill()
    c.move_to(-20, -6); c.line_to(20, -6); stroke(c, (0.08, 0.08, 0.11), 3); c.restore(); w = 406 * (1 - 0.90 * op); c.rectangle(337, 967, w, 768); fillstroke(c, RED, INK, 10); w > 320 and (c.arc(690, 1360, 18, 0, 7), fillstroke(c, GOLD, INK, 7)); c.restore(); tag(c, "NEXT!", 210, 1080, ease_back((t - t0 - 0.6) / 0.3) if t > t0 + 0.6 else 0, 74, INK, GOLD, -0.08)
    rrect(c, 340, 690, 400, 150, 24); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "2026", 540, 806, 120, GOLD); slam(c, "199 KIDS", 540, 1560, 150, t, hit, r=-0.05)


def s_date(c, ck, lips, t):
    d0, d1 = ck.times[DATE]; t0 = ck.scene_t[SHOTS.index(DATE)][0]; m = d0 + (d1 - d0) * 0.62; bg(c, (0.46, 0.34, 0.52), (0.34, 0.24, 0.40)); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, m, 14), t=t); g = cairo.RadialGradient(540, 1300, 60, 540, 1300, 720); g.add_color_stop_rgba(0, 1, 0.84, 0.56, 0.75); g.add_color_stop_rgba(1, 1, 0.80, 0.56, 0.0); c.set_source(g); c.rectangle(-300, 300, 1700, 1800); c.fill()
    character(c, "girl", 200, 1800, 2.5, "wave" if t > m else "deadpan", t, 1, t % 2.7 < 0.1); character(c, "boy", 880, 1800, 2.5, "wave" if t > m else "deadpan", t, -1, t % 3.1 < 0.1); c.rectangle(526, 1510, 28, 330); fillstroke(c, WOOD, INK, 9); c.save(); c.translate(540, 1510); c.scale(1, 0.20); c.arc(0, 0, 220, 0, 7); c.restore(); fillstroke(c, WHITE, INK, 11); rrect(c, 522, 1370, 36, 130, 8); fillstroke(c, (1, 0.97, 0.86), INK, 8); c.save(); c.translate(540, 1340); c.scale(1, 1.4 + 0.2 * math.sin(t * 17)); c.arc(0, 0, 18, 0, 7); c.restore(); fillstroke(c, GOLD, INK, 6)
    k = ease_back((t - m) / 0.28) if t > m else 0
    for d in (-1, 1):
        if k > 0.02: c.save(); c.translate(540 + d * 150, 1080 + 8 * math.sin(t * 3 + d)); c.rotate(d * 0.07); SC(c, k); rrect(c, -130, -90, 260, 180, 18); fillstroke(c, WHITE, INK, 11); rrect(c, -130, -90, 260, 60, 18); fillstroke(c, TEAL, INK, 9); text(c, "DNA KIT", 0, -44, 46, WHITE); heart(c, 0, 34, 0.42); c.restore()
    tag(c, "FIRST DATE", 540, 800, ease_back((t - t0 - 0.2) / 0.3) if t > t0 + 0.2 else 0, 88, INK, GOLD, -0.03)
    if t > m + 0.35: hearts(c, 540, 1290, t, 5, 120, 170)


DRAW = [s_kids, s_limit, s_party, s_where, s_lied, s_web, s_match, s_ban, s_next, s_date]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"crowd": 1.6, "stampr": 0.3, "smash": 0.6, "hornp": 0.5, "sag": 0.6, "plink": 0.2, "matchd": 0.6, "scratch": 0.4, "gavel": 0.3, "creak": 0.6, "grow": 1.0, "chime": 0.6}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.1, "crowd"), (E(KIDS) - 0.73, "stampr"), (F(LIMIT, 0.72) + 0.18, "smash"), (S(PARTY) + 0.2, "hornp"), (F(PARTY, 0.58), "sag"), (E(LIED) - 0.40, "stampr"), (S(WEB) + 0.2, "grow"), (F(MATCH, 0.62), "matchd"), (E(MATCH) + 0.12, "scratch"), (F(BAN, 0.30), "gavel"), (F(BAN, 0.52), "pop"), (S(NEXT) + 0.35, "creak"), (E(NEXT) - 0.53, "stampr"), (F(DATE, 0.62), "chime")]
    ev += [(F(WHERE, f), "plink") for f in (0.16, 0.44, 0.74)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "crowd": return 0.03 * sum(S(f + 60 * S(3 + i)) * (0.5 + 0.5 * S(2.1 + 0.7 * i)) for i, f in enumerate((720, 860, 990, 1130))) * fade * 0.6
    if kind == "stampr": return 0.28 * S(110) * np.exp(-t * 24) + 0.16 * lo(4) * np.exp(-t * 40)
    if kind == "smash": return 0.22 * lo(3) * np.exp(-t * 14) + 0.12 * S(300 + 700 * t) * np.exp(-t * 8)
    if kind == "hornp": return 0.06 * np.sign(S(440 + 10 * S(24))) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 8)
    if kind == "sag": return 0.09 * S(420 - 300 * t / d + 8 * S(6)) * fade
    if kind == "plink": return 0.14 * S(1050 + 500 * t / d) * np.exp(-t * 16)
    if kind == "matchd": return 0.08 * sum(S(f) * (t > i * 0.08) * np.exp(-np.maximum(0, t - i * 0.08) * 7) for i, f in enumerate((880, 1109, 1319)))
    if kind == "scratch": return 0.16 * (nz - lo(4)) * fade * (0.6 + 0.4 * S(30 - 40 * t)) + 0.05 * S(900 - 1500 * t) * fade
    if kind == "gavel": return 0.34 * S(190) * np.exp(-t * 34) + 0.18 * lo(3) * np.exp(-t * 60)
    if kind == "creak": return 0.07 * S(300 + 130 * S(5) + 160 * t) * fade * (0.6 + 0.4 * np.sign(S(38)))
    if kind == "grow": return 0.06 * S(300 + 700 * t / d) * (0.6 + 0.4 * np.sign(S(12))) * fade
    return 0.07 * (S(1319) + 0.6 * S(1976)) * np.exp(-t * 6)
