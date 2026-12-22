"""126 "Stuck together": hand-animated test Reel (camera moves, acted scenes, toon 3D). Same Doc Stick, same colours."""
import math, random
import numpy as np
import cairo, cv2
from base import (W, H, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import character, BLUE, PINK
import three as T

WHITE, GOLD, SEPIA, PAPER = (1, 1, 1), (0.93, 0.70, 0.22), (0.93, 0.86, 0.72), (0.98, 0.95, 0.87)
CX, CY = 540, 1060
# beat numbers (see briefs/126_stuck_together.json)
HOOK, STORY, AMB, BLANKET, NEIGH, YEAR, SIGNED, PROBLEM, GONE, PRANK, RESPECT, CENTURY, CAN, CLAMP, SECS, RELAX, WILD, HEAR, END = range(19)
SHOTS = [HOOK, STORY, YEAR, SIGNED, PRANK, CENTURY, CAN, CLAMP, WILD, END]


_bg = ()
def bg(c, wall=BG, floor=FLOOR, line=True):
    global _bg
    _bg = (wall, floor, line)
    c.set_source_rgb(*wall); c.rectangle(-3000, -3000, 7000, 3000 + GROUND); c.fill()
    c.set_source_rgb(*floor); c.rectangle(-3000, GROUND, 7000, 3000); c.fill()
    if line: c.move_to(-3000, GROUND); c.line_to(4000, GROUND); stroke(c, (0.80, 0.76, 0.68), 4)


def cam(c, x=CX, y=CY, z=1.0, r=0.0, shake=0.0, t=0.0):
    c.translate(CX + shake * math.sin(t * 97), CY + shake * math.cos(t * 83)); c.rotate(r); c.scale(z, z); c.translate(-x, -y); bg(c, *_bg)                 # repaint so the floor moves with the camera


def kick(t, t0, amp=26, d=0.4): return amp * (1 - (t - t0) / d) ** 2 if t0 <= t < t0 + d else 0.0


def doc(c, x, s, pose, t, lips, y=GROUND, r=0.0, face=1, sx=1.0, sy=1.0):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(sx, sy)
    character(c, "doc", 0, 0, s, pose, t, face, t % 3.7 < 0.11, 0 if pose == "shocked" else lips.level(t), 0.8 if pose == "shocked" else 0); c.restore()


def burst(c, x, y, k, r0, r1, n=14, col=RED, w=10):
    if not 0 < k < 1: return
    for i in range(n):
        a = 2 * math.pi * i / n + 0.2; e = ease_out(k); ra, rb = r0 + (r1 - r0) * e, r0 + (r1 - r0) * min(1, e + 0.25)
        c.move_to(x + ra * math.cos(a), y + ra * math.sin(a)); c.line_to(x + rb * math.cos(a), y + rb * math.sin(a))
    c.set_source_rgba(*col, 1 - k); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def puff(c, x, y, k, s=1.0, n=7, seed=1):
    if not 0 < k < 1: return
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(math.pi, 2 * math.pi); d = rnd.uniform(40, 150) * s * ease_out(k); r = rnd.uniform(22, 48) * s * (1 - k * 0.6)
        c.arc(x + d * math.cos(a), y + 0.6 * d * math.sin(a), r, 0, 2 * math.pi); c.set_source_rgba(0.78, 0.74, 0.66, 0.85 * (1 - k)); c.fill()


def slam(c, s, x, y, size, t, t0, r=-0.1, col=RED):
    if t < t0: return
    k = clamp((t - t0) / 0.16); z = 1 + 2.2 * (1 - ease_out(k)); w = text_w(c, s, size) + 70; h = size + 50
    c.save(); c.translate(x, y); c.rotate(r); c.scale(z, z)
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgba(1, 1, 1, 0.92 * k); c.fill_preserve(); c.set_source_rgba(*col, k); c.set_line_width(12); c.stroke()
    text(c, s, 0, size * 0.36, size, col); c.restore()


# ------------------------------------------------------------------ shots
MB, MP = T.magnet(BLUE, 1), T.magnet(PINK, -1)

def magnets(c, x, y, sc, gap, R, wob=0.0):
    m = MB.move((-gap / 2, 0, 0)) + MP.move((gap / 2, 0, 0)); T.draw(c, m, x, y, sc, R)


def s_hook(c, ck, lips, t):
    snap = 0.75; bg(c); push = 1 + 0.05 * clamp(t / 3)
    cam(c, z=push + 0.10 * math.exp(-max(0, t - snap) * 5) * (t >= snap), shake=kick(t, snap, 34), t=t)
    k = clamp(t / snap); gap = 1.25 * (1 - ease_in(k)); j = 0.05 * math.sin(t * 60) * k * (t < snap)
    end = ck.scene_t[0][1]; tug = 0.0
    if t > snap + 0.6: tug = 0.10 * abs(math.sin((t - snap - 0.6) * 7))           # straining to come apart, and failing
    w = math.exp(-max(0, t - snap) * 4) * math.sin((t - snap) * 30) if t >= snap else 0
    R = T.rot(0.42 * math.sin(1 + 2.2 * max(0, t - snap)) + 0.12 * w, 0.32 * math.sin(t * 1.5), 0.10 * w)
    if tug:
        for sgn in (-1, 1):
            for i in range(3):
                x = CX + sgn * (430 + 26 * i); c.move_to(x, 860 + 20 * i); c.line_to(x, 960 - 20 * i)
            c.set_source_rgba(*INK, 0.25 + 4 * tug); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    magnets(c, CX + j * 90, 910, 160, gap + tug, R)
    burst(c, CX, 910, (t - snap) / 0.45, 120, 420, col=GOLD, w=14)
    doc(c, CX, 1.75, "shocked" if snap <= t < snap + 0.8 else "deadpan", t, lips)


def ambulance(c, x, t, tilt, spin):
    c.save(); c.translate(x, GROUND - 60); c.rotate(tilt)
    rrect(c, 0, -400, 640, 380, 34); fillstroke(c, WHITE, INK, 9)
    c.move_to(-4, -40); c.line_to(-150, -40); c.curve_to(-172, -40, -176, -60, -170, -120); c.line_to(-150, -190); c.line_to(-90, -330); c.curve_to(-84, -345, -70, -350, -50, -350); c.line_to(4, -350); c.close_path(); fillstroke(c, WHITE, INK, 9)
    c.move_to(-20, -200); c.line_to(-126, -200); c.line_to(-76, -315); c.line_to(-20, -315); c.close_path(); fillstroke(c, (0.62, 0.82, 0.93), INK, 7)
    c.rectangle(5, -170, 630, 52); c.set_source_rgb(*RED); c.fill(); text(c, "AMBULANCE", 330, -215, 84, RED)
    on = int(t * 9) % 2; rrect(c, 60, -455, 130, 55, 18); fillstroke(c, (0.25, 0.5, 1.0) if on else RED, INK, 7)
    for i in range(6):
        a = math.pi + math.pi * (i + 0.5) / 6; c.move_to(125 + 85 * math.cos(a), -430 + 85 * math.sin(a)); c.line_to(125 + 125 * math.cos(a), -430 + 125 * math.sin(a))
    c.set_source_rgba(*((0.25, 0.5, 1.0) if on else RED), 0.9); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.arc(-158, -95, 17, 0, 7); fillstroke(c, GOLD, INK, 5); c.restore()
    for wx in (-60, 480):
        c.save(); c.translate(x + wx, GROUND - 58); c.arc(0, 0, 62, 0, 7); fillstroke(c, (0.2, 0.2, 0.22), INK, 6); c.arc(0, 0, 28, 0, 7); fillstroke(c, (0.8, 0.82, 0.85), INK, 5)
        c.rotate(spin); [(c.rotate(math.pi / 2), c.move_to(8, 0), c.line_to(26, 0)) for _ in range(4)]; stroke(c, INK, 5); c.restore()


def eyes(c, x, y, t, look=(0, 1), s=1.0):
    for d in (-1, 1):
        c.save(); c.translate(x + d * 17 * s, y); c.scale(1, 0.12 if (t + x) % 2.3 < 0.1 else 1); c.arc(0, 0, 15 * s, 0, 7); fillstroke(c, WHITE, INK, 4)
        c.arc(look[0] * 6 * s, look[1] * 6 * s, 6 * s, 0, 7); c.set_source_rgb(*INK); c.fill(); c.restore()


def houses(c, t, t0):
    cols = [(0.86, 0.62, 0.50), (0.62, 0.72, 0.80), (0.90, 0.78, 0.52), (0.70, 0.78, 0.62), (0.80, 0.66, 0.76), (0.86, 0.62, 0.50)]
    n = 0
    for i, col in enumerate(cols):
        a = t0 + 0.05 * i; h = [930, 860, 990, 900, 960, 880][i]
        if t < a: continue
        k = ease_back((t - a) / 0.4); x = -340 + i * 294; top = GROUND - h * k
        c.move_to(x - 12, top); c.line_to(x + 147, top - 130 * k); c.line_to(x + 306, top); c.close_path(); fillstroke(c, (0.55, 0.32, 0.28), INK, 8)
        c.rectangle(x, top, 294, h * k); fillstroke(c, col, INK, 8)
        for r in range(2):
            for q in range(2):
                n += 1; wx, wy = x + 40 + q * 118, top + 60 + r * 190; op = t0 + 0.35 + 0.06 * ((n * 7) % 11)
                lit = t > op; rrect(c, wx, wy, 96, 120, 8); fillstroke(c, (1.0, 0.90, 0.45) if lit else (0.25, 0.28, 0.36), INK, 6)
                if lit: eyes(c, wx + 48, wy + 84 - 14 * ease_back((t - op) / 0.25), t, look=(clamp((330 - wx) / 300, -1, 1), 0.8))


def blanket(c, x, t, t0):
    if t < t0: return
    k = clamp((t - t0) / 0.32); y = -900 * (1 - ease_in(k)); sq = 1 + 0.12 * math.exp(-max(0, t - t0 - 0.32) * 7) * math.cos((t - t0 - 0.32) * 26) * (k >= 1)
    c.save(); c.translate(x, GROUND + y); c.scale(2 - sq, sq)
    def shape():
        c.move_to(-135, 4); c.curve_to(-120, -250, -95, -590, 0, -590); c.curve_to(95, -590, 120, -250, 135, 4)
        for i in range(5): c.curve_to(135 - 54 * i - 14, -26, 135 - 54 * i - 40, -26, 135 - 54 * (i + 1), 4)
        c.close_path()
    shape(); c.set_source_rgb(*RED); c.fill(); c.save(); shape(); c.clip()
    c.set_source_rgba(1, 1, 1, 0.28)
    for i in range(-3, 4): c.rectangle(i * 62 - 11, -620, 22, 640)
    for i in range(11): c.rectangle(-160, -600 + i * 62, 320, 22)
    c.fill(); c.restore(); shape(); stroke(c, INK, 9); c.restore()
    if k >= 1: eyes(c, x, GROUND - 470, t, look=(math.sin(t * 3), 0.1), s=1.25)


def s_story(c, ck, lips, t):
    a, b, n = ck.at([AMB, 0]), ck.at([BLANKET, 0]), ck.at([NEIGH, 0]); stop = a + 0.42
    q = ease_inout((t - n) / 0.45); z = 0.84 - 0.20 * q; bg(c)
    cam(c, x=640 - 60 * q, y=CY + 40 * q, z=z, shake=kick(t, stop, 22) + kick(t, b + 0.32, 14, 0.25), t=t)
    if t >= n: c.save(); c.rectangle(-3000, -3000, 7000, 3000 + GROUND); c.clip(); houses(c, t, n); c.restore()
    jump = clamp((t - a - 0.10) / 0.55); air = 4 * jump * (1 - jump)
    dx = 420 - 200 * ease_out(jump)
    pose = "shocked" if a < t < b else "point" if t < a else "deadpan"
    doc(c, dx, 2.1, pose, t, lips, y=GROUND - 330 * air, r=-0.35 * air)
    if t >= a - 0.05:
        k = clamp((t - a + 0.05) / 0.47); x = 560 + 1500 * (1 - ease_out(k)); brake = math.exp(-max(0, t - stop) * 6) * (t >= stop)
        if k < 1:
            for i in range(5): c.move_to(x + 660, 1190 + 66 * i); c.line_to(x + 660 + 260 + 70 * (i % 3), 1190 + 66 * i)
            c.set_source_rgba(*INK, 0.35); c.set_line_width(9); c.stroke()
        ambulance(c, x, t, -0.06 * brake * math.cos((t - stop) * 18), -x / 60)
        for wx in (-60, 480): puff(c, x + wx, GROUND, (t - stop + 0.12) / 0.6, seed=wx)
    blanket(c, dx, t, b)


def journal(c, x, y, s, ry, rz=0.0):
    """Orthographic spinning journal; its cover is drawn through the projected face."""
    w, h, d = 1.0, 1.32, 0.16; R = T.rot(0.12, ry, rz)
    T.draw(c, T.box(w, h, d, (0.50, 0.17, 0.15)), x, y, s, R, persp=0, outline=18)
    front = (R @ np.array([0, 0, -1.0]))[2] < 0
    if not front: return
    u, v, o = R @ np.array([1.0, 0, 0]), R @ np.array([0, 1.0, 0]), R @ np.array([0, 0, -d / 2])
    c.save(); c.transform(cairo.Matrix(u[0], u[1], v[0], v[1], x + o[0] * s, y + o[1] * s))
    ww, hh = w * s, h * s; rrect(c, -ww * 0.44, -hh * 0.45, ww * 0.88, hh * 0.90, 10); fillstroke(c, PAPER, INK, 5)
    k = s / 480
    c.scale(k, k); text(c, "MEDICAL", 0, -170, 84); text(c, "NEWS", 0, -86, 84)
    c.rectangle(-180, -58, 360, 8); c.set_source_rgb(*INK); c.fill(); text(c, "1884", 0, 78, 130, RED)
    for i in range(5): c.rectangle(-170, 122 + i * 30, 340 - 60 * (i % 2), 10)
    c.set_source_rgb(0.62, 0.57, 0.48); c.fill(); c.restore()


def s_year(c, ck, lips, t):
    t0 = ck.at([YEAR, 0]) - 0.05; e = ck.times[YEAR][1]; land = t0 + 1.55; k = clamp((t - t0) / 1.2)
    m = ease_inout((t - t0) / 0.9); wall = tuple(a + (b - a) * m for a, b in zip(BG, SEPIA)); bg(c, wall, tuple(x * 0.92 for x in wall), False)
    cam(c, z=1 + 0.05 * clamp((t - land) / 2), shake=kick(t, land, 30), t=t)
    fade = 1 - clamp((t - land + 0.25) / 0.25)
    for i in range(9):                                                  # time tunnel
        r = ((i / 9 + (t - t0) * 0.9) % 1) ** 2 * 1300
        c.save(); c.translate(CX, 1060); c.rotate(-(t - t0) * 2 + i); c.arc(0, 0, r, 0, 5.2); c.set_source_rgba(0.55, 0.38, 0.20, 0.55 * fade + 0.10); c.set_line_width(6 + r / 50); c.stroke(); c.restore()
    if t < land:
        f = 1 - ease_in((t - t0 - 0.9) / 0.6)
        if f > 0.02: c.save(); c.translate(CX, 1240); c.rotate(-(t - t0) * 7); c.scale(f, f); character(c, "doc", 0, 230, 1.9, "shocked", t, 1, False, 0, 0); c.restore()
    yr = int(round(2026 - (2026 - 1884) * ease_inout(k)))
    if t < land: text(c, str(yr), CX, 850, 200, RED, outline=22)
    b0 = land - 0.55
    if t >= b0:
        q = ease_out((t - b0) / 0.55); s = 40 + 480 * q; j = math.exp(-max(0, t - land) * 6) * math.sin((t - land) * 24) * (t > land)
        journal(c, CX, 1090, s, (1 - q) * 11 + 0.22 * math.sin((t - land) * 1.6) * (t > land), 0.06 * j - 0.05)
    burst(c, CX, 1090, (t - land) / 0.4, 380, 620, 18, INK, 12)


def davis(c, x, y, s, t, hat=True, monocle=True, solid=1.0, coat=(0.36, 0.30, 0.26)):
    """The invented Dr Davis: bust with top hat, monocle and a huge moustache."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-105, 150); c.curve_to(-100, 60, -50, 48, 0, 48); c.curve_to(50, 48, 100, 60, 105, 150); c.close_path(); fillstroke(c, coat, INK, 6)
    c.move_to(-26, 50); c.line_to(0, 110); c.line_to(26, 50); c.close_path(); fillstroke(c, WHITE, INK, 5)
    c.arc(0, -10, 62, 0, 7); fillstroke(c, WHITE, INK, 7)
    for ex in (-22, 22): c.arc(ex, -18, 6, 0, 7); c.set_source_rgb(*INK); c.fill()
    if monocle: c.arc(22, -18, 19, 0, 7); stroke(c, GOLD, 6); c.move_to(40, -10); c.line_to(58, 60); stroke(c, GOLD, 4)
    wig = 3 * math.sin(t * 5)
    c.move_to(0, 12); c.curve_to(-20, 2, -44, 8, -66, -8 - wig); c.curve_to(-58, 32, -20, 36, 0, 22); c.curve_to(20, 36, 58, 32, 66, -8 - wig); c.curve_to(44, 8, 20, 2, 0, 12); c.close_path(); c.set_source_rgb(*INK); c.fill()
    if hat: rrect(c, -48, -150, 96, 92, 6); fillstroke(c, (0.17, 0.17, 0.20), INK, 6); c.rectangle(-48, -84, 96, 16); c.set_source_rgb(*RED); c.fill(); rrect(c, -82, -68, 164, 18, 8); fillstroke(c, (0.17, 0.17, 0.20), INK, 6)
    c.restore()


def gold_frame(c, x, y, w, h, inside):
    rrect(c, x - w / 2 - 34, y - h / 2 - 34, w + 68, h + 68, 14); fillstroke(c, GOLD, INK, 9); c.rectangle(x - w / 2, y - h / 2, w, h); fillstroke(c, inside, INK, 7)


_dust = None
def dust():
    """Points sampled from the portrait, with their colours, for the disappearing act."""
    global _dust
    if _dust is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 460, 520); c = cairo.Context(s); davis(c, 230, 270, 1.6, 0); s.flush()
        a = np.ndarray((520, s.get_stride() // 4, 4), np.uint8, s.get_data()); r = random.Random(4); _dust = []
        for yy in range(6, 520, 13):
            for xx in range(6, 460, 13):
                if a[yy, xx, 3] > 200: _dust.append((xx - 230, yy - 270, tuple(a[yy, xx, i] / 255 for i in (2, 1, 0)), r.random(), r.uniform(-1, 1)))
    return _dust


def s_signed(c, ck, lips, t):
    t0, p, g = ck.at([SIGNED, 0]), ck.at([PROBLEM, 0]), ck.at([GONE, 0]); e = ck.times[SIGNED][1]; hit = g + 0.75
    zin = ease_out((t - p) / 0.22) - ease_inout((t - g + 0.05) / 0.3); bg(c, SEPIA, tuple(x * 0.92 for x in SEPIA))
    cam(c, x=CX + 100 * zin, y=CY - 95 * zin, z=1 + 0.02 * (t - t0) + 0.45 * zin, r=-0.05 * zin, shake=kick(t, hit, 30), t=t)
    x, y = 660, 990; gold_frame(c, x, y, 430, 500, (0.80, 0.74, 0.60))
    if t < g + 0.15: davis(c, x, y + 20, 1.6, t)
    else:
        c.save(); c.set_dash([18, 14]); c.arc(x, y + 4, 99, 0, 7); c.set_source_rgba(*INK, 0.55); c.set_line_width(6); c.stroke()
        c.move_to(x - 168, y + 240); c.curve_to(x - 160, y + 116, x - 80, y + 97, x, y + 97); c.curve_to(x + 80, y + 97, x + 160, y + 116, x + 168, y + 240); c.set_line_width(6); c.stroke(); c.restore()
        k = (t - g - 0.15) / 1.1
        for px, py, col, r, v in dust():
            q = clamp((k - 0.35 * (px + 230) / 460) / 0.65)
            if q >= 1: continue
            f = ease_in(q) * 0.6 + q * 0.4; d = 6.5 * (1 - q)
            c.arc(x + px + 520 * f * (0.5 + r), y + 20 + py - 260 * f + 90 * v * f, d + 1, 0, 7); c.set_source_rgba(*col, 1 - q * 0.6); c.fill()
    rrect(c, x - 235, 1310, 470, 104, 12); fillstroke(c, PAPER, INK, 7)                      # name plate, signed live
    w = text_w(c, "E. Y. Davis", 66); k = clamp((t - t0 - 0.25) / max(0.6, e - t0 - 0.45)); c.save(); c.rectangle(x - w / 2 - 10, 1300, (w + 20) * k, 130); c.clip(); text(c, "E. Y. Davis", x, 1385, 66, (0.12, 0.20, 0.50)); c.restore()
    if 0 < k < 1:
        px, py = x - w / 2 + w * k, 1375 + 16 * math.sin(t * 34); c.move_to(px, py); c.line_to(px + 60, py - 110); stroke(c, INK, 16); c.move_to(px, py); c.line_to(px + 58, py - 106); stroke(c, GOLD, 8)
    doc(c, 190, 2.1, "point" if t < p else "deadpan" if t < g else "shocked", t, lips)
    slam(c, "NOT REAL", x, 1010, 92, t, hit)


def s_prank(c, ck, lips, t):
    t0, r0 = ck.at([PRANK, 0]), ck.at([RESPECT, 0]); off = t0 + 0.75; sp = ease_out((t - r0) / 0.4)
    bg(c); z = 1 + 0.16 * ease_out((t - off) / 0.25) * (1 - sp); cam(c, z=z, shake=kick(t, off, 20), t=t); x = 560
    if sp > 0:
        for i in range(12):
            a = i * math.pi / 6 + t * 0.6; c.move_to(x, 1040); c.arc(x, 1040, 1500 * sp, a, a + math.pi / 12); c.close_path()
        c.set_source_rgba(1.0, 0.86, 0.40, 0.55); c.fill(); c.set_source_rgb(*FLOOR); c.rectangle(-500, GROUND, 2200, 900); c.fill()
    c.move_to(x - 60, GROUND); c.line_to(x, 1360); c.line_to(x + 60, GROUND); stroke(c, INK, 13)
    m = ease_back((t - off) / 0.35); s = 1.75
    davis(c, x, 1140, s, t, hat=False, monocle=False, coat=(0.24, 0.34, 0.52))
    c.save(); c.translate(x + 270 * m, 1140 + 60 * m); c.rotate(0.35 * m)                    # the disguise comes off
    rrect(c, -84, -262, 168, 161, 10); fillstroke(c, (0.17, 0.17, 0.20), INK, 10); c.rectangle(-84, -147, 168, 28); c.set_source_rgb(*RED); c.fill(); rrect(c, -143, -119, 286, 32, 12); fillstroke(c, (0.17, 0.17, 0.20), INK, 10)
    c.arc(38, -31, 33, 0, 7); stroke(c, GOLD, 10); c.restore()
    c.move_to(x + 130, 1330); c.line_to(x + 190 + 80 * m, 1330 - 60 * m); c.line_to(x + 200 + 70 * m, 1300 - 215 * m); stroke(c, INK, 12)
    doc(c, 170, 1.9, "shocked" if off < t < r0 else "deadpan", t, lips)
    if t < r0 + 0.1: slam(c, "PRANK", 560, 780, 110, t, off + 0.12, r=-0.08)
    if sp > 0:
        for i in range(5):
            k = ease_back((t - r0 - 0.12 * i) / 0.3); star(c, x - 260 + 130 * i, 800 - 40 * math.sin(math.pi * i / 4), 52 * k, GOLD)


def star(c, x, y, r, col):
    if r < 1: return
    for i in range(10): a = -math.pi / 2 + i * math.pi / 5; q = r if i % 2 == 0 else r * 0.45; c.line_to(x + q * math.cos(a), y + q * math.sin(a))
    c.close_path(); fillstroke(c, col, INK, 7)


def s_century(c, ck, lips, t):
    t0, e = ck.scene_t[SHOTS.index(CENTURY)]; n = 13; step = (e - t0 - 0.95) / n; fall = e - 0.55; bg(c); hgt = 0
    done = clamp((t - t0) / (step * n)); top = done * n * 88
    cam(c, y=CY - max(0, top - 520) * 0.98, shake=kick(t, fall, 12, 0.5), t=t)
    cols = [RED, BLUE, GOLD, (0.35, 0.62, 0.45), (0.55, 0.40, 0.65)]
    topple = ease_in((t - fall) / 0.6)
    c.save(); c.translate(650, GROUND); c.rotate(0.16 * topple + 0.012 * math.sin(t * 9) * done)
    for i in range(n):
        a = t0 + step * i
        if t < a: break
        k = ease_in((t - a) / 0.16); y = -88 * (i + 1) - 360 * (1 - k); w = 380 - 46 * ((i * 5) % 3); xo = 26 * math.sin(i * 2.4)
        c.save(); c.translate(xo + 60 * i * topple, y); c.rotate(topple * 0.12 * i * (-1) ** i); rrect(c, -w / 2, 0, w, 84, 10); fillstroke(c, cols[i % 5], INK, 7)
        c.rectangle(-w / 2 + 26, 8, 12, 68); c.set_source_rgba(1, 1, 1, 0.6); c.fill(); text(c, "DAVIS 1884", 12, 58, 40, WHITE); c.restore()
    c.restore()
    doc(c, 210, 2.0, "think", t, lips)
    c.identity_matrix(); yrs = int(round(100 * ease_out(done))); text(c, f"{yrs} YEARS", 540, 800, 130, RED, outline=22)


def s_can(c, ck, lips, t):
    t0 = ck.at([CAN, 0]); bg(c); k = sum(ease_out((t - t0 - d) / 0.12) for d in (0.05, 0.38, 0.72)) / 3
    cam(c, y=CY + (1062 - CY) * k, z=1 + 2.0 * k, r=0.05 * k, shake=kick(t, t0 + 0.05, 10, 0.12) + kick(t, t0 + 0.38, 14, 0.12) + kick(t, t0 + 0.72, 18, 0.15), t=t)
    doc(c, CX, 2.25, "deadpan", t, lips)


def stopwatch(c, x, y, s, t, t0):
    if t < t0: return
    c.save(); c.translate(x, y); k = ease_back((t - t0) / 0.35); c.scale(s * k, s * k)
    rrect(c, -20, -168, 40, 44, 8); fillstroke(c, RED, INK, 7); c.arc(0, 0, 125, 0, 7); fillstroke(c, WHITE, INK, 11)
    a = (t - t0) * 3.2; c.move_to(0, 0); c.arc(0, 0, 96, -math.pi / 2, -math.pi / 2 + min(a, 6.28)); c.close_path(); c.set_source_rgba(*RED, 0.25); c.fill()
    for i in range(12): q = i * math.pi / 6; c.move_to(100 * math.cos(q), 100 * math.sin(q)); c.line_to(112 * math.cos(q), 112 * math.sin(q))
    stroke(c, INK, 6); c.move_to(0, 0); c.line_to(92 * math.sin(a), -92 * math.cos(a)); stroke(c, RED, 9); c.arc(0, 0, 11, 0, 7); c.set_source_rgb(*INK); c.fill(); c.restore()


def s_clamp(c, ck, lips, t):
    t0, s0, r0 = ck.at([CLAMP, 0]), ck.at([SECS, 0]), ck.at([RELAX, 0]); shut = ck.times[CLAMP][1] - 0.25; op = r0 + 0.45
    lift = 1 - ease_in((t - shut + 0.12) / 0.12) if t < op else ease_back((t - op) / 0.35)
    bg(c); cam(c, z=1 + 0.08 * math.exp(-max(0, t - shut) * 6) * (t >= shut), shake=kick(t, shut, 30) + kick(t, op, 12, 0.25), t=t)
    settle = ease_out((t - t0) / 0.8); strain = 0.05 * math.sin(t * 40) * (shut < t < op)
    R = T.rot(0.18, 5.5 * (1 - settle) + 0.45 * math.sin(t * 1.7) + strain, strain); y = 1190 - (40 * abs(math.sin((t - op) * 9)) * math.exp(-(t - op) * 4) if t > op else 0)
    sh, body, key = T.padlock(lift); [T.draw(c, m, 620, y, 205 * settle, R, outline=o) for m, o in ((sh, 16), (body, 16), (key, 1))]
    burst(c, 620, y - 60, (t - shut) / 0.4, 230, 430, 16, RED, 13); burst(c, 620, y - 100, (t - op) / 0.5, 230, 420, 12, (0.20, 0.65, 0.40), 11)
    stopwatch(c, 905, 850, 0.85, t, s0 - 0.05)
    doc(c, 190, 2.1, "point" if t < shut else "shocked" if t < s0 else "deadpan", t, lips)


def bubble(c, x, y, w, h, s, size, k, tail):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); rrect(c, -w / 2, -h, w, h, 30); fillstroke(c, WHITE, INK, 8)
    c.move_to(tail - 20, -6); c.line_to(tail, 40); c.line_to(tail + 22, -6); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.move_to(tail - 20, -2); c.line_to(tail, 40); c.line_to(tail + 22, -2); stroke(c, INK, 8)
    text(c, s, 0, -h / 2 + size * 0.36, size); c.restore()


def s_wild(c, ck, lips, t):
    t0, h0 = ck.scene_t[SHOTS.index(WILD)][0], ck.at([HEAR, 0]); d = (h0 - t0) / 3; bg(c)
    cam(c, x=CX + 12 * math.sin((t - t0) * 0.8), shake=kick(t, h0 + 0.3, 30), t=t)
    who = [("boy", 170, 1), ("girl", 540, 1), ("boy", 900, -1)]; say = [("AMBULANCE!", 44, 330), ("FIRE CREW!", 56, 420), ("HELICOPTER!", 72, 560)]
    for i, (kd, x, f) in enumerate(who):
        a = t0 + d * i; hop = 60 * abs(math.sin((t - a) * 9)) * (0 < t - a < 0.5)
        character(c, kd, x, GROUND - hop, 1.75, "shocked" if t > a + 0.1 else "deadpan", t, f, False, 0, 0)
    for i, (s, sz, w) in enumerate(say):
        x = [205, 520, 750][i]; bubble(c, x, [1090, 960, 815][i], w, sz + 56, s, sz, ease_back((t - t0 - d * i - 0.05) / 0.3), [-20, 10, 120][i])
    slam(c, "HEARSAY", CX, 1370, 140, t, h0 + 0.3, r=-0.12)


def s_end(c, ck, lips, t):
    t0, e = ck.times[END]; hit = t0 + (e - t0) * 0.62; bg(c); z = 1 + 0.16 * ease_inout((t - t0) / (hit - t0)) + 0.06 * math.exp(-max(0, t - hit) * 6) * (t >= hit)
    cam(c, y=CY + 30 * (z - 1), z=z, shake=kick(t, hit, 40, 0.5), t=t)
    w = math.exp(-max(0, t - hit) * 3.5) * math.sin((t - hit) * 22) if t >= hit else 0
    doc(c, CX, 2.25, "deadpan", t, lips, r=0.05 * w)
    k = ease_in((t - hit + 0.4) / 0.4)
    if k > 0:                                                              # the magnets find his head mirror
        x, y = CX + 900 * (1 - k) + 55 * w, 860 - 500 * (1 - k); spin = (1 - k) * 9
        T.draw(c, MB.move((0, 0, 0)) + MP, x, y, 92, T.rot(0.25 + spin, 0.2 + 0.25 * w, spin + 0.12 * w), outline=13)
    burst(c, CX, 960, (t - hit) / 0.45, 170, 420, 16, GOLD, 13)


DRAW = [s_hook, s_story, s_year, s_signed, s_prank, s_century, s_can, s_clamp, s_wild, s_end]
CUT = {1, 3, 6}                                                            # hard cut into these shots; the rest whip-pan


def run(c, ck, lips, t, shots, cut):
    """Draw the current shot; shots not in `cut` enter with a motion-blurred whip pan. Shared by all films."""
    i = ck.scene(t); a, b = ck.scene_t[i]; dx = v = 0.0
    if i > 0 and i not in cut and t - a < 0.20: k = (t - a) / 0.20; dx = W * (1 - ease_out(k)); v = (1 - k) ** 2
    if i + 1 < len(shots) and i + 1 not in cut and b - t < 0.12: k = 1 - (b - t) / 0.12; dx = -W * 0.7 * ease_in(k); v = k * k
    c.save(); c.identity_matrix(); c.set_source_rgb(*BG); c.paint(); c.translate(dx, 0); shots[i](c, ck, lips, t); c.restore()
    if v > 0.02:                                                           # motion blur on the whip
        s = c.get_target(); s.flush(); a_ = np.ndarray((H, W, 4), np.uint8, s.get_data()); n = int(3 + 190 * v) | 1
        a_[:] = cv2.blur(a_, (n, 1)); s.mark_dirty()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
SOUNDS = {"clank", "siren", "skid", "poof", "boing", "paper", "tick", "rewind", "crash"}


def events(ck):
    at = lambda b, d=0.0: ck.at([b, d]); st = ck.scene_t; ev = [(0.75, "clank")]
    ev += [(at(AMB, -0.05), "siren"), (at(AMB, 0.2), "skid"), (at(BLANKET, 0.32), "thud")] + [(at(NEIGH, 0.35 + 0.12 * i), "pop") for i in range(6)]
    y0 = at(YEAR, -0.05); ev += [(y0, "rewind"), (y0 + 1.55, "thud"), (at(PROBLEM), "whoosh"), (at(GONE, 0.15), "poof"), (at(GONE, 0.75), "thud")]
    ev += [(at(PRANK, 0.75), "boing"), (at(PRANK, 0.87), "thud")] + [(at(RESPECT, 0.12 * i), "ding") for i in range(1)]
    a, b = st[SHOTS.index(CENTURY)]; step = (b - a - 0.95) / 13; ev += [(a + step * i + 0.14, "paper") for i in range(13)] + [(b - 0.55, "crash")]
    ev += [(at(CAN, d), "thud") for d in (0.05, 0.38, 0.72)]
    shut = ck.times[CLAMP][1] - 0.25; ev += [(shut, "clank")] + [(at(SECS, 0.25 * i), "tick") for i in range(6)] + [(at(RELAX, 0.45), "boing")]
    a = st[SHOTS.index(WILD)][0]; d = (at(HEAR) - a) / 3; ev += [(a + d * i + 0.05, "pop") for i in range(3)] + [(at(HEAR, 0.3), "thud")]
    t0, e = ck.times[END]; ev += [(t0 + (e - t0) * 0.62 - 0.4, "whoosh"), (t0 + (e - t0) * 0.62, "clank")]
    return ev + [(st[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    d = {"clank": 0.7, "siren": 1.1, "skid": 0.4, "poof": 0.7, "boing": 0.5, "paper": 0.08, "tick": 0.05, "rewind": 1.3, "crash": 0.7}[kind]
    n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); S = lambda f: np.sin(2 * np.pi * (f * t if np.isscalar(f) else np.cumsum(f) / sr))
    lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); fade = np.sin(np.pi * np.arange(n) / n)
    if kind == "clank": return 0.16 * sum(S(f) * np.exp(-t * q) for f, q in ((523, 7), (1187, 9), (1973, 12), (2741, 16))) + 0.35 * S(90) * np.exp(-t * 18)
    if kind == "siren": return 0.10 * np.sign(S(np.where((t * 3.6).astype(int) % 2 == 0, 760.0, 570.0))) * 0.6 * np.minimum(1, (d - t) * 3)
    if kind == "skid": return 0.10 * S(1500 - 900 * t / d + 60 * np.sin(t * 220)) * fade + 0.05 * nz * fade
    if kind == "poof": return 0.45 * lo(24) * np.exp(-t * 5) + 0.05 * S(1400 + 1800 * t) * np.exp(-t * 6)
    if kind == "boing": return 0.28 * S(210 + 160 * np.sin(t * 60) * np.exp(-t * 5) + 200 * t) * np.exp(-t * 7)
    if kind == "paper": return 0.30 * (S(150) + 0.5 * lo(6)) * np.exp(-t * 55)
    if kind == "tick": return 0.25 * S(1800) * np.exp(-t * 110)
    if kind == "rewind": return 0.10 * S(300 + 900 * np.abs(np.sin(t * 16)) * (1 - t / d)) * fade + 0.12 * lo(12) * fade
    return 0.35 * lo(16) * np.exp(-t * 5) * (1 + np.sin(t * 70)) + 0.3 * S(65) * np.exp(-t * 9)
