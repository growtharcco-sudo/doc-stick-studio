"""131 "Can sex kill you": hand-animated Reel. Death waits outside a bedroom door and has a very slow night."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER

# beats (briefs/131_can_sex_kill_you.json)
HOOK, TECH, SLOW, CHECK, HOW, SEV, STAIRS, JUICY, OLD, CHEAT, PAIN, SEE, DANGER, ELSE = range(14)
SHOTS = [HOOK, SLOW, CHECK, STAIRS, JUICY, OLD, PAIN, DANGER]
WALL, CARPET, ROBE, BONE, WOOD = (0.70, 0.64, 0.78), (0.58, 0.32, 0.38), (0.20, 0.17, 0.27), (0.96, 0.94, 0.88), (0.66, 0.43, 0.28)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


# ------------------------------------------------------------------ models
def _heart():
    m = T.Mesh(); nu, nv = 40, 18
    def p(i, j):
        u, v = 2 * math.pi * i / nu, math.pi * j / nv; x = 16 * math.sin(u) ** 3 / 17; y = -(13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u)) / 17
        k = math.sin(v) ** 0.75; return (x * k, (y + 0.05) * k - 0.05, -0.52 * math.cos(v))
    for i in range(nu):
        for j in range(nv):
            q = [p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1)]; z = sum(a[2] for a in q) / 4
            m.add(q, (0.92, 0.26, 0.28), (0, 0.05, 0) if abs(z) < 0.2 else (q[0][0] * 0.6, q[0][1] * 0.6, 0))
    return m


HEART = _heart()


def reaper(c, x, y, s, t, mood="bored", look=(0, 0), scythe=1, lean=0.0, arm=None, web=0.0, r=0.0):
    """Death: a small floating robe with a friendly skull. (x, y) = hem centre. moods: bored, keen, shock, sad, asleep."""
    c.save(); c.translate(x, y - 14 * s - 7 * s * math.sin(t * 2.6)); c.rotate(r + lean); c.scale(s, s)
    if scythe:
        c.save(); c.translate(scythe * 104, 0); c.rotate(scythe * (0.05 + 0.02 * math.sin(t * 2)))
        c.move_to(0, 0); c.line_to(0, -330); stroke(c, INK, 19); c.move_to(0, 0); c.line_to(0, -330); stroke(c, WOOD, 10)
        c.move_to(scythe * 8, -334); c.curve_to(-scythe * 60, -372, -scythe * 150, -350, -scythe * 186, -262); c.curve_to(-scythe * 140, -306, -scythe * 70, -316, scythe * 8, -300); c.close_path(); fillstroke(c, (0.82, 0.86, 0.90), INK, 7)
        if web > 0:                                                        # cobwebs, he's been here a while
            for i in range(5): c.move_to(0, -300); c.line_to(-scythe * (30 + 26 * i) * web, -300 + (110 - 14 * i) * web)
            for q in (0.45, 0.8): [c.line_to(-scythe * (30 + 26 * i) * web * q, -300 + (110 - 14 * i) * web * q) if i else c.move_to(-scythe * 30 * web * q, -300 + 110 * web * q) for i in range(5)]
            stroke(c, (0.95, 0.95, 0.98), 3.5)
        c.restore()
    c.move_to(-86, 0); c.curve_to(-84, -110, -70, -160, -62, -200); c.curve_to(-74, -300, -30, -322, 6, -326); c.curve_to(50, -318, 74, -286, 62, -200); c.curve_to(72, -150, 84, -110, 88, 0)
    for i in range(6): xx = 88 - 29 * i; c.curve_to(xx - 6, 22 + 6 * math.sin(t * 5 + i), xx - 23, 22 + 6 * math.sin(t * 5 + i), xx - 29, 0)
    c.close_path(); fillstroke(c, ROBE, INK, 8)
    c.save(); c.translate(0, -238); c.scale(1, 1.12); c.arc(0, 0, 52, 0, 7); c.restore(); c.set_source_rgb(0.08, 0.07, 0.12); c.fill()
    c.save(); c.translate(look[0] * 5, -236 + look[1] * 4); c.scale(1, 1.05); c.arc(0, 0, 42, 0, 7); c.restore(); c.set_source_rgb(*BONE); c.fill()
    fx, fy = look[0] * 9, -242 + look[1] * 6; big = 1.25 if mood == "shock" else 1.0
    for d in (-1, 1):
        ex = fx + d * 16.5
        if mood == "asleep": c.arc(ex, fy, 9, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 5); continue
        if mood == "keen": c.arc(ex, fy + 5, 11, 1.12 * math.pi, 1.88 * math.pi); stroke(c, INK, 7); continue
        c.save(); c.translate(ex, fy); c.scale(1, 1.2); c.arc(0, 0, 11.5 * big, 0, 7); c.restore(); c.set_source_rgb(*INK); c.fill()
        c.arc(ex + look[0] * 4, fy + look[1] * 5, 4 * big, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
        if mood in ("bored", "sad"): c.rectangle(ex - 15, fy - 18, 30, 16); c.set_source_rgb(*BONE); c.fill(); c.move_to(ex - 13, fy - 2 + (d * 4 if mood == "sad" else 0)); c.line_to(ex + 13, fy - 2 - (d * 4 if mood == "sad" else 0)); stroke(c, INK, 4.5)
    c.move_to(fx - 3, fy + 16); c.line_to(fx, fy + 11); c.line_to(fx + 3, fy + 16); stroke(c, INK, 3)
    my = fy + 28
    if mood == "keen": c.arc(fx, my - 8, 17, 0.1 * math.pi, 0.9 * math.pi); c.close_path(); c.set_source_rgb(*INK); c.fill()
    elif mood == "shock": c.arc(fx, my + 1, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
    elif mood == "sad": c.arc(fx, my + 8, 12, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, 5)
    else: c.move_to(fx - 12, my); c.line_to(fx + 12, my); stroke(c, INK, 5)
    if scythe: c.move_to(scythe * 52, -150); c.line_to(scythe * 103, -168); stroke(c, INK, 24); c.move_to(scythe * 52, -150); c.line_to(scythe * 98, -166); stroke(c, ROBE, 12); c.arc(scythe * 104, -168, 11, 0, 7); fillstroke(c, BONE, INK, 5)
    if arm:
        c.move_to(-46 if arm[0] < 0 else 46, -150); c.line_to(*arm); stroke(c, INK, 24); c.move_to(-46 if arm[0] < 0 else 46, -150); c.line_to(*arm); stroke(c, ROBE, 12); c.arc(arm[0], arm[1], 11, 0, 7); fillstroke(c, BONE, INK, 5)
    c.restore()


def door(c, x, label, glow=0.0, col=WOOD, shake=0.0, w=330, h=720, tag=False, t=0):
    c.save(); c.translate(x + shake, GROUND); rrect(c, -w / 2 - 30, -h - 30, w + 60, h + 30, 10); fillstroke(c, (0.93, 0.90, 0.84), INK, 9); c.rectangle(-w / 2, -h, w, h); fillstroke(c, col, INK, 8)
    dk = tuple(v * 0.84 for v in col)
    for yy, hh in ((-h + 40, 250), (-h + 330, 340)): rrect(c, -w / 2 + 38, yy + 70 * (yy < -500), w - 76, hh - 70 * (yy < -500), 10); fillstroke(c, dk, INK, 6)
    c.arc(w / 2 - 34, -h * 0.46, 17, 0, 7); fillstroke(c, GOLD, INK, 6)
    if label:
        sz = 40 if max(map(len, label)) > 9 else 50; bh = 22 + 48 * len(label); rrect(c, -w / 2 + 10, -h + 20, w - 20, bh, 10); fillstroke(c, PAPER, INK, 6)
        for i, l in enumerate(label): text(c, l, 0, -h + 20 + 47 + 48 * i, sz)
    if tag: c.save(); c.translate(w / 2 - 34, -h * 0.46); c.rotate(0.10 * math.sin(t * 2.2)); c.move_to(0, 0); c.line_to(0, 40); stroke(c, INK, 5); rrect(c, -48, 36, 96, 132, 10); fillstroke(c, RED, INK, 6); [text(c, s, 0, 76 + 32 * i, 20, WHITE) for i, s in enumerate(("DO NOT", "DISTURB", "PLEASE"))]; c.restore()
    if glow > 0:                                                           # warm light under the door
        g = cairo.LinearGradient(0, -6, 0, 150); g.add_color_stop_rgba(0, 1, 0.86, 0.45, 0.95 * glow); g.add_color_stop_rgba(1, 1, 0.86, 0.45, 0)
        c.move_to(-w / 2, -5); c.line_to(w / 2, -5); c.line_to(w / 2 + 70, 150); c.line_to(-w / 2 - 70, 150); c.close_path(); c.set_source(g); c.fill()
    c.restore()


def wallpaper(c, x0=-1200, x1=3600):
    for x in range(x0, x1, 150): c.rectangle(x, -400, 60, 400 + GROUND - 40); 
    c.set_source_rgba(1, 1, 1, 0.10); c.fill(); c.rectangle(x0, GROUND - 46, x1 - x0, 46); fillstroke(c, (0.93, 0.90, 0.84), INK, 6)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    e, k0 = ck.times[HOOK][1], ck.at([TECH, 0]); hit = ck.times[TECH][1] - 0.30; bg(c, WALL, CARPET, False)
    cam(c, x=CX + 30 * clamp(t / 3), y=CY + 20, z=1.0 + 0.05 * clamp(t / 3) + 0.10 * ease_out((t - k0) / 0.3), shake=kick(t, 0.45, 16, 0.3) + kick(t, hit, 28), t=t); wallpaper(c)
    door(c, 390, ("BEDROOM",), 0.8 + 0.2 * math.sin(t * 6), tag=True, t=t)
    ap = ease_back((t + 0.35) / 0.45); reaper(c, 800, GROUND + 40, 2.05 * max(0.86, ap), t, "bored" if t < 0.45 else "keen" if t > k0 else "shock" if t < 0.9 else "bored", (-0.4, 0.1) if t < 0.45 else (0, 0.2) if t < k0 else (-0.9, 0), 1, arm=(-105, -215 + 12 * math.sin(t * 12)) if t > k0 else None)
    doc(c, 165, 1.7, "point" if t < k0 else "shrug", t, lips, y=GROUND + 90)
    slam(c, "YES", 420, 900, 170, t, hit, r=-0.10)


def s_slow(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(SLOW)]; u = t - t0; k = clamp(u / (e - t0)); bg(c, WALL, CARPET, False); cam(c, x=CX + 40 * k, y=CY + 60 * k, z=1.0 + 0.16 * ease_inout(k), t=t); wallpaper(c)
    door(c, 230, ("BEDROOM",), 0.9, tag=True, t=t)
    c.save(); c.translate(890, 850); c.scale(0.85, 0.85); c.arc(0, 0, 105, 0, 7); fillstroke(c, WHITE, INK, 11); a = u * 7.5                      # hours fly by
    for i in range(12): g = i * math.pi / 6; c.move_to(80 * math.cos(g), 80 * math.sin(g)); c.line_to(92 * math.cos(g), 92 * math.sin(g))
    stroke(c, INK, 6); c.move_to(0, 0); c.line_to(76 * math.sin(a), -76 * math.cos(a)); stroke(c, INK, 8); c.move_to(0, 0); c.line_to(48 * math.sin(a / 12), -48 * math.cos(a / 12)); stroke(c, RED, 10); c.arc(0, 0, 9, 0, 7); c.set_source_rgb(*INK); c.fill(); c.restore()
    for lx in (520, 790): c.rectangle(lx, GROUND - 190, 26, 200)
    fillstroke(c, WOOD, INK, 7); rrect(c, 490, GROUND - 225, 350, 44, 12); fillstroke(c, WOOD, INK, 8)
    nod = 0.10 * max(0, math.sin(u * 3.4)) * (k > 0.35); reaper(c, 610, GROUND - 160, 1.45, t * 0.6, "bored" if k < 0.42 else "asleep", (0.8 * math.sin(u * 2), 0.3), 1, web=ease_out((u - 0.5) / 0.9), r=-nod)
    if k > 0.42:
        for i in range(3): q = (u * 0.9 + i / 3) % 1; text(c, "z", 850 + 60 * q, 1180 - 170 * q, 54 + 40 * q, INK, outline=10)


NC, NR, N = 88, 78, 6847
_xy = np.array([(j, i) for i in range(NR) for j in range(NC)][:N], float); _r = random.Random(21); LIT = [i for i in _r.sample(range(N), 60) if 12 < i % NC < 76 and 8 < i // NC < 70][:17]


def s_check(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(CHECK)][0]; h0, v0, e = ck.at([HOW, 0]), ck.at([SEV, -0.2]), ck.times[CHECK][1]; bg(c, line=False); c.set_source_rgb(*BG); c.paint(); sp = 10.9; ox, oy = CX - sp * (NC - 1) / 2, 720
    k = ease_inout((t - t0 - 0.15) / 1.7); z = math.exp(math.log(26) * (1 - k)); hot = LIT[8]; hx, hy = ox + sp * (hot % NC), oy + sp * (hot // NC); fx, fy = hx + (CX - hx) * k, hy + (CY + 60 - hy) * k
    c.save(); c.translate(CX + kick(t, v0 + 0.15, 22) * math.sin(t * 97), CY + 60); c.scale(z, z); c.translate(-fx, -fy); hw, hh = 620 / z, 1100 / z
    P = _xy * sp + (ox, oy); vis = (abs(P[:, 0] - fx) < hw) & (abs(P[:, 1] - fy) < hh); dim = ease_out((t - v0) / 0.3); r = 4.1
    for x, y in P[vis]:
        if z > 4: c.move_to(x, y + r); c.curve_to(x - 1.7 * r, y - 0.1 * r, x - 0.9 * r, y - 1.4 * r, x, y - 0.5 * r); c.curve_to(x + 0.9 * r, y - 1.4 * r, x + 1.7 * r, y - 0.1 * r, x, y + r); c.close_path()
        else: c.rectangle(x - 3.1, y - 3.1, 6.2, 6.2)
    c.set_source_rgb(*[a + (b - a) * dim for a, b in zip((0.45, 0.42, 0.50), (0.80, 0.77, 0.74))]); c.fill()
    if t > v0:
        for i, n in enumerate(LIT):
            q = ease_back((t - v0 - 0.02 * i) / 0.25); x, y = P[n]; R = 13 * max(q, 0) * (1 + 0.12 * math.sin(t * 7 + i))
            if q > 0: c.arc(x, y, R + 0.1, 0, 7); fillstroke(c, RED, INK, 3.5)
    c.restore()
    m = ease_out((t - t0 - 0.2) / max(0.8, e - t0 - 0.4)); a = 1 - ease_in((t - h0 + 0.3) / 0.25)
    if a > 0 and t > t0 + 0.2: c.save(); c.translate(CX, 1190); SC(c, 0.9 + 0.1 * a); text(c, f"{int(round(N * m)):,}", 0, 0, 230, tuple(RED), outline=34); c.restore() if a > 0.5 else c.restore()
    if h0 <= t < v0: k2 = ease_back((t - h0) / 0.3); reaper(c, 830, 1700 + 700 * (1 - k2), 1.75, t, "keen", (-0.6, -0.5), 1, arm=(-110, -235)); doc(c, 200, 1.9, "think", t, lips, y=1670)
    if t >= v0: q = ease_back((t - v0 - 0.12) / 0.3); c.save(); c.translate(CX, 1240); SC(c, q); text(c, "17", 0, 0, 380, RED, outline=44); c.restore(); reaper(c, 860, 1710, 1.6, t, "sad", (-0.4, 0.7), 1); doc(c, 200, 1.9, "deadpan", t, lips, y=1670)


def s_stairs(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(STAIRS)]; u = clamp((t - t0 - 0.1) / (e - t0 - 0.75)); sw, sh, n = 104, 74, 8
    def pos(p):                                                            # p 0..1 over two flights with a landing between
        q = p * (2 * n + 3); f = n
        if q <= f: s_ = q; return s_ * sw, math.ceil(s_) * sh, s_ % 1
        if q <= f + 3: return q * sw, f * sh, q % 1
        s_ = q - 3; return q * sw, min(2 * n, math.ceil(s_)) * sh, q % 1
    bg(c, (0.86, 0.91, 0.95), FLOOR, False); x, h, ph = pos(ease_inout(u) * 0.5 + u * 0.5); hs = getattr(s_stairs, "_", 0); p = ease_inout(u) * 0.5 + u * 0.5
    ch = p * 2 * n * sh; cam(c, x=x + 130, y=GROUND - ch - 380, z=0.92, shake=kick(t, e - 0.6, 14, 0.25), t=t)
    pts = [(-1200, 0), (0, 0)]
    for i in range(1, n + 1): pts += [((i - 1) * sw, i * sh), (i * sw, i * sh)]
    pts += [((n + 3) * sw, n * sh)]
    for i in range(1, n + 1): pts += [((n + 3 + i - 1) * sw, (n + i) * sh), ((n + 3 + i) * sw, (n + i) * sh)]
    pts += [(5200, 2 * n * sh), (5200, -1500), (-1200, -1500)]
    for a, b in pts: c.line_to(a, GROUND - b)
    c.close_path(); fillstroke(c, (0.80, 0.70, 0.60), INK, 10)
    for a, b in (((-40, 0), (n * sw - 20, n * sh)), (((n) * sw - 20, n * sh), ((n + 3) * sw - 20, n * sh)), (((n + 3) * sw - 20, n * sh), ((2 * n + 3) * sw, 2 * n * sh))): c.move_to(a[0], GROUND - a[1] - 210); c.line_to(b[0], GROUND - b[1] - 210)
    stroke(c, INK, 24); 
    for a, b in (((-40, 0), (n * sw - 20, n * sh)), (((n) * sw - 20, n * sh), ((n + 3) * sw - 20, n * sh)), (((n + 3) * sw - 20, n * sh), ((2 * n + 3) * sw, 2 * n * sh))): c.move_to(a[0], GROUND - a[1] - 210); c.line_to(b[0], GROUND - b[1] - 210)
    stroke(c, (0.93, 0.90, 0.84), 11)
    for nx, ny, lab in ((n * sw + 150, n * sh, "1"), ((2 * n + 3) * sw + 240, 2 * n * sh, "2")): q = ease_back((x - nx + 330) / 200) if x > nx - 330 else 0; c.save(); c.translate(nx, GROUND - ny - 540); SC(c, q); c.arc(0, 0, 92, 0, 7); fillstroke(c, WHITE, INK, 10); text(c, lab, 0, 42, 120, RED); c.restore()
    done = u >= 1; hop = 0 if done else 46 * math.sin(math.pi * ph); beat = 1 + 0.07 * max(0, math.sin(t * (13 if done else 17))); gx, gy = x + 10, GROUND - h; hy = gy - 235 - hop
    for d in (-1, 1): sw_ = 0 if done else 26 * math.sin(t * 17 + (d > 0) * math.pi); c.move_to(gx + d * 34, hy + 100); c.line_to(gx + d * 36 + sw_, gy - (0 if done else hop * (0.4 if d > 0 else 0.9))); c.rel_line_to(24, 0); stroke(c, INK, 13)
    for d in (-1, 1): c.move_to(gx + d * 118, hy + 10); c.line_to(gx + d * 176, hy + (-90 if done and d > 0 else 30 + d * 26 * math.sin(t * 17))); stroke(c, INK, 13)
    T.draw(c, HEART, gx, hy, 142 * beat, T.rot(0.05, 0.35 + 0.12 * math.sin(t * 5), 0.06 * math.sin(t * 9)), outline=15)
    c.save(); c.translate(gx + 22, hy); c.rotate(0.03); rrect(c, -132, -96, 236, 38, 16); fillstroke(c, WHITE, INK, 7); c.rectangle(-128, -83, 228, 12); c.set_source_rgb(*BLUE); c.fill()
    for d in (-1, 1): c.save(); c.translate(d * 30, -22); c.scale(1, 1.15); c.arc(0, 0, 19, 0, 7); c.restore(); fillstroke(c, WHITE, INK, 5); c.arc(d * 30 + 6, -20, 8, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.arc(4, 20, 17, 0, math.pi); c.close_path(); fillstroke(c, (0.35, 0.05, 0.08), INK, 5); c.restore()
    for i in range(4):
        q = (t * 1.6 + i * 0.27) % 1; c.arc(gx - 90 - 90 * q, hy - 110 - 60 * math.sin(math.pi * q) + 60 * q + 14 * i, 11, 0, 7); c.set_source_rgba(0.35, 0.65, 0.92, 1 - q); c.fill()


def s_juicy(c, ck, lips, t):
    t0 = ck.scene_t[SHOTS.index(JUICY)][0]; u = t - t0; bg(c, (0.36, 0.20, 0.26), (0.24, 0.13, 0.18), False); cam(c, z=1 + 0.10 * ease_inout(u / 1.6), t=t)
    for x in range(-200, 1300, 170):                                       # cinema seats behind him
        for yy in (1240, 1420): rrect(c, x + (yy == 1420) * 85, yy, 150, 300, 44); fillstroke(c, (0.62, 0.18, 0.22), INK, 7)
    g = cairo.RadialGradient(CX, 1000, 60, CX, 1000, 760); g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.34 + 0.05 * math.sin(t * 13)); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0); c.set_source(g); c.paint()
    k = ease_back((u - 0.02) / 0.4); munch = abs(math.sin(u * 8)); reaper(c, CX, 1900 + 900 * (1 - k), 3.1, t, "keen", (0, 0.1), 0, arm=(30 - 6 * munch, -120 - 78 * munch))
    by = 1650 + 800 * (1 - k); c.move_to(400, by - 210); c.line_to(680, by - 210); c.line_to(645, by + 120); c.line_to(435, by + 120); c.close_path(); fillstroke(c, WHITE, INK, 10)
    for i in range(3): xx = 445 + 84 * i; c.move_to(xx, by - 205); c.line_to(xx + 40, by - 205); c.line_to(xx + 34 - 4 * i, by + 115); c.line_to(xx + 8 - 4 * i + 4, by + 115); c.close_path(); c.set_source_rgb(*RED); c.fill()
    r = random.Random(3)
    for i in range(16): x = 415 + 250 * r.random(); y = by - 215 - 44 * r.random(); c.arc(x, y, 24, 0, 7); fillstroke(c, (1, 0.95, 0.72), INK, 5)
    for i in range(7): q = (u * 1.5 + i * 0.31) % 1; c.arc(540 + (i - 3) * 95 * q, by - 260 - 330 * 4 * q * (1 - q) * 0.6, 19, 0, 7); fillstroke(c, (1, 0.95, 0.72), INK, 5)


STONES = [(162, ("AT THE", "GYM")), (414, ("WORK", "TRIP")), (666, ("LATE", "MEETING")), (918, ("AT", "HOME"))]


def s_graves(c, ck, lips, t):
    t0, h0 = ck.scene_t[SHOTS.index(OLD)][0], ck.at([CHEAT, 0]); sky, grass = (0.50, 0.50, 0.70), (0.38, 0.52, 0.42); bg(c, sky, grass); cam(c, z=1 + 0.006 * (t - t0), shake=kick(t, h0 + 0.1, 24) + sum(kick(t, t0 + 0.3 + 0.16 * i, 7, 0.15) for i in range(4)), t=t)
    c.arc(870, 760, 90, 0, 7); fillstroke(c, (1, 0.95, 0.78), INK, 7)
    for i in range(3): c.save(); c.translate(((t * 40 + i * 430) % 1500) - 200, 820 + 70 * i); c.scale(1, 0.3); c.arc(0, 0, 200, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, 0.16); c.fill()
    reaper(c, 540, GROUND - 60, 1.5, t, "keen" if t > h0 else "bored", (0.7 * math.sin(t * 2), 0.4), 1)
    for i, (x, l) in enumerate(STONES):
        a = t0 + 0.2 + 0.16 * i; k = ease_back((t - a) / 0.3) if t > a else 0; hot = t > h0 + 0.08 * i and i < 3; g = GROUND + 150; c.save(); c.rectangle(-400, 0, 2000, g); c.clip(); c.translate(x, g + 430 * (1 - k)); c.rotate((-0.03, 0.02, -0.02, 0.03)[i] + (0.02 * math.sin(t * 30) * math.exp(-(t - h0) * 3) if hot else 0))
        c.move_to(-112, 20); c.line_to(-112, -270); c.curve_to(-112, -390, 112, -390, 112, -270); c.line_to(112, 20); c.close_path(); fillstroke(c, (0.95, 0.72, 0.70) if hot else (0.80, 0.82, 0.86), INK, 9)
        text(c, "HE SAID:", 0, -262, 34, (0.35, 0.35, 0.42)); [text(c, s, 0, -190 + 58 * j, 44 if len(s) > 6 else 50 if len(s) > 5 else 58, INK) for j, s in enumerate(l)]
        if hot:
            q = ease_out((t - h0 - 0.08 * i) / 0.18); c.save(); c.translate(0, -60); c.rotate(-0.16); SC(c, 2 - q); rrect(c, -98, -34, 196, 70, 10); c.set_source_rgba(1, 1, 1, 0.95 * q); c.fill_preserve(); c.set_source_rgba(*RED, q); c.set_line_width(8); c.stroke(); text(c, "LIAR", 0, 20, 58, RED); c.restore()
        c.restore(); puff(c, x, g, (t - a) / 0.5, 0.8, seed=i)
    if t > h0 + 0.1: k = ease_back((t - h0 - 0.1) / 0.3); c.save(); c.translate(CX, 900); c.rotate(-0.05); SC(c, k); text(c, "3 IN 4", 0, 0, 210, RED, outline=34); c.restore()


def s_pain(c, ck, lips, t):
    t0, s0 = ck.scene_t[SHOTS.index(PAIN)][0], ck.at([SEE, 0]); hit = s0 + 0.25; bg(c); cam(c, z=1 + 0.04 * (t - t0), shake=kick(t, hit, 26), t=t)
    for i in range(4): c.rectangle(560 + 130 * i, GROUND - 80 * (i + 1), 900, 80 * (i + 1) + 6)
    fillstroke(c, (0.80, 0.70, 0.60), INK, 9); 
    for i in range(4): c.rectangle(560 + 130 * i, GROUND - 80 * (i + 1), 900, 80 * (i + 1) + 4); c.set_source_rgb(0.80, 0.70, 0.60); c.fill(); c.move_to(560 + 130 * i, GROUND); c.line_to(560 + 130 * i, GROUND - 80 * (i + 1)); c.line_to(690 + 130 * i, GROUND - 80 * (i + 1)); stroke(c, INK, 9)
    k = ease_back((t - t0 - 0.35) / 0.4) if t < hit else 1 - ease_in((t - hit - 0.35) / 0.4)
    if k > 0: reaper(c, 1130 - 235 * k, GROUND - 290, 1.2, t, "keen" if t < hit else "shock", (-0.8, 0.2), 1)
    bx, by, s = 690, GROUND - 160, 1.75; character(c, "boy", bx, by, s, "shocked" if t < s0 else "deadpan", t, -1, False, 0, 0); hx, hy = bx, by - 135 * s
    if t < s0 + 0.2:
        for i in range(2): q = (t * 1.5 + i / 2) % 1; c.arc(hx, hy, 24 + 90 * q, 0, 7); c.set_source_rgba(*RED, 0.9 * (1 - q)); c.set_line_width(11); c.stroke()
        T.draw(c, HEART, hx, hy, 34 * (1 + 0.15 * math.sin(t * 15)), T.rot(0, 0.2), outline=9)
    doc(c, 215, 2.1, "point", t, lips); slam(c, "SEE A DOCTOR", 500, 880, 100, t, hit, r=-0.06)


def s_end(c, ck, lips, t):
    t0, h0, e = ck.scene_t[SHOTS.index(DANGER)][0], ck.at([ELSE, 0]), ck.times[ELSE][1]; k = ease_inout((t - h0 + 0.35) / 0.5); bg(c, WALL, CARPET, False)
    cam(c, x=CX + 1000 * k, y=CY + 20 + 30 * ease_out((t - e) / 0.5), z=1 + 0.05 * clamp((t - t0) / 1.5) * (1 - k) + 0.10 * ease_out((t - h0 - 0.3) / 0.5) * k, r=-0.03 * math.sin(math.pi * k), shake=kick(t, h0 + 0.25, 10, 0.2) + kick(t, h0 + 0.5, 10, 0.2) + kick(t, h0 + 0.75, 10, 0.2), t=t); wallpaper(c)
    door(c, 640, ("YOUR", "BEDROOM"), 0.35, (0.55, 0.62, 0.72)); doc(c, 270, 2.1, "point" if t < h0 else "shrug", t, lips, y=GROUND + 60)
    for i in range(3): q = (t * 0.7 + i / 3) % 1; text(c, "z", 760 + 60 * q, 800 - 130 * q, 48 + 34 * q, INK)
    kn = max(0, math.sin((t - h0 - 0.12) * 25)) if h0 + 0.12 < t < h0 + 0.95 else 0
    door(c, 1420, ("SOMEBODY", "ELSE'S"), 0.9 + 0.1 * math.sin(t * 9), (0.80, 0.30, 0.32), shake=5 * kn * math.sin(t * 90), tag=False, t=t)
    rx = 1780; reaper(c, rx, GROUND + 60, 1.95, t, "keen", (-0.9, 0.0) if t < e else (0, 0.2), 1, arm=(-118 - 16 * kn, -206))
    for i in range(3):
        a = h0 + 0.2 + 0.25 * i; q = (t - a) / 0.35
        if 0 < q < 1: text(c, "KNOCK", 1350 + 30 * i, 1330 - 110 * i - 40 * q, 66, INK, outline=12) if q < 0.9 else None
    c.save(); c.translate(rx - 2, GROUND + 60 - 14 * 1.95 - 7 * 1.95 * math.sin(t * 2.6) - 172 * 1.95); SC(c, 1.95)      # dressed for the occasion
    for d in (-1, 1): c.move_to(0, 0); c.line_to(d * 26, -14); c.line_to(d * 26, 14); c.close_path(); fillstroke(c, RED, INK, 5)
    c.arc(0, 0, 7, 0, 7); fillstroke(c, RED, INK, 4); c.restore()


DRAW = [s_hook, s_slow, s_check, s_stairs, s_juicy, s_graves, s_pain, s_end]
CUT = {1}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"thunder": 1.5, "snore": 1.3, "heart": 0.42, "knock": 0.12, "crickets": 1.6, "drum": 0.5, "step": 0.07, "count": 1.4}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); st = ck.scene_t; S = lambda b: st[SHOTS.index(b)]; E = lambda b: ck.times[b][1]
    ev = [(0.05, "thunder"), (E(TECH) - 0.30, "thud"), (S(SLOW)[0] + 0.1, "crickets"), (S(SLOW)[0] + 1.3, "snore"), (S(CHECK)[0] + 0.2, "count"), (at(HOW, 0.05), "pop"), (at(SEV, -0.14), "thud")]
    a, b = S(STAIRS); ev += [(a + 0.15 + i * (b - a - 0.85) / 12, "step") for i in range(12)] + [(b - 0.6, "ding")]
    a = S(JUICY)[0]; ev += [(a + 0.25 + 0.17 * i, "pop") for i in range(6)]
    a = S(OLD)[0]; ev += [(a + 0.25 + 0.16 * i, "paper") for i in range(4)] + [(E(CHEAT) + 0.08, "drum")]
    a = S(PAIN)[0]; ev += [(a + 0.1 + 0.55 * i, "heart") for i in range(4) if a + 0.1 + 0.55 * i < at(SEE)] + [(at(SEE, 0.25), "thud")]
    ev += [(at(ELSE, 0.2 + 0.25 * i), "knock") for i in range(3)] + [(E(ELSE) + 0.1, "ding")]
    return ev + [(st[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT] + [(at(ELSE, -0.35), "whoosh")]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); S = lambda f: np.sin(2 * np.pi * (f * t if np.isscalar(f) else np.cumsum(f) / sr))
    lo = lambda k: np.convolve(nz, np.ones(k) / k, "same")
    if kind == "thunder": return 0.55 * lo(60) * np.minimum(1, t * 40) * np.exp(-t * 2.6) * (1 + 0.6 * S(7))
    if kind == "snore": return 0.10 * lo(10) * fade * (0.5 + 0.5 * S(34)) + 0.03 * S(88) * fade
    if kind == "heart": return 0.35 * S(62) * (np.exp(-t * 22) + 0.8 * (t > 0.16) * np.exp(-np.maximum(0, t - 0.16) * 22))
    if kind == "knock": return 0.35 * (S(210) + 0.6 * S(390) + 0.3 * lo(6)) * np.exp(-t * 45)
    if kind == "crickets": return 0.03 * S(4300) * (np.sin(2 * np.pi * 26 * t) > 0) * ((t * 2.2) % 1 < 0.45) * np.minimum(1, (d - t) * 4)
    if kind == "drum": g = np.where(t < 0.18, t, t - 0.18); return 0.18 * lo(3) * np.exp(-g * 26) + 0.14 * S(190) * np.exp(-g * 24)
    if kind == "step": return 0.12 * (S(130) + 0.5 * lo(8)) * np.exp(-t * 60)
    return 0.05 * S(500 + 700 * t / d) * ((t * 22) % 1 < 0.4) * np.minimum(1, (d - t) * 6)
