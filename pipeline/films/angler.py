"""138 "Her boyfriend is a pair of testicles": hand-animated Reel. A deep-sea horror film that is really a love story. Light comes from her lure."""
import math, random
import numpy as np
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T
from films.stuck import bg, cam, kick, doc, burst, puff, slam, eyes, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.clarity import hearts

# beats (briefs/138_clingiest_boyfriend.json)
HOOK, JOKE, TINY, SIXTY, SMELL, BITE, NEVER, FUSE, BLOOD, LOSE, LEFT, EIGHT, BRUSH = range(13)
SHOTS = [HOOK, TINY, SMELL, FUSE, LOSE, EIGHT, BRUSH]
ABYSS, ABYSS2, HIDE, HIDE2, GLOW, GUY, GUY2 = (0.05, 0.13, 0.24), (0.02, 0.05, 0.12), (0.52, 0.34, 0.50), (0.66, 0.46, 0.58), (0.65, 1.0, 0.85), (0.36, 0.76, 0.80), (0.98, 0.86, 0.45)
SC = lambda c, k: c.scale(max(k, 1e-3), max(k, 1e-3))


def _body():
    m = T.Mesh(); nu, nv = 34, 20; r = random.Random(3)
    def p(i, j):
        u, v = 2 * math.pi * i / nu, math.pi * j / nv; x = -math.cos(v); q = math.sin(v) ** 0.8; k = 1.0 if x < 0.15 else 1 - 0.55 * ((x - 0.15) / 0.85) ** 1.3
        return (1.22 * x, 0.98 * q * k * math.sin(u), 0.80 * q * k * math.cos(u))
    for i in range(nu):
        for j in range(nv): q = [p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1)]; y = sum(a[1] for a in q) / 4; col = HIDE2 if y > 0.42 else HIDE; w = r.uniform(0.95, 1.03); m.add(q, tuple(v * w for v in col), (0, 0, 0))
    return m


BODY = _body()


def fin(c, pts, col, w=9): c.move_to(*pts[0]); [c.curve_to(*pts[i], *pts[i + 1], *pts[i + 2]) for i in range(1, len(pts), 3)]; c.close_path(); fillstroke(c, col, INK, w)


def lure(x, y, s, t): return x - (1.28 + 0.05 * math.sin(t * 1.9)) * s, y - (0.98 + 0.05 * math.sin(t * 2.7)) * s


def lady(c, x, y, s, t, jaw=0.3, look=(-0.6, 0.2), mood="calm"):
    """The anglerfish, facing left. s = half her height."""
    w = math.sin(t * 5) * 0.12; c.save(); c.translate(x + 1.05 * s, y); c.rotate(w); c.scale(s, s); fin(c, [(0, -0.22), (0.35, -0.30), (0.55, -0.62), (0.92, -0.60), (0.72, -0.25), (0.72, 0.25), (0.92, 0.60), (0.55, 0.62), (0.35, 0.30), (0, 0.22)], HIDE2, 0.045); [(c.move_to(0.18, 0.07 * i), c.line_to(0.70, 0.20 * i)) for i in (-2, -1, 0, 1, 2)]; stroke(c, INK, 0.022); c.restore()
    c.save(); c.translate(x + 0.28 * s, y - 0.82 * s); c.scale(s, s); fin(c, [(-0.25, 0.10), (-0.10, -0.30), (0.20, -0.42), (0.42, -0.26), (0.40, -0.05), (0.42, 0.08), (0.44, 0.22)], HIDE2, 0.045); c.restore()
    lx, ly = lure(x, y, s, t); c.move_to(x - 0.42 * s, y - 0.86 * s); c.curve_to(x - 0.50 * s, y - 1.45 * s, x - 1.20 * s, y - 1.50 * s, lx, ly)
    for col, k in ((INK, 0.095), (HIDE2, 0.045)): c.set_source_rgb(*col); c.set_line_width(k * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve()
    c.new_path(); T.draw(c, BODY, x, y, s, T.rot(0.04 * math.sin(t * 2), 0.10), persp=9, outline=max(9, 0.055 * s))
    c.save(); c.translate(x, y); c.scale(s, s); o = 0.10 + 0.34 * jaw                                     # the famous underbite
    c.move_to(-1.13, 0.02 - 0.3 * o); c.curve_to(-0.80, 0.02, -0.45, 0.08, -0.18, -0.02); c.curve_to(-0.20, 0.30 + o, -0.62, 0.42 + o, -1.06, 0.16 + o); c.close_path(); fillstroke(c, (0.20, 0.04, 0.10), INK, 0.05)
    for i in range(7): q = i / 6; tx = -1.06 + 0.80 * q; y0 = 0.0 + 0.05 * math.sin(math.pi * q) - 0.25 * o * (1 - q); h = 0.15 + 0.07 * (i % 2); c.move_to(tx - 0.05, y0); c.line_to(tx + 0.05, y0); c.line_to(tx + 0.01, y0 + min(h, o + 0.12)); c.close_path(); fillstroke(c, (0.97, 0.98, 0.90), INK, 0.018)
    for i in range(6): q = (i + 0.5) / 6; tx = -1.02 + 0.74 * q; y0 = 0.19 + o * (1 - 0.25 * q) + 0.14 * math.sin(math.pi * q) * 0.9; h = 0.19 + 0.08 * ((i + 1) % 2); c.move_to(tx - 0.05, y0); c.line_to(tx + 0.05, y0); c.line_to(tx - 0.01, y0 - h); c.close_path(); fillstroke(c, (0.97, 0.98, 0.90), INK, 0.018)
    ex, ey = -0.50, -0.38; c.arc(ex, ey, 0.185, 0, 7); fillstroke(c, (1, 0.96, 0.78), INK, 0.045)
    if mood == "love": c.save(); c.translate(ex, ey + 0.01); SC(c, 1 + 0.12 * math.sin(t * 8)); c.move_to(0, 0.12); c.curve_to(-0.20, -0.02, -0.11, -0.15, 0, -0.05); c.curve_to(0.11, -0.15, 0.20, -0.02, 0, 0.12); c.close_path(); c.set_source_rgb(*RED); c.fill(); c.restore()
    else: c.arc(ex + 0.07 * look[0], ey + 0.07 * look[1], 0.085, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(ex + 0.07 * look[0] - 0.03, ey + 0.07 * look[1] - 0.03, 0.026, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
    if mood in ("smug", "evil"): c.save(); c.arc(ex, ey, 0.17, 0, 7); c.clip(); c.rectangle(ex - 0.2, ey - 0.2, 0.4, 0.17); c.set_source_rgb(*HIDE); c.fill(); c.restore(); c.move_to(ex - 0.18, ey - 0.03); c.line_to(ex + 0.18, ey - 0.03); stroke(c, INK, 0.04)
    if mood in ("love", "smug"): [(c.move_to(ex + 0.12 + 0.045 * i, ey - 0.17 + 0.03 * i), c.line_to(ex + 0.19 + 0.06 * i, ey - 0.27 + 0.03 * i)) for i in range(3)]; stroke(c, INK, 0.03)
    for a, b, q in ((0.30, -0.42, 0.05), (0.55, -0.16, 0.04), (0.18, -0.12, 0.035), (0.70, 0.18, 0.035)): c.arc(a, b, q, 0, 7); c.set_source_rgba(*INK, 0.25); c.fill()
    c.save(); c.translate(0.24, 0.42); c.rotate(0.35 * math.sin(t * 6)); fin(c, [(0, -0.08), (0.20, -0.16), (0.42, -0.05), (0.44, 0.08), (0.30, 0.20), (0.12, 0.16), (0, 0.10)], HIDE2, 0.04); c.restore(); c.restore()
    c.arc(lx, ly, 0.13 * s, 0, 7); fillstroke(c, GLOW, INK, 0.035 * s); c.arc(lx - 0.04 * s, ly - 0.04 * s, 0.04 * s, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()


def guy(c, x, y, s, t, mood="love", eye=1.0, fins=1.0, face=1, r=0.0, body=1.0):
    """The tiny male, facing right (face=1). eye / fins shrink to 0 as he dissolves."""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * face, s)
    if fins > 0.02: c.save(); c.translate(-0.95, 0); c.rotate(0.35 * math.sin(t * 16)); SC(c, fins); fin(c, [(0.10, -0.12), (-0.20, -0.20), (-0.40, -0.55), (-0.72, -0.52), (-0.55, -0.20), (-0.55, 0.20), (-0.72, 0.52), (-0.40, 0.55), (-0.20, 0.20), (0.10, 0.12)], GUY2, 0.08); c.restore(); c.save(); c.translate(-0.10, -0.58); SC(c, fins); fin(c, [(-0.34, 0.10), (-0.20, -0.30), (0.10, -0.38), (0.36, 0.10)], GUY2, 0.08); c.restore()
    c.save(); c.scale(1.06 * body, 0.80 * body); c.arc(0, 0, 1, 0, 7); c.restore(); fillstroke(c, GUY, INK, 0.10)
    for q in (-0.62, -0.28): c.move_to(q * body, -0.55 * body); c.curve_to((q + 0.12) * body, -0.2 * body, (q + 0.12) * body, 0.2 * body, q * body, 0.55 * body)
    stroke(c, (0.24, 0.58, 0.66), 0.10)
    if eye > 0.02:
        ex, ey = 0.42, -0.16; c.save(); c.translate(ex, ey); SC(c, eye); c.arc(0, 0, 0.33, 0, 7); fillstroke(c, WHITE, INK, 0.08)
        if mood == "love": c.move_to(0, 0.20); c.curve_to(-0.34, -0.04, -0.18, -0.26, 0, -0.08); c.curve_to(0.18, -0.26, 0.34, -0.04, 0, 0.20); c.close_path(); c.set_source_rgb(*RED); c.fill()
        else: c.arc(0.10, 0.02, 0.15, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.restore()
    else: [(c.move_to(0.40 + d * 0.13, -0.17 - 0.13 * d), c.line_to(0.40 - d * 0.13, -0.17 - 0.13 * d * -1)) for d in (-1, 1)]; stroke(c, INK, 0.08); c.move_to(0.27, -0.30); c.line_to(0.53, -0.04); c.move_to(0.53, -0.30); c.line_to(0.27, -0.04); stroke(c, INK, 0.08)
    c.arc(0.98, -0.10, 0.10, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(0.62, 0.20, 0.22, 0.1 * math.pi, 0.75 * math.pi); stroke(c, INK, 0.07); c.save(); c.translate(-0.10, 0.18); c.rotate(0.5 * math.sin(t * 13)); SC(c, max(fins, 0.02)); fin(c, [(0.10, -0.10), (-0.10, -0.16), (-0.40, 0.02), (-0.34, 0.20), (-0.16, 0.26), (0.04, 0.18), (0.10, 0.08)], GUY2, 0.07); c.restore(); c.restore()


def twins(c, x, y, s, t, seed=0, ang=0.0, happy=True):
    """All that is left of him: the channel's two round friendly faces, on a little stalk."""
    if s < 0.5: return
    c.save(); c.translate(x, y); c.rotate(ang + 0.10 * math.sin(t * 5 + seed)); c.scale(s, s); [(c.move_to(0, -1.15), c.curve_to(d * 0.10, -0.80, d * 0.72, -0.60, d * 0.78, -0.05)) for d in (-1, 1)]; stroke(c, INK, 0.30); [(c.move_to(0, -1.15), c.curve_to(d * 0.10, -0.80, d * 0.72, -0.60, d * 0.78, -0.05)) for d in (-1, 1)]; stroke(c, GUY, 0.14)
    for d in (-1, 1):
        c.save(); c.translate(d * 0.78, 0.32 + 0.08 * math.sin(t * 7 + d + seed)); c.arc(0, 0, 0.60, 0, 7); fillstroke(c, GUY, INK, 0.11)
        for e in (-1, 1): c.arc(e * 0.19, -0.06, 0.075, 0, 7); c.set_source_rgb(*INK); c.fill()
        c.arc(0, 0.12, 0.16, 0.12 * math.pi, 0.88 * math.pi); stroke(c, INK, 0.07); c.restore()
    c.restore()


def sea(c, t, y0=-400):
    g = cairo.LinearGradient(0, 200, 0, 1900); g.add_color_stop_rgb(0, 0.10, 0.27, 0.42); g.add_color_stop_rgb(1, 0.04, 0.10, 0.22); c.set_source(g); c.paint(); r = random.Random(3)
    for i in range(40): q = (t * r.uniform(0.01, 0.05) + r.random()) % 1; c.arc(r.uniform(-300, 1400) + 16 * math.sin(t + i), 100 + 1900 * q, r.uniform(2, 6), 0, 7); c.set_source_rgba(0.85, 0.95, 1, 0.45); c.fill()


def dark(c, a, holes):
    """Darkness with soft holes of light. holes: (x, y, radius, strength), in current coordinates."""
    c.push_group(); c.save(); c.identity_matrix(); c.set_source_rgba(0.01, 0.02, 0.06, a); c.paint(); c.restore(); c.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r, k in holes: g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 0, 0, 0, k); g.add_color_stop_rgba(0.45, 0, 0, 0, 0.80 * k); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
    c.pop_group_to_source(); c.paint()


def halo(c, x, y, r, t): g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *GLOW, 0.75 + 0.1 * math.sin(t * 7)); g.add_color_stop_rgba(1, *GLOW, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()


def tag(c, s, x, y, k, size=56, col=INK, fill=WHITE, r=0.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(r); SC(c, k); w = text_w(c, s, size) + 56; rrect(c, -w / 2, -size * 0.80, w, size * 1.6, 14); fillstroke(c, fill, INK, 8); text(c, s, 0, size * 0.36, size, col); c.restore()


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    j0 = ck.at([JOKE, 0]); e = ck.times[JOKE][1]; q = ease_inout((t - j0) / 0.8); c.save(); cam(c, z=1.08 - 0.10 * q, x=CX + 14 * math.sin(t), shake=2 + kick(t, j0 + 0.25, 22), t=t); sea(c, t); x, y, s = 610, 1190, 312; lady(c, x, y, s, t, 0.35 + 0.25 * math.sin(t * 2.2) + 0.5 * math.exp(-max(0, t - j0 - 0.2) * 4) * (t > j0 + 0.2), (-0.8, 0) if t < j0 else (0.9, 0.7), "calm"); tx, ty = x + 0.16 * s, y + 1.12 * s; twins(c, tx, ty, 58, t); lx, ly = lure(x, y, s, t)
    dark(c, 0.93 - 0.62 * q, [(lx, ly, 620 + 500 * q, 0.98), (tx, ty + 15, 270, 0.97), (x - 0.5 * s, y - 0.3 * s, 430, 0.85)]); halo(c, lx, ly, 190, t)
    k = ease_back((t + 0.2) / 0.3); tag(c, "BOYFRIEND", tx + 170, ty + 195, k, 58, RED, r=-0.04); c.move_to(tx + 130, ty + 120); c.curve_to(tx + 116, ty + 90, tx + 106, ty + 74, tx + 88, ty + 56); stroke(c, WHITE, 11); c.move_to(tx + 88, ty + 56); c.line_to(tx + 120, ty + 60); c.move_to(tx + 88, ty + 56); c.line_to(tx + 90, ty + 88); stroke(c, WHITE, 11); c.restore()


def s_size(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(TINY)]; z0 = ck.at([SIXTY, 0]); q = ease_inout((t - z0 + 0.15) / 1.1); u = t - t0; hx, hy = 215, 1430; z = math.exp(math.log(9.0) * (1 - q)); fx, fy = hx + (CX - hx) * q, hy + (CY + 90 - hy) * q; sea(c, t); c.save(); c.translate(CX + kick(t, z0 + 0.95, 22) * math.sin(t * 97), CY + 110 * (1 - q) + 90 * q); c.scale(z, z); c.translate(-fx, -fy)
    lady(c, 705, 1340, 330, t, 0.25, (-1, 0.6), "calm"); lx, ly = lure(705, 1340, 330, t); c.save(); c.translate(hx, hy); f = 1 + 0.5 * q; guy(c, 0, 2 * math.sin(t * 5), 13 * f / 1.0, t, "ok"); c.restore()
    c.restore()
    if q < 0.5: hero_k = ease_back((u - 0.25) / 0.3); tag(c, "HIM", CX, 850, hero_k * (1 - 2 * q), 84, INK, GOLD, -0.05)
    else: k = ease_back((q - 0.5) / 0.4); tag(c, "HIM", 175, 1660, k, 54, INK, GOLD, -0.05); c.move_to(180, 1605); c.line_to(205, 1485); stroke(c, WHITE, 9); c.move_to(205, 1485); c.line_to(182, 1510); c.move_to(205, 1485); c.line_to(219, 1516); stroke(c, WHITE, 9)
    slam(c, "60X LONGER", 540, 765, 104, t, z0 + 0.95, r=-0.05)


def s_bite(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(SMELL)]; b0, n0 = ck.at([BITE, 0]), ck.at([NEVER, 0]); hit = ck.times[BITE][1] - 0.45; u = t - t0; q = ease_inout((t - b0 + 0.2) / 0.7); go = ease_in((t - hit + 0.28) / 0.28); c.save(); cam(c, x=CX + 90 * q, z=1.0 + 0.10 * q + 0.10 * ease_out((t - hit) / 0.2), shake=2 + kick(t, hit, 36), t=t); sea(c, t)
    X, Y, S = 1000 + 1.45 * 330 - 500 * q, 1140, 330; wob = 10 * math.sin(t * 60) * math.exp(-max(0, t - hit) * 5) * (t > hit); lady(c, X + wob, Y, S, t, 0.2 + 0.8 * (t > hit) * math.exp(-max(0, t - hit) * 2.5), (-0.7, 0.9), "calm" if t < hit + 0.7 else "love"); lx, ly = lure(X, Y, S, t); tx, ty = X - 0.30 * S, Y + 0.88 * S
    p0 = (190 + 70 * ease_inout(u / 1.5), 1530 + 26 * math.sin(t * 3)); gx, gy = p0[0] + (tx - 66 - p0[0]) * go, p0[1] + (ty + 46 - p0[1]) * go
    guy(c, gx + wob, gy, 62, t * (1 + go), "ok" if t < b0 else "love", r=-0.62 * go); burst(c, tx, ty + 20, (t - hit) / 0.45, 60, 250, 14, GOLD, 13)
    dark(c, 0.88 - 0.45 * ease_out((t - hit) / 0.3) * (t > hit), [(lx, ly, 640, 0.97), (gx, gy, 330, 0.96), (tx, ty, 360 * q, 0.9)]); halo(c, lx, ly, 180, t)
    if t < hit:                                                            # her perfume
        for i in range(12): p = ((i / 12) - t * 0.14) % 1; hx, hy = gx + 90 + (tx - gx - 90) * p, gy + (ty - gy) * p + 38 * math.sin(p * 9 + t * 2); a = math.sin(math.pi * p); c.save(); c.translate(hx, hy); SC(c, 15 + 9 * a); c.move_to(0, 0.9); c.curve_to(-1.5, -0.2, -0.8, -1.2, 0, -0.4); c.curve_to(0.8, -1.2, 1.5, -0.2, 0, 0.9); c.close_path(); c.set_source_rgba(1.0, 0.45, 0.60, 0.95 * a); c.fill(); c.restore()
    c.restore()
    if t > hit: hearts(c, 0, 0, 0, 0) if False else None; tag(c, "CHOMP", 300, 1230, ease_back((t - hit) / 0.2) * (1 - ease_in((t - n0) / 0.2)), 84, RED, WHITE, -0.12)
    slam(c, "FOREVER", 540, 775, 150, t, ck.times[NEVER][1] - 0.45, r=-0.06)


def skin(c, t):
    """Extreme close-up of her side: he hangs on from below left."""
    sea(c, t); c.move_to(-400, -400); c.line_to(1500, -400); c.line_to(1500, 1330); c.curve_to(1150, 1210, 700, 1180, 430, 1075); c.curve_to(200, 990, 60, 900, -400, 830); c.close_path(); fillstroke(c, HIDE, INK, 18); r = random.Random(9)
    for i in range(16): c.arc(r.uniform(60, 1080), r.uniform(690, 990), r.uniform(8, 26), 0, 7); c.set_source_rgba(*INK, 0.16); c.fill()


JX, JY = 640, 1165                                                          # where they join


def stalk(c, k):
    for col, w in ((INK, 150), (GUY, 118)): c.move_to(JX, JY - 26); c.line_to(JX - 26, JY + 150); c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_source_rgba(*col, k); c.set_line_width(w); c.stroke()


def s_fuse(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(FUSE)]; b0 = ck.at([BLOOD, 0]); u = t - t0; m = ease_inout((u - 0.4) / 1.0); c.save(); cam(c, z=1.0 + 0.09 * ease_inout(u / 3), x=CX + 20, y=CY + 40, shake=2, t=t); skin(c, t); stalk(c, 1); guy(c, JX - 70, JY + 245, 205, t * 0.7, "love", r=-1.12)
    g = cairo.LinearGradient(0, JY - 60, 0, JY + 110); g.add_color_stop_rgba(0, *HIDE, 1); g.add_color_stop_rgba(1, *HIDE, 0); c.save(); c.rectangle(JX - 62, JY - 60, 114, 170); c.set_source(g); c.clip(); c.paint_with_alpha(m); c.restore()
    if m < 1:                                                              # zip!
        for i in range(12): p = (t * 2 + i * 0.31) % 1; a = i * 0.52; c.arc(JX + (30 + 130 * p) * math.cos(a), JY + (20 + 90 * p) * math.sin(a), 9 * (1 - p), 0, 7); c.set_source_rgba(1, 0.95, 0.55, 1 - p); c.fill()
    if t > b0:
        c.move_to(-60, 760); c.curve_to(300, 800, 560, 860, JX - 4, JY - 30); c.curve_to(JX - 20, JY + 60, JX - 60, JY + 180, JX - 110, JY + 330); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.62, 0.08, 0.14, 0.9); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgba(0.93, 0.25, 0.28, 0.95); c.set_line_width(22); c.stroke()
        B = [(-60, 760), (300, 800), (560, 860), (JX - 4, JY - 30)]; C2 = [(JX - 4, JY - 30), (JX - 20, JY + 60), (JX - 60, JY + 180), (JX - 110, JY + 330)]; bz = lambda P, v: tuple((1 - v) ** 3 * P[0][k] + 3 * (1 - v) ** 2 * v * P[1][k] + 3 * (1 - v) * v * v * P[2][k] + v ** 3 * P[3][k] for k in (0, 1))
        for i in range(10): v = (t * 0.7 + i / 10) % 1; x, y = bz(B, v / 0.6) if v < 0.6 else bz(C2, (v - 0.6) / 0.4); c.arc(x, y, 11, 0, 7); c.set_source_rgb(1, 0.80, 0.80); c.fill()
    c.restore(); sk = ck.times[FUSE][1] - 0.35; tag(c, "SKIN: SHARED", 760, 1480, ease_back((t - sk) / 0.25) if t > sk else 0, 62, (0.16, 0.48, 0.30), r=-0.03); tag(c, "BLOOD: SHARED", 760, 1610, ease_back((t - b0 - 0.35) / 0.25) if t > b0 + 0.35 else 0, 62, RED, r=0.02)


def s_lose(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(LOSE)]; l0 = ck.at([LEFT, 0]); d = ck.times[LOSE][1] - ck.times[LOSE][0]; hits = [t0 + 0.05 + ck.times[LOSE][0] - t0 + d * k for k in (0.18, 0.47, 0.82)]; pop = ck.times[LEFT][1] - 0.75; u = t - t0; c.save(); cam(c, z=1.0 + 0.10 * ease_out((t - pop) / 0.25) * (t > pop), y=CY + 40, x=CX, shake=sum(kick(t, h, 14, 0.2) for h in hits) + kick(t, pop, 26), t=t); skin(c, t); eye0 = 0
    if t < pop: stalk(c, 1); g = cairo.LinearGradient(0, JY - 60, 0, JY + 110); g.add_color_stop_rgba(0, *HIDE, 1); g.add_color_stop_rgba(1, *HIDE, 0); c.save(); c.rectangle(JX - 62, JY - 60, 114, 170); c.clip(); c.set_source(g); c.paint(); c.restore()
    eye = 1 - ease_in((t - hits[0]) / 0.18); fins = 1 - ease_in((t - hits[1]) / 0.2); bd = 1 - 0.36 * ease_inout((t - hits[2]) / 0.4); px, py = JX - 70, JY + 245
    if t < pop: guy(c, px, py - 60 * (1 - bd), 205, t * 0.7, "ok", eye, fins, 1, -1.12, bd + 0.04 * math.sin(t * 40) * (t > pop - 0.4))
    else: k = ease_back((t - pop) / 0.3); twins(c, JX - 10, JY + 165, 145 * k, t); burst(c, JX - 24, JY + 230, (t - pop) / 0.45, 160, 360, 16, GOLD, 13)
    for h, (x, y) in zip(hits, ((px + 20, py - 110), (px - 40, py + 200), (px, py))): puff(c, x, y, (t - h) / 0.5, 1.2, 9, int(h * 10))
    c.restore()
    if t < pop:
        for i, (h, lab) in enumerate(zip(hits, ("EYES", "FINS", "ORGANS"))):
            y = 1400 + 125 * i; gone = t > h; tag(c, lab, 865, y, ease_back((u - 0.05 * i) / 0.25), 64, (0.55, 0.55, 0.6) if gone else INK); 
            if gone: k = ease_out((t - h) / 0.12); w = 150; c.move_to(865 - w, y); c.line_to(865 - w + 2 * w * k, y - 6); stroke(c, RED, 15)
    tag(c, "HIM, NOW", 815, 1620, ease_back((t - pop - 0.15) / 0.25) if t > pop + 0.15 else 0, 72, INK, GOLD, -0.05)


def s_eight(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(EIGHT)]; u = t - t0; dur = ck.times[EIGHT][1] - 0.35 - t0; n = int(clamp(0.13 + u / dur * 0.9) * 8); c.save(); cam(c, z=1.02, x=CX, shake=2, t=t); sea(c, t); x, y, s = 600, 1260 + 14 * math.sin(t * 2), 325; P = [(-0.62, 0.83, 0.3), (-0.30, 0.98, 0.15), (0.04, 1.02, 0), (0.38, 0.93, -0.2), (0.70, 0.74, -0.45), (0.98, 0.50, -0.75), (0.62, -0.72, -2.6), (0.94, -0.50, -2.2)]
    for i, (a, b, r) in enumerate(P):
        ta = t0 + (i + 1 - 0.13 * 8) / 8 / 0.9 * dur; k = 1 if i == 0 else ease_back((t - ta) / 0.25) if t > ta else 0
        if k > 0: twins(c, x + a * s - 26 * math.sin(r), y + b * s + 32 * math.cos(r), 48 * k, t, i, r)
    lady(c, x, y, s, t, 0.35, (0, 0), "smug"); lx, ly = lure(x, y, s, t); dark(c, 0.55, [(lx, ly, 700, 0.95), (x, y, 760, 0.95)]); halo(c, lx, ly, 190, t); c.restore()
    c.save(); c.translate(845, 800); SC(c, 1 + 0.18 * math.exp(-((u / dur * 7.2 + 0.93) % 1) * 4) * (n < 8)); rrect(c, -185, -82, 370, 164, 22); fillstroke(c, (0.07, 0.07, 0.13), WHITE, 8); text(c, "BOYFRIENDS", 0, -34, 42, (0.65, 0.70, 0.85)); text(c, f"{n}", 0, 60, 108, GOLD); c.restore()


def brush(c, x, y, s, r, col):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -11, -130, 22, 220, 11); fillstroke(c, col, INK, 7); rrect(c, -34, -132, 26, 66, 6); fillstroke(c, WHITE, INK, 6); [(c.move_to(-34, -122 + 13 * i), c.line_to(-14, -122 + 13 * i)) for i in range(5)]; stroke(c, (0.55, 0.75, 0.90), 4); c.restore()


def s_brush(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(BRUSH)]; hit = ck.times[BRUSH][1] - 0.55; u = t - t0; bg(c, (0.80, 0.90, 0.90), (0.62, 0.72, 0.74), False); cam(c, z=1.0 + 0.09 * ease_inout(u / 3), x=CX + 20, y=CY + 30, shake=kick(t, hit, 24), t=t)
    for x in range(-300, 1500, 140): c.move_to(x, -300); c.line_to(x, GROUND)
    for y in range(-280, GROUND, 140): c.move_to(-300, y); c.line_to(1500, y)
    c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(7); c.stroke(); c.move_to(-900, GROUND); c.line_to(2400, GROUND); stroke(c, INK, 8)
    rrect(c, 380, 770, 330, 370, 40); fillstroke(c, (0.90, 0.72, 0.45), INK, 10); rrect(c, 408, 798, 274, 314, 26); fillstroke(c, (0.88, 0.96, 1.0), INK, 7); c.move_to(450, 1000); c.line_to(560, 860); c.move_to(500, 1030); c.line_to(630, 862); stroke(c, WHITE, 13)
    rrect(c, 500, 1330, 96, 240, 8); fillstroke(c, (0.90, 0.93, 0.96), INK, 9); c.move_to(370, 1262); c.line_to(726, 1262); c.curve_to(716, 1372, 640, 1400, 548, 1400); c.curve_to(456, 1400, 380, 1372, 370, 1262); c.close_path(); fillstroke(c, WHITE, INK, 10)
    brush(c, 560, 1160, 0.82, 0.16, PINK); c.move_to(510, 1160); c.line_to(610, 1160); c.line_to(600, 1258); c.line_to(520, 1258); c.close_path(); fillstroke(c, (0.60, 0.82, 0.92), INK, 8)
    character(c, "girl", 210, GROUND + 60, 2.2, "point" if t < hit else "shrug", t, 1, t % 2.9 < 0.1); j = 7 * math.sin(t * 50); back = 60 * ease_out((t - hit) / 0.2) if t > hit else 0; character(c, "boy", 880 + j + back, GROUND + 60, 2.2, "shocked", t, -1, False)
    brush(c, 880 + j + back - 104, GROUND + 60 - 470, 0.95, -0.35 + 0.05 * math.sin(t * 45), BLUE)
    for i in range(4): q = (t * 1.5 + i / 4) % 1; bx = 880 + back + (-1) ** i * (74 + 60 * q); c.arc(bx, GROUND - 440 + 130 * q * q + 24 * i, 11, 0, 7); c.set_source_rgba(0.35, 0.65, 0.92, 1 - q); c.fill()
    slam(c, "TOO SOON!", 640, 1130 - 390, 118, t, hit, r=-0.06)


DRAW = [s_hook, s_size, s_bite, s_fuse, s_lose, s_eight, s_brush]
CUT = {4}


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"drone": 2.6, "sting": 0.9, "bite": 0.35, "zipper": 0.8, "pulse": 0.42, "vanish": 0.25, "gurgle": 1.1, "squeak": 0.3}
SOUNDS = _S | set(NEW)


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); S = lambda b: ck.scene_t[SHOTS.index(b)][0]; E = lambda b: ck.times[b][1]; T0, T1 = ck.times[LOSE]; pop = E(LEFT) - 0.75; d8 = E(EIGHT) - 0.35 - S(EIGHT)
    ev = [(0.0, "drone"), (at(JOKE, 0.2), "sting"), (S(TINY) + 0.25, "pop"), (at(SIXTY, 0.95), "thud"), (S(SMELL) + 0.1, "gurgle"), (E(BITE) - 0.45, "bite"), (E(NEVER) - 0.42, "thud"), (S(FUSE) + 0.4, "zipper")] + [(at(BLOOD, 0.1 + 0.55 * i), "pulse") for i in range(3)]
    ev += [(T0 + 0.05 + (T1 - T0) * k, "vanish") for k in (0.18, 0.47, 0.82)] + [(pop, "pop"), (pop + 0.12, "ding")] + [(S(EIGHT) + (i + 1 - 1.04) / 7.2 * d8, "squeak") for i in range(1, 8)] + [(E(BRUSH) - 0.52, "thud")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr)
    if kind == "drone": return (0.10 * S(55) + 0.07 * S(58.5) + 0.05 * S(110 + 3 * S(0.8))) * np.minimum(1, t * 6) * np.minimum(1, (d - t) * 2) + 0.05 * lo(80)
    if kind == "sting": return 0.06 * (S(311) + S(330) + S(466) + S(494)) * np.exp(-t * 4) * np.minimum(1, t * 80)
    if kind == "bite": return 0.30 * lo(4) * np.exp(-t * 34) + 0.22 * S(120) * np.exp(-t * 20)
    if kind == "zipper": return 0.10 * (nz - lo(6)) * ((t * (30 + 40 * t)) % 1 < 0.5) * fade
    if kind == "pulse": return 0.28 * S(60) * (np.exp(-t * 22) + 0.8 * (t > 0.16) * np.exp(-np.maximum(0, t - 0.16) * 22))
    if kind == "vanish": return 0.12 * S(900 - 2600 * t) * np.exp(-t * 14) + 0.06 * lo(3) * np.exp(-t * 20)
    if kind == "gurgle": return 0.09 * S(240 + 120 * S(9)) * fade * (0.5 + 0.5 * S(5))
    return 0.09 * S(700 + 1500 * t) * np.exp(-t * 10)
