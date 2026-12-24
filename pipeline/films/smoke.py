"""162 "They blew smoke up his butt": hand-animated Reel. Georgian London, a wet man, and the worst first aid kit in history."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti

# beats (briefs/162_smoke_up_your_butt.json)
HOOK, WHY, KITS, DEFIB, CASH, MOUTH, POISON, NOW = range(8)
SHOTS = [HOOK, WHY, KITS, DEFIB, CASH, MOUTH, POISON, NOW]
WOOD, WOODL, RIVER, RIVER2, SKYL, STONE, GREEN, SMK, COAT, DARK = (0.52, 0.34, 0.22), (0.72, 0.50, 0.32), (0.36, 0.62, 0.74), (0.26, 0.50, 0.64), (0.86, 0.90, 0.92), (0.74, 0.72, 0.70), (0.26, 0.62, 0.40), (0.62, 0.62, 0.68), (0.36, 0.30, 0.52), (0.18, 0.16, 0.22)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def smoke(c, x, y, t, dx=0, dy=-1, n=7, L=300, s=1.0, a=1.0, seed=0):
    """A puffing stream from (x, y) heading (dx, dy)."""
    for i in range(n):
        v = (t * 0.75 + i / n + seed * 0.13) % 1; r = (14 + 46 * v) * s; px = x + dx * L * v + 18 * math.sin(t * 3 + i * 2 + seed) * v; py = y + dy * L * v
        c.arc(px, py, r, 0, 7); c.set_source_rgba(*INK, a * (1 - v) * 0.9); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgba(0.90, 0.90, 0.94, a * (1 - v) * 0.95); c.fill()


def geo(c, x, y, s, t, pose="point", face=1, coat=COAT, hat=True, kind="boy"):
    """A Georgian gentleman: long coat, tricorn hat, little white wig."""
    character(c, kind, x, y, s, pose, t, face, (t + x) % 3 < 0.1); b = 1.6 * math.sin(t * 2.2 + 1.7); c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, b)
    c.move_to(-17, -176); c.line_to(17, -176); c.line_to(36, -50); c.line_to(8, -56); c.line_to(0, -96); c.line_to(-8, -56); c.line_to(-36, -50); c.close_path(); fillstroke(c, coat, INK, 4.5); [(c.arc(0, -160 + 16 * i, 3, 0, 7), c.set_source_rgb(*GOLD), c.fill()) for i in range(4)]
    for d in (-1, 1): [(c.arc(d * 29, -206 + 13 * i, 8, 0, 7), fillstroke(c, WHITE, INK, 3)) for i in range(2)]
    H = DARK if hat else WHITE; c.move_to(18, -214); c.line_to(53, -212); stroke(c, INK if hat else WHITE, 9) if hat else None; c.new_path(); c.arc(0, -213, 31.5, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, H, INK, 3.5)
    if hat: c.move_to(-52, -226); c.curve_to(-30, -268, 30, -268, 52, -226); c.curve_to(56, -246, 34, -236, 0, -222); c.curve_to(-34, -236, -56, -246, -52, -226); c.close_path(); fillstroke(c, DARK, INK, 4); c.new_path()
    c.restore()


def drowned(c, x, y, s, t, awake=0.0, sm=0.0):
    """Lying on his back, head left. (x, y) = feet end on the table top. sm: smoke out of his ears."""
    hx, hy = x - 212 * s, y - 34 * s; c.save(); c.translate(x, y - 20 * s); c.scale(s, s); c.move_to(-184, 0); c.line_to(-84, 0); c.move_to(-84, 0); c.line_to(0, -10); c.move_to(-84, 0); c.line_to(0, 8); c.move_to(-158, 0); c.line_to(-120, 26 if awake < 0.5 else -46); c.move_to(-158, 0); c.line_to(-128, 24 if awake < 0.5 else -50); stroke(c, INK, 5.5); c.restore()
    if sm > 0: [smoke(c, hx + d * 30 * s, hy - 6 * s, t, d * 0.55, -0.85, 6, 330 * sm, 0.85 * s / 2.6, 1, d) for d in (-1, 1)]
    c.save(); c.translate(hx, hy); c.scale(s, s); c.arc(0, 0, 28, 0, 7); fillstroke(c, (0.80, 0.90, 0.96) if awake < 0.5 else WHITE, INK, 5.5); c.arc(0, -4, 30, 1.0 * math.pi, 2.0 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 3.5); c.move_to(-20, -4); c.line_to(-52, -2); stroke(c, INK, 8); c.move_to(-20, -4); c.line_to(-50, -2); stroke(c, BLUE, 4)
    for d in (-1, 1):
        if awake < 0.5: [(c.move_to(d * 11 - 5, 4 - 5 * q), c.line_to(d * 11 + 5, 4 + 5 * q)) for q in (-1, 1)]; stroke(c, INK, 3)
        else: c.arc(d * 11, 3, 8.5, 0, 7); fillstroke(c, WHITE, INK, 2.8); c.arc(d * 11 + 2, 3, 3, 0, 7); c.set_source_rgb(*INK); c.fill()
    if awake < 0.5: c.arc(4, 18, 5, 0, math.pi); c.close_path(); fillstroke(c, (0.95, 0.5, 0.55), INK, 2.5)
    else: oval(c, 0, 18, 6, 8); c.set_source_rgb(*INK); c.fill()
    c.restore()


def bellows(c, x, y, s, k, r=0.0):
    """k 0 closed .. 1 open. Nozzle points left at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); a = 0.10 + 0.30 * k; c.move_to(0, 0); c.line_to(70, 0); stroke(c, INK, 26); c.move_to(0, 0); c.line_to(70, 0); stroke(c, GOLD, 13)
    c.move_to(66, 0); c.line_to(250 * math.cos(a), -250 * math.sin(a)); c.curve_to(290, -60 * k, 290, 60 * k, 250 * math.cos(a), 250 * math.sin(a)); c.close_path(); fillstroke(c, (0.50, 0.26, 0.22), INK, 9); [(c.move_to(66, 0), c.line_to(262, 250 * math.sin(a) * q), stroke(c, INK, 4)) for q in (-0.4, 0, 0.4)]
    for d in (-1, 1): c.save(); c.translate(60, 0); c.rotate(d * a); c.move_to(0, -14); c.curve_to(60, -60, 170, -64, 206, -16); c.line_to(300, -14); c.line_to(300, 14); c.line_to(206, 16); c.curve_to(170, 34, 60, 34, 0, 14); c.close_path(); fillstroke(c, WOODL, INK, 9); c.restore()
    c.restore()


def censor(c, x, y, s, k=1.0, r=-0.04):
    c.save(); c.translate(x, y); c.rotate(r); SC(c, s * k); rrect(c, -170, -72, 340, 144, 12); fillstroke(c, DARK, INK, 9); text(c, "CENSORED", 0, 20, 55, WHITE); c.restore()


def table(c, x0, x1, y):
    c.rectangle(x0, y, x1 - x0, 46); fillstroke(c, WOODL, INK, 12); [(c.rectangle(q, y + 46, 38, 1850 - y - 46), fillstroke(c, WOOD, INK, 10)) for q in (x0 + 34, x1 - 72)]


def skyline(c, t, y=1300):
    for i, (x, w_, h) in enumerate(((-20, 170, 260), (150, 130, 360), (280, 180, 230), (640, 160, 320), (800, 140, 220), (940, 170, 380))): c.rectangle(x, y - h, w_, h); fillstroke(c, (0.80, 0.76, 0.74) if i % 2 else (0.72, 0.66, 0.66), INK, 9); c.move_to(x - 14, y - h); c.line_to(x + w_ / 2, y - h - 80); c.line_to(x + w_ + 14, y - h); c.close_path(); fillstroke(c, (0.52, 0.40, 0.42), INK, 9); [(c.rectangle(x + 24 + 60 * j, y - h + 34, 32, 46), fillstroke(c, (1, 0.90, 0.56), INK, 6)) for j in range(int((w_ - 24) // 60))]
    c.rectangle(500, y - 190, 100, 190); fillstroke(c, STONE, INK, 9); c.arc(550, y - 190, 62, math.pi, 0); c.close_path(); fillstroke(c, (0.62, 0.74, 0.74), INK, 9)


def river(c, t, y=1300, y1=2300):
    c.rectangle(-60, y, 1200, y1 - y); fillstroke(c, RIVER, INK, 10); r = random.Random(4); [(c.move_to(X, Y), c.rel_curve_to(22, -20, 44, -20, 66, 0), stroke(c, (0.62, 0.82, 0.90), 9)) for X, Y in [((r.uniform(0, 1080) + 40 * t) % 1140 - 40, y + 40 + r.uniform(0, 1) * 480) for _ in range(12)]]


def kitbox(c, x, y, s, k=0.0, lab="RESCUE KIT"):
    """Wooden box on a post, door open k 0..1 shows the bellows."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-20, 0, 40, 330); fillstroke(c, WOOD, INK, 10); rrect(c, -190, -260, 380, 270, 14); fillstroke(c, WOODL, INK, 12); rrect(c, -166, -236, 332, 222, 8); fillstroke(c, (0.34, 0.20, 0.18), INK, 8)
    if k > 0.05: bellows(c, -130, -130, 0.72, 0.6, 0.0); c.move_to(-110, -46); c.curve_to(-40, -10, 40, -80, 130, -40); stroke(c, INK, 20); c.move_to(-110, -46); c.curve_to(-40, -10, 40, -80, 130, -40); stroke(c, (0.90, 0.86, 0.76), 9)
    w_ = 380 * (1 - k)
    if w_ > 12: rrect(c, -190, -260, w_, 270, 12); fillstroke(c, WOODL, INK, 12); (text(c, lab, 0, -110, 58, INK) if k < 0.1 else None)
    c.restore()


def coin(c, x, y, s, t):
    w_ = abs(math.cos(t)); c.save(); c.translate(x, y); c.scale(max(0.12, w_) * s, s); c.arc(0, 0, 46, 0, 7); fillstroke(c, GOLD, INK, 9); c.arc(0, 0, 30, 0, 7); stroke(c, (0.74, 0.54, 0.16), 6); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m, w = at(ck, HOOK, 0.52), at(ck, HOOK, 0.86); P = 0.55; k = 0.5 + 0.5 * math.cos((t - m) * 2 * math.pi / P) if t > m else 1; on = clamp((t - m) / 0.4); bg(c, (0.88, 0.92, 0.92), (0.62, 0.56, 0.52)); cam(c, z=1.02 + 0.05 * ease_inout((t - m) / 0.4), shake=kick(t, 0.03, 12) + kick(t, m, 18) + kick(t, w, 24), t=t); skyline(c, t, 1330); river(c, t, 1330, 1570); c.rectangle(-60, 1565, 1200, 800); fillstroke(c, STONE, INK, 11)
    geo(c, 905, 1800, 2.7, t, "deadpan", -1); drowned(c, 800, 1600, 2.6, t, 1.0 if t > w else 0.0, on); table(c, 60, 860, 1600); bellows(c, 700, 1535, 1.0, k, -0.10); censor(c, 610, 1520, 0.86, 1)
    [(c.move_to(150 + 90 * i, 1650), c.line_to(150 + 90 * i, 1690 + 60 * ((t * 1.3 + i * 0.37) % 1)), stroke(c, RIVER, 12)) for i in range(6)]; c.save(); c.translate(400, 1520); c.rotate(0.2 * math.sin(t * 9)); oval(c, 0, 0, 40, 22); fillstroke(c, (0.98, 0.62, 0.32), INK, 7); c.move_to(34, 0); c.line_to(62, -20); c.line_to(62, 20); c.close_path(); fillstroke(c, (0.98, 0.62, 0.32), INK, 7); c.arc(-18, -4, 4, 0, 7); c.set_source_rgb(*INK); c.fill(); c.restore()
    if t > w: speech(c, 520, 1010, "WHAT ARE YOU DOING?!", ease_back((t - w) / 0.22), (-250, 330), 62)
    elif t > m + 0.15: tag(c, "PUFF PUFF", 640, 1050, ease_back((t - m - 0.15) / 0.25), 90, INK, WHITE, 0.04)
    else: tag(c, "DROWNED, 1774", 540, 860, ease_back((t - 0.4) / 0.3) if t > 0.4 else 0, 80, INK, GOLD, -0.02)


def s_why(c, ck, lips, t):
    t0 = ck.scene_t[WHY][0]; m = at(ck, WHY, 0.62); bg(c, (0.93, 0.86, 0.74), (0.60, 0.44, 0.34)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); rrect(c, 340, 720, 660, 740, 16); fillstroke(c, (0.22, 0.36, 0.32), WOOD, 20); text(c, "THE THEORY", 670, 810, 76, WHITE); W_ = (0.92, 0.96, 0.90)
    character(c, "boy", 0, 0, 0.001); c.save(); c.translate(670, 1330); c.arc(0, -320, 62, 0, 7); stroke(c, W_, 12); c.move_to(0, -258); c.line_to(0, -90); c.move_to(0, -90); c.line_to(-60, 50); c.move_to(0, -90); c.line_to(60, 50); c.move_to(0, -210); c.line_to(-80, -130); c.move_to(0, -210); c.line_to(80, -130); stroke(c, W_, 12); c.restore()
    if t > t0 + 0.9: k = ease_back((t - t0 - 0.9) / 0.3); c.save(); c.translate(485, 1010); SC(c, k); text(c, "1. SMOKE", 0, 0, 44, GOLD); c.restore(); [smoke(c, 670, 1310 - 60 * j, t, 0, -1, 5, 230, 0.5, clamp((t - t0 - 1.1) / 0.4)) for j in (0,)]
    if t > m: k = ease_back((t - m) / 0.3); heart(c, 670, 1130, 0.9 + 0.25 * abs(math.sin(t * 8)), RED); c.save(); c.translate(880, 1010); SC(c, k); text(c, "2. ???", 0, 0, 56, GOLD); c.restore(); c.save(); c.translate(872, 1190); SC(c, k); text(c, "3. ALIVE!", 0, 0, 50, (0.60, 0.95, 0.65)); c.restore()
    geo(c, 185, 1810, 2.6, t, "point", 1); geo(c, 640, 1830, 1.9, t, "think", -1, (0.62, 0.28, 0.28)); geo(c, 900, 1830, 1.9, t + 1, "think" if t < m else "wave", -1, (0.30, 0.48, 0.42)); (speech(c, 780, 1590 - 180 + 60, "GENIUS!", 0, (0, 0)))


def s_kits(c, ck, lips, t):
    t0 = ck.scene_t[KITS][0]; m = at(ck, KITS, 0.62); k = ease_out((t - m) / 0.35); bg(c, SKYL, STONE); cam(c, z=1.03, shake=kick(t, m, 16), t=t); c.save(); skyline(c, t, 1240); river(c, t, 1240, 1500); c.restore(); bx = ((t - t0) * 60) % 1300 - 140; c.save(); c.translate(bx, 1390); c.rotate(0.03 * math.sin(t * 3)); c.move_to(-130, -20); c.line_to(130, -20); c.line_to(96, 40); c.line_to(-96, 40); c.close_path(); fillstroke(c, WOOD, INK, 10); c.restore(); character(c, "girl", bx, 1385, 0.9, "wave", t)
    c.rectangle(-60, 1490, 1200, 900); fillstroke(c, STONE, INK, 11); [(kitbox(c, x, 1480 + 0 * i, 0.42, 0, "KIT")) for i, x in enumerate((130, 950))]; kitbox(c, 540, 1560, 1.45, k); tag(c, "RIVER THAMES", 300, 1180, ease_back((t - t0 - 0.2) / 0.3) if t0 + 0.2 < t < m else 0, 60, WHITE, RIVER2, -0.03); (burst(c, 540, 1380, (t - m - 0.2) / 0.4, 330, 480, 16, GOLD, 14))
    if t > m + 0.3: q = ease_back((t - m - 0.3) / 0.25); tag(c, "BELLOWS", 330, 1010, q, 70, WHITE, RED, -0.04); tag(c, "TUBE", 830, 1650, q, 70, WHITE, RED, 0.04)


def s_defib(c, ck, lips, t):
    t0 = ck.scene_t[DEFIB][0]; m = at(ck, DEFIB, 0.52); bg(c, (0.96, 0.94, 0.90), (0.80, 0.76, 0.72)); cam(c, z=1.03, shake=kick(t, m, 24), t=t); c.move_to(540, 660); c.line_to(540, 1900); stroke(c, INK, 10); k = ease_back((t - t0 - 0.1) / 0.3)
    c.save(); c.translate(275, 1130); SC(c, max(k, 0.01)); rrect(c, -190, -230, 380, 460, 40); fillstroke(c, (0.26, 0.70, 0.44), INK, 14); heart(c, 0, -50, 1.5, WHITE); c.move_to(16, -120); c.line_to(-30, -40); c.line_to(6, -40); c.line_to(-14, 30); c.line_to(40, -62); c.line_to(4, -62); c.close_path(); fillstroke(c, GOLD, INK, 6); text(c, "AED", 0, 170, 110, WHITE); c.restore(); text(c, "TODAY", 275, 800, 92, INK)
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(808, 1130); SC(c, k); rrect(c, -190, -230, 380, 460, 40); fillstroke(c, WOODL, INK, 14); c.save(); c.translate(0, -50); [(c.arc(d * 48, 0, 66, 0, 7), fillstroke(c, PINK, INK, 11)) for d in (-1, 1)]; c.rectangle(-46, -52, 92, 104); c.set_source_rgb(*PINK); c.fill(); c.move_to(0, -30); c.line_to(0, 60); stroke(c, INK, 9); c.restore(); text(c, "PUFF", 0, 170, 110, INK); c.restore(); smoke(c, 808, 1000, t, 0.5, -1, 6, 150, 0.6); text(c, "1774", 808, 800, 92, RED)
    character(c, "boy", 275, 1820, 1.7, "wave", t); (geo(c, 808, 1820, 1.7, t, "wave", -1) if t > m else None)


def s_cash(c, ck, lips, t):
    t0 = ck.scene_t[CASH][0]; p, m = at(ck, CASH, 0.30), at(ck, CASH, 0.68); bg(c, (0.90, 0.94, 0.86), STONE); cam(c, z=1.03, shake=kick(t, p, 16) + kick(t, m, 18), t=t); q = ease_inout((t - m + 0.1) / 0.35)
    c.save(); c.translate(-1150 * q, 0); rrect(c, 120, 720, 840, 260, 24); fillstroke(c, PAPER, INK, 12); text(c, "REWARD", 540, 820, 96, RED); text(c, "4 GUINEAS", 540, 930, 92, INK); geo(c, 300, 1810, 2.5, t, "wave", 1); geo(c, 790, 1810, 2.5, t, "point", -1, (0.62, 0.28, 0.28)); [(coin(c, 540 + 120 * math.sin(i * 2.1), 1080 + ((t - p) * 900 + 150 * i) % 620, 1.0, t * 7 + i) if t > p else None) for i in range(6)]; c.restore()
    if q > 0:
        c.save(); c.translate(1150 * (1 - q), 0); river(c, t, 1500, 2300); c.rectangle(-60, 1480, 1200, 40); fillstroke(c, WOODL, INK, 10); u = t - m; geo(c, 270, 1490, 1.9, t, "wave", 1, (0.62, 0.28, 0.28)); j = 40 * abs(math.sin(t * 5)); character(c, "boy", 700, 1960 - j * 0.6, 2.2, "wave", t, -1, True); c.rectangle(520, 1720, 380, 500); c.set_source_rgb(*RIVER); c.fill(); [(c.move_to(560 + 110 * i, 1724), c.rel_curve_to(22, -20, 44, -20, 66, 0), stroke(c, WHITE, 9)) for i in range(3)]; tag(c, "OH NO. HELP. AGAIN.", 700, 1330, ease_back((u - 0.35) / 0.25) if u > 0.35 else 0, 62, INK, WHITE, 0.03); tag(c, "3RD TIME TODAY", 540, 830, ease_back((u - 0.75) / 0.25) if u > 0.75 else 0, 88, WHITE, RED, -0.03); c.restore()


def s_mouth(c, ck, lips, t):
    t0 = ck.scene_t[MOUTH][0]; m = at(ck, MOUTH, 0.66); bg(c, (0.94, 0.88, 0.92), (0.66, 0.54, 0.60)); cam(c, z=1.03 + 0.08 * ease_inout((t - m) / 0.4), shake=kick(t, m, 24), t=t); drowned(c, 620, 1600, 2.2, t, 0, clamp((t - t0 - 0.8) / 0.4) * (t < m)); table(c, 40, 680, 1600); g = clamp((t - m) / 0.8)
    c.arc(850, 1330, 150, 0, 7); fillstroke(c, (1 - 0.42 * g, 1 - 0.10 * g, 1 - 0.40 * g), INK, 14); c.move_to(850, 1480); c.line_to(870, 1820); stroke(c, INK, 18); c.move_to(700, 1290); c.curve_to(760, 1130, 940, 1130, 1000, 1290); c.curve_to(1010, 1200, 900, 1220, 850, 1200); c.curve_to(800, 1220, 690, 1200, 700, 1290); c.close_path(); fillstroke(c, DARK, INK, 11); [(c.arc(850 + d * 152, 1320 + 44 * i, 27, 0, 7), fillstroke(c, WHITE, INK, 9)) for d in (-1, 1) for i in range(3)]
    for d in (-1, 1):
        ex = 846 + d * 50
        if t < m: c.arc(ex, 1318, 15, 0, 7); c.set_source_rgb(*INK); c.fill(); (oval(c, 850 + d * 84, 1388, 34, 28), c.set_source_rgba(*PINK, 0.8), c.fill())
        else: c.arc(ex, 1310, 34, 0, 7); fillstroke(c, WHITE, INK, 9); c.arc(ex, 1312, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.move_to(790, 1410); c.curve_to(700, 1450, 640, 1480, 580, 1530); stroke(c, INK, 32); c.move_to(790, 1410); c.curve_to(700, 1450, 640, 1480, 580, 1530); stroke(c, (0.96, 0.92, 0.84), 17); censor(c, 480, 1520, 0.80)
    v = (t * 1.6) % 1
    if t < m: tag(c, "BLOW...", 560, 1000, ease_back((t - t0 - 0.5) / 0.3) if t > t0 + 0.5 else 0, 92, INK, WHITE, -0.04)
    else: [(c.arc(600 + 200 * ((v + i / 3) % 1), 1520 - 100 * ((v + i / 3) % 1), 13, 0, 7), fillstroke(c, (0.52, 0.72, 0.36), INK, 5)) for i in range(3)]; tag(c, "NEVER INHALE", 540, 860, ease_back((t - m) / 0.25), 104, WHITE, RED, 0.03); smoke(c, 720, 1230, t, -0.5, -1, 5, 200, 0.6, g); smoke(c, 980, 1230, t, 0.4, -1, 5, 200, 0.6, g, 2)


def s_poison(c, ck, lips, t):
    t0 = ck.scene_t[POISON][0]; m, p = at(ck, POISON, 0.58), at(ck, POISON, 0.86); bg(c, (0.84, 0.88, 0.96), (0.62, 0.66, 0.78)); cam(c, z=1.03, shake=kick(t, m, 20) + kick(t, p, 28), t=t); geo(c, 220, 1810, 2.6, t, "point", 1, (0.30, 0.34, 0.46)); c.rectangle(430, 1560, 580, 46); fillstroke(c, WOODL, INK, 12); [(c.rectangle(x, 1606, 34, 220), fillstroke(c, WOOD, INK, 10)) for x in (470, 936)]
    c.save(); c.translate(720, 1556); c.scale(1.35, 1.35); c.move_to(-44, -290); c.line_to(44, -290); c.line_to(44, -200); c.curve_to(150, -160, 150, 0, 110, 0); c.line_to(-110, 0); c.curve_to(-150, 0, -150, -160, -44, -200); c.close_path(); fillstroke(c, (0.90, 0.96, 1.0), INK, 10); c.move_to(-118, -90); c.line_to(118, -90); c.curve_to(136, -40, 124, -6, 106, -6); c.line_to(-106, -6); c.curve_to(-124, -6, -136, -40, -118, -90); c.close_path(); c.set_source_rgb(*((0.66, 0.46, 0.22) if t < m else (0.52, 0.78, 0.36))); c.fill(); rrect(c, -36, -328, 72, 44, 8); fillstroke(c, WOODL, INK, 8); rrect(c, -92, -146, 184, 76, 8); fillstroke(c, PAPER, INK, 7); text(c, "NICOTINE", 0, -96, 33, INK); c.restore()
    tag(c, "1811", 720, 830, ease_back((t - t0 - 0.15) / 0.3) if t0 + 0.15 < t else 0, 110, INK, GOLD, -0.02)
    if t > m: k = ease_back((t - m) / 0.28); c.save(); c.translate(930, 1200); c.rotate(0.10); SC(c, k); c.move_to(0, -120); c.line_to(120, 90); c.line_to(-120, 90); c.close_path(); fillstroke(c, GOLD, INK, 13); text(c, "!", 0, 70, 150, INK); c.restore(); heart(c, 470, 1300, 1.2 + 0.1 * math.sin(t * 20), RED); text(c, "x_x", 470, 1310, 62, WHITE)
    slam(c, "PARTY OVER", 540, 1040, 130, t, p, -0.05)


def s_now(c, ck, lips, t):
    t0 = ck.scene_t[NOW][0]; a, b, d_ = at(ck, NOW, 0.22), at(ck, NOW, 0.48), at(ck, NOW, 0.78); bg(c, (0.80, 0.93, 0.92), (0.58, 0.77, 0.77)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, b, 12) + kick(t, d_, 20), t=t); character(c, "doc", 215, 1810, 2.7, "point", t, 1, t % 3 < 0.1, lips.level(t))
    for T_, y, n, lab, col in ((a, 850, "1", "CALL FOR HELP", BLUE), (b, 1070, "2", "START CPR", GREEN)):
        if t > T_: k = ease_back((t - T_) / 0.25); c.save(); c.translate(640, y); SC(c, k); rrect(c, -340, -86, 680, 172, 26); fillstroke(c, WHITE, INK, 12); c.arc(-250, 0, 58, 0, 7); fillstroke(c, col, INK, 9); text(c, n, -250, 28, 80, WHITE); text(c, lab, 72, 24, 60, INK); c.restore()
    k = ease_back((t - d_) / 0.28) if t > d_ else 0
    c.save(); c.translate(720, 1440); c.move_to(-170, 60); c.curve_to(-60, 90, 40, 60, 160, -50); stroke(c, INK, 40); c.move_to(-170, 60); c.curve_to(-60, 90, 40, 60, 160, -50); stroke(c, (0.96, 0.92, 0.84), 22); c.move_to(-230, -30); c.line_to(-120, -30); c.curve_to(-120, 110, -230, 110, -230, -30); c.close_path(); fillstroke(c, WOODL, INK, 11); c.restore(); (smoke(c, 545, 1400, t, 0, -1, 5, 180, 0.6) if t < d_ else None)
    if k > 0: c.save(); c.translate(690, 1450); SC(c, k); c.arc(0, 0, 210, 0, 7); c.move_to(-148, -148); c.line_to(148, 148); c.set_source_rgb(*INK); c.set_line_width(54); c.stroke(); c.arc(0, 0, 210, 0, 7); c.new_sub_path(); c.move_to(-148, -148); c.line_to(148, 148); c.set_source_rgb(*RED); c.set_line_width(34); c.stroke(); c.restore(); tag(c, "NO PIPE NEEDED", 660, 1745, k, 76, WHITE, RED, -0.03)


DRAW = [s_hook, s_why, s_kits, s_defib, s_cash, s_mouth, s_poison, s_now]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"drips": 1.2, "puffs": 1.8, "wakeup": 0.5, "chalk": 0.8, "dingh": 0.5, "gulls": 1.2, "creakb": 0.45, "beepa": 0.4, "poofb": 0.45, "coins": 1.1, "splashy": 0.7, "blow": 1.0, "cough": 0.8, "bubbles": 0.9, "scratch": 0.6, "tick1": 0.2, "nope": 0.45}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "drips"), (A(HOOK, 0.52), "puffs"), (A(HOOK, 0.86), "wakeup"), (S(WHY) + 0.3, "chalk"), (A(WHY, 0.62), "dingh"), (S(KITS) + 0.15, "gulls"), (A(KITS, 0.62), "creakb"), (S(DEFIB) + 0.15, "beepa"), (A(DEFIB, 0.52), "poofb"), (A(CASH, 0.30), "coins"), (A(CASH, 0.68) + 0.2, "splashy"), (S(MOUTH) + 0.6, "blow"), (A(MOUTH, 0.66), "cough"), (A(POISON, 0.58), "bubbles"), (A(POISON, 0.86), "scratch"), (A(NOW, 0.22), "tick1"), (A(NOW, 0.48), "tick1"), (A(NOW, 0.78), "nope")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "drips": q = t % 0.4; return 0.10 * S(900 + 2600 * q) * np.exp(-q * 30)
    if kind == "puffs": q = (t % 0.55) / 0.55; return 0.10 * lo(9) * np.sin(np.pi * q) ** 2 * 1.6 + 0.04 * S(150 + 60 * q) * np.sin(np.pi * q) ** 2
    if kind == "wakeup": return 0.11 * S(350 + 1300 * t / d) * fade
    if kind == "chalk": return 0.08 * (nz - lo(4)) * (np.sin(2 * np.pi * 7 * t) > 0) * fade * 0.8
    if kind == "dingh": return 0.08 * (S(1175) + 0.5 * S(1760)) * np.exp(-t * 7)
    if kind == "gulls": return 0.05 * S(1500 + 500 * np.sin(2 * np.pi * 2.5 * t)) * ((t % 0.5) < 0.25) * fade
    if kind == "creakb": return 0.05 * np.sign(S(60 + 110 * t / d)) * fade + 0.05 * S(320 + 500 * t) * fade
    if kind == "beepa": return 0.06 * S(1000) * ((t < 0.12) | (t > 0.22))
    if kind == "poofb": return 0.14 * lo(7) * np.exp(-t * 9) * 1.5 + 0.10 * S(200 - 120 * t / d) * np.exp(-t * 8)
    if kind == "coins": q = t % 0.13; return 0.05 * (S(3100) + S(4170)) * np.exp(-q * 40) * fade
    if kind == "splashy": return 0.13 * (nz - lo(3)) * np.exp(-t * 6) * 0.8 + 0.07 * lo(12) * np.exp(-t * 4)
    if kind == "blow": return 0.11 * lo(10) * fade * 2
    if kind == "cough": q = t % 0.27; return 0.16 * lo(5) * np.exp(-q * 22) + 0.08 * S(210 - 200 * q) * np.exp(-q * 20)
    if kind == "bubbles": q = t % 0.12; return 0.10 * S(400 + 2200 * q) * np.exp(-q * 26) * fade
    if kind == "scratch": return 0.09 * (nz - lo(3)) * np.abs(S(6)) * fade + 0.07 * S(900 - 1200 * t) * fade
    if kind == "tick1": return 0.12 * S(700 + 1400 * t) * np.exp(-t * 24)
    return 0.08 * np.sign(S(160)) * 0.6 * ((t < 0.16) | (t > 0.23)) * np.exp(-t * 2)
