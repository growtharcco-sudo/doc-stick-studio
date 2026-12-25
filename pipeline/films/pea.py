"""182 "It was a pea": hand-animated Reel. A scary shadow, a brave surgeon and one very comfortable vegetable."""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval
from films.octoheart import confetti
from films.twowombs import page
from films.cone import lungs, tunnel

# beats (briefs/182_it_was_a_pea.json)
HOOK, COUGH, TESTS, FOUND, HOW, LIGHT, DINNER, END = range(8)
SHOTS = [HOOK, COUGH, TESTS, FOUND, HOW, LIGHT, DINNER, END]
PEA, PEA2, LEAF, LEAF2, SKIN, HAIR, CARD, XRAY, BONE, FLESH, FLESH2, WOOD, WOOD2, STEEL, SHEET, TEAL = (0.52, 0.80, 0.32), (0.32, 0.60, 0.22), (0.38, 0.72, 0.34), (0.20, 0.48, 0.22), (0.99, 0.87, 0.78), (0.94, 0.94, 0.96), (0.58, 0.42, 0.66), (0.06, 0.10, 0.20), (0.78, 0.92, 1.0), (0.98, 0.68, 0.68), (0.86, 0.44, 0.50), (0.72, 0.50, 0.33), (0.50, 0.33, 0.22), (0.82, 0.86, 0.90), (0.74, 0.88, 0.96), (0.32, 0.72, 0.70)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))
at = lambda ck, b, f: ck.times[b][0] + (ck.times[b][1] - ck.times[b][0]) * f
pop = lambda t, t0, d=0.28: ease_back((t - t0) / d) if t > t0 else 0


# ------------------------------------------------------------------ cast
def leaf(c, x, y, r, s):
    if s < 0.02: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.move_to(0, 0); c.curve_to(26, -46, 84, -46, 112, 0); c.curve_to(84, 40, 26, 40, 0, 0); c.close_path(); fillstroke(c, LEAF, INK, 9); c.move_to(12, 0); c.line_to(88, 0); stroke(c, LEAF2, 6); c.restore()


def pea(c, x, y, s, t, mood="happy", grow=0.0, r=0.0, arms=False, legs=False):
    """The star. (x, y) = centre, radius ~100*s. grow 0..1 raises the sprout. mood: happy | smug | shock | sleepy | mad."""
    if s < 0.03: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    if grow > 0.02:
        h = 190 * grow; sw = 14 * math.sin(t * 3); c.move_to(0, -80); c.curve_to(-26, -80 - h * 0.4, 30 + sw, -80 - h * 0.6, 8 + sw, -80 - h); stroke(c, INK, 27); c.move_to(0, -80); c.curve_to(-26, -80 - h * 0.4, 30 + sw, -80 - h * 0.6, 8 + sw, -80 - h); stroke(c, LEAF, 13); [leaf(c, 8 + sw, -80 - h, a + 0.1 * math.sin(t * 4 + a), 0.95 * grow) for a in (-0.45, math.pi + 0.45)]
    if legs: [(c.move_to(d * 32, 84), c.line_to(d * 34, 146), c.line_to(d * 34 + d * 20, 146)) for d in (-1, 1)]; stroke(c, INK, 13)
    if arms:
        w = 22 * math.sin(t * 9)
        for d, hx, hy in ((-1, -156, 30), (1, 158, -64 + w)): c.move_to(d * 88, 6); c.curve_to(d * 120, 26, d * 140, 10, hx, hy); stroke(c, INK, 13); c.arc(hx, hy, 14, 0, 7); fillstroke(c, PEA, INK, 7)
    c.arc(0, 0, 100, 0, 7); fillstroke(c, PEA, INK, 13); c.arc(-34, -42, 24, 0, 7); c.set_source_rgba(1, 1, 1, 0.42); c.fill()
    for d in (-1, 1):
        if mood == "sleepy": c.new_sub_path(); c.arc(d * 33, -4, 15, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 8)
        else:
            c.arc(d * 33, -6, 22 if mood != "shock" else 26, 0, 7); fillstroke(c, WHITE, INK, 7); c.arc(d * 33 + (6 if mood == "smug" else 0), -4, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
            if mood == "smug": c.rectangle(d * 33 - 27, -32, 54, 24); c.save(); c.clip(); c.arc(d * 33, -6, 25.5, 0, 7); c.set_source_rgb(*PEA2); c.fill(); c.restore(); c.move_to(d * 33 - 24, -9); c.line_to(d * 33 + 24, -9); stroke(c, INK, 7)
            if mood == "mad": c.move_to(d * 12, -32); c.line_to(d * 56, -46); stroke(c, INK, 10)
        oval(c, d * 64, 24, 14, 9); c.set_source_rgba(*RED, 0.35); c.fill()
    if mood == "shock": oval(c, 0, 44, 14, 17); c.set_source_rgb(*INK); c.fill()
    elif mood == "mad": c.new_sub_path(); c.arc(0, 58, 20, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 9)
    elif mood == "sleepy": oval(c, 0, 40, 9, 9); c.set_source_rgb(*INK); c.fill()
    else: c.new_sub_path(); c.arc(0, 24, 25, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 9)
    c.restore()


def grandpa(c, x, y, s, t, mood="happy", hands=((-44, -96), (44, -96)), lean=0.0, face=1, gown=False):
    """75 and unbothered: round glasses, white side hair, moustache, cardigan. mood: happy | cough | worry | laugh | gape."""
    if s < 0.03: return
    col = SHEET if gown else CARD; c.save(); c.translate(x, y); c.rotate(lean); c.scale(s * face, s); [(c.move_to(d * 13, -58), c.line_to(d * 15, -3), c.line_to(d * 28, -2)) for d in (-1, 1)]; stroke(c, INK, 8); b = 1.5 * math.sin(t * 2.2) + (5 * abs(math.sin(t * 11)) if mood == "laugh" else 0); c.translate(0, b)
    c.move_to(-22, -172); c.line_to(22, -172); c.curve_to(38, -130, 38, -90, 34, -50); c.line_to(-34, -50); c.curve_to(-38, -90, -38, -130, -22, -172); c.close_path(); fillstroke(c, col, INK, 5.5)
    if not gown: c.move_to(-11, -170); c.line_to(0, -132); c.line_to(11, -170); c.close_path(); fillstroke(c, WHITE, INK, 4); c.move_to(0, -132); c.line_to(0, -52); stroke(c, INK, 4); [(c.arc(8, q, 3.4, 0, 7), c.set_source_rgb(*GOLD), c.fill()) for q in (-112, -90, -68)]
    else: [(c.arc(q, w, 3.4, 0, 7), c.set_source_rgb(*BLUE), c.fill()) for q, w in ((-16, -130), (12, -118), (-6, -98), (18, -84), (-20, -72))]
    for d, (hx, hy) in zip((-1, 1), hands):
        mx, my = (d * 23 + hx) / 2 + d * 11, (-160 + hy) / 2 + 10
        for q, lw in ((INK, 17), (col, 9)): c.move_to(d * 22, -160); c.line_to(mx, my); c.line_to(hx, hy); stroke(c, q, lw)
        c.arc(hx, hy, 10, 0, 7); fillstroke(c, SKIN, INK, 4.5)
    c.translate(0, -208); [(c.arc(d * 31, -2, 15, 0, 7), fillstroke(c, HAIR, INK, 4.5)) for d in (-1, 1)]; c.arc(0, 0, 33, 0, 7); fillstroke(c, SKIN, INK, 5.5); c.move_to(-8, -31); c.curve_to(-2, -46, 10, -44, 14, -36); stroke(c, INK, 4)
    for d in (-1, 1):
        c.arc(d * 13, -4, 11.5, 0, 7); fillstroke(c, (0.94, 0.98, 1.0), INK, 3.8)
        if mood in ("happy", "laugh"): c.new_sub_path(); c.arc(d * 13, -1, 5.5, 1.1 * math.pi, 1.9 * math.pi); stroke(c, INK, 3.4)
        elif mood == "cough": [(c.move_to(d * 13 - 5, -4 - e * 4), c.line_to(d * 13 + 5, -4 + e * 4)) for e in (-1, 1)]; stroke(c, INK, 3.4)
        else: c.arc(d * 13, -3, 3.8, 0, 7); c.set_source_rgb(*INK); c.fill()
        if mood == "worry": c.move_to(d * 6, -22); c.line_to(d * 20, -17); stroke(c, INK, 3.6)
    c.move_to(-2, -4); c.line_to(2, -4); stroke(c, INK, 3.4)
    if mood in ("cough", "gape", "laugh"): oval(c, 0, 20, 9, 8 if mood != "laugh" else 9); fillstroke(c, (0.45, 0.08, 0.12), INK, 3.5)
    elif mood == "worry": c.new_sub_path(); c.arc(0, 26, 8, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 3.6)
    else: c.new_sub_path(); c.arc(0, 14, 8, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 3.6)
    [(c.move_to(0, 8), c.curve_to(d * 6, 5, d * 16, 8, d * 19, 15), c.curve_to(d * 12, 16, d * 5, 14, 0, 12), c.close_path()) for d in (-1, 1)]; fillstroke(c, HAIR, INK, 3); c.restore()


def xray(c, t, spot=1.0):
    """Chest film with one very suspicious spot at (690, 1390)."""
    rrect(c, 120, 890, 840, 930, 26); fillstroke(c, (0.10, 0.17, 0.32), STEEL, 16); c.save(); rrect(c, 130, 900, 820, 910, 20); c.clip(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    [oval(c, 540 + d * 185, 1370, 150, 330, d * -0.10) for d in (-1, 1)]; c.set_source_rgba(0.02, 0.05, 0.12, 0.85); c.fill(); c.move_to(540, 860); c.line_to(540, 1840); c.set_source_rgba(*BONE, 0.55); c.set_line_width(40); c.stroke(); [(c.move_to(500, 930 + 74 * i), c.line_to(580, 930 + 74 * i)) for i in range(13)]; c.set_source_rgba(0.10, 0.17, 0.32, 0.8); c.set_line_width(9); c.stroke()
    [(c.move_to(540 + d * 24, 1010 + 98 * i), c.curve_to(540 + d * 190, 950 + 98 * i, 540 + d * 340, 1030 + 98 * i, 540 + d * 330, 1130 + 98 * i)) for d in (-1, 1) for i in range(7)]; c.set_source_rgba(*BONE, 0.40); c.set_line_width(25); c.stroke()
    if spot > 0.03: g = 1 + 0.06 * math.sin(t * 6); [(oval(c, 690, 1390, r * spot * g, r * 0.88 * spot * g), c.set_source_rgba(0.86, 0.95, 1.0, a), c.fill()) for r, a in ((112, 0.18), (86, 0.30), (60, 0.55))]
    c.restore()


def pipe_label(c, s, x, y, col, k): tag(c, s, x, y, k, 62, WHITE, col)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.36), at(ck, HOOK, 0.82); z = 1.02 + 0.30 * ease_inout((t - a) / max(m - a, 0.1)) if t < m else 1.02; bg(c, XRAY, XRAY, False); cam(c, z=z, y=960 + 230 * clamp((z - 1.02) / 0.3) if t < m else CY, shake=kick(t, m, 32), t=t) if t < m else cam(c, z=1.02, shake=kick(t, m, 32), t=t); xray(c, t, 1 if t < m else 0)
    if t < m:
        if t > 0.5: c.arc(690, 1390, 165 + 9 * math.sin(t * 7), 0, 7 if t > 0.9 else 7 * (t - 0.5) / 0.4); stroke(c, RED, 15)
        tag(c, "UH OH.", 540, 790, pop(t, 0.45), 120, WHITE, RED, -0.03) if t < a else None
    else: k = pop(t, m, 0.35); burst(c, 600, 1500, (t - m) / 0.5, 250, 560, 20, GOLD, 17); pea(c, 600, 1580, 1.85 * k, t, "happy", 0.9 * ease_out((t - m) / 0.6), arms=True); tag(c, "A PEA?!", 540, 790, pop(t, m), 140, INK, GOLD, -0.03)


def s_cough(c, ck, lips, t):
    t0 = ck.scene_t[COUGH][0]; a, m = at(ck, COUGH, 0.34), at(ck, COUGH, 0.70)
    if t < m:
        co = t > a - 0.1; h = co and (t * 2.6) % 1 < 0.5; bg(c, (0.98, 0.92, 0.80), (0.80, 0.62, 0.48)); cam(c, z=1.03, shake=9 if h else 0, t=t); grandpa(c, 360, 1860, 3.4, t, "cough" if co else "happy", ((-44, -96), (26, -176)) if co else ((-44, -96), (44, -96)), 0.10 if h else 0)
        if co: [(c.save(), c.translate(480, 1190), c.rotate(-0.5 + 0.34 * i), c.move_to(70, 0), c.line_to(130 + 50 * ((t * 2.6) % 0.5) * 2, 0), stroke(c, INK, 13), c.restore()) for i in range(4) if h]; page(c, 800, 1420, 1.0 + 0.10 * h, "MONTH", str(1 + int((t - a + 0.1) * 2.6) % 6 if t < a + 2.2 else 6), r=0.05); tag(c, "COUGH! COUGH!", 540, 780, 1 + 0.10 * h, 100, WHITE, RED, -0.03)
        else: tag(c, "AGE: 75", 540, 780, pop(t, t0 + 0.15), 110, INK, WHITE, -0.02)
        return
    q = ease_inout((t - m - 0.15) / 0.7); bg(c, (1.0, 0.90, 0.88), (0.94, 0.74, 0.74)); cam(c, z=1.03, shake=kick(t, m, 16) + 5 * (0 < q < 1), t=t)
    for d in (-1, 1): c.save(); c.rectangle(540 if d > 0 else -200, 700, 740, 1300); c.clip(); k = 1 - 0.45 * q if d > 0 else 1; c.translate(540, 1090); c.scale(1, 1); c.translate(-540, -1090); (c.translate(540, 1150), c.scale(k, 1 - 0.35 * q), c.translate(-540, -1150)) if d > 0 else None; lungs(c, 540, 1390, 1.75, t, FLESH if d < 0 else tuple(u + (v - u) * q * 0.6 for u, v in zip(FLESH, (0.62, 0.56, 0.70))), INK, "happy" if d < 0 and q < 0.3 else "sad"); c.restore()
    [(c.save(), c.translate(860 + 60 * u, 1500 - 140 * u), c.scale(1 + u, 1 + u), oval(c, 0, 0, 22, 16), c.set_source_rgba(1, 1, 1, 0.9 * (1 - u)), c.fill(), c.restore()) for u in ((t * 1.6 + i / 4) % 1 for i in range(4)) if q > 0]; tag(c, "PFFFFT...", 540, 780, pop(t, m + 0.1), 118, INK, WHITE, 0.02)


def s_tests(c, ck, lips, t):
    t0 = ck.scene_t[TESTS][0]; a, m = at(ck, TESTS, 0.26), at(ck, TESTS, 0.68)
    if t < m:
        bg(c, (0.88, 0.95, 0.95), (0.66, 0.78, 0.80)); T_ = [a + 0.25 + i * (m - a - 0.7) / 2 for i in range(3)]; cam(c, z=1.03, shake=sum(kick(t, q, 20, 0.25) for q in T_), t=t)
        for i, q in enumerate(T_): x = 215 + 325 * i; k = pop(t, t0 + 0.12 + 0.12 * i); c.save(); c.translate(x, 1330); c.rotate((-0.05, 0.03, 0.06)[i]); SC(c, k); rrect(c, -145, -270, 290, 560, 12); fillstroke(c, PAPER, INK, 12); text(c, f"TEST {i + 1}", 0, -180, 62, INK); [(c.rectangle(-105, -130 + 44 * j, 210 - 50 * (j % 2), 14), c.set_source_rgba(0, 0, 0, 0.22), c.fill()) for j in range(4)]; text(c, "CANCER?", 0, 110, 52, INK); c.restore(); slam(c, "NO", x, 1575, 140, t, q, -0.12, PEA2) if t > q else None
        tag(c, "SO WHAT IS IT?" if t > T_[2] else "WAITING...", 540, 780, pop(t, T_[2] + 0.1 if t > T_[2] + 0.1 else t0 + 0.15), 100, INK, GOLD if t > T_[2] else WHITE, -0.02); return
    bg(c, (0.13, 0.17, 0.28), (0.20, 0.25, 0.36)); cam(c, z=1.03 + 0.05 * clamp((t - m) / 1.5), shake=kick(t, m, 14), t=t); c.move_to(420, 1195); c.line_to(1250, 900); c.line_to(1250, 1700); c.close_path(); c.set_source_rgba(1, 0.96, 0.66, 0.38); c.fill(); character(c, "doc", 380, 1870, 3.5, "point", t, 1, False, lips.level(t)); b = 1.6 * math.sin(t * 2.2) * 3.5; c.save(); c.translate(380, 1870 + b); c.scale(3.5, 3.5); rrect(c, -27, -198, 54, 27, 9); fillstroke(c, TEAL, INK, 5); c.arc(20, -226, 12, 0, 7); fillstroke(c, GOLD, INK, 5); c.restore(); tag(c, "GOING IN.", 540, 780, pop(t, m), 122, WHITE, TEAL, -0.02)


def s_found(c, ck, lips, t):
    t0 = ck.scene_t[FOUND][0]; a, m = at(ck, FOUND, 0.26), at(ck, FOUND, 0.52); bg(c, FLESH2, FLESH2, False); cam(c, z=1.03 + 0.05 * clamp((t - t0) / 1.0), shake=kick(t, a, 22), t=t); tunnel(c, t)
    if t < a: X, Y = 540 + 200 * math.sin(t * 4), 1300 + 120 * math.cos(t * 3); c.push_group(); c.rectangle(-300, -300, 1700, 2600); c.set_source_rgba(0.05, 0.02, 0.06, 0.82); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.arc(X, Y, 210, 0, 7); c.fill(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint(); [(c.arc(540 + d * 34, 1370, 13, 0, 7), c.set_source_rgb(1, 1, 1), c.fill()) for d in (-1, 1) if t % 1.1 > 0.12]; tag(c, "HELLO?", 540, 790, pop(t, t0 + 0.1), 108, INK, WHITE, -0.02); return
    k = pop(t, a, 0.35); oval(c, 540, 1660, 330, 70); fillstroke(c, FLESH2, INK, 12); pea(c, 540, 1530, 1.65 * k, t, "smug" if t > a + 0.5 else "shock", 0.75 * clamp((t - a) / 0.6), arms=False)
    if t < m: [(c.save(), c.translate(540, 1420), c.rotate(i * math.pi / 8 + t * 0.4), c.move_to(0, -420), c.line_to(0, -500), stroke(c, GOLD, 17), c.restore()) for i in range(16)]; tag(c, "FOUND IT!", 540, 780, pop(t, a), 128, INK, GOLD, -0.02)
    else: j = pop(t, m); c.save(); c.translate(870, 1360); SC(c, j); rrect(c, -50, -330, 100, 640, 10); fillstroke(c, GOLD, INK, 12); [(c.move_to(-46, -290 + 58 * i), c.line_to(-46 + (52 if i % 5 == 0 else 28), -290 + 58 * i)) for i in range(11)]; stroke(c, INK, 7); c.restore(); tag(c, "HALF AN INCH LONG", 540, 780, pop(t, m), 84, INK, WHITE, -0.02); speech(c, 330, 985, "DO YOU MIND?", pop(t, m + 0.5), (60, 190), 62)


def s_how(c, ck, lips, t):
    t0 = ck.scene_t[HOW][0]; a, m = at(ck, HOW, 0.38), at(ck, HOW, 0.62)
    if t < m:
        bg(c, (0.99, 0.90, 0.84), (0.92, 0.72, 0.68)); cam(c, z=1.03, shake=kick(t, a + 0.25, 18), t=t); P = lambda d: (c.move_to(540, 840), c.line_to(540, 1160), c.curve_to(540, 1330, 540 + d * 250, 1330, 540 + d * 250, 1520), c.line_to(540 + d * 250, 2000))
        for q, lw in ((INK, 218), (FLESH, 190)): [P(d) for d in (-1, 1)]; c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, q, lw)
        def pos(u, d):
            if u < 0.4: return 540, 840 + 320 * u / 0.4
            v = (u - 0.4) / 0.35
            if v < 1: return 540 + d * 250 * (3 * v * v - 2 * v ** 3), 1160 + 360 * v
            return 540 + d * 250, 1520 + 400 * (u - 0.75) / 0.25
        [pea(c, *pos(u, -1), 0.62, t + i, "happy", r=5 * u) for i, u in enumerate(((t - t0) * 0.75 + j / 3) % 1 for j in range(3))]
        if t > a - 0.45: u = min((t - a + 0.45) / 1.15, 0.86); pea(c, *pos(u, 1), 0.72, t, "shock", r=-6 * u)
        pipe_label(c, "STOMACH", 270, 1770, PEA2, 1); pipe_label(c, "LUNGS", 810, 1770, RED, 1); tag(c, "WRONG WAY!" if t > a + 0.2 else "DINNER TIME", 540, 780, pop(t, a + 0.2 if t > a + 0.2 else t0 + 0.12), 108, WHITE if t > a + 0.2 else INK, RED if t > a + 0.2 else WHITE, -0.02); return
    g = ease_inout((t - m - 0.6) / 0.9); bg(c, FLESH, FLESH2); cam(c, z=1.03, shake=kick(t, m, 10), t=t); [(c.move_to(-60, 1000 + 130 * i), c.curve_to(300, 940 + 130 * i, 700, 1080 + 130 * i, 1140, 1000 + 130 * i)) for i in range(3)]; c.set_source_rgba(*FLESH2, 0.6); c.set_line_width(22); c.stroke()
    pea(c, 540, 1480, 1.6, t, "sleepy" if g < 0.5 else "happy", g); oval(c, 540, 1650, 400, 120); fillstroke(c, (0.62, 0.86, 0.96), INK, 14); oval(c, 540, 1640, 330, 70); c.set_source_rgba(1, 1, 1, 0.35); c.fill(); [(c.arc(540 + 300 * math.sin(i * 2.4), 1640 - 110 * ((t * 0.8 + i / 9) % 1), 17, 0, 7), c.set_source_rgba(1, 1, 1, 0.7), c.fill_preserve(), stroke(c, INK, 5)) for i in range(9)]
    for i in range(3): x = 220 + 640 * (i == 1) + 740 * (i == 2) * 0; (c.move_to(x, 1330), [c.line_to(x + 22 * math.sin(j * 0.9 + t * 5), 1330 - 20 * j) for j in range(11)], c.set_source_rgba(1, 1, 1, 0.75), c.set_line_width(15), c.stroke()) if i < 2 else None
    tag(c, "WARM. WET. PERFECT.", 540, 780, pop(t, m), 80, INK, GOLD, -0.02); speech(c, 800, 1180, "SPA DAY!", pop(t, m + 0.8), (-80, 150), 70)


def s_light(c, ck, lips, t):
    t0 = ck.scene_t[LIGHT][0]; a, m = at(ck, LIGHT, 0.36), at(ck, LIGHT, 0.72)
    if t < m:
        g = ease_out(clamp((t - t0 - 0.1) / 0.8)); bg(c, (0.80, 0.94, 0.98), (0.58, 0.78, 0.50)); cam(c, z=1.03, shake=kick(t, a, 28) + 4 * (g < 1), t=t); S = 3.3; hx, hy = 540, 1880 - 208 * S
        for i in range(12): an = -math.pi / 2 + (i - 5.5) * 0.36; L = (300 + 70 * math.sin(i * 2.1)) * g; ex, ey = hx + L * math.cos(an) * 1.25, hy + L * math.sin(an) * 0.78; w = 20 * math.sin(t * 3 + i); (c.move_to(hx, hy), c.curve_to(hx + (ex - hx) * 0.4 - w, hy + (ey - hy) * 0.3, ex - 30 + w, ey + 60, ex, ey)); stroke(c, INK, 27); (c.move_to(hx, hy), c.curve_to(hx + (ex - hx) * 0.4 - w, hy + (ey - hy) * 0.3, ex - 30 + w, ey + 60, ex, ey)); stroke(c, LEAF, 13); [leaf(c, ex, ey, an + e, 0.95 * g) for e in (-0.8, 0.0, 0.8)]; pea(c, (hx + ex) / 2, (hy + ey) / 2 + 30, 0.27 * g, t + i) if i % 3 == 1 else None
        grandpa(c, 540, 1880, S, t, "gape" if g > 0.4 else "worry", ((-60, -190), (60, -190))); tag(c, "FULL JUNGLE?", 540, 740, pop(t, t0 + 0.12), 88, INK, WHITE, -0.02) if t < a else slam(c, "NOPE", 540, 1560, 230, t, a, -0.10); return
    bg(c, (0.05, 0.03, 0.08), (0.05, 0.03, 0.08), False); cam(c, z=1.03, shake=kick(t, m, 8), t=t)
    if t % 1.5 > 0.12: [(c.arc(540 + d * 75, 1360, 50, 0, 7), c.set_source_rgb(1, 1, 1), c.fill(), c.arc(540 + d * 75 + 18 * math.sin(t * 3), 1362, 20, 0, 7), c.set_source_rgb(*INK), c.fill()) for d in (-1, 1)]
    speech(c, 540, 1060, "WHO TURNED OFF THE SUN?", pop(t, m + 0.35), (0, 180), 58); tag(c, "NO LIGHT IN HERE", 540, 780, pop(t, m), 88, INK, GOLD, -0.02)


def s_dinner(c, ck, lips, t):
    t0 = ck.scene_t[DINNER][0]; a, m = at(ck, DINNER, 0.46), at(ck, DINNER, 0.84); bg(c, (0.90, 0.96, 0.98), (0.72, 0.82, 0.86)); cam(c, z=1.03, shake=kick(t, m, 28), t=t)
    if t < a: j = clamp((t - t0) / 1.0); grandpa(c, 300, 1870, 3.2, t, "happy", ((-44, -96), (62, -210)), gown=True); c.save(); c.translate(780, 1660); rrect(c, -130, -210, 260, 300, 30); fillstroke(c, (0.90, 0.97, 1.0), INK, 13); rrect(c, -146, -246, 292, 52, 16); fillstroke(c, STEEL, INK, 11); pea(c, 0, -20, 0.78, t, "mad", 0.42); c.restore(); tag(c, "BYE, PEA!", 540, 780, pop(t, t0 + 0.2), 118, WHITE, PEA2, -0.02); confetti(c, t, 26, 900); return
    o = t > m; u = ease_out((t - m) / 0.3) if o else 0; grandpa(c, 540, 1620, 3.0, t, "happy" if not o else "gape", ((-70, -110), (70, -110)) if not o else ((-62, -200), (62, -200)), gown=True); rrect(c, 60, 1610, 960, 70, 20); fillstroke(c, STEEL, INK, 13); c.rectangle(110, 1680, 860, 300); fillstroke(c, SHEET, INK, 12); oval(c, 540, 1604, 300, 46); fillstroke(c, WHITE, INK, 12)
    if o: [pea(c, 540 + dx, 1560 - dy - 16 * abs(math.sin(t * 7 + i)), 0.50, t + i, "happy") for i, (dx, dy) in enumerate(((-190, 0), (-95, 0), (0, 0), (95, 0), (190, 0), (-142, 78), (-47, 78), (47, 78), (142, 78), (-90, 150), (0, 156), (90, 150)))]
    c.save(); c.translate(540 + 420 * u, 1590 - 300 * u); c.rotate(0.95 * u); c.arc(0, 0, 270, math.pi, 0); c.close_path(); fillstroke(c, STEEL, INK, 14); c.arc(-90, -120, 60, 1.05 * math.pi, 1.45 * math.pi); stroke(c, WHITE, 16); c.arc(0, -286, 24, 0, 7); fillstroke(c, GOLD, INK, 10); c.restore(); tag(c, "DINNER IS SERVED" if not o else "SERIOUSLY?!", 540, 780, pop(t, a if not o else m), 88 if not o else 116, INK if not o else WHITE, WHITE if not o else RED, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a = at(ck, END, 0.30); e = ck.times[END][1] + 0.35
    if t < a: bg(c, (0.99, 0.94, 0.82), (0.84, 0.68, 0.50)); cam(c, z=1.03, shake=0, t=t); grandpa(c, 380, 1860, 3.6, t, "laugh", ((-44, -96), (74, -176)), gown=True); X, Y = 380 + 74 * 3.6, 1860 - 176 * 3.6; c.move_to(X, Y + 40); c.line_to(X + 90, Y - 60); stroke(c, INK, 24); [(c.move_to(X + 78 + 16 * i, Y - 80 + 16 * i), c.line_to(X + 120 + 16 * i, Y - 122 + 16 * i)) for i in range(3)]; stroke(c, INK, 11); pea(c, X + 160, Y - 150, 0.62, t, "shock"); tag(c, "HA HA HA!", 540, 780, pop(t, t0 + 0.12), 118, INK, GOLD, -0.03); return
    o = t > e; bg(c, (0.90, 0.95, 0.88), (0.68, 0.78, 0.64)); h = o and t < e + 0.35; cam(c, z=1.03, shake=kick(t, a, 12) + kick(t, e, 32), t=t); character(c, "doc", 400, 1870, 3.6, "point" if not o else "shocked" if t > e + 0.35 else "deadpan", t, 1, False, lips.level(t) if not o else 0.9 if h else 0, 0)
    if not o: c.save(); c.translate(810, 1330); SC(c, pop(t, a + 0.15)); lungs(c, 0, 0, 0.78, t, FLESH, INK, "happy"); c.restore(); tag(c, "COUGH WON'T QUIT?", 540, 740, pop(t, a), 84, INK, WHITE, -0.02); tag(c, "SEE A DOCTOR", 540, 1770, pop(t, a + 0.5), 100, WHITE, RED, 0.02)
    else: u = clamp((t - e) / 0.7); k = ease_out(u); pea(c, 470 + 350 * k, 1150 + 575 * u * u - 120 * math.sin(math.pi * u), 0.35 + 0.65 * k, t, "happy", 0.6 * k, r=8 * (1 - u), arms=u >= 1); tag(c, "*COUGH*" if t < e + 0.7 else "OH NO.", 540, 780, pop(t, e if t < e + 0.7 else e + 0.7), 130, WHITE, RED, -0.03)


DRAW = [s_hook, s_cough, s_tests, s_found, s_how, s_light, s_dinner, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"dread": 2.2, "heartb": 2.0, "peapop": 0.9, "coughs": 1.6, "deflate": 1.3, "stampn": 0.4, "gloves": 0.4, "echo": 1.3, "angel": 1.6, "sproutup": 0.8, "gulpp": 0.5, "wrongw": 0.8, "spa": 1.8, "jungle": 1.2, "nopeb2": 0.7, "switch": 0.4, "tada2": 1.0, "lidd": 1.0, "peasing": 0.9, "laughs": 1.2, "bigcough": 0.6, "plopp": 0.5}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]; e = ck.times[END][1] + 0.35; a, m = A(TESTS, 0.26), A(TESTS, 0.68)
    ev = [(0.02, "dread"), (A(HOOK, 0.40), "heartb"), (A(HOOK, 0.82), "peapop"), (A(COUGH, 0.34) - 0.1, "coughs"), (A(COUGH, 0.70) + 0.15, "deflate"), (m, "gloves"), (S(FOUND) + 0.1, "echo"), (A(FOUND, 0.26), "angel"), (A(FOUND, 0.26) + 0.1, "sproutup"), (S(HOW) + 0.2, "gulpp"), (S(HOW) + 0.9, "gulpp"), (A(HOW, 0.38) + 0.2, "wrongw"), (A(HOW, 0.62), "spa"), (A(HOW, 0.62) + 0.7, "sproutup"), (S(LIGHT) + 0.1, "jungle"), (A(LIGHT, 0.36), "nopeb2"), (A(LIGHT, 0.72), "switch"), (S(DINNER) + 0.2, "tada2"), (A(DINNER, 0.84), "lidd"), (A(DINNER, 0.84) + 0.25, "peasing"), (S(END) + 0.1, "laughs"), (A(END, 0.30) + 0.5, "stampn"), (e, "bigcough"), (e + 0.7, "plopp")]
    ev += [(a + 0.25 + i * (m - a - 0.7) / 2, "stampn") for i in range(3)]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum(S(f) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "dread": return 0.07 * (S(98) + S(103.8) + 0.5 * S(196)) * fade + 0.08 * S(1250) * np.exp(-(t % 0.8) * 16) * end
    if kind == "heartb": q = t % 0.8; return 0.20 * S(62) * (np.exp(-q * 20) + 0.7 * (q > 0.22) * np.exp(-np.maximum(0, q - 0.22) * 20)) * end
    if kind == "peapop": return 0.20 * S(300 + 900 * np.minimum(t, 0.09) / 0.09) * np.exp(-t * 14) + arp((0.001, 784, 988, 1319), 0.09, 0.06, 6)
    if kind == "coughs": q = t % 0.385; return 0.22 * lo(7) * (np.exp(-q * 22) + 0.6 * (q > 0.13) * np.exp(-np.maximum(0, q - 0.13) * 24)) * end + 0.07 * np.sign(S(170 - 60 * q)) * np.exp(-q * 20) * end
    if kind == "deflate": return 0.12 * lo(4) * fade * (0.6 + 0.4 * np.sin(2 * np.pi * 27 * t)) + 0.06 * S(620 - 420 * t / d + 30 * np.sin(2 * np.pi * 13 * t)) * fade
    if kind == "stampn": return 0.25 * S(102) * np.exp(-t * 18) + 0.11 * lo(4) * np.exp(-t * 34)
    if kind == "gloves": return 0.20 * lo(2) * np.exp(-t * 60) + 0.12 * S(260 + 500 * t) * np.exp(-t * 26)
    if kind == "echo": q = t % 0.34; return 0.11 * S(520 - 90 * t / d) * np.exp(-q * 11) * np.exp(-t * 2.2) * end + 0.03 * lo(18) * fade
    if kind == "angel": return 0.034 * sum(S(f * (1 + 0.003 * np.sin(2 * np.pi * 5 * t))) for f in (523, 659, 784, 1047, 1319)) * np.minimum(1, t * 5) * end * np.exp(-t * 0.8)
    if kind == "sproutup": return 0.10 * S(320 + 760 * (t / d) ** 1.6 + 16 * np.sin(2 * np.pi * 14 * t)) * fade
    if kind == "gulpp": return 0.15 * S(300 - 170 * np.abs(np.sin(2 * np.pi * 2.2 * t))) * fade
    if kind == "wrongw": return 0.055 * sum(S(f) for f in (311, 415, 440)) * ((t % 0.24) < 0.17) * end
    if kind == "spa": return arp((523, 659, 784, 988, 784), 0.28, 0.05, 2.6) + 0.06 * S(420 + 500 * (t % 0.21)) * np.exp(-(t % 0.21) * 22) * end
    if kind == "jungle": return 0.08 * S(260 + 900 * t / d + 60 * np.sin(2 * np.pi * 9 * t)) * fade + 0.06 * lo(3) * fade
    if kind == "nopeb2": return 0.10 * (S(147) + 0.5 * S(294) + 0.3 * S(441)) * ((t < 0.22) | (t > 0.3)) * end + 0.18 * S(80) * np.exp(-t * 14)
    if kind == "switch": return 0.20 * lo(2) * np.exp(-t * 120) + 0.10 * S(180 - 220 * t) * np.exp(-t * 14)
    if kind == "tada2": return 0.05 * sum(S(f) for f in (392, 523, 659, 784)) * np.where(t < 0.12, np.exp(-t * 7), np.where(t < 0.16, 0, np.exp(-np.maximum(0, t - 0.16) * 4))) * end
    if kind == "lidd": return 0.05 * (S(1568) + 0.7 * S(2350) + 0.5 * S(3140)) * np.exp(-t * 4.5) * end + 0.09 * lo(2) * np.exp(-t * 40)
    if kind == "peasing": q = t % 0.15; return 0.09 * S(620 + 170 * np.sin(np.floor(t / 0.15) * 2.1)) * np.exp(-q * 13) * end
    if kind == "laughs": q = t % 0.2; return 0.11 * (S(205 - 30 * t - 60 * q) + 0.5 * S(410 - 60 * t - 120 * q)) * np.exp(-q * 13) * end
    if kind == "bigcough": return 0.27 * lo(7) * np.exp(-t * 11) + 0.09 * np.sign(S(180 - 90 * t)) * np.exp(-t * 13)
    return 0.19 * S(420 - 460 * t) * np.exp(-t * 13) + 0.06 * S(880) * (t > 0.16) * np.exp(-np.maximum(0, t - 0.16) * 16)
