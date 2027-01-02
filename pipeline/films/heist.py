"""210 "Heist": a gang of E. coli tries to break into the bladder. Does peeing after sex stop them?"""
import math, random
import cairo
from base import (W, GROUND, BG, FLOOR, INK, RED, clamp, ease_out, ease_in, ease_inout, ease_back, stroke, fillstroke, text, text_w, rrect)
from chars import BLUE, PINK
from films.stuck import bg, cam, kick, burst, puff, slam, run, sound as _snd, SOUNDS as _S, CX, CY, WHITE, GOLD, PAPER
from films.iceberg import speech
from films.angler import tag
from films.space import oval, heart, hearts
from films.octoheart import confetti
from films.brakes import her, him, block, car, road, SC, at, pop, SKYB, GRASS, WOOD, WOOD2, STEEL, CREAM, NIGHT, YEL, GO2
from films.preheat import face, mix
from films.dash import cross
from films.alarm import gauge
from films.snooze import bed, night, ROOM, ROOMF

# beats (briefs/210_pee_after_sex.json)
HOOK, GANG, RIDE, TUNNEL, FLOOD, PROOF, DOORS, END = range(8)
SHOTS = [HOOK, GANG, RIDE, TUNNEL, FLOOD, PROOF, DOORS, END]
DARK, DARK2, COLI, COLI2, PINKT, PINKD, PEE, PEE2, VAULT = (0.20, 0.22, 0.34), (0.14, 0.15, 0.24), (0.52, 0.78, 0.40), (0.30, 0.54, 0.24), (0.99, 0.80, 0.82), (0.88, 0.56, 0.60), (1.0, 0.86, 0.30), (0.94, 0.70, 0.14), (0.66, 0.72, 0.80)


# ------------------------------------------------------------------ props
def coli(c, x, y, s, t, i=0, mood="flat", r=0.0, prop=None):
    """E. coli burglar: a green capsule with a bandit mask and wavy tails. (x, y) = centre, about 300 wide, faces right."""
    if s < 0.03: return
    c.save(); c.translate(x, y + 8 * s * math.sin(t * 7 + i)); c.rotate(r); c.scale(s, s)
    for k in (-1, 0, 1): c.move_to(-120, 26 * k); [c.line_to(-120 - 13 * q, 26 * k + 17 * math.sin(q * 0.8 - t * 14 + i + k)) for q in range(1, 9)]
    stroke(c, INK, 10); rrect(c, -140, -82, 280, 164, 82); fillstroke(c, COLI, INK, 13); [(oval(c, q, z, 14, 9), c.set_source_rgb(*COLI2), c.fill()) for q, z in ((-92, -24), (-70, 34), (-30, 54))]
    rrect(c, -36, -46, 178, 52, 22); c.set_source_rgb(*INK); c.fill()
    for q in (16, 88): c.arc(q, -20, 20, 0, 7); c.set_source_rgb(*WHITE); c.fill(); c.arc(q + 5, -20, 9, 0, 7); c.set_source_rgb(*INK); c.fill()
    if mood == "scared": oval(c, 54, 38, 20, 22); fillstroke(c, (0.60, 0.12, 0.16), INK, 7)
    elif mood == "happy": c.new_sub_path(); c.arc(54, 22, 25, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 9)
    else: c.move_to(34, 40); c.line_to(76, 32); stroke(c, INK, 9)
    if prop == "bag": c.arc(-30, -128, 50, 0, 7); fillstroke(c, (0.86, 0.72, 0.48), INK, 10); text(c, "$", -30, -106, 60, INK)
    if prop == "hat": c.move_to(-110, -78); c.line_to(70, -78); stroke(c, INK, 24); rrect(c, -76, -150, 112, 72, 12); fillstroke(c, (0.30, 0.30, 0.40), INK, 9)
    if prop == "map": rrect(c, 60, 40, 130, 92, 6); fillstroke(c, PAPER, INK, 8); c.move_to(76, 112); c.line_to(110, 76); c.line_to(140, 96); c.line_to(172, 58); stroke(c, RED, 8)
    c.restore()


def vault(c, x, y, s, t, lab="BLADDER", spin=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.arc(0, 0, 230, 0, 7); fillstroke(c, VAULT, INK, 17); c.arc(0, 0, 184, 0, 7); stroke(c, (0.50, 0.56, 0.66), 10); [(c.arc(207 * math.cos(q * math.pi / 4), 207 * math.sin(q * math.pi / 4), 11, 0, 7), c.set_source_rgb(*INK), c.fill()) for q in range(8)]
    c.save(); c.translate(0, 62); c.rotate(spin); [(c.move_to(0, 0), c.line_to(70 * math.cos(q * 2.094), 70 * math.sin(q * 2.094)), c.arc(70 * math.cos(q * 2.094), 70 * math.sin(q * 2.094), 8, 0, 7)) for q in range(3)]; stroke(c, INK, 17); c.arc(0, 0, 24, 0, 7); fillstroke(c, GOLD, INK, 9); c.restore(); rrect(c, -160, -104, 320, 86, 12); fillstroke(c, YEL, INK, 11); text(c, lab, 0, -41, 58, INK); c.restore()


def flame(c, x, y, t):
    for col, w, h in (((0.96, 0.36, 0.20), 165, 470), ((1.0, 0.62, 0.18), 112, 320), (YEL, 62, 180)):
        H = h * (1 + 0.06 * math.sin(t * 11 + w)); c.move_to(x - w, y); c.curve_to(x - w * 1.3, y - H * 0.5, x - w * 0.2, y - H * 0.6, x + 14 * math.sin(t * 9), y - H); c.curve_to(x + w * 0.4, y - H * 0.55, x + w * 1.3, y - H * 0.5, x + w, y); c.curve_to(x + w * 0.5, y + 44, x - w * 0.5, y + 44, x - w, y); c.close_path(); fillstroke(c, col, INK, 12)
    face(c, x, y - 60, 1.0, "flat", t)


def tunnel(c, y, h, x0=-200, x1=1300, col=PINKT):
    c.rectangle(x0, y - h, x1 - x0, 2 * h); c.set_source_rgb(*col); c.fill(); [(c.move_to(x0, y + d * h), c.line_to(x1, y + d * h)) for d in (-1, 1)]; stroke(c, INK, 17); [(c.move_to(x0 + 60 + 120 * i, y + d * h - d * 8), c.line_to(x0 + 90 + 120 * i, y + d * h - d * 30)) for i in range(int((x1 - x0 - 60) / 120)) for d in (-1, 1)]; stroke(c, PINKD, 9)


# ------------------------------------------------------------------ shots
def s_hook(c, ck, lips, t):
    a, m = at(ck, HOOK, 0.38), at(ck, HOOK, 0.78)
    if t < m:
        bg(c, (0.80, 0.92, 0.98), (0.60, 0.74, 0.84)); cam(c, z=1.02, shake=kick(t, 0.1, 14) + kick(t, a, 14), t=t); rrect(c, 690, 1060, 330, 720, 16); fillstroke(c, WHITE, INK, 15); rrect(c, 735, 1110, 240, 110, 12); fillstroke(c, (0.28, 0.54, 0.80), INK, 11); text(c, "TOILET", 855, 1186, 58, WHITE); c.arc(740, 1440, 20, 0, 7); fillstroke(c, GOLD, INK, 9)
        u = clamp(t / (a + 0.2)); x = -40 + 620 * ease_out(u); run_ = u < 1; her(c, max(x, 260 * 0 + x), 1880 - (30 * abs(math.sin(t * 15)) if run_ else 0), 2.7, t, "shock" if run_ else "flat", ((-60, -150 + 20 * math.sin(t * 20)), (70, -170 - 20 * math.sin(t * 20))) if run_ else ((-44, -98), (44, -98)), lean=0.12 if run_ else 0); tag(c, "GO PEE! NOW!" if t < a else "DOES IT WORK?", 540, 780, 1 if t < 0.2 else pop(t, 0.0 if t < a else a), 116 if t < a else 106, WHITE if t < a else INK, RED if t < a else YEL, -0.02); return
    bg(c, DARK, DARK2); cam(c, z=1.03, shake=kick(t, m, 24), t=t); c.move_to(540, 840); c.line_to(60, 1900); c.line_to(1020, 1900); c.close_path(); c.set_source_rgba(1, 0.96, 0.7, 0.20); c.fill(); [coli(c, x, y, 0.95 * pop(t, m + 0.1 * i), t, i, "flat", 0, p) for i, (x, y, p) in enumerate(((270, 1330, "hat"), (790, 1390, "bag"), (540, 1690, "map")))]; tag(c, "THE GANG", 540, 780, pop(t, m), 140, INK, YEL, -0.03)


def s_gang(c, ck, lips, t):
    t0 = ck.scene_t[GANG][0]; a, m = at(ck, GANG, 0.28), at(ck, GANG, 0.58)
    if t < m: bg(c, (0.96, 0.84, 0.72), (0.80, 0.60, 0.48)); cam(c, z=1.03, shake=kick(t, t0 + 0.2, 10), t=t); rrect(c, 110, 1210, 860, 560, 90); fillstroke(c, (0.96, 0.66, 0.62), INK, 17); [(c.move_to(200, y), c.curve_to(380, y - 50, 700, y + 50, 880, y), stroke(c, (0.86, 0.50, 0.48), 13)) for y in (1330, 1470, 1610)]; [coli(c, x, y, 0.72, t, i, "happy") for i, (x, y) in enumerate(((340, 1390), (740, 1450), (420, 1640), (790, 1660)))]; block(c, 540, 1130, pop(t, a), "HOME: YOUR GUT", (0.74, 0.36, 0.34), -0.015, 620); tag(c, "E. COLI", 540, 780, pop(t, t0 + 0.12), 150, WHITE, COLI2, -0.02); return
    bg(c, DARK, DARK2); cam(c, z=1.03, shake=kick(t, m, 14), t=t); u = ease_out((t - m) / 0.4); vault(c, 700, 1330, 1.35 * (0.7 + 0.3 * u), t, spin=0.6 * math.sin(t * 2)); [coli(c, x, y, 0.72, t, i, "happy", -0.25) for i, (x, y) in enumerate(((180, 1700), (470, 1790)))]; heart(c, 300, 1480 - 14 * math.sin(t * 5), 0.9, RED); tag(c, "THE DREAM JOB", 540, 770, pop(t, m), 106, INK, YEL, -0.02)


def s_ride(c, ck, lips, t):
    t0 = ck.scene_t[RIDE][0]; m = at(ck, RIDE, 0.52)
    if t < m: bg(c, SKYB, GRASS); cam(c, z=1.03, shake=5, t=t); road(c, t, 1.1); car(c, 540, 1790, 1.22, t, 1.3, -0.02); [coli(c, x, y, 0.56, t, i, "happy", -0.08, p) for i, (x, y, p) in enumerate(((300, 1470, "bag"), (580, 1370, "hat"), (800, 1480, None)))]; tag(c, "GETAWAY CAR", 540, 780, pop(t, t0 + 0.12), 114, WHITE, RED, -0.02); return
    bg(c, (1.0, 0.92, 0.90), (0.94, 0.78, 0.76)); cam(c, z=1.03, shake=kick(t, m, 12), t=t); rrect(c, 560, 1100, 800, 620, 30); fillstroke(c, PINKD, INK, 17); c.arc(760, 1420, 150, 0, 7); fillstroke(c, DARK2, INK, 17); v = ease_inout((t - m) / 1.8); [coli(c, 60 + 330 * v - 170 * i, 1420 + 90 * i, 0.72, t, i, "happy", -0.1) for i in range(2)]; c.move_to(470, 1250); c.line_to(570, 1320); stroke(c, INK, 15); block(c, 540, 1000, pop(t, m + 0.35), "URETHRA", (0.72, 0.30, 0.40), -0.015, 430); tag(c, "THE PEE TUNNEL", 540, 770, pop(t, m), 102, INK, YEL, -0.02)


def s_tunnel(c, ck, lips, t):
    t0 = ck.scene_t[TUNNEL][0]; a, m = at(ck, TUNNEL, 0.36), at(ck, TUNNEL, 0.62); bg(c, (1.0, 0.92, 0.90), (0.94, 0.78, 0.76)); cam(c, z=1.02, shake=kick(t, a, 12) + kick(t, m, 18), t=t); tunnel(c, 1230, 90, -200, 890); vault(c, 960, 1230, 0.52, t, "")
    q = clamp((t - t0 - 0.4) / 6.5); coli(c, 90 + 420 * q, 1230, 0.46, t, 0, "scared" if q > 0.35 else "flat"); block(c, 390, 1055, pop(t, t0 + 0.15), "HIM: ABOUT 20 CM", (0.24, 0.50, 0.74), -0.01, 640)
    k = pop(t, a)
    if k > 0.03: tunnel(c, 1680, 90, 672, 890); vault(c, 960, 1680, 0.52, t, ""); block(c, 390, 1505, k, "HER: ABOUT 4 CM", (0.84, 0.34, 0.50), 0.01, 620); u = clamp((t - a - 0.2) / 1.2); [coli(c, -80 + 760 * u - 190 * i, 1680, 0.46, t, i, "happy") for i in range(3)]
    tag(c, "SAME JOB, TWO TUNNELS" if t < m else "HALF OF WOMEN GET A UTI", 540, 770, pop(t, t0 + 0.1 if t < m else m), 72 if t < m else 66, INK if t < m else WHITE, WHITE if t < m else RED, -0.015)


def s_flood(c, ck, lips, t):
    t0 = ck.scene_t[FLOOD][0]; m = at(ck, FLOOD, 0.50); bg(c, (1.0, 0.92, 0.90), (0.94, 0.78, 0.76)); w = t > m; cam(c, z=1.03, shake=(9 if w and t < m + 1.8 else 0) + kick(t, m, 24), t=t); tunnel(c, 1430, 270, -200, 800); vault(c, 890, 1430, 1.0, t, spin=-2 * clamp((t - m) / 0.5)); u = ease_in((t - m) / 1.3) if w else 0
    if w:
        X = 760 - 1100 * clamp((t - m) / 0.9); c.save(); c.rectangle(-300, 1168, 1060, 524); c.clip(); c.move_to(760, 1168); c.line_to(X, 1168); [c.line_to(X - 46 * math.sin(k * 1.2 + t * 16), 1168 + 52 * k) for k in range(11)]; c.line_to(760, 1692); c.close_path(); fillstroke(c, PEE, INK, 13); [(c.move_to(X + 120 + 210 * k - (t * 900) % 210, 1260 + 110 * (k % 4)), c.rel_line_to(110, 0)) for k in range(9)]; stroke(c, PEE2, 15); c.restore()
    [coli(c, x + (30 * (t - t0) if not w else 30 * (m - t0)) - 1500 * u, y, 0.78, t, i, "happy" if not w else "scared", -0.5 * u * (i + 1)) for i, (x, y) in enumerate(((180, 1310), (430, 1420), (220, 1570)))]; tag(c, "ALMOST THERE..." if not w else "FLUSH!", 540, 780, pop(t, t0 + 0.12 if not w else m, 0.2), 102 if not w else 170, INK, WHITE if not w else PEE, -0.03)


def s_proof(c, ck, lips, t):
    t0 = ck.scene_t[PROOF][0]; a, b, m = at(ck, PROOF, 0.30), at(ck, PROOF, 0.44), at(ck, PROOF, 0.76); bg(c, (0.92, 0.95, 1.0), (0.72, 0.78, 0.90)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, m, 14), t=t); v = 0.5 + 0.3 * math.sin(t * 3) if t < a else 0.20 + 0.03 * math.sin(t * 9); gauge(c, 540, 1420, 330, v, "PROOF", GO2); block(c, 540, 1000, pop(t, a), "WEAK", (0.86, 0.44, 0.16), -0.02, 260) if t < m else None
    [(c.save(), c.translate(270 + 270 * i, 1730), c.rotate((-0.06, 0.03, -0.02)[i]), SC(c, pop(t, b + 0.15 * i)), rrect(c, -105, -130, 210, 260, 10), fillstroke(c, PAPER, INK, 11), text(c, "STUDY", 0, -62, 50, INK), [(c.move_to(-70, q), c.line_to(70, q), stroke(c, (0.66, 0.70, 0.78), 9)) for q in (-24, 12)], text(c, ("YES?", "NO?", "MAYBE")[i], 0, 90, 46, RED), c.restore()) for i in range(3) if t > b + 0.15 * i + 0.02]
    tag(c, "THE HONEST PART" if t < m else "FREE AND HARMLESS", 540, 770, pop(t, t0 + 0.12 if t < m else m), 96 if t < m else 80, INK if t < m else WHITE, WHITE if t < m else GO2, -0.02)


def s_doors(c, ck, lips, t):
    t0 = ck.scene_t[DOORS][0]; a, b, m = at(ck, DOORS, 0.34), at(ck, DOORS, 0.54), at(ck, DOORS, 0.66)
    if t < m:
        bg(c, (1.0, 0.94, 0.82), (0.90, 0.74, 0.56)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, b, 16), t=t); her(c, 540, 1880, 2.5, t, "flat", ((-70, -170), (70, -170)))
        for q, l, y, w in ((a, "STOPS PREGNANCY", 1020, 680), (b, "STOPS AN STI", 1170, 540)):
            block(c, 540, y, pop(t, q - 0.35), l, (0.42, 0.44, 0.52), -0.01, w); k = clamp((t - q) / 0.15); (c.move_to(540 - w * 0.45, y + 36), c.line_to(540 - w * 0.45 + w * 0.9 * k, y + 36 - 72 * k), stroke(c, RED, 26)) if k > 0 else None
        tag(c, "WHAT IT WON'T DO", 540, 770, pop(t, t0 + 0.12), 92, WHITE, RED, -0.02); return
    bg(c, (1.0, 0.92, 0.90), (0.94, 0.78, 0.76)); cam(c, z=1.03, shake=kick(t, m, 14), t=t)
    for x, col, l, i in ((290, PEE, "PEE", 0), (790, (1.0, 0.66, 0.78), "BABIES", 1)): rrect(c, x - 190, 1120, 380, 700, 26); fillstroke(c, col, INK, 17); rrect(c, x - 150, 1180, 300, 120, 14); fillstroke(c, WHITE, INK, 12); text(c, l, x, 1262, 68, INK); c.arc(x + 130, 1500, 22, 0, 7); fillstroke(c, GOLD, INK, 10); face(c, x - 10, 1460, 1.3, "happy" if i else "flat", t)
    tag(c, "DIFFERENT DOORS", 540, 770, pop(t, m), 94, INK, YEL, -0.02)


def s_end(c, ck, lips, t):
    t0 = ck.scene_t[END][0]; a, m = at(ck, END, 0.24), at(ck, END, 0.84); b = at(ck, END, 0.58)
    if t < a: bg(c, (0.80, 0.92, 0.98), (0.60, 0.74, 0.84)); cam(c, z=1.03, t=t); rrect(c, 340, 1000, 400, 800, 18); fillstroke(c, WHITE, INK, 16); rrect(c, 400, 1060, 280, 120, 12); fillstroke(c, (0.28, 0.54, 0.80), INK, 11); text(c, "TOILET", 540, 1142, 66, WHITE); speech(c, 760, 1330, "AHHHH.", pop(t, t0 + 0.2), (-120, 90), 72); tag(c, "GO PEE", 540, 770, pop(t, t0 + 0.08), 140, WHITE, GO2, -0.02); return
    if t < m: bg(c, (0.90, 0.97, 0.96), (0.68, 0.84, 0.82)); cam(c, z=1.03, shake=kick(t, a, 16) + kick(t, b, 14), t=t); her(c, 350, 1880, 3.0, t, "sick" if t < b else "happy"); cross(c, 760, 1430, 1.5 * pop(t, b)) if t > b else None; flame(c, 770, 1640, t) if t < b else None; tag(c, "IF IT BURNS..." if t < b else "SEE A DOCTOR", 540, 770, pop(t, a if t < b else b), 110, WHITE, (0.92, 0.42, 0.12) if t < b else GO2, -0.02); return
    bg(c, ROOM, ROOMF); cam(c, z=1.03, shake=kick(t, m, 10), t=t); night(c, t); bed(c, t, "love", "love", 0.06, -0.06); hearts(c, 540, 1230, t, 8, 280, 170); tag(c, "THEN CUDDLES", 540, 770, pop(t, m), 108, WHITE, (0.86, 0.34, 0.50), -0.02)


DRAW = [s_hook, s_gang, s_ride, s_tunnel, s_flood, s_proof, s_doors, s_end]
CUT = set()


def draw(c, ck, lips, t): run(c, ck, lips, t, DRAW, CUT)


# ------------------------------------------------------------------ sound
NEW = {"runny": 1.5, "hmm0": 0.6, "spy": 2.0, "home0": 1.2, "vault0": 1.0, "carz": 1.8, "drip0": 1.2, "short0": 0.5, "tiptoe": 1.4, "flush0": 2.6, "weak0": 0.8, "paper0": 0.35, "freeb": 0.8, "nope0": 0.4, "door0": 0.5, "ahh0": 0.9, "sizz": 0.9, "doc0": 0.9, "cozy": 1.6}
SOUNDS = _S | set(NEW)


def events(ck):
    A = lambda b, f: at(ck, b, f); S = lambda b: ck.scene_t[b][0]
    ev = [(0.05, "runny"), (A(HOOK, 0.38), "hmm0"), (A(HOOK, 0.78), "spy"), (S(GANG) + 0.15, "home0"), (A(GANG, 0.58), "vault0"), (S(RIDE) + 0.05, "carz"), (A(RIDE, 0.52), "drip0"), (S(TUNNEL) + 0.1, "tiptoe"), (A(TUNNEL, 0.36), "short0"), (A(TUNNEL, 0.62), "nope0"), (S(FLOOD) + 0.1, "tiptoe"), (A(FLOOD, 0.50), "flush0"), (S(PROOF) + 0.1, "hmm0"), (A(PROOF, 0.30), "weak0")] + [(A(PROOF, 0.44) + 0.15 * i, "paper0") for i in range(3)] + [(A(PROOF, 0.76), "freeb"), (A(DOORS, 0.34), "nope0"), (A(DOORS, 0.54), "nope0"), (A(DOORS, 0.66), "door0"), (S(END) + 0.2, "ahh0"), (A(END, 0.24), "sizz"), (A(END, 0.58), "doc0"), (A(END, 0.84), "cozy")]
    return ev + [(ck.scene_t[i][0] - 0.2, "whoosh") for i in range(1, len(DRAW)) if i not in CUT]


def sound(kind, sr, rng):
    if kind not in NEW: return _snd(kind, sr, rng)
    import numpy as np
    d = NEW[kind]; n = int(d * sr); t = np.arange(n) / sr; nz = rng.standard_normal(n); fade = np.sin(np.pi * np.arange(n) / n); lo = lambda k: np.convolve(nz, np.ones(k) / k, "same"); S = lambda f: np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / sr); end = np.minimum(1, (d - t) * 8)
    arp = lambda fs, g, a, q=5: a * sum((S(f) + 0.3 * S(2 * f)) * (t > i * g) * np.exp(-np.maximum(0, t - i * g) * q) for i, f in enumerate(fs)) * end
    if kind == "runny": return sum((0.15 * S(190 if i % 2 else 160) * np.exp(-np.maximum(0, t - i * 0.14) * 36) + 0.05 * lo(4) * np.exp(-np.maximum(0, t - i * 0.14) * 50)) * (t > i * 0.14) for i in range(10)) * end
    if kind == "hmm0": return arp((392, 466), 0.18, 0.07, 5)
    if kind == "spy": return arp((165, 165, 196, 165, 147, 156, 165), 0.22, 0.075, 7) + 0.02 * (nz - lo(3)) * (np.sin(2 * np.pi * 4.5 * t) > 0.8) * end
    if kind == "home0": return arp((392, 494, 587, 494), 0.16, 0.05, 5)
    if kind == "vault0": return 0.16 * S(74) * np.exp(-t * 4) + 0.07 * lo(3) * (np.sin(2 * np.pi * 11 * t) > 0.6) * end
    if kind == "carz": f = 78 + 64 * np.minimum(1, t * 1.2); return 0.06 * (np.sign(S(f)) * 0.5 + S(2 * f) * 0.5) * np.minimum(1, t * 10) * end
    if kind == "drip0": return arp((1175, 880, 1319), 0.34, 0.06, 13)
    if kind == "short0": return 0.15 * S(900 - 1200 * t) * np.exp(-t * 7) * end
    if kind == "tiptoe": return arp((247, 262, 247, 262, 277, 294), 0.21, 0.07, 13)
    if kind == "flush0": return (0.20 * lo(5) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t)) + 0.16 * lo(28) * 1.6 + 0.04 * S(260 + 90 * np.sin(2 * np.pi * 9 * t))) * np.minimum(1, t * 9) * np.minimum(1, (d - t) * 1.1)
    if kind == "weak0": return 0.10 * S(392 - 190 * t) * np.exp(-t * 3) * end
    if kind == "paper0": return 0.13 * (nz - lo(3)) * 0.6 * np.exp(-t * 17)
    if kind == "freeb": return arp((659, 880, 1109), 0.10, 0.06, 5)
    if kind == "nope0": return 0.24 * S(104) * np.exp(-t * 14) + 0.08 * lo(5) * np.exp(-t * 26)
    if kind == "door0": return 0.19 * S(150) * np.exp(-t * 20) + 0.10 * lo(4) * np.exp(-t * 30) + (t > 0.2) * 0.14 * S(190) * np.exp(-np.maximum(0, t - 0.2) * 22)
    if kind == "ahh0": return 0.07 * lo(6) * fade + arp((523, 784), 0.14, 0.05, 4)
    if kind == "sizz": return 0.11 * (nz - lo(2)) * 0.6 * np.exp(-t * 2.4) * end
    if kind == "doc0": return arp((659, 784, 988), 0.12, 0.06, 5)
    return arp((392, 523, 659, 784, 1047), 0.14, 0.045, 2.8)
