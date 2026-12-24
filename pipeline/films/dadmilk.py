"""154 "Men can make milk": hand-animated Reel. Dad's milk factory has been closed for years, nobody ever phones it, and a cow is judging him."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.guest import baby
from films.space import oval, heart, hearts
from films.twodads import dad

# beats (briefs/154_men_can_make_milk.json)
CAN, PARTS, SIGNAL, SPIKE, BABIES, BATS, DOCTOR, DIAPER = range(8)
SHOTS = [CAN, PARTS, SIGNAL, SPIKE, BABIES, BATS, DOCTOR, DIAPER]
NIGHTW, NIGHTF, MILK, STEEL, STEELD, BRICK, JUNG, JUNGF, BAT, BATD = (0.56, 0.60, 0.84), (0.42, 0.44, 0.66), (0.98, 0.98, 1.0), (0.78, 0.83, 0.90), (0.56, 0.62, 0.72), (0.94, 0.80, 0.70), (0.62, 0.84, 0.66), (0.38, 0.62, 0.44), (0.62, 0.46, 0.38), (0.44, 0.30, 0.26)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ cast
def cow(c, x, y, s, t, mood="deadpan", face=1, look=0.0, bell=True):
    """Head and shoulders of a cow. (x, y) = bottom centre."""
    c.save(); c.translate(x, y); c.scale(s * face, s); b = 3 * math.sin(t * 2.1); c.move_to(-150, 0); c.curve_to(-150, -130, -90, -170, 0, -170); c.curve_to(90, -170, 150, -130, 150, 0); c.close_path(); fillstroke(c, WHITE, INK, 11); oval(c, -86, -60, 42, 50, 0.4); c.set_source_rgb(0.16, 0.16, 0.20); c.fill(); c.translate(0, b)
    for d in (-1, 1): c.save(); c.translate(d * 104, -286); c.rotate(d * (0.35 + 0.10 * math.sin(t * 3 + d))); oval(c, d * 34, 0, 54, 26); fillstroke(c, WHITE if d > 0 else (0.16, 0.16, 0.20), INK, 9); oval(c, d * 36, 2, 30, 12); c.set_source_rgb(*PINK); c.fill(); c.restore(); c.move_to(d * 52, -350); c.curve_to(d * 66, -400, d * 92, -404, d * 96, -432); c.curve_to(d * 116, -384, d * 104, -352, d * 82, -330); c.close_path(); fillstroke(c, (0.96, 0.90, 0.76), INK, 8)
    c.move_to(-100, -300); c.curve_to(-96, -380, 96, -380, 100, -300); c.curve_to(100, -230, 74, -190, 78, -150); c.line_to(-78, -150); c.curve_to(-74, -190, -100, -230, -100, -300); c.close_path(); fillstroke(c, WHITE, INK, 11); oval(c, 50, -300, 42, 48); c.set_source_rgb(0.16, 0.16, 0.20); c.fill()
    oval(c, 0, -140, 98, 58); fillstroke(c, (1.0, 0.76, 0.78), INK, 10); [(oval(c, d * 36, -154, 12, 16), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; ch = 8 * math.sin(t * 5) * (mood == "deadpan"); c.move_to(-46 + ch, -112); c.curve_to(-20, -104, 20, -104, 46 + ch, -112); stroke(c, INK, 7)
    for d in (-1, 1):
        c.arc(d * 46, -282, 27, 0, 7); fillstroke(c, WHITE, INK, 7); c.arc(d * 46 + 9 * look, -280, 9 if mood == "shock" else 13, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "deadpan": c.rectangle(d * 46 - 30, -314, 60, 24); c.set_source_rgb(*(WHITE if d < 0 else (0.16, 0.16, 0.20))); c.fill(); c.move_to(d * 46 - 28, -290); c.line_to(d * 46 + 28, -290); stroke(c, INK, 8)
    if bell: c.move_to(-90, -96); c.curve_to(-40, -56, 40, -56, 90, -96); stroke(c, RED, 17); c.move_to(-28, -30); c.curve_to(-26, -78, 26, -78, 28, -30); c.close_path(); fillstroke(c, GOLD, INK, 8); c.arc(0, -24, 9, 0, 7); fillstroke(c, GOLD, INK, 6)
    c.restore()


def bottle(c, x, y, s, r=0.0, k=0.8):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -46, -150, 92, 150, 24); fillstroke(c, (0.90, 0.96, 1.0), INK, 9); c.save(); rrect(c, -41, -145, 82, 140, 20); c.clip(); c.rectangle(-50, -150 * k, 100, 160); c.set_source_rgb(*MILK); c.fill(); c.restore(); rrect(c, -46, -150, 92, 150, 24); stroke(c, INK, 9); rrect(c, -50, -178, 100, 34, 10); fillstroke(c, BLUE, INK, 8); c.move_to(-26, -178); c.curve_to(-26, -212, -14, -212, 0, -232); c.curve_to(14, -212, 26, -212, 26, -178); c.close_path(); fillstroke(c, (0.96, 0.80, 0.60), INK, 8); c.restore()


def factory(c, t, on, y0=1000):
    """Dad's milk plant: tanks, pipes, sleeping cells. on 0..1."""
    for y, x0, x1 in ((y0, 90, 990), (y0 + 210, 90, 990)): c.move_to(x0, y); c.line_to(x1, y); stroke(c, INK, 50); c.move_to(x0, y); c.line_to(x1, y); stroke(c, MILK if on > 0.5 else STEEL, 28)
    for x in (200, 540, 880):
        c.move_to(x, y0); c.line_to(x, y0 + 420); stroke(c, INK, 50); c.move_to(x, y0); c.line_to(x, y0 + 420); stroke(c, MILK if on > 0.5 else STEEL, 28)
        for y in (y0, y0 + 210): c.save(); c.translate(x, y); c.rotate(t * 2.5 * on); c.arc(0, 0, 52, 0, 7); fillstroke(c, RED if on < 0.5 else (0.30, 0.74, 0.46), INK, 10); [(c.move_to(-34 * math.cos(a), -34 * math.sin(a)), c.line_to(34 * math.cos(a), 34 * math.sin(a))) for a in (0.4, 0.4 + math.pi / 2)]; stroke(c, WHITE, 10); c.restore()
    for i, x in enumerate((370, 710)):
        for j, y in enumerate((y0 + 105, y0 + 330)):
            q = 6 * math.sin(t * 7 + i + j) * on; c.arc(x, y + q, 64, 0, 7); fillstroke(c, (1.0, 0.86, 0.74), INK, 9)
            for d in (-1, 1): (c.arc(x + d * 23, y - 6 + q, 11, 0.1 * math.pi, 0.9 * math.pi), stroke(c, INK, 6)) if on < 0.5 else (c.arc(x + d * 23, y - 6 + q, 8, 0, 7), c.set_source_rgb(*INK), c.fill())
            c.arc(x, y + 20 + q, 14, 0.1 * math.pi, 0.9 * math.pi) if on > 0.5 else (c.move_to(x - 9, y + 26), c.line_to(x + 9, y + 26)); stroke(c, INK, 6)
            if on < 0.5: v = (t * 0.45 + 0.3 * i + 0.2 * j) % 1; text(c, "Z", x + 62 + 30 * v, y - 44 - 60 * v, 34 + 26 * v, (0.34, 0.44, 0.66))


def phone(c, x, y, s, t, ring=0.0, web=True):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-150, 0); c.curve_to(-140, -110, -90, -150, 0, -150); c.curve_to(90, -150, 140, -110, 150, 0); c.close_path(); fillstroke(c, RED, INK, 12); c.arc(0, -66, 52, 0, 7); fillstroke(c, WHITE, INK, 9); [(c.arc(34 * math.cos(a), -66 + 34 * math.sin(a), 8, 0, 7), c.set_source_rgb(*INK), c.fill()) for a in [i * math.pi / 4 for i in range(8)]]
    c.save(); c.translate(0, -178 - 26 * ring * abs(math.sin(t * 22))); c.rotate(0.16 * ring * math.sin(t * 44)); c.move_to(-130, 22); c.curve_to(-120, -44, 120, -44, 130, 22); stroke(c, INK, 56); c.move_to(-130, 22); c.curve_to(-120, -44, 120, -44, 130, 22); stroke(c, RED, 34); c.restore()
    if ring > 0.1: [(c.move_to(d * (200 + 30 * i), -240 - 20 * i), c.curve_to(d * (240 + 34 * i), -190, d * (240 + 34 * i), -130, d * (200 + 30 * i), -80 + 20 * i)) for d in (-1, 1) for i in range(2)]; stroke(c, GOLD, 15)
    if web:
        for a in range(6): c.move_to(-196, -270); c.line_to(-196 + 230 * math.cos(a * 0.3), -270 + 230 * math.sin(a * 0.3))
        for r in (70, 130, 190): c.new_sub_path(); c.arc(-196, -270, r, 0, 1.5)
        c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(6); c.stroke()
    c.restore()


def bat(c, x, y, s, t, seed=0, open_=0.0, mood="happy", carton=True):
    """Hanging upside down from (x, y)."""
    c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(t * 1.8 + seed)); c.scale(s, s); [(c.move_to(d * 18, 0), c.line_to(d * 20, 52)) for d in (-1, 1)]; stroke(c, INK, 11); w = 60 + 110 * open_ + 10 * math.sin(t * 4 + seed)
    for d in (-1, 1): c.move_to(d * 40, 70); c.curve_to(d * (60 + w), 50, d * (70 + w), 130, d * (56 + w), 210); c.curve_to(d * (40 + w * 0.6), 180, d * (30 + w * 0.5), 214, d * (30 + w * 0.3), 224); c.curve_to(d * 50, 190, d * 46, 190, d * 40, 180); c.close_path(); fillstroke(c, BATD, INK, 9)
    oval(c, 0, 120, 60, 78); fillstroke(c, BAT, INK, 10); [(c.move_to(d * 58, 268), c.line_to(d * 74, 330), c.line_to(d * 22, 298), c.close_path()) for d in (-1, 1)]; fillstroke(c, BAT, INK, 9); oval(c, 0, 232, 68, 58); fillstroke(c, BAT, INK, 10)
    for d in (-1, 1): c.arc(d * 26, 246, 18, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(d * 26, 248, 9 if mood == "happy" else 6, 0, 7); c.set_source_rgb(*INK); c.fill(); oval(c, d * 46, 222, 11, 8); c.set_source_rgba(*PINK, 0.7); c.fill()
    c.arc(0, 214, 16, 1.1 * math.pi, 1.9 * math.pi) if mood == "happy" else c.arc(0, 206, 9, 0, 7); stroke(c, INK, 6)
    if carton: c.save(); c.translate(0, 132); c.rectangle(-32, -28, 64, 62); fillstroke(c, WHITE, INK, 7); c.move_to(-32, -28); c.line_to(0, -54); c.line_to(32, -28); c.close_path(); fillstroke(c, BLUE, INK, 7); text(c, "MILK", 0, 16, 23, INK); c.restore()
    c.restore()


def drips(c, x, y, t, n=3, h=70, seed=0.0):
    for i in range(n): v = (t * 1.1 + i / n + seed) % 1; oval(c, x + 7 * math.sin(i * 3), y + h * v * v, 8 * (1 - 0.3 * v), 13 * (1 - 0.3 * v)); fillstroke(c, MILK, INK, 4)


# ------------------------------------------------------------------ shots
def s_can(c, ck, lips, t):
    d0, d1 = ck.times[CAN]; m = d0 + (d1 - d0) * 0.42; bg(c, NIGHTW, NIGHTF); cam(c, z=1.02 + 0.04 * clamp(t / 3) + 0.02 * (t > m), shake=kick(t, 0.03, 12) + kick(t, m, 24), t=t); rrect(c, 60, 700, 330, 140, 22); fillstroke(c, (0.10, 0.10, 0.16), INK, 12); text(c, "3:00 AM", 225, 798, 76, (1.0, 0.42, 0.36))
    rrect(c, 640, 760, 350, 420, 18); fillstroke(c, (0.18, 0.20, 0.40), INK, 14); c.save(); rrect(c, 648, 768, 334, 404, 12); c.clip(); c.arc(720, 850, 36, 0, 7); c.set_source_rgb(1, 0.95, 0.74); c.fill(); cow(c, 830, 1290, 0.80, t, "deadpan" if t < m else "shock", 1, -0.9); c.restore(); c.move_to(815, 760); c.line_to(815, 860); stroke(c, INK, 9) if False else c.new_path()
    dad(c, 330, 1810, 2.75, t, 0, "deadpan" if t < m else "shocked"); baby(c, 760, 1810, 1.45, t, "angry" if t < m else "shock", 0, "up")
    if t < m: speech(c, 780, 1330, "WAAAH!", 1 + 0.05 * math.sin(t * 20), (-10, 90), 70)
    else: bottle(c, 560, 1500 - 20 * abs(math.sin(t * 6)), 1.35 * ease_back((t - m) / 0.3), 0.08 * math.sin(t * 4)); tag(c, "YES, REALLY", 345, 960, ease_back((t - m - 0.35) / 0.25) if t > m + 0.35 else 0, 70, WHITE, RED, -0.04)


def s_parts(c, ck, lips, t):
    d0, d1 = ck.times[PARTS]; T = (d0 + (d1 - d0) * 0.30, d0 + (d1 - d0) * 0.78); t0 = ck.scene_t[SHOTS.index(PARTS)][0]; bg(c, BRICK, BRICK, False); cam(c, z=1.03, shake=sum(kick(t, x, 12, 0.2) for x in T), t=t); factory(c, t, 0, 1180); rrect(c, 170, 700, 740, 120, 20); fillstroke(c, (0.14, 0.14, 0.20), INK, 12); text(c, "DAD MILK FACTORY", 540, 786, 72, GOLD)
    for T_, x, lab in ((T[0], 300, "NIPPLES"), (T[1], 770, "DUCTS")):
        if t > T_: k = ease_back((t - T_) / 0.25); c.save(); c.translate(x, 950); SC(c, k); rrect(c, -215, -72, 430, 144, 22); fillstroke(c, WHITE, INK, 11); text(c, lab, 42, 25, 66, INK); c.move_to(-180, 2); c.line_to(-156, 30); c.line_to(-112, -34); stroke(c, (0.20, 0.66, 0.34), 19); c.restore()
    c.save(); c.translate(540, 1745); c.rotate(-0.03); rrect(c, -210, -62, 420, 124, 14); fillstroke(c, RED, INK, 11); text(c, "CLOSED", 0, 30, 88, WHITE); c.restore() if t > t0 else None


def s_signal(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SIGNAL)][0]; d0, d1 = ck.times[SIGNAL]; m = d0 + (d1 - d0) * 0.60; bg(c, (0.84, 0.88, 0.96), (0.64, 0.70, 0.82)); cam(c, z=1.03 + 0.06 * ease_inout((t - m) / 0.5), shake=kick(t, m, 14), t=t); c.rectangle(230, 1560, 620, 56); fillstroke(c, (0.66, 0.46, 0.30), INK, 12); [c.rectangle(x, 1616, 46, 240) or fillstroke(c, (0.52, 0.34, 0.22), INK, 10) for x in (270, 764)]; phone(c, 540, 1556, 1.45, t, 0, True); fx = 900 - 120 * math.sin(t * 0.8); c.move_to(860, 700); c.line_to(860, 1130 + 14 * math.sin(t * 2)); stroke(c, WHITE, 5); oval(c, 860, 1150 + 14 * math.sin(t * 2), 26, 22); fillstroke(c, INK, INK, 4); [(c.move_to(860, 1150), c.line_to(860 + d * 46, 1130 + 18 * q)) for d in (-1, 1) for q in range(3)]; stroke(c, INK, 5); [(c.arc(860 + d * 9, 1146 + 14 * math.sin(t * 2), 5, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for d in (-1, 1)]
    tag(c, "NO CALLS SINCE BIRTH", 520, 830, ease_back((t - t0 - 0.35) / 0.3) if t0 + 0.35 < t < m else 0, 62, INK, WHITE, -0.03); tag(c, "PROLACTIN", 520, 850, ease_back((t - m) / 0.25) if t > m else 0, 124, WHITE, (0.48, 0.36, 0.76), -0.03); tag(c, "THE MILK HORMONE", 540, 1010, ease_back((t - m - 0.3) / 0.25) if t > m + 0.3 else 0, 60, INK, WHITE, 0.02)


def s_spike(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(SPIKE)][0]; d0, d1 = ck.times[SPIKE]; a = d0 + (d1 - d0) * 0.22; m = d0 + (d1 - d0) * 0.72; bg(c, (0.99, 0.90, 0.72), (0.86, 0.70, 0.50)); cam(c, z=1.03, shake=4 * (a < t < a + 0.7) + kick(t, m, 18), t=t)
    if t < a + 0.9: phone(c, 540, 1560, 1.6, t, 1 if t > a else 0, False); tag(c, "RING RING!", 540, 900, ease_back((t - a) / 0.25) if t > a else 0, 120, WHITE, RED, -0.04); c.rectangle(200, 1564, 680, 56); fillstroke(c, (0.66, 0.46, 0.30), INK, 12); return
    c.rectangle(80, 1590, 920, 56); fillstroke(c, (0.66, 0.46, 0.30), INK, 12); [c.rectangle(x, 1646, 40, 240) or fillstroke(c, (0.52, 0.34, 0.22), INK, 10) for x in (130, 910)]; dad(c, 420, 1880 - 60, 2.75, t, 1, "deadpan" if t < m else "shocked"); c.rectangle(80, 1590, 920, 56); fillstroke(c, (0.66, 0.46, 0.30), INK, 12)
    c.save(); c.translate(660, 1590); c.move_to(-120, -90); c.curve_to(-110, 0, -60, 0, -50, 0); c.line_to(50, 0); c.curve_to(60, 0, 110, 0, 120, -90); c.close_path(); fillstroke(c, WHITE, INK, 11); c.save(); c.scale(1, 0.2); c.arc(0, -450, 120, 0, 7); c.restore(); fillstroke(c, (0.96, 0.64, 0.34), INK, 9); [(c.move_to(q, -130 - 8 * math.sin(t * 3 + q)), c.curve_to(q + 18, -160, q - 18, -184, q, -214)) for q in (-36, 36)]; c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(11); c.stroke(); c.restore()
    if t > m: [drips(c, 420 + d * 26, 1410, t, 3, 90, 0.3 * (d > 0)) for d in (-1, 1)]; tag(c, "WAIT, WHAT?", 620, 940, ease_back((t - m) / 0.25), 96, WHITE, RED, -0.04)
    tag(c, "EATING AGAIN", 775, 1190, 1 if t < m else 0, 56, INK, WHITE, 0.03)


def s_babies(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(BABIES)][0]; d0, d1 = ck.times[BABIES]; h = d0 + (d1 - d0) * 0.40; e = d0 + (d1 - d0) * 0.80; bg(c, (0.84, 0.94, 1.0), (0.84, 0.94, 1.0), False); cam(c, z=1.03 + 0.05 * ease_inout((t - e) / 0.4), y=CY + 40, shake=kick(t, h, 14) + kick(t, e, 14), t=t)
    for i in range(20):
        x, y = 150 + 195 * (i % 5), 1170 + 205 * (i // 5); one = i == 12; k = ease_back((t - t0 - 0.03 * i) / 0.25) if t > t0 + 0.03 * i else 0
        if k < 0.03: continue
        baby(c, x, y, 0.60 * k * (1 + 0.16 * one * (t > h)), t + i, ("shock" if t < e else "smug") if one and t > h else "sleep" if False else "bliss", 0, "hips" if one else "up")
        if one and t > h: [drips(c, x + d * 12, y - 66, t, 2, 44, 0.3 * (d > 0)) for d in (-1, 1)]; c.arc(x, y - 78, 128, 0, 7); c.set_dash([26, 18], -t * 60); stroke(c, RED, 11); c.set_dash([])
    p = 1 + 0.5 * math.exp(-max(0, t - h) * 8) * (t > h); c.save(); c.translate(540, 780); c.scale(p, p); rrect(c, -330, -90, 660, 180, 26); fillstroke(c, WHITE, INK, 12); text(c, "1 IN 20" if t > h else "NEWBORNS", 0, 36, 98, RED if t > h else INK); c.restore(); tag(c, "BOYS TOO", 540, 950, ease_back((t - e) / 0.25) if t > e else 0, 76, WHITE, BLUE, 0.03)


def s_bats(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(BATS)][0]; d0, d1 = ck.times[BATS]; m = d0 + (d1 - d0) * 0.66; bg(c, JUNG, JUNGF); cam(c, z=1.03, shake=kick(t, m, 20), t=t)
    for i in range(5): c.save(); c.translate(60 + 250 * i, 1560); c.rotate(0.10 * math.sin(t + i)); [(c.move_to(0, 0), c.curve_to(d * 40, -140, d * 130, -190, d * 190, -150), c.curve_to(d * 120, -120, d * 60, -60, 0, 0)) for d in (-1, 1)]; fillstroke(c, (0.30, 0.56, 0.36), INK, 8); c.restore()
    c.move_to(-60, 800); c.curve_to(300, 760, 700, 850, 1160, 790); stroke(c, INK, 58); c.move_to(-60, 800); c.curve_to(300, 760, 700, 850, 1160, 790); stroke(c, (0.56, 0.38, 0.26), 34)
    for i, x in enumerate((190, 540, 890)): bat(c, x, 812 + 10 * (i == 1), 1.42, t, i * 1.7, 0.12 * ease_back((t - m) / 0.3) if t > m else 0, "happy", t > m)
    character(c, "doc", 540, 1880, 1.75, "think" if t < m else "shocked", t, 1, t % 3 < 0.1, lips.level(t) if t < m else 0); tag(c, "ALL MALE", 830, 1450, ease_back((t - m - 0.25) / 0.25) if t > m + 0.25 else 0, 72, WHITE, RED, 0.05); tag(c, "MALAYSIA", 225, 1450, ease_back((t - t0 - 0.35) / 0.3) if t0 + 0.35 < t else 0, 62, INK, GOLD, -0.05)


def s_doctor(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(DOCTOR)][0]; d0, d1 = ck.times[DOCTOR]; m = d0 + (d1 - d0) * 0.62; bg(c, (0.82, 0.94, 0.92), (0.58, 0.78, 0.76)); cam(c, z=1.03, shake=kick(t, m, 16), t=t); character(c, "doc", 240, 1810, 2.6, "point", t, 1, t % 3 < 0.1, lips.level(t)); dad(c, 850, 1810, 2.3, t, 1, "shocked" if t < m else "deadpan", -1); [drips(c, 850 + d * 20, 1475, t, 3, 70, 0.3 * (d > 0)) for d in (-1, 1)]
    k = ease_back((t - t0 - 0.25) / 0.3) if t > t0 + 0.25 else 0; c.save(); c.translate(540, 890); c.rotate(-0.02); SC(c, k); rrect(c, -400, -170, 800, 340, 28); fillstroke(c, WHITE, INK, 13); text(c, "LEAKING MILK?", 0, -44, 92, INK); text(c, "SEE A DOCTOR", 0, 86, 92, RED if t > m else (0.80, 0.80, 0.84)); c.restore()


def s_diaper(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(DIAPER)][0]; d0, d1 = ck.times[DIAPER]; m = d0 + (d1 - d0) * 0.62; bg(c, NIGHTW, NIGHTF); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.4), shake=kick(t, m, 22), t=t); rrect(c, 60, 700, 330, 140, 22); fillstroke(c, (0.10, 0.10, 0.16), INK, 12); text(c, "3:01 AM", 225, 798, 76, (1.0, 0.42, 0.36)); dad(c, 270, 1810, 2.6, t, 0, "deadpan" if t < m else "shrug"); baby(c, 545, 1820, 1.25, t, "smug", 0, "hips"); cow(c, 850, 1880, 1.30, t, "deadpan", 1, -0.9 if t < m + 0.9 else 0)
    if t > m:
        for i in range(9): v = clamp((t - m - 0.05 * i) / 0.28); x, y = 440 + 62 * (i % 3) - 20 * (i // 3 % 2), 1430 - 66 * (i // 3) - 500 * (1 - ease_in(v)); (c.save(), c.translate(x - 30, y), c.move_to(-46, -26), c.line_to(46, -26), c.curve_to(44, 10, 24, 26, 0, 28), c.curve_to(-24, 26, -44, 10, -46, -26), c.close_path(), fillstroke(c, WHITE, INK, 8), [(rrect(c, d * 36 - 11, -24, 22, 14, 4), fillstroke(c, (0.60, 0.84, 1.0), INK, 5)) for d in (-1, 1)], c.restore()) if v > 0 else None
        tag(c, "DIAPER DUTY", 640, 930, ease_back((t - m) / 0.25), 100, WHITE, RED, -0.03); speech(c, 830, 1190, "MOO.", ease_back((t - m - 0.75) / 0.25) if t > m + 0.75 else 0, (10, 120), 78)


DRAW = [s_can, s_parts, s_signal, s_spike, s_babies, s_bats, s_doctor, s_diaper]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"cry": 0.7, "ta": 0.5, "blipa": 0.2, "cobweb": 0.6, "ringr": 0.9, "drip": 0.5, "boinga": 0.35, "bats": 0.6, "okk": 0.5, "flump": 0.6, "moo": 0.9}
SOUNDS = _S | set(NEW)


def events(ck):
    S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; F = lambda b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
    ev = [(0.0, "cry"), (F(CAN, 0.42), "ta"), (F(PARTS, 0.30), "blipa"), (F(PARTS, 0.78), "blipa"), (S(SIGNAL) + 0.25, "cobweb"), (F(SIGNAL, 0.60), "pop"), (F(SPIKE, 0.22), "ringr"), (F(SPIKE, 0.72), "drip"), (F(BABIES, 0.40), "boinga"), (F(BABIES, 0.80), "pop"), (F(BATS, 0.66), "bats"), (F(DOCTOR, 0.62), "okk"), (F(DIAPER, 0.62), "flump"), (F(DIAPER, 0.62) + 0.72, "moo")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "cry": return 0.05 * (S(560 + 120 * np.sin(np.pi * t / d) + 26 * S(8)) + 0.5 * S(1120 + 240 * np.sin(np.pi * t / d))) * fade
    if kind == "ta": return 0.06 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 6) for i, f in enumerate((659, 880)))
    if kind == "blipa": return 0.11 * S(620 + 500 * t / d) * fade
    if kind == "cobweb": return 0.05 * S(330 - 120 * t / d + 6 * S(5)) * fade
    if kind == "ringr": return 0.055 * (S(1480) + S(1865)) * (0.5 + 0.5 * np.sign(S(22))) * ((t % 0.5) < 0.36) * np.minimum(1, (d - t) * 8)
    if kind == "drip": return 0.13 * S(700 + 900 * (t % 0.16) * 5) * np.exp(-(t % 0.16) * 26) * fade
    if kind == "boinga": return 0.13 * S(260 + 260 * np.exp(-t * 5) * (1 + np.sin(t * 60))) * np.exp(-t * 7)
    if kind == "bats": return 0.05 * S(2400 + 500 * S(17)) * (0.5 + 0.5 * np.sign(S(13))) * fade + 0.04 * lo(4) * fade
    if kind == "okk": return 0.07 * sum(S(f) * (t > i * 0.09) * np.exp(-np.maximum(0, t - i * 0.09) * 8) for i, f in enumerate((784, 1047)))
    if kind == "flump": return 0.15 * lo(9) * np.exp(-(t % 0.09) * 26) * np.exp(-t * 3)
    return 0.09 * (S(165 - 34 * t / d) + 0.6 * S(330 - 68 * t / d) + 0.3 * S(495 - 100 * t / d)) * fade
