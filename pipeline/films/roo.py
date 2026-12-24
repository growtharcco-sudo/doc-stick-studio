"""164 "Kangaroo moms have three": hand-animated Reel. A very busy mum, a three lane tollbooth, a jellybean with ambitions and a baby on pause."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.twodads import swimmer
from films.frozen import embryo
from films.hiswomb import womb
from films.octoheart import confetti

# beats (briefs/164_kangaroo_moms_have_three.json)
HOOK, LANES, BEAN, PAUSE, THREE, MILK, HUMAN, POUCH = range(8)
SHOTS = [HOOK, LANES, BEAN, PAUSE, THREE, MILK, HUMAN, POUCH]
FUR, FUR2, BELLY, DIRT, DIRT2, SKYO, GREEN, ROAD, TEAL = (0.80, 0.54, 0.36), (0.62, 0.38, 0.24), (0.98, 0.88, 0.74), (0.90, 0.60, 0.40), (0.74, 0.42, 0.28), (1.0, 0.86, 0.66), (0.28, 0.64, 0.42), (0.40, 0.40, 0.46), (0.36, 0.72, 0.72)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f


# ------------------------------------------------------------------ cast
def rhead(c, x, y, s, t, mood="tired", shades=False, look=0.0, r=0.0):
    """Kangaroo head, (x, y) = centre. mood: tired | happy | shock | proud."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for d in (-1, 1): c.save(); c.translate(d * 42, -62); c.rotate(d * (0.32 + 0.05 * math.sin(t * 3 + d))); oval(c, 0, -62, 25, 74); fillstroke(c, FUR, INK, 9); oval(c, 0, -56, 11, 50); c.set_source_rgb(*PINK); c.fill(); c.restore()
    c.move_to(-70, -40); c.curve_to(-64, -96, 64, -96, 70, -40); c.curve_to(76, 10, 48, 40, 40, 66); c.curve_to(30, 96, -30, 96, -40, 66); c.curve_to(-48, 40, -76, 10, -70, -40); c.close_path(); fillstroke(c, FUR, INK, 10); oval(c, 0, 52, 42, 34); fillstroke(c, BELLY, INK, 7); oval(c, 0, 34, 20, 13); c.set_source_rgb(*INK); c.fill()
    for d in (-1, 1):
        ex, ey = d * 32, -26
        if shades: continue
        if mood == "happy" or t % 3 < 0.1: c.arc(ex, ey + 5, 14, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 7)
        else:
            c.arc(ex, ey, 21, 0, 7); fillstroke(c, WHITE, INK, 6); c.arc(ex + 9 * look, ey + 2, 6 if mood == "shock" else 10, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood in ("tired", "proud"): c.save(); c.arc(ex, ey, 18, 0, 7); c.clip(); c.rectangle(ex - 24, ey - 24, 48, 22); c.set_source_rgb(*FUR); c.fill(); c.restore(); c.move_to(ex - 21, ey - 3); c.line_to(ex + 21, ey - 3); stroke(c, INK, 6)
            if mood == "tired": c.arc(ex, ey + 18, 17, 0.2 * math.pi, 0.8 * math.pi); stroke(c, FUR2, 5)
        [(c.move_to(ex + d * (15 + 6 * j), ey - 10 + 5 * j), c.line_to(ex + d * (25 + 6 * j), ey - 22 + 7 * j)) for j in range(2)]; stroke(c, INK, 5)
    if shades: [(rrect(c, d * 32 - 28, -46, 56, 36, 12), fillstroke(c, (0.12, 0.12, 0.16), INK, 6)) for d in (-1, 1)]; c.move_to(-6, -32); c.line_to(6, -32); stroke(c, INK, 8)
    if mood == "shock": oval(c, 0, 66, 9, 11); c.set_source_rgb(*INK); c.fill()
    elif mood == "tired": c.move_to(-12, 66); c.line_to(12, 66); stroke(c, INK, 5)
    else: c.arc(0, 54, 16, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 6)
    c.restore()


def roo(c, x, y, s, t, mood="tired", arms="hips", pouch=None, shades=False, face=1, look=0.0, hop=0.0):
    """Kangaroo mum, front view. (x, y) = feet. pouch() draws a baby peeking out, origin at the pouch rim."""
    c.save(); c.translate(x, y - hop); c.scale(s * face, s); b = 3 * math.sin(t * 2.4 + x); tw = 12 * math.sin(t * 2)
    c.move_to(60, -110); c.curve_to(150, -90, 190, -20, 250, -14 + tw * 0.4); c.curve_to(200, 14, 110, 6, 40, -30); c.close_path(); fillstroke(c, FUR, INK, 10)
    for d in (-1, 1): oval(c, d * 66, -72, 48, 66); fillstroke(c, FUR, INK, 10); c.save(); c.translate(d * 78, -12); c.rotate(d * 0.10); oval(c, d * 14, 0, 60, 18); fillstroke(c, FUR2, INK, 9); c.restore()
    c.translate(0, b); c.move_to(-38, -300); c.curve_to(-60, -220, -92, -150, -80, -70); c.curve_to(-70, -26, 70, -26, 80, -70); c.curve_to(92, -150, 60, -220, 38, -300); c.close_path(); fillstroke(c, FUR, INK, 10); c.move_to(-20, -280); c.curve_to(-36, -210, -62, -150, -54, -80); c.curve_to(-46, -50, 46, -50, 54, -80); c.curve_to(62, -150, 36, -210, 20, -280); c.close_path(); fillstroke(c, BELLY, INK, 5)
    if pouch: c.save(); c.translate(0, -140); pouch(); c.restore()
    c.move_to(-54, -142); c.curve_to(-30, -124, 30, -124, 54, -142); c.curve_to(64, -90, 40, -56, 0, -56); c.curve_to(-40, -56, -64, -90, -54, -142); c.close_path(); fillstroke(c, (0.94, 0.80, 0.64), INK, 8)
    A = {"hips": (-104, -190, -66, -156), "up": (-104, -280, -122, -336 + 9 * math.sin(t * 12)), "down": (-76, -200, -72, -150), "point": None, "shrug": (-98, -224, -132, -262)}[arms]
    for d in (-1, 1):
        q = A if A else ((-104, -250, -170, -270) if d == 1 else (-104, -190, -66, -156))
        for col, w_ in ((INK, 32), (FUR, 18)): c.move_to(d * 42, -250); c.line_to(-d * q[0], q[1]); c.line_to(-d * q[2], q[3]); stroke(c, col, w_)
        c.arc(-d * q[2], q[3], 14, 0, 7); fillstroke(c, FUR2, INK, 6)
    rhead(c, 0, -368, 1.0, t, mood, shades, look); c.restore()


def bean(c, x, y, s, t, mood="happy", arms="up", r=0.0, pack=False, helmet=False):
    """A newborn joey: a pink jellybean with ambition. (x, y) = centre."""
    if s < 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); w_ = 8 * math.sin(t * 12)
    if pack: rrect(c, -78, -34, 44, 66, 12); fillstroke(c, BLUE, INK, 7)
    for d in (-1, 1): c.move_to(d * 14, 44); c.line_to(d * 22 + w_ * d * 0.4, 70); stroke(c, INK, 9); c.move_to(d * 34, -4); c.line_to(d * 62, (-44 + w_ * d) if arms == "up" else 20); stroke(c, INK, 9)
    c.move_to(-34, -44); c.curve_to(-24, -84, 40, -80, 44, -34); c.curve_to(48, 0, 34, 10, 42, 34); c.curve_to(46, 66, -10, 70, -28, 40); c.curve_to(-48, 8, -46, -14, -34, -44); c.close_path(); fillstroke(c, (1.0, 0.66, 0.72), INK, 9); c.arc(-14, -52, 8, 0, 7); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    for d in (-1, 1):
        ex = 6 + d * 17
        if mood == "happy": c.arc(ex, -24, 5.5, 0, 7); c.set_source_rgb(*INK); c.fill()
        elif mood == "sleep": c.arc(ex, -27, 8, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 5)
        else: c.arc(ex, -26, 11, 0, 7); fillstroke(c, WHITE, INK, 4); c.arc(ex, -26, 4, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.arc(6, -10, 9, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 5)
    if helmet: c.arc(4, -44, 44, 1.02 * math.pi, 1.98 * math.pi); c.close_path(); fillstroke(c, GOLD, INK, 7)
    c.restore()


def joey(c, x, y, s, t, mood="happy"):
    """The older kid, on foot."""
    roo(c, x, y, s, t, mood, "up")


def outback(c, t, wall=SKYO):
    c.arc(880, 830, 90, 0, 7); fillstroke(c, (1.0, 0.70, 0.30), INK, 9); c.move_to(60, 1562); c.curve_to(120, 1330, 200, 1300, 330, 1310); c.curve_to(460, 1290, 560, 1340, 620, 1562); c.close_path(); fillstroke(c, (0.84, 0.44, 0.30), INK, 10); [(c.save(), c.translate(x, y), [(c.move_to(q * 14, 0), c.line_to(q * 22, -34 - 10 * (q == 0))) for q in (-1, 0, 1)], stroke(c, GREEN, 9), c.restore()) for x, y in ((120, 1680), (960, 1640), (870, 1860), (60, 1860))]


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    m = at(ck, HOOK, 0.50); y = at(ck, HOOK, 0.80); bg(c, SKYO, DIRT); cam(c, z=1.02 + 0.04 * ease_inout((t - m) / 0.3), shake=kick(t, 0.03, 14) + kick(t, m, 24) + kick(t, y, 14), t=t); outback(c, t); hop = 150 * abs(math.sin(t * 5.2)) if t < m - 0.15 else 0
    roo(c, 540 if t > m - 0.15 else 540, 1790, 1.75, t, "proud" if t < y else "happy", "hips" if t < m else "up", (lambda: bean(c, 0, -16, 0.72, t, "happy", "up")) if t > m else None, False, 1, 0, hop); (puff(c, 540, 1800, ((t * 5.2 / math.pi) % 1) / 0.6, 1.2) if t < m - 0.15 else None)
    if t > m: k = ease_back((t - m) / 0.28); p = 1 + 0.06 * math.sin(t * 9); burst(c, 860, 1130, (t - m) / 0.4, 150, 290, 14, RED, 14); c.save(); c.translate(860, 1130); c.rotate(0.08); SC(c, k * p); c.arc(0, 0, 140, 0, 7); fillstroke(c, RED, WHITE, 16); c.arc(0, 0, 150, 0, 7); stroke(c, INK, 11); text(c, "x3", 0, 52, 150, WHITE); c.restore()
    tag(c, "G'DAY.", 230, 1080, ease_back((t - 0.3) / 0.25) if t > 0.3 else 0, 78, INK, WHITE, -0.06)


def s_lanes(c, ck, lips, t):
    t0 = ck.scene_t[LANES][0]; a, b = at(ck, LANES, 0.10), at(ck, LANES, 0.56); bg(c, (0.76, 0.90, 0.98), (0.60, 0.78, 0.48)); cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, b, 18), t=t); c.rectangle(60, 1010, 960, 1400); fillstroke(c, ROAD, INK, 12); [(c.rectangle(x - 8, 1010 + ((t * 120) % 130) + 130 * i - 130, 16, 70), c.set_source_rgb(*WHITE), c.fill()) for x in (380, 700) for i in range(9)]
    for i, x in enumerate((220, 860)):
        for j in range(3): v = ((t - t0) * 0.42 + j / 3 + 0.17 * i) % 1; y = 1980 - 900 * v; (c.save(), c.translate(x, y), c.rotate(-math.pi / 2), swimmer(c, 0, 0, 0.95, t * 1.4 + j, 1, 0, "calm"), c.restore()) if t > a else None
    if t > b: v = clamp((t - b) / 2.2); [bean(c, 540, 1130 + 760 * ((v + q) % 1.0), 1.15, t, "happy", "up", 0.1 * math.sin(t * 8)) for q in (0,)]; [(c.move_to(500, 1300 + 200 * i), c.line_to(540, 1340 + 200 * i), c.line_to(580, 1300 + 200 * i), c.set_source_rgba(1, 1, 1, 0.45), c.set_line_width(18), c.stroke()) for i in range(3)]
    rrect(c, 30, 960, 1020, 80, 14); fillstroke(c, (0.80, 0.82, 0.86), INK, 12)
    for x, l1, l2, col, T_ in ((220, "SPERM", "ONLY", BLUE, a), (860, "SPERM", "ONLY", BLUE, a + 0.15), (540, "BABY", "EXIT", GREEN, b)):
        k = ease_back((t - T_) / 0.28) if t > T_ else 0; c.save(); c.translate(x, 850); SC(c, k); rrect(c, -146, -130, 292, 236, 22); fillstroke(c, col, INK, 12); rrect(c, -132, -116, 264, 208, 16); stroke(c, WHITE, 6); text(c, l1, 0, -26, 62, WHITE); text(c, l2, 0, 54, 62, WHITE); c.restore()


def s_bean(c, ck, lips, t):
    t0 = ck.scene_t[BEAN][0]; m = at(ck, BEAN, 0.52); u = ease_inout((t - m) / max(0.8, ck.times[BEAN][1] - m)); bg(c, SKYO, DIRT); cam(c, z=1.03, shake=kick(t, t0 + 0.5, 12), t=t)
    if t < m:
        c.save(); c.translate(540, 1500); c.scale(1, 0.30); c.arc(0, 0, 440, 0, 7); c.restore(); fillstroke(c, WHITE, INK, 12); [(c.save(), c.translate(x, 1420), c.rotate(r), c.scale(1.5, 1), c.arc(0, 0, 52, 0, 7), c.restore(), fillstroke(c, col, INK, 10), c.arc(x - 24, 1398, 10, 0, 7), c.set_source_rgba(1, 1, 1, 0.8), c.fill()) for x, r, col in ((300, 0.3, GREEN), (480, -0.2, GOLD), (800, 0.2, BLUE))]; k = ease_back((t - t0 - 0.35) / 0.3) if t > t0 + 0.35 else 0; bean(c, 640, 1360, 1.5 * k, t, "happy", "up"); tag(c, "NOT CANDY", 700, 1130, ease_back((t - t0 - 0.8) / 0.25) if t > t0 + 0.8 else 0, 76, WHITE, RED, 0.05); tag(c, "JELLYBEANS", 540, 1660, 1, 66, INK, WHITE)
    else:
        c.move_to(120, -300); c.curve_to(130, 500, 330, 1200, 300, 2400); c.line_to(1400, 2400); c.line_to(1400, -300); c.close_path(); fillstroke(c, BELLY, INK, 13); r = random.Random(5); [(c.move_to(X, Y), c.rel_line_to(-10, 34), stroke(c, (0.90, 0.74, 0.58), 7)) for X, Y in [(r.uniform(420, 1040), r.uniform(720, 1850)) for _ in range(46)]]
        c.move_to(420, 1010); c.curve_to(560, 1090, 880, 1090, 1010, 1010); c.curve_to(1050, 760, 900, 690, 715, 690); c.curve_to(530, 690, 380, 760, 420, 1010); c.close_path(); c.set_source_rgb(0.62, 0.36, 0.30); c.fill_preserve(); stroke(c, INK, 12); X, Y = 690 + 60 * math.sin(u * 9), 1760 - 760 * u; [(c.arc(690 + 60 * math.sin(q * 9), 1760 - 760 * q, 7, 0, 7), c.set_source_rgb(*RED), c.fill()) for q in [i / 22 for i in range(23)] if q < u]; c.move_to(X, Y - 40); c.line_to(700, 1010); stroke(c, INK, 6); bean(c, X, Y, 1.15, t, "happy", "up", 0.25 * math.sin(t * 9), True, True); tag(c, "POUCH", 715, 800, 1, 84, WHITE, GREEN, -0.02); tag(c, "NO HELP. NO ROPE.", 330, 1800, ease_back((t - m - 0.7) / 0.25) if t > m + 0.7 else 0, 54, WHITE, RED, -0.04) if False else None


def s_pause(c, ck, lips, t):
    t0 = ck.scene_t[PAUSE][0]; m = at(ck, PAUSE, 0.62); fr = t if t < m else m; bg(c, (0.94, 0.86, 0.92), (0.72, 0.56, 0.66)); cam(c, z=1.03, shake=kick(t, m, 22), t=t); [(rrect(c, 90 + 320 * i, 1500, 260, 60, 20), fillstroke(c, TEAL, INK, 11), rrect(c, 90 + 320 * i, 1300, 260, 210, 26), fillstroke(c, TEAL, INK, 11), c.rectangle(110 + 320 * i, 1560, 24, 130), fillstroke(c, INK, INK, 2), c.rectangle(306 + 320 * i, 1560, 24, 130), fillstroke(c, INK, INK, 2)) for i in range(3)]; rrect(c, 300, 700, 480, 200, 18); fillstroke(c, (0.12, 0.12, 0.16), INK, 12); text(c, "NOW SERVING", 540, 770, 50, WHITE); text(c, "BABY NO. 1", 540, 862, 72, (1.0, 0.40, 0.36))
    embryo(c, 540, 1400 + (0 if t > m else 12 * math.sin(fr * 6)), 1.75, fr, "happy"); c.save(); c.translate(700, 1520); c.rotate(0.12); rrect(c, -62, -46, 124, 92, 10); fillstroke(c, PAPER, INK, 8); text(c, "NO. 2", 0, 18, 46, INK); c.restore()
    c.save(); c.translate(200, 1110); c.arc(0, 0, 84, 0, 7); fillstroke(c, WHITE, INK, 11); a = fr * 3; c.move_to(0, 0); c.line_to(60 * math.sin(a), -60 * math.cos(a)); c.move_to(0, 0); c.line_to(38 * math.sin(a / 6), -38 * math.cos(a / 6)); stroke(c, INK, 10); c.restore()
    if t > m: c.rectangle(-300, -300, 1700, 2600); c.set_source_rgba(0.45, 0.62, 0.92, 0.30); c.fill(); k = ease_back((t - m) / 0.25); c.save(); c.translate(540, 1130); SC(c, k); [(rrect(c, d * 62 - 38, -110, 76, 220, 14), fillstroke(c, WHITE, INK, 13)) for d in (-1, 1)]; c.restore(); tag(c, "PAUSED", 540, 1780, k, 110, WHITE, BLUE, -0.03)


def s_three(c, ck, lips, t):
    t0 = ck.scene_t[THREE][0]; T = [at(ck, THREE, f) for f in (0.46, 0.64, 0.86)]; bg(c, SKYO, DIRT); cam(c, z=1.03, shake=sum(kick(t, q, 13) for q in T), t=t); outback(c, t); roo(c, 610, 1800, 1.80, t, "tired", "shrug", lambda: bean(c, 0, -16, 0.80, t, "happy", "up"), False, 1, 0)
    joey(c, 210, 1810 - 40 * abs(math.sin(t * 6)), 0.95, t + 1)
    if t > T[2]: k = ease_back((t - T[2]) / 0.3); c.move_to(655, 1640); c.line_to(860, 1400); stroke(c, INK, 8); c.save(); c.translate(890, 1330); SC(c, k); c.arc(0, 0, 128, 0, 7); fillstroke(c, (1.0, 0.86, 0.88), INK, 13); embryo(c, 0, 0, 0.95, T[2], "happy"); [(rrect(c, 60 + d * 16 - 9, 40, 18, 56, 4), fillstroke(c, WHITE, INK, 6)) for d in (-1, 1)]; c.restore()
    for i, (T_, x, y, lab) in enumerate(((T[0], 210, 1290, "1"), (T[1], 420, 1470, "2"), (T[2], 890, 1150, "3"))): k = ease_back((t - T_) / 0.22) if t > T_ else 0; c.save(); c.translate(x, y); SC(c, k); c.arc(0, 0, 64, 0, 7); fillstroke(c, (BLUE, RED, GREEN)[i], INK, 11); text(c, lab, 0, 32, 92, WHITE); c.restore()


def s_milk(c, ck, lips, t):
    t0 = ck.scene_t[MILK][0]; a, b = at(ck, MILK, 0.40), at(ck, MILK, 0.62); bg(c, (0.86, 0.94, 0.92), (0.66, 0.78, 0.76)); cam(c, z=1.03, shake=kick(t, a, 14) + kick(t, b, 14), t=t); rrect(c, 130, 700, 820, 620, 40); fillstroke(c, RED, INK, 14); text(c, "MOM'S MILK BAR", 540, 800, 78, WHITE); rrect(c, 180, 1300, 720, 60, 14); fillstroke(c, (0.70, 0.74, 0.80), INK, 12); rrect(c, 160, 1640, 760, 60, 14); fillstroke(c, (0.70, 0.74, 0.80), INK, 12); [(c.rectangle(x, 1700, 40, 140), fillstroke(c, (0.60, 0.64, 0.70), INK, 10)) for x in (200, 840)]
    for x, T_, l1, l2, col in ((330, a, "NEWBORN", "MIX", (0.80, 0.94, 1.0)), (750, b, "BIG KID", "MIX", (1.0, 0.95, 0.78))):
        rrect(c, x - 160, 850, 320, 230, 20); fillstroke(c, WHITE, INK, 11); text(c, l1, x, 945, 50, INK); text(c, l2, x, 1035, 60, RED); rrect(c, x - 34, 1340, 68, 90, 10); fillstroke(c, (0.60, 0.64, 0.70), INK, 10); f = clamp((t - T_) / 0.9)
        if 0 < f < 1: c.rectangle(x - 13, 1430, 26, 200); c.set_source_rgb(*col); c.fill()
        c.move_to(x - 76, 1450); c.line_to(x + 76, 1450); c.line_to(x + 58, 1636); c.line_to(x - 58, 1636); c.close_path(); c.set_source_rgba(1, 1, 1, 0.5); c.fill_preserve(); stroke(c, INK, 10); h = 150 * f; (c.move_to(x - 58 - 0.097 * h + 4, 1632 - h), c.line_to(x + 58 + 0.097 * h - 4, 1632 - h), c.line_to(x + 54, 1632), c.line_to(x - 54, 1632), c.close_path(), c.set_source_rgb(*col), c.fill()) if h > 4 else None; k = ease_back((t - T_) / 0.22) if t > T_ else 0.6; c.arc(x, 1205, 52 * max(0.8, k), 0, 7); fillstroke(c, GREEN if t > T_ else WHITE, INK, 10)
    bean(c, 330, 1570, 0.01, t); bean(c, 110, 1560, 1.25, t, "happy", "up"); joey(c, 965, 1830, 0.62, t); tag(c, "AT THE SAME TIME", 540, 1790, ease_back((t - at(ck, MILK, 0.86)) / 0.25) if t > at(ck, MILK, 0.86) else 0, 66, INK, GOLD, -0.02)


def s_human(c, ck, lips, t):
    t0 = ck.scene_t[HUMAN][0]; m, n = at(ck, HUMAN, 0.34), at(ck, HUMAN, 0.74); bg(c, (0.90, 0.86, 1.0), (0.70, 0.64, 0.86)); cam(c, z=1.03, shake=kick(t, m, 16) + kick(t, n, 16), t=t); character(c, "girl", 230, 1810, 3.1, "deadpan" if t < m else "shocked" if t < m + 0.8 else "wave", t, 1, t % 3 < 0.1); k = ease_back((t - m) / 0.35) if t > m else 0
    if k > 0.02:
        c.arc(230, 1530, 15, 0, 7); fillstroke(c, PINK, INK, 7); c.move_to(252, 1524); c.line_to(440, 1400); c.set_dash([18, 14]); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.set_dash([]); c.save(); c.translate(705, 1270); SC(c, k); rrect(c, -300, -230, 600, 460, 50); fillstroke(c, (1.0, 0.90, 0.92), INK, 16); q = 12 * math.sin(t * 5); womb(c, -138, 10 + q, 0.76, t, "happy", "down"); womb(c, 138, 10 - q, 0.76, t + 1, "happy", "down"); heart(c, 0, -120, 0.62, RED); c.restore(); tag(c, "TWO WOMBS", 705, 940, k, 84, WHITE, RED, -0.02)
    if t > n: k = ease_back((t - n) / 0.28); c.save(); c.translate(690, 1690); SC(c, k); rrect(c, -330, -100, 660, 200, 26); fillstroke(c, WHITE, INK, 12); text(c, "1 IN 2,000", 0, -4, 100, BLUE); text(c, "WOMEN", 0, 72, 60, INK); c.restore()


def s_pouch(c, ck, lips, t):
    t0 = ck.scene_t[POUCH][0]; m = at(ck, POUCH, 0.30); bg(c, SKYO, DIRT); cam(c, z=1.03 + 0.03 * ease_inout((t - m) / 0.5), shake=kick(t, m, 14), t=t); outback(c, t); roo(c, 720, 1810, 1.62, t, "proud", "hips", lambda: bean(c, 0, -16, 0.80, t, "happy", "up"), True); character(c, "girl", 250, 1810, 2.7, "deadpan" if t < m + 0.3 else "shrug", t, 1, t % 3.1 < 0.1); c.save(); c.translate(250, 1810); c.scale(2.7, 2.7); c.translate(0, 1.6 * math.sin(t * 2.2 + 1.7)); c.move_to(-19, -112); c.curve_to(-8, -106, 8, -106, 19, -112); c.curve_to(22, -86, 12, -80, 0, -80); c.curve_to(-12, -80, -22, -86, -19, -112); c.close_path(); c.set_dash([5, 4]); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke(); c.set_dash([]); c.restore(); tag(c, "NO POUCH", 285, 1040, ease_back((t - m) / 0.28) if t > m else 0, 70, WHITE, RED, -0.04); tag(c, "GOT SNACKS IN MINE", 700, 830, ease_back((t - m - 0.7) / 0.28) if t > m + 0.7 else 0, 52, INK, WHITE, 0.03)


DRAW = [s_hook, s_lanes, s_bean, s_pause, s_three, s_milk, s_human, s_pouch]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"boings": 1.6, "tadar": 0.7, "honk": 0.5, "popl": 0.2, "exitd": 0.6, "plinkb": 0.3, "climb": 1.6, "muzak": 1.6, "pausew": 0.5, "countd": 0.22, "pourr": 0.9, "zipr": 0.4, "dingr3": 0.5, "wompw": 0.8}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.03, "boings"), (A(HOOK, 0.50), "tadar"), (A(LANES, 0.10), "popl"), (A(LANES, 0.10) + 0.15, "popl"), (A(LANES, 0.10) + 0.6, "honk"), (A(LANES, 0.56), "exitd"), (S(BEAN) + 0.35, "plinkb"), (A(BEAN, 0.52) + 0.1, "climb"), (S(PAUSE) + 0.1, "muzak"), (A(PAUSE, 0.62), "pausew"), (A(MILK, 0.40), "pourr"), (A(MILK, 0.62), "pourr"), (A(HUMAN, 0.34), "zipr"), (A(HUMAN, 0.74), "dingr3"), (A(POUCH, 0.30), "wompw")]
    ev += [(A(THREE, f), "countd") for f in (0.46, 0.64, 0.86)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs))
    if kind == "boings": q = t % 0.6; return 0.10 * S(170 + 420 * q + 30 * np.sin(2 * np.pi * 18 * q)) * np.exp(-q * 6) * np.minimum(1, (d - t) * 5)
    if kind == "tadar": return arp((587, 740, 880, 1175), 0.07, 0.05)
    if kind == "honk": return 0.05 * (np.sign(S(415)) + np.sign(S(523))) * 0.5 * ((t < 0.13) | ((t > 0.2) & (t < 0.42)))
    if kind == "popl": return 0.11 * S(480 + 1500 * t) * np.exp(-t * 24)
    if kind == "exitd": return arp((784, 1047, 1319), 0.08, 0.05, 6)
    if kind == "plinkb": return 0.12 * S(1200 + 500 * t) * np.exp(-t * 16)
    if kind == "climb": q = t % 0.2; return 0.08 * S(420 + 420 * t / d + 500 * q) * np.exp(-q * 20)
    if kind == "muzak": return arp((392, 494, 587, 494, 440, 523, 659), 0.21, 0.035, 5)
    if kind == "pausew": return 0.11 * S(700 * (1 - t / d) + 60) * np.exp(-t * 3)
    if kind == "countd": return 0.13 * S(880) * np.exp(-t * 18)
    if kind == "pourr": return 0.08 * (nz - lo(5)) * 0.6 * fade + 0.06 * S(380 + 500 * t / d + 60 * np.sin(2 * np.pi * 13 * t)) * fade
    if kind == "zipr": return 0.10 * S(400 + 1000 * t / d) * fade
    if kind == "dingr3": return 0.08 * (S(1319) + 0.4 * S(2637)) * np.exp(-t * 7)
    return 0.09 * S(np.where(t < 0.35, 311, 233) * (1 + 0.01 * np.sin(2 * np.pi * 6 * t))) * fade
