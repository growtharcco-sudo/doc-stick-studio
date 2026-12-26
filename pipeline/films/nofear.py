"""185 "She can't feel fear": hand-animated Reel. One calm woman, one scared monster, two missing almonds."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.sniff import adult

# beats (briefs/185_she_cant_feel_fear.json)
HOOK, SNAKE, HAUNT, ALMOND, GONE, DANGER, PANIC, END = range(8)
SHOTS = [HOOK, SNAKE, HAUNT, ALMOND, GONE, DANGER, PANIC, END]
FUR, FUR2, NIGHT, NIGHT2, GHOST, NUT, NUT2, BRAIN, BRAIN2, GREEN, GREEN2, WOOD, WOOD2, STEEL, CREAM, SPID, GLASS = (0.54, 0.40, 0.78), (0.38, 0.26, 0.60), (0.14, 0.12, 0.26), (0.24, 0.20, 0.38), (0.95, 0.96, 1.0), (0.86, 0.60, 0.36), (0.66, 0.42, 0.24), (0.97, 0.70, 0.76), (0.86, 0.50, 0.60), (0.40, 0.72, 0.36), (0.24, 0.50, 0.26), (0.74, 0.52, 0.35), (0.50, 0.33, 0.22), (0.80, 0.84, 0.90), (0.99, 0.95, 0.84), (0.20, 0.18, 0.26), (0.80, 0.93, 0.98)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0
her = lambda c, x, y, s, t, mood="happy", hands=((-44, -98), (44, -98)), **k: adult(c, x, y, s, t, "lab", mood, hands, 3, **k)


# ------------------------------------------------------------------ cast
def eyes2(c, d, y, r, look=(0, 0), wide=False, brow=0):
    for q in (-1, 1):
        c.arc(q * d, y, r, 0, 7); fillstroke(c, WHITE, INK, r * 0.32); c.arc(q * d + look[0] * r * 0.4, y + look[1] * r * 0.4, r * (0.28 if wide else 0.45), 0, 7); c.set_source_rgb(*INK); c.fill()
        if brow: c.move_to(q * (d - r), y - r * (0.9 if brow > 0 else 1.7)); c.line_to(q * (d + r), y - r * (1.7 if brow > 0 else 0.9)); stroke(c, INK, r * 0.45)


def monster(c, x, y, s, t, mood="roar", r=0.0):
    """Furry purple haunted-house employee. (x, y) = feet, about 330 tall at s=1. mood: roar | scared | shy."""
    if s < 0.03: return
    sh = 5 * math.sin(t * 60) if mood == "scared" else 0; c.save(); c.translate(x + sh, y); c.rotate(r); c.scale(s, s); w = math.sin(t * 8)
    up = mood in ("roar", "scared")
    for d in (-1, 1):
        P = (d * 176, -250 + 18 * w * d) if mood == "roar" else (d * 70, -170) if mood == "scared" else (d * 128, -70)
        for q, lw in ((INK, 50), (FUR, 30)): c.move_to(d * 96, -150); c.curve_to(d * 150, -150, d * 160, -170, *P); stroke(c, q, lw)
        [(c.move_to(P[0] + j * 15, P[1] - 14), c.line_to(P[0] + j * 19, P[1] - 42)) for j in (-1, 0, 1)] if mood == "roar" else None; stroke(c, INK, 9) if mood == "roar" else c.new_path()
        c.move_to(d * 42, -262); c.curve_to(d * 60, -300, d * 88, -310, d * 98, -334); c.curve_to(d * 104, -296, d * 98, -268, d * 80, -244); c.close_path(); fillstroke(c, CREAM, INK, 9)
        rrect(c, d * 48 - 32, -28, 64, 30, 14); fillstroke(c, FUR2, INK, 9)
    c.new_path(); n = 30; [c.line_to((118 + (11 if i % 2 else -5)) * math.cos(i * 2 * math.pi / n), -146 + (134 + (11 if i % 2 else -5)) * math.sin(i * 2 * math.pi / n)) for i in range(n)]; c.close_path(); fillstroke(c, FUR, INK, 11); oval(c, 0, -90, 66, 58); c.set_source_rgba(1, 1, 1, 0.22); c.fill()
    c.translate(0, -186); eyes2(c, 38, 0, 28 if mood != "scared" else 36, (0, 0.4) if mood != "scared" else (0, 0), mood == "scared", 0 if mood != "roar" else 1)
    if mood == "roar": oval(c, 0, 66, 62, 36 + 5 * w); fillstroke(c, (0.45, 0.08, 0.14), INK, 9); [(c.move_to(q - 11, e0), c.line_to(q + 11, e0), c.line_to(q, e0 + e1), c.close_path(), c.set_source_rgb(1, 1, 1), c.fill()) for q, e0, e1 in ((-30, 42, 24), (0, 36, 24), (30, 42, 24), (-18, 94, -20), (18, 94, -20))]
    elif mood == "scared": oval(c, 0, 62, 18, 23); fillstroke(c, (0.45, 0.08, 0.14), INK, 8); [(c.move_to(d * 86, -10), c.curve_to(d * 98, 10, d * 92, 24, d * 82, 24), c.curve_to(d * 72, 24, d * 74, 8, d * 86, -10), c.close_path(), fillstroke(c, (0.6, 0.84, 0.98), INK, 5)) for d in (-1, 1)]
    else: c.new_sub_path(); c.arc(0, 40, 26, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 9)
    c.restore()


def ghost(c, x, y, s, t, boo=True):
    if s < 0.03: return
    c.save(); c.translate(x, y + 12 * math.sin(t * 5)); c.scale(s, s); c.move_to(-96, 110); c.curve_to(-104, -170, 104, -170, 96, 110); [c.curve_to(96 - 48 * i - 12, 140 + 12 * math.sin(t * 9 + i), 96 - 48 * i - 36, 140 + 12 * math.sin(t * 9 + i), 96 - 48 * (i + 1), 106) for i in range(4)]; c.close_path(); fillstroke(c, GHOST, INK, 11); [(oval(c, d * 32, -34, 17, 24), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]; oval(c, 0, 26, 22, 27 + 4 * math.sin(t * 14)); c.set_source_rgb(*INK); c.fill(); [(c.move_to(d * 88, 0), c.line_to(d * 138, -50 + 12 * math.sin(t * 9))) for d in (-1, 1)]; stroke(c, INK, 40); [(c.move_to(d * 84, 2), c.line_to(d * 137, -49 + 12 * math.sin(t * 9))) for d in (-1, 1)]; stroke(c, GHOST, 20); c.restore()


def spider(c, x, y, s, t, top=-900):
    if s < 0.03: return
    c.move_to(x, top); c.line_to(x, y); stroke(c, INK, 6); c.save(); c.translate(x, y); c.rotate(0.10 * math.sin(t * 4)); c.scale(s, s)
    for d in (-1, 1): [(c.move_to(d * 40, -10 + 14 * j), c.line_to(d * (118 + 6 * j), -76 + 42 * j + 9 * math.sin(t * 13 + j)), c.line_to(d * (150 - 6 * j), -10 + 46 * j)) for j in range(4)]
    c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, INK, 13); c.arc(0, 0, 72, 0, 7); fillstroke(c, SPID, INK, 11); eyes2(c, 25, -12, 19); c.move_to(-20, 26); c.line_to(-11, 46); c.line_to(-2, 26); c.move_to(2, 26); c.line_to(11, 46); c.line_to(20, 26); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()


def serpent(c, x, y, s, t, mood="calm", face=-1):
    """Big coiled snake, head up. (x, y) = bottom centre."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.scale(s * face, s); q = 16 * math.sin(t * 2.6)
    for i, (w, h) in enumerate(((190, 0), (156, -54), (118, -104))): oval(c, 0, h - 40, w, 48); fillstroke(c, GREEN if i % 2 == 0 else (0.52, 0.80, 0.42), INK, 12); [(oval(c, w * 0.72 * u, h - 32 + 14 * (1 - u * u), 15, 9), c.set_source_rgb(*GREEN2), c.fill()) for u in (-0.8, -0.4, 0, 0.4, 0.8)]
    for col, lw in ((INK, 86), (GREEN, 62)): c.move_to(20, -140); c.curve_to(150, -220, -60 + q, -270, 30 + q, -390); stroke(c, col, lw)
    c.translate(48 + q, -410); oval(c, 0, 0, 78, 52); fillstroke(c, GREEN, INK, 12); c.move_to(74, 12); c.line_to(112, 12); c.line_to(132, 0); c.move_to(112, 12); c.line_to(132, 25); stroke(c, RED, 8) if math.sin(t * 7) > -0.2 else c.new_path()
    for d in (0, 1): c.arc(4 + 38 * d, -18, 16, 0, 7); fillstroke(c, (0.99, 0.90, 0.40), INK, 6); oval(c, 6 + 38 * d, -18, 4.5, 11); c.set_source_rgb(*INK); c.fill()
    if mood == "mad": c.move_to(-14, -46); c.line_to(16, -32); c.move_to(62, -46); c.line_to(32, -32); stroke(c, INK, 9)
    c.restore()


def almond(c, x, y, s, t, mood="happy", r=0.0, a=1.0, bell=0.0):
    """One amygdala, with a face. mood: happy | alarm. bell = ringing amount."""
    if s < 0.03 or a <= 0.02: return
    c.save(); c.translate(x, y); c.rotate(r + 0.14 * bell * math.sin(t * 40)); c.scale(s, s)
    if a < 1: c.push_group()
    c.move_to(0, -140); c.curve_to(92, -60, 104, 60, 0, 116); c.curve_to(-104, 60, -92, -60, 0, -140); c.close_path(); fillstroke(c, NUT, INK, 13); [(c.move_to(q, -70 + abs(q)), c.curve_to(q * 1.5, -20, q * 1.5, 20, q, 74 - abs(q))) for q in (-44, 0, 44)]; stroke(c, NUT2, 5); eyes2(c, 28, -4, 21, wide=mood == "alarm")
    if mood == "alarm": oval(c, 0, 46, 15, 19); fillstroke(c, (0.45, 0.08, 0.14), INK, 6)
    else: c.new_sub_path(); c.arc(0, 28, 19, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 8)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def bigbrain(c, x, y, s, t):
    """Friendly side-on brain, flat drawing."""
    c.save(); c.translate(x, y); c.scale(s, s); L = ((-250, -20, 120), (-190, -140, 120), (-60, -205, 125), (90, -200, 120), (205, -120, 118), (240, 10, 110), (140, 95, 110), (-10, 100, 120), (-150, 90, 115), (0, -40, 190)); [(c.arc(q, w, r + 13, 0, 7), c.set_source_rgb(*INK), c.fill()) for q, w, r in L]; c.move_to(120, 150); c.line_to(170, 330); c.line_to(250, 320); c.line_to(210, 130); c.close_path(); fillstroke(c, BRAIN2, INK, 13); [(c.arc(q, w, r, 0, 7), c.set_source_rgb(*BRAIN), c.fill()) for q, w, r in L]
    for p in (((-290, -40), (-220, -90), (-200, 20), (-120, -30)), ((-190, -200), (-110, -230), (-130, -120), (-40, -160)), ((0, -270), (60, -200), (100, -270), (150, -190)), ((190, -190), (270, -120), (180, -80), (290, -20)), ((120, 60), (190, 10), (210, 100), (270, 50)), ((-210, 120), (-150, 60), (-90, 150), (-30, 110)), ((20, 150), (60, 90), (100, 150), (130, 110))): c.move_to(*p[0]); c.curve_to(*p[1], *p[2], *p[3])
    stroke(c, BRAIN2, 15); c.restore()


def meter(c, x, y, v, k=1.0, lab="FEAR"):
    """Fear score card, 0..10."""
    if k < 0.03: return
    c.save(); c.translate(x, y); SC(c, k); rrect(c, -165, -120, 330, 240, 22); fillstroke(c, WHITE, INK, 13); rrect(c, -165, -120, 330, 78, 22); fillstroke(c, RED if v > 5 else BLUE, INK, 13); text(c, lab, 0, -60, 58, WHITE); text(c, f"{int(v)}/10", 0, 78, 112, INK); c.restore()


def fear(c, x, y, s, t, mood="shy"):
    """Fear, as a small worried friend."""
    if s < 0.03: return
    c.save(); c.translate(x + 2.5 * math.sin(t * 50), y); c.scale(s, s); [(c.move_to(d * 30, -8), c.line_to(d * 32, 28), c.line_to(d * 50, 28)) for d in (-1, 1)]; stroke(c, INK, 11); c.move_to(-82, 0); c.curve_to(-90, -170, 90, -170, 82, 0); c.curve_to(50, 14, -50, 14, -82, 0); c.close_path(); fillstroke(c, FUR, INK, 11); c.translate(0, -78); eyes2(c, 27, 0, 24, (0.6, 0), True, -1); c.move_to(-16, 40); [c.line_to(-16 + 8 * j, 40 + (5 if j % 2 else -3)) for j in range(5)]; stroke(c, INK, 6); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    T_ = [0.35, at(ck, HOOK, 0.54), at(ck, HOOK, 0.63), at(ck, HOOK, 0.70)]; m = at(ck, HOOK, 0.80); bg(c, (0.30, 0.26, 0.46), WOOD2); cam(c, z=1.02, shake=sum(kick(t, q, 26, 0.3) for q in T_) + kick(t, m, 14), t=t); rrect(c, 60, 930, 230, 300, 12); fillstroke(c, NIGHT, INK, 12); c.move_to(175, 930); c.line_to(175, 1230); c.move_to(60, 1080); c.line_to(290, 1080); stroke(c, WOOD, 12)
    monster(c, 800, 1700, 1.75 * pop(t, T_[3], 0.18), t, "roar" if t < m else "shy"); ghost(c, 180, 1290, 1.15 * pop(t, T_[0], 0.22) * (1 + 0.45 * math.sin(math.pi * clamp((t - T_[1]) / 0.4))), t); spider(c, 560, 860 + 170 * ease_back(clamp((t - T_[2]) / 0.25)), 0.95, t, 850) if t > T_[2] else None
    rrect(c, 190, 1500, 560, 300, 50); fillstroke(c, (0.90, 0.48, 0.40), INK, 14); her(c, 470, 1860, 2.9, t, "happy", ((-44, -98), (34, -176 - 7 * math.sin(t * 2.5)))); cx, cy = 470 + 40 * 2.9, 1860 - 190 * 2.9; rrect(c, cx - 32, cy - 40, 64, 62, 12); fillstroke(c, WHITE, INK, 9); c.arc(cx + 36, cy - 10, 17, -1.4, 1.4); stroke(c, INK, 8); rrect(c, 150, 1700, 660, 150, 40); fillstroke(c, (0.90, 0.48, 0.40), INK, 14) if 0 else c.new_path()
    if t < m:
        i = sum(t > q for q in T_) - 1; (tag(c, ("BOO!", "BOOO!!", "HISSS!", "RAAAR!")[i], 540, 780, pop(t, T_[i], 0.18), 140, WHITE, RED, (-0.04, 0.03, 0.04, -0.03)[i]) if i >= 0 else None)
    else: tag(c, "...TEA?", 540, 780, pop(t, m), 130, INK, WHITE, -0.02); meter(c, 860, 1080, 0, pop(t, m + 0.35) * 0.95)


def s_snake(c, ck, lips, t):
    t0 = ck.scene_t[SNAKE][0]; m = at(ck, SNAKE, 0.60); bg(c, (0.88, 0.95, 0.86), WOOD); cam(c, z=1.03, shake=kick(t, m, 16) + (4 if t > m + 0.2 else 0), t=t); [(rrect(c, 60 + 330 * i, 900, 300, 210, 10), fillstroke(c, GLASS, INK, 11), oval(c, 210 + 330 * i, 1080, 84, 20), fillstroke(c, (GREEN, GOLD, RED)[i], INK, 8), c.arc(210 + 330 * i + 40, 1048, 20, 0, 7), fillstroke(c, (GREEN, GOLD, RED)[i], INK, 7)) for i in range(3)]; c.rectangle(0, 1110, 1080, 30); fillstroke(c, WOOD2, INK, 10)
    serpent(c, 770, 1840, 1.35 * pop(t, t0 + 0.15), t, "calm" if t < m else "mad"); r = abs(math.sin(t * 6)); her(c, 290, 1860, 2.9, t, "happy", ((-44, -98), (74 + 14 * r, -160 - 10 * r)))
    if t < m: tag(c, "WARNING: IT BITES", 540, 780, pop(t, t0 + 0.2), 84, WHITE, RED, -0.02)
    else: n = min(15, 1 + int((t - m) / 0.075)); speech(c, 420, 1040, "CAN I TOUCH IT?", pop(t, m), (-90, 130), 66); tag(c, f"ASKED x{n}", 540, 780, 1 + 0.10 * (n < 15) * math.sin(t * 60), 124, INK, GOLD, -0.02)


def s_haunt(c, ck, lips, t):
    t0 = ck.scene_t[HAUNT][0]; a, m = at(ck, HAUNT, 0.34), at(ck, HAUNT, 0.74); bg(c, NIGHT, NIGHT2); cam(c, z=1.03, shake=kick(t, t0 + 0.35, 24) + kick(t, m, 26), t=t); c.arc(900, 900, 78, 0, 7); fillstroke(c, (0.99, 0.93, 0.66), INK, 11); c.move_to(40, 1570); c.line_to(40, 1050); c.line_to(190, 900); c.line_to(340, 1050); c.line_to(340, 1570); c.close_path(); fillstroke(c, NIGHT2, INK, 12); [(rrect(c, x, y, 62, 84, 8), fillstroke(c, (0.99, 0.78, 0.26), INK, 8)) for x, y in ((90, 1090), (226, 1090), (90, 1270), (226, 1270))]; [(c.move_to(720 + 50 * i, 960 + 26 * (i % 2)), c.curve_to(735 + 50 * i, 940 + 26 * (i % 2), 742 + 50 * i, 944 + 26 * (i % 2), 747 + 50 * i, 960 + 26 * (i % 2)), c.curve_to(752 + 50 * i, 944 + 26 * (i % 2), 760 + 50 * i, 940 + 26 * (i % 2), 774 + 50 * i, 960 + 26 * (i % 2))) for i in range(2)]; stroke(c, INK, 9)
    pk = t > a + 0.5; j = 100 * abs(math.sin((t - m) * 9)) * math.exp(-(t - m) * 2) if t > m else 0; monster(c, 760 + (60 * ease_out((t - m) / 0.3) if t > m else 0), 1850 - j, 1.95 * pop(t, t0 + 0.2), t, "scared" if t > m else "roar"); q = 0.5 + 0.5 * math.sin(t * 11) if pk and t < m else 1 if t > m else 0; lx = 280; her(c, lx, 1860, 2.9, t, "happy", ((-44, -98), (52 + 34 * q, -150 - 42 * q)) if pk else ((-44, -98), (44, -98)))
    if t > m: speech(c, 700, 1070, "EEEK!", pop(t, m), (60, 160), 110); tag(c, "SHE SCARED IT", 540, 780, pop(t, m), 104, WHITE, RED, -0.02)
    elif pk: tag(c, "POKE. POKE.", 540, 780, pop(t, a + 0.5), 118, INK, GOLD, -0.02)
    elif t > a: tag(c, "HA HA HA!", 540, 780, pop(t, a), 118, INK, GOLD, -0.02)
    else: tag(c, "HAUNTED HOUSE", 540, 780, pop(t, t0 + 0.12), 98, INK, WHITE, -0.02)


def s_almond(c, ck, lips, t):
    t0 = ck.scene_t[ALMOND][0]; a, m = at(ck, ALMOND, 0.22), at(ck, ALMOND, 0.72); al = t > m; bg(c, (0.90, 0.93, 1.0) if not al else (1.0, 0.84, 0.80), (0.70, 0.76, 0.90) if not al else (0.92, 0.58, 0.54)); cam(c, z=1.03 + 0.05 * clamp((t - t0) / 3), shake=kick(t, m, 14) + 6 * al, t=t); bigbrain(c, 540, 1340, 1.22, t)
    [almond(c, 540 + d * 125, 1370 + 7 * math.sin(t * 4 + d), 0.92 * pop(t, a + 0.15 * (d > 0)), t, "alarm" if al else "happy", 0.18 * d, 1, 1.0 if al else 0) for d in (-1, 1)]
    if al: [(c.save(), c.translate(540, 1370), c.rotate(b + s0 * 0.30), c.arc(0, 0, 330 + 50 * ((t * 3) % 1), -0.16, 0.16), stroke(c, RED, 17), c.restore()) for b in (0, math.pi) for s0 in (-1, 0, 1)]
    tag(c, "YOUR ALARM BELLS" if al else "AMYGDALA" if t > at(ck, ALMOND, 0.46) else "INSIDE YOUR BRAIN", 540, 770, pop(t, m if al else at(ck, ALMOND, 0.46) if t > at(ck, ALMOND, 0.46) else t0 + 0.12), 86 if al else 122 if t > at(ck, ALMOND, 0.46) else 86, WHITE if al else INK, RED if al else GOLD if t > at(ck, ALMOND, 0.46) else WHITE, -0.02)


def s_gone(c, ck, lips, t):
    t0 = ck.scene_t[GONE][0]; m = at(ck, GONE, 0.38); f = at(ck, GONE, 0.86)
    if t < m: g = clamp((t - t0 - 0.6) / max(m - t0 - 0.9, 0.3)); bg(c, (0.84, 0.86, 0.92), (0.62, 0.64, 0.74)); cam(c, z=1.03, t=t); bigbrain(c, 540, 1340, 1.22, t); [(almond(c, 540 + d * 125, 1370, 0.92, t, "happy", 0.18 * d, 1 - g), c.move_to(540 + d * 125, 1240), c.curve_to(540 + d * 210, 1310, 540 + d * 220, 1420, 540 + d * 125, 1477), c.curve_to(540 + d * 30, 1420, 540 + d * 40, 1310, 540 + d * 125, 1240), c.set_dash([18, 16]), c.set_source_rgba(*INK, g), c.set_line_width(8), c.stroke(), c.set_dash([])) for d in (-1, 1)]; tag(c, "HERS ARE GONE", 540, 770, pop(t, t0 + 0.5), 102, INK, WHITE, -0.02); return
    bg(c, (0.99, 0.93, 0.82), (0.86, 0.72, 0.56)); cam(c, z=1.03, shake=kick(t, f, 26), t=t); B = (("HAPPY", GOLD), ("SAD", BLUE), ("ANGRY", RED), ("AFRAID", FUR)); step = (f - m) / 3.4
    for i, (lab, col) in enumerate(B):
        T_ = m + 0.1 + step * i if i < 3 else f; k = pop(t, T_); x, y = 300 + 480 * (i % 2), 1130 + 400 * (i // 2); on = i < 3
        if k > 0.03:
            c.save(); c.translate(x, y); SC(c, k); rrect(c, -205, -170, 410, 340, 34); fillstroke(c, WHITE if on else (0.70, 0.70, 0.74), INK, 14); c.arc(0, -40, 92, 0, 7); fillstroke(c, col if on else (0.54, 0.54, 0.58), INK, 11); c.save(); c.translate(0, -44); [(c.arc(d * 30, -8, 9, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]
            if i == 0: c.new_sub_path(); c.arc(0, 14, 28, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 9)
            elif i == 1: c.new_sub_path(); c.arc(0, 52, 26, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 9)
            elif i == 2: c.move_to(-50, -38); c.line_to(-16, -22); c.move_to(50, -38); c.line_to(16, -22); c.move_to(-24, 40); c.line_to(24, 40); stroke(c, INK, 9)
            else: oval(c, 0, 36, 14, 18); c.set_source_rgb(*INK); c.fill()
            c.restore(); text(c, lab, 0, 132, 72, INK); c.restore()
            if on: c.save(); c.translate(x + 165, y - 150); SC(c, k); c.arc(0, 0, 50, 0, 7); fillstroke(c, GREEN, INK, 10); c.move_to(-22, 2); c.line_to(-6, 20); c.line_to(24, -18); stroke(c, WHITE, 14); c.restore()
            else: c.move_to(x - 165, y - 130); c.line_to(x + 165, y + 130); c.move_to(x + 165, y - 130); c.line_to(x - 165, y + 130); stroke(c, INK, 48); c.move_to(x - 165, y - 130); c.line_to(x + 165, y + 130); c.move_to(x + 165, y - 130); c.line_to(x - 165, y + 130); stroke(c, RED, 28)
    tag(c, "STILL WORKING:" if t < f else "OUT OF ORDER", 540, 770, pop(t, m if t < f else f), 98, INK if t < f else WHITE, WHITE if t < f else RED, -0.02)


def s_danger(c, ck, lips, t):
    t0 = ck.scene_t[DANGER][0]; m = at(ck, DANGER, 0.36)
    if t < m: bg(c, (0.99, 0.86, 0.48), (0.90, 0.56, 0.36)); [(c.save(), c.translate(540, 1400), c.rotate(i * math.pi / 8 + t * 0.3), c.move_to(0, 0), c.line_to(-90, -1500), c.line_to(90, -1500), c.close_path(), c.set_source_rgba(1, 1, 1, 0.25), c.fill(), c.restore()) for i in range(16)]; o = t > at(ck, DANGER, 0.24); cam(c, z=1.03, shake=kick(t, at(ck, DANGER, 0.24), 26), t=t); [(c.save(), c.translate(540, 1400), c.rotate(i * math.pi / 8 + t * 0.3), c.move_to(0, 0), c.line_to(-90, -1500), c.line_to(90, -1500), c.close_path(), c.set_source_rgba(1, 1, 1, 0.25), c.fill(), c.restore()) for i in range(16)]; w = 26 * math.sin(t * 7); c.move_to(470, 1390); c.line_to(610, 1390); c.line_to(790 + w, 1800); c.line_to(300 + w, 1810); c.close_path(); fillstroke(c, RED, INK, 13); her(c, 540, 1880, 3.3, t, "happy", ((-58, -92), (58, -92))); (tag(c, "SUPERPOWER?", 540, 780, pop(t, t0 + 0.12), 110, INK, WHITE, -0.02) if not o else slam(c, "NOPE", 540, 780, 150, t, at(ck, DANGER, 0.24), -0.04)); return
    u = clamp((t - m) / 3.2); bg(c, (0.78, 0.90, 0.97), (0.62, 0.74, 0.52)); cam(c, z=1.03, shake=0, t=t); c.move_to(760, 1700); c.line_to(1200, 1700); c.line_to(1200, 2100); c.line_to(800, 2100); c.close_path(); c.set_source_rgb(0.20, 0.24, 0.40); c.fill(); c.move_to(-60, 1700); c.line_to(760, 1700); c.line_to(790, 1790); c.line_to(770, 1870); c.line_to(806, 2100); c.line_to(-60, 2100); c.close_path(); fillstroke(c, (0.62, 0.74, 0.52), INK, 12)
    for i, (x, y, s) in enumerate(((880, 1290, "CLIFF"), (170, 1240, "STOP"))): c.move_to(x, y); c.line_to(x, 1700); stroke(c, INK, 24); c.move_to(x, y); c.line_to(x, 1700); stroke(c, WOOD, 11); rrect(c, x - 140, y - 80, 280, 150, 16); fillstroke(c, GOLD if i == 0 else RED, INK, 12); text(c, s, x, y + 22, 78, INK if i == 0 else WHITE)
    x = 330 + 300 * u; her(c, x, 1700, 2.1, t, "happy", ((-40, -90 + 16 * math.sin(t * 9)), (40, -90 - 16 * math.sin(t * 9))), kick_=1.0); k = pop(t, m + 0.4); c.save(); c.translate(x, 1090); SC(c, k); c.move_to(-54, 30); c.curve_to(-54, -80, 54, -80, 54, 30); c.close_path(); fillstroke(c, (0.68, 0.68, 0.72), INK, 10); c.arc(0, 38, 14, 0, 7); fillstroke(c, (0.68, 0.68, 0.72), INK, 8); c.restore(); text(c, "zzz", x + 100, 1060 + 8 * math.sin(t * 4), 58, INK) if k > 0.5 else None; tag(c, "NO ALARM", 540, 780, pop(t, m), 118, WHITE, RED, -0.02)


def s_panic(c, ck, lips, t):
    t0 = ck.scene_t[PANIC][0]; m = at(ck, PANIC, 0.58); o = t > m; bg(c, (0.88, 0.95, 0.96) if not o else (1.0, 0.76, 0.72), (0.68, 0.80, 0.84) if not o else (0.86, 0.50, 0.48)); cam(c, z=1.03 + 0.05 * o, shake=(kick(t, m, 40, 0.5) + 7) if o else 0, t=t); character(c, "doc", 860, 1870, 2.5, "think" if not o else "shocked", t, -1, False); s = 3.4; her(c, 370, 1880, s, t, "happy" if not o else "shock", ((-44, -98), (44, -98)) if not o else ((-56, -218), (56, -218)))
    if not o: X, Y = 370, 1880 - 190 * s; c.move_to(X + 40, Y + 30); c.curve_to(X + 180, Y + 240, X + 90, Y + 470, X + 260, Y + 560); stroke(c, INK, 27); c.move_to(X + 40, Y + 30); c.curve_to(X + 180, Y + 240, X + 90, Y + 470, X + 260, Y + 560); stroke(c, STEEL, 13); c.move_to(X - 62, Y - 24); c.curve_to(X - 30, Y - 50, X + 30, Y - 50, X + 62, Y - 24); c.curve_to(X + 60, Y + 50, X + 26, Y + 66, X, Y + 66); c.curve_to(X - 26, Y + 66, X - 60, Y + 50, X - 62, Y - 24); c.close_path(); fillstroke(c, GLASS, INK, 11); text(c, "CO2", X, Y + 24, 40, BLUE); tag(c, "A LAB TEST", 540, 780, pop(t, t0 + 0.15), 112, INK, WHITE, -0.02); meter(c, 820, 1090, 0, pop(t, t0 + 0.4))
    else: v = min(10, 1 + 9 * clamp((t - m) / 0.35)); meter(c, 830, 1090, v, 1.1 + 0.05 * math.sin(t * 25)); tag(c, "FEAR!", 540, 770, pop(t, m, 0.2), 160, WHITE, RED, -0.04)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; m = at(ck, END, 0.40); e = ck.times[END][1] + 0.35
    if t < m: bg(c, (0.92, 0.88, 1.0), (0.72, 0.66, 0.88)); cam(c, z=1.03, shake=0, t=t); character(c, "doc", 320, 1870, 3.3, "point", t, 1, False, lips.level(t)); fear(c, 780, 1830, 2.3 * pop(t, t0 + 0.15), t); tag(c, "THIS IS FEAR", 540, 780, pop(t, t0 + 0.2), 104, WHITE, FUR, -0.02); return
    o = t > e; bg(c, (0.88, 0.95, 0.86), (0.66, 0.78, 0.60)); cam(c, z=1.03, shake=kick(t, e, 34), t=t); serpent(c, 885 - (90 * ease_out((t - e) / 0.15) if o else 0), 1850, 1.25, t, "mad"); character(c, "doc", 215 - (40 * ease_out((t - e) / 0.2) if o else 0), 1870, 2.9, "shocked" if o else "point", t, 1, False, 0 if o else lips.level(t), 0.9 if o else 0); fear(c, 500, 1840, 1.35, t)
    if not o: speech(c, 505, 1520, "MAYBE DON'T?", pop(t, m + 0.15), (0, 110), 50); tag(c, "GOOD FRIEND", 540, 780, pop(t, m), 108, INK, GOLD, -0.02)
    else: tag(c, "TOLD YOU!", 540, 780, pop(t, e + 0.12), 130, WHITE, RED, -0.03); burst(c, 640, 1300, (t - e) / 0.4, 80, 260, 12, GOLD, 13)


DRAW = [s_hook, s_snake, s_haunt, s_almond, s_gone, s_danger, s_panic, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"boo1": 0.8, "hiss1": 0.8, "roar1": 1.1, "sip": 0.7, "zero": 0.6, "rattle": 1.2, "asks": 1.2, "organ": 1.6, "giggle6": 0.9, "poke": 0.25, "eek": 0.7, "magic": 1.0, "alarmb": 1.6, "dust": 1.2, "okding": 0.4, "buzzer6": 0.7, "hero": 1.1, "nah": 0.7, "whistle": 2.4, "breath": 1.6, "panic6": 1.8, "timid": 0.9, "strike": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; a, m = A(HAUNT, 0.34), A(HAUNT, 0.74); g, f = A(GONE, 0.38), A(GONE, 0.86)
    ev = [(0.35, "boo1"), (A(HOOK, 0.54), "boo1"), (A(HOOK, 0.63), "hiss1"), (A(HOOK, 0.70), "roar1"), (A(HOOK, 0.80) + 0.05, "sip"), (A(HOOK, 0.80) + 0.4, "zero"), (S(SNAKE) + 0.2, "rattle"), (A(SNAKE, 0.60), "asks"), (S(HAUNT) + 0.05, "organ"), (S(HAUNT) + 0.3, "roar1"), (a, "giggle6"), (m, "eek"), (A(ALMOND, 0.22), "magic"), (A(ALMOND, 0.72), "alarmb"), (S(GONE) + 0.6, "dust"), (f, "buzzer6"), (S(DANGER) + 0.1, "hero"), (A(DANGER, 0.24), "nah"), (A(DANGER, 0.36) + 0.1, "whistle"), (max(S(PANIC) + 0.3, A(PANIC, 0.58) - 1.7), "breath"), (A(PANIC, 0.58), "panic6"), (S(END) + 0.15, "timid"), (e, "strike"), (e + 0.1, "ohshort")]
    ev = [q for q in ev if q[1] in SOUNDS]; ev += [(g + 0.1 + (f - g) / 3.4 * i, "okding") for i in range(3)]; t = a + 0.62
    while t < m - 0.1: ev.append((t, "poke")); t += 2 * math.pi / 11
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "boo1": return 0.12 * S(430 + 130 * np.sin(np.pi * t / d) + 24 * np.sin(2 * np.pi * 7 * t)) * fade + 0.15 * S(90) * np.exp(-t * 12)
    if kind == "hiss1": return 0.14 * (nz - lo(3)) * 0.5 * np.exp(-t * 3) * end + 0.10 * S(1300 - 700 * t) * np.exp(-t * 14)
    if kind == "roar1": return np.clip(0.11 * np.sign(S(88 + 26 * np.sin(np.pi * t / d) + 9 * np.sin(2 * np.pi * 24 * t))) * fade + 0.20 * lo(12) * fade, -0.4, 0.4)
    if kind == "sip": return 0.07 * (nz - lo(4)) * 0.5 * (0.5 + 0.5 * np.sin(2 * np.pi * 34 * t)) * fade + 0.03 * S(700 + 500 * t) * fade
    if kind == "zero": return 0.08 * S(np.where(t < 0.18, 392, 294)) * np.where(t < 0.18, np.exp(-t * 6), np.exp(-(t - 0.18) * 6)) * end
    if kind == "rattle": return 0.12 * (nz - lo(3)) * 0.5 * (np.sin(2 * np.pi * 31 * t) > 0) * fade
    if kind == "asks": q = t % 0.075; return 0.11 * S(560 + 440 * t / d + 1500 * q) * np.exp(-q * 34) * end
    if kind == "organ": return 0.030 * sum(S(f) + 0.5 * S(2 * f) for f in (147, 175, 208, 247)) * np.where(t < 0.3, 1, np.where(t < 0.36, 0, np.exp(-np.maximum(0, t - 0.36) * 1.8))) * end
    if kind == "giggle6": q = t % 0.13; return 0.10 * S(520 - 110 * t + 900 * q) * np.exp(-q * 20) * end
    if kind == "poke": return 0.17 * S(620 + 900 * t) * np.exp(-t * 26)
    if kind == "eek": return 0.11 * S(1150 + 330 * np.minimum(1, t * 6) + 45 * np.sin(2 * np.pi * 17 * t)) * np.exp(-t * 3) * end
    if kind == "magic": return arp((784, 988, 1175, 1568), 0.08, 0.05, 4)
    if kind == "alarmb": return 0.055 * (S(1050) + 0.6 * S(1580) + 0.4 * S(2650)) * np.exp(-(t % 0.055) * 26) * end
    if kind == "dust": return 0.06 * lo(3) * fade + 0.06 * S(620 - 420 * t / d) * fade
    if kind == "okding": return 0.09 * (S(988) + 0.5 * S(1480)) * np.exp(-t * 11)
    if kind == "buzzer6": return 0.10 * (S(147) + 0.5 * S(294) + 0.3 * S(441)) * ((t < 0.22) | (t > 0.3)) * end
    if kind == "hero": return 0.045 * sum(S(f) for f in (392, 523, 659, 784)) * np.where(t < 0.13, np.exp(-t * 6), np.where(t < 0.18, 0, np.exp(-np.maximum(0, t - 0.18) * 3))) * end
    if kind == "nah": return 0.10 * S(np.where(t < 0.2, 233, 165)) * np.where(t < 0.2, 1, np.exp(-(t - 0.2) * 5)) * end + 0.22 * S(90) * np.exp(-t * 16)
    if kind == "whistle":
        F = np.array([784, 880, 988, 1175, 988, 880, 784, 988, 1175, 1319, 1175, 988])[np.floor(t / 0.2).astype(int) % 12].astype(float); q = t % 0.2; return 0.055 * S(F + 8 * np.sin(2 * np.pi * 6 * t)) * np.minimum(1, q * 60) * np.exp(-q * 5) * end
    if kind == "breath": return 0.10 * lo(6) * np.abs(np.sin(2 * np.pi * 0.62 * t)) * end
    if kind == "panic6": q = t % 0.27; return 0.24 * S(66) * (np.exp(-q * 24) + 0.6 * (q > 0.1) * np.exp(-np.maximum(0, q - 0.1) * 24)) * end + 0.045 * (S(622) + S(659)) * fade + 0.10 * lo(4) * np.exp(-t * 14)
    if kind == "timid": return 0.08 * S(660 + 34 * np.sin(2 * np.pi * 15 * t) - 120 * t) * fade
    return 0.18 * (nz - lo(3)) * 0.5 * np.exp(-t * 7) + 0.10 * S(1500 - 1400 * t) * np.exp(-t * 9) + 0.20 * S(100) * np.exp(-t * 14)
