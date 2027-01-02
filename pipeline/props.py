"""Doc Stick props: every drawable object, drawn at its anchor point (0, 0) at scale 1.

Each prop is registered with @prop(name, bbox, anchor, doc):
  bbox   (x0, y0, x1, y1) around the anchor at scale 1, used by the layout check
  anchor "ground" (bottom-centre stands on the floor) or "center"
The draw function gets (c, st): st.t (seconds into the Reel), st.age (seconds since it appeared),
st.state / st.prev / st.since (current state, previous state, seconds since the change),
st.moving (True while sliding in or out) and st.args (the brief's "args").

Adding a prop for a new topic is allowed (ROUTINE.md step 4): register it here, keep the flat cartoon style
(thick dark outlines, flat fills, no gradients), give an honest bbox, and check it with make_reel.py --sheet.
"""
import math
from types import SimpleNamespace
from base import INK, RED, stroke, fillstroke, rrect, text, text_w, ease_out, ease_inout, clamp

PROPS = {}
BLUE = (0.25, 0.55, 0.90); GREEN = (0.38, 0.66, 0.30); DGREEN = (0.16, 0.33, 0.13); LGREEN = (0.74, 0.86, 0.55)
BROWN = (0.55, 0.36, 0.18); DBROWN = (0.33, 0.20, 0.09); PEACH = (0.96, 0.80, 0.66); DPEACH = (0.55, 0.35, 0.25)
YELLOW = (0.99, 0.80, 0.20); TEAL = (0.20, 0.68, 0.75); DTEAL = (0.08, 0.35, 0.40); PINK = (0.95, 0.55, 0.68)
PURPLE = (0.55, 0.40, 0.80); GREY = (0.60, 0.60, 0.62); WHITE = (1, 1, 1); NAVY = (0.10, 0.22, 0.48)
COLORS = {"red": RED, "ink": INK, "blue": BLUE, "green": (0.15, 0.62, 0.45), "teal": TEAL, "pink": PINK,
          "purple": PURPLE, "yellow": (0.95, 0.65, 0.10), "navy": NAVY, "grey": (0.4, 0.4, 0.4)}


def col(name, default=RED): return COLORS.get(name, default) if isinstance(name, str) else (name or default)


def prop(name, bbox, anchor="center", doc=""):
    def reg(fn):
        if name in PROPS: raise ValueError(f"prop name '{name}' is already used: pick a new name")
        PROPS[name] = SimpleNamespace(draw=fn, bbox=bbox, anchor=anchor, doc=doc); return fn
    return reg


def ellipse(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


def wavy_up(c, x, y, t, color, n=3, gap=50, rise=60, w=6, spd=0.8):
    """Rising wavy lines (stink, steam, heat)."""
    for i in range(n):
        ph = (t * spd + i / n) % 1
        c.save(); c.translate(x + (i - (n - 1) / 2) * gap, y - ph * rise); c.move_to(0, 0)
        for k in range(3): c.curve_to(12, -10 - k * 22, -12, -14 - k * 22, 0, -22 - k * 22)
        c.set_source_rgba(*color, (1 - ph) * 0.9); c.set_line_width(w); c.stroke(); c.restore()


# ------------------------------------------------------------------ animals and nature
@prop("crocodile", (-215, -125, 365, 0), "ground", "side-view crocodile facing left. state 'sad' = sad eyes + tear")
def crocodile(c, st):
    t, ow = st.t, 5
    for i, lx in enumerate((-20, 30, 100, 150)):
        ph = math.sin(t * 14 + i * 1.6) * 6 if st.moving else 0
        c.rectangle(lx + ph, -34, 28, 34); fillstroke(c, GREEN, DGREEN, ow)
    tw = math.sin(t * 3) * 10
    c.move_to(150, -95); c.curve_to(240, -95, 300, -50 + tw, 360, -30 + tw); c.curve_to(300, -20, 230, -30, 150, -30); c.close_path()
    fillstroke(c, GREEN, DGREEN, ow)
    ellipse(c, 60, -62, 125, 46); fillstroke(c, GREEN, DGREEN, ow)
    c.save(); c.translate(60, -40); c.scale(100, 16); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.set_source_rgb(*LGREEN); c.fill()
    for rx in range(-10, 170, 30):
        dy = abs(rx - 60) * 0.12
        c.move_to(rx, -100 + dy); c.line_to(rx + 12, -122 + dy); c.line_to(rx + 24, -100 + dy); fillstroke(c, GREEN, DGREEN, 4)
    for i in range(9):
        tx = -205 + i * 17
        c.move_to(tx, -44); c.line_to(tx + 8, -30); c.line_to(tx + 16, -44); c.close_path()
        c.set_source_rgb(1, 1, 1); c.fill_preserve(); stroke(c, DGREEN, 2)
    rrect(c, -215, -88, 200, 46, 22); fillstroke(c, GREEN, DGREEN, ow)
    c.move_to(-205, -60); c.line_to(-30, -60); stroke(c, DGREEN, 3)
    c.arc(-196, -78, 4.5, 0, 2 * math.pi); c.set_source_rgb(*DGREEN); c.fill()
    c.arc(-40, -100, 28, 0, 2 * math.pi); fillstroke(c, GREEN, DGREEN, ow)
    c.arc(-44, -104, 17, 0, 2 * math.pi); fillstroke(c, WHITE, DGREEN, 3)
    if st.state == "sad":
        c.arc(-48, -98, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.move_to(-63, -112); c.line_to(-26, -120); c.line_to(-26, -122); c.line_to(-63, -122); c.close_path(); c.set_source_rgb(*GREEN); c.fill()
        c.move_to(-64, -110); c.line_to(-24, -124); stroke(c, DGREEN, 5)
        c.move_to(-55, -86); c.curve_to(-57, -78, -53, -74, -55, -70); stroke(c, (0.5, 0.77, 0.91), 5)
    elif (t % 3.3) < 0.12:
        c.move_to(-58, -104); c.line_to(-30, -104); stroke(c, INK, 4)
    else:
        c.arc(-50, -104, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()


@prop("poop", (-62, -125, 62, 0), "ground", "cartoon poop pile with stink lines (args.stink default true)")
def poop(c, st):
    for (cy, rx, ry) in ((-24, 62, 26), (-58, 48, 22), (-86, 32, 17)):
        ellipse(c, 0, cy, rx, ry); fillstroke(c, BROWN, DBROWN, 5)
    c.move_to(-6, -100); c.curve_to(0, -124, 18, -118, 10, -104); fillstroke(c, BROWN, DBROWN, 5)
    ellipse(c, -20, -64, 12, 5); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    if st.args.get("stink", True): wavy_up(c, 0, -140, st.t, (0.45, 0.55, 0.35))


@prop("sun", (-92, -92, 92, 92), "center", "spinning cartoon sun")
def sun(c, st):
    c.save(); c.rotate(st.t * 0.8)
    for k in range(10):
        c.save(); c.rotate(k * math.pi / 5); c.move_to(62, 0); c.line_to(88, 0); stroke(c, (0.98, 0.62, 0.10), 9); c.restore()
    c.arc(0, 0, 48, 0, 2 * math.pi); fillstroke(c, YELLOW, (0.90, 0.50, 0.05), 6); c.restore()


@prop("flame", (-60, -150, 60, 0), "ground", "flickering flame (heat, fever, burning)")
def flame(c, st):
    f = math.sin(st.t * 14) * 6
    c.move_to(0, -150 - f); c.curve_to(50, -90, 60, -40, 40, -10); c.curve_to(25, 5, -25, 5, -40, -10); c.curve_to(-60, -40, -50, -90, 0, -150 - f)
    fillstroke(c, (0.98, 0.45, 0.12), (0.70, 0.20, 0.05), 5)
    c.move_to(0, -90 + f); c.curve_to(25, -55, 28, -25, 15, -10); c.curve_to(5, -2, -5, -2, -15, -10); c.curve_to(-28, -25, -25, -55, 0, -90 + f)
    c.set_source_rgb(*YELLOW); c.fill()


@prop("drop", (-45, -75, 45, 55), "center", "water drop (sweat, drinking water). args.color")
def drop(c, st):
    c.move_to(0, -75); c.curve_to(30, -30, 45, 0, 45, 15); c.curve_to(45, 40, 25, 55, 0, 55); c.curve_to(-25, 55, -45, 40, -45, 15)
    c.curve_to(-45, 0, -30, -30, 0, -75); fillstroke(c, col(st.args.get("color"), (0.45, 0.75, 0.95)), NAVY, 5)
    ellipse(c, -15, 15, 8, 14); c.set_source_rgba(1, 1, 1, 0.7); c.fill()


# ------------------------------------------------------------------ body and biology (cartoon, never anatomical)
@prop("twins", (-70, -35, 70, 35), "center", "'the twins' (two round friendly faces). state: happy|cold|hot|chill")
def twins(c, st):
    mood = st.state or "happy"
    c.save()
    if mood == "cold": c.translate(math.sin(st.t * 70) * 3, 0)
    fill = {"cold": (0.78, 0.88, 0.98), "hot": (0.98, 0.66, 0.55)}.get(mood, PEACH)
    for cx in (-34, 34):
        c.arc(cx, 0, 32, 0, 2 * math.pi); fillstroke(c, fill, DPEACH, 5)
        if mood == "chill":
            rrect(c, cx - 24, -14, 22, 14, 5); c.set_source_rgb(*INK); c.fill()
            rrect(c, cx + 2, -14, 22, 14, 5); c.set_source_rgb(*INK); c.fill()
            c.move_to(cx - 24, -10); c.line_to(cx + 24, -10); stroke(c, INK, 3)
            c.move_to(cx - 10, 12); c.curve_to(cx - 4, 18, cx + 4, 18, cx + 10, 12); stroke(c, INK, 3.5); continue
        for ex in (-9, 9):
            c.arc(cx + ex, -6, 3.5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        if mood == "cold":
            c.move_to(cx - 10, 12)
            for k in range(5): c.line_to(cx - 10 + (k + 1) * 4, 12 + (-4 if k % 2 == 0 else 0))
            stroke(c, INK, 3)
        elif mood == "hot":
            ellipse(c, cx, 13, 7, 6); c.set_source_rgb(0.4, 0.08, 0.08); c.fill()
            c.move_to(cx + 26, -24); c.curve_to(cx + 32, -14, cx + 32, -10, cx + 26, -8); c.curve_to(cx + 20, -10, cx + 20, -14, cx + 26, -24)
            c.set_source_rgb(0.5, 0.77, 0.91); c.fill()
        else:
            c.move_to(cx - 9, 10); c.curve_to(cx - 3, 17, cx + 3, 17, cx + 9, 10); stroke(c, INK, 3.5)
    c.restore()


@prop("heart", (-80, -75, 80, 75), "center", "beating cartoon heart (love, heartbeat). args.color")
def heart(c, st):
    s = 1 + 0.08 * max(0, math.sin(st.t * 8)) ** 8
    c.save(); c.scale(s, s)
    c.move_to(0, 70); c.curve_to(-90, 10, -80, -70, -35, -70); c.curve_to(-15, -70, 0, -55, 0, -40)
    c.curve_to(0, -55, 15, -70, 35, -70); c.curve_to(80, -70, 90, 10, 0, 70)
    fillstroke(c, col(st.args.get("color"), RED), (0.45, 0.06, 0.05), 6)
    ellipse(c, -42, -38, 14, 9); c.set_source_rgba(1, 1, 1, 0.5); c.fill(); c.restore()


@prop("brain", (-95, -75, 95, 70), "center", "cartoon brain (thinking, hormones, nerves)")
def brain(c, st):
    for (x, y, r) in ((-50, -20, 45), (0, -40, 48), (50, -20, 45), (-30, 25, 42), (30, 25, 42)):
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*PINK); c.fill()
    for (x, y, r) in ((-50, -20, 45), (0, -40, 48), (50, -20, 45), (-30, 25, 42), (30, 25, 42)):
        c.arc(x, y, r, 0, 2 * math.pi); stroke(c, (0.55, 0.20, 0.30), 5)
    c.move_to(0, -80); c.curve_to(10, -40, -10, 0, 0, 60); stroke(c, (0.55, 0.20, 0.30), 5)
    for (x, y) in ((-50, -25), (45, -10), (-25, 30), (25, 25)):
        c.move_to(x - 15, y); c.curve_to(x - 5, y - 12, x + 5, y + 12, x + 15, y); stroke(c, (0.55, 0.20, 0.30), 4)


@prop("virus", (-85, -85, 85, 85), "center", "cartoon germ with spikes and an angry face (infection, flu, fever)")
def virus(c, st):
    c.save(); c.rotate(math.sin(st.t * 2) * 0.15)
    gcol = col(st.args.get("color"), (0.40, 0.75, 0.35))
    for k in range(10):
        a = k * math.pi / 5; x, y = math.cos(a) * 62, math.sin(a) * 62
        c.move_to(x * 0.8, y * 0.8); c.line_to(x * 1.2, y * 1.2); stroke(c, DGREEN, 6)
        c.arc(x * 1.25, y * 1.25, 9, 0, 2 * math.pi); fillstroke(c, gcol, DGREEN, 4)
    c.arc(0, 0, 58, 0, 2 * math.pi); fillstroke(c, gcol, DGREEN, 6)
    for ex in (-18, 18):
        c.arc(ex, -8, 9, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 3); c.arc(ex, -6, 4, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-28, -24); c.line_to(-8, -16); c.move_to(28, -24); c.line_to(8, -16); stroke(c, INK, 5)
    c.move_to(-16, 24); c.curve_to(-6, 14, 6, 14, 16, 24); stroke(c, INK, 5)
    c.restore()


@prop("bacteria", (-80, -40, 80, 40), "center", "friendly rod bacteria (gut, good bacteria). args.color")
def bacteria(c, st):
    w = math.sin(st.t * 5) * 6
    rrect(c, -75, -32, 150, 64, 32); fillstroke(c, col(st.args.get("color"), (0.60, 0.50, 0.90)), (0.30, 0.20, 0.55), 5)
    for k in range(3):
        c.move_to(75, -10 + k * 10); c.curve_to(90, -16 + k * 10 + w, 100, -4 + k * 10 - w, 112, -10 + k * 10); stroke(c, (0.30, 0.20, 0.55), 3)
    for ex in (-25, 5):
        c.arc(ex, -6, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-20, 12); c.curve_to(-12, 20, -2, 20, 6, 12); stroke(c, INK, 4)


@prop("egg_cell", (-95, -95, 95, 95), "center", "the egg cell: big round cell with a glowing edge (fertility topics)")
def egg_cell(c, st):
    c.arc(0, 0, 92, 0, 2 * math.pi); c.set_source_rgb(0.99, 0.88, 0.70); c.fill()
    c.arc(0, 0, 80, 0, 2 * math.pi); fillstroke(c, (1.0, 0.94, 0.82), (0.80, 0.55, 0.30), 6)
    c.arc(-14, -10, 26, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.70, 0.45); c.fill()


@prop("sperm", (-90, -26, 90, 26), "center", "cartoon sperm cell swimming right (tadpole style). args.count 1-5")
def sperm(c, st):
    n = int(st.args.get("count", 1))
    for i in range(n):
        dy = (i - (n - 1) / 2) * 60; dx = ((i * 37) % 50) - 25
        c.save(); c.translate(dx, dy)
        c.move_to(-20, 0)
        for k in range(6):
            x = -20 - (k + 1) * 12; y = math.sin(st.t * 12 + k * 0.9) * 8
            c.line_to(x, y)
        stroke(c, INK, 4)
        ellipse(c, 0, 0, 24, 17); fillstroke(c, WHITE, INK, 4)
        c.arc(8, -4, 3, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.restore()


# ------------------------------------------------------------------ medical and science objects
@prop("thermometer", (-55, -340, 70, 190), "center",
      "thermometer. args: level 0-1, color, label, value; state 'hot' rises to args.level_hot (red)")
def thermometer(c, st):
    a = st.args; level = a.get("level", 0.6) * ease_out(st.age / 0.8)
    color = col(a.get("color"), BLUE)
    if st.state == "hot":
        k = ease_out(st.since / 0.8); level = a.get("level", 0.6) + (a.get("level_hot", 0.85) - a.get("level", 0.6)) * k
        if st.since > 0.4: color = RED
    rrect(c, -28, -330, 56, 330, 28); fillstroke(c, WHITE, INK, 6)
    c.arc(0, 20, 48, 0, 2 * math.pi); fillstroke(c, color, INK, 6)
    h = 300 * level; rrect(c, -14, -h, 28, h + 20, 14); c.set_source_rgb(*color); c.fill()
    for i in range(6):
        c.move_to(28, -40 - i * 48); c.line_to(44, -40 - i * 48); stroke(c, INK, 4)
    if a.get("label"): text(c, a["label"], 0, 120, 40)
    if a.get("value"): text(c, a["value"], 0, 175, 50, color)


@prop("ring", (-207, -207, 207, 207), "center",
      "percentage ring that counts up. args: value (0-100), suffix ('%'), line1, line2 (small grey text), color")
def ring(c, st):
    a = st.args; r = 190; k = ease_out((st.age - 0.3) / 1.6)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); stroke(c, (0.85, 0.83, 0.78), 34)
    p = a.get("value", 50) / 100 * k
    if p > 0.001:
        c.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); stroke(c, col(a.get("color", "green")), 34)
    v = a.get("value", 50) * k
    s = (f"{v:.1f}" if a.get("decimals") else f"{int(round(v))}") + a.get("suffix", "%")
    text(c, s, 0, 40, 128 if len(s) <= 4 else 100)
    if a.get("line1"): text(c, a["line1"], 0, 98, 30, (0.4, 0.4, 0.4))
    if a.get("line2"): text(c, a["line2"], 0, 138, 30, (0.4, 0.4, 0.4))


@prop("big_number", (-260, -110, 260, 40), "center", "a big number that counts up. args: value, prefix, suffix, decimals, color")
def big_number(c, st):
    a = st.args; k = ease_out(st.age / 1.2); v = a.get("value", 0) * k
    d = a.get("decimals", 0 if float(a.get("value", 0)).is_integer() else 1)
    s = a.get("prefix", "") + (f"{v:,.{d}f}" if d else f"{int(round(v)):,}") + a.get("suffix", "")
    text(c, s, 0, 0, 150 if len(s) <= 6 else 110, col(a.get("color"), INK), outline=16)


@prop("condom", (-100, -100, 100, 100), "center", "closed condom wrapper (a teal foil square with a ring). Never opened")
def condom(c, st):
    c.save(); c.rotate(-0.12)
    c.move_to(-90, -90)
    for i in range(12): c.line_to(-90 + i * 15 + 7.5, -98 if i % 2 == 0 else -90)
    c.line_to(90, -90)
    for i in range(12): c.line_to(98 if i % 2 == 0 else 90, -90 + i * 15 + 7.5)
    c.line_to(90, 90)
    for i in range(12): c.line_to(90 - i * 15 - 7.5, 98 if i % 2 == 0 else 90)
    c.line_to(-90, 90)
    for i in range(12): c.line_to(-98 if i % 2 == 0 else -90, 90 - i * 15 - 7.5)
    c.close_path(); fillstroke(c, TEAL, DTEAL, 6)
    c.arc(0, 0, 50, 0, 2 * math.pi); stroke(c, DTEAL, 8); c.arc(0, 0, 36, 0, 2 * math.pi); stroke(c, (0.55, 0.85, 0.88), 5)
    c.restore()


@prop("shield", (-90, -105, 90, 105), "center", "blue shield with a white tick (protection)")
def shield(c, st):
    c.move_to(0, -100); c.curve_to(40, -80, 70, -78, 85, -78); c.curve_to(85, 10, 60, 70, 0, 100)
    c.curve_to(-60, 70, -85, 10, -85, -78); c.curve_to(-70, -78, -40, -80, 0, -100); c.close_path()
    fillstroke(c, (0.25, 0.47, 0.85), NAVY, 7)
    c.move_to(-36, 0); c.line_to(-8, 28); c.line_to(40, -28); stroke(c, WHITE, 16)


@prop("warning", (-105, -100, 105, 85), "center", "yellow warning triangle with !")
def warning(c, st):
    c.move_to(0, -95); c.line_to(100, 80); c.line_to(-100, 80); c.close_path(); fillstroke(c, (0.98, 0.78, 0.18), INK, 9)
    text(c, "!", 0, 62, 140)


@prop("check", (-90, -90, 90, 90), "center", "green circle with a white tick (true, healthy, yes)")
def check(c, st):
    c.arc(0, 0, 85, 0, 2 * math.pi); fillstroke(c, (0.20, 0.70, 0.40), (0.05, 0.35, 0.18), 7)
    c.move_to(-40, 0); c.line_to(-10, 32); c.line_to(45, -32); stroke(c, WHITE, 18)


@prop("bigx", (-150, -150, 150, 150), "center", "big red X slammed over something (false, does not work). args.size")
def bigx(c, st):
    s = st.args.get("size", 150)
    c.move_to(-s, -s); c.line_to(s, s); c.move_to(s, -s); c.line_to(-s, s); stroke(c, RED, 30)


@prop("qmark", (-70, -110, 70, 70), "center", "big red question mark")
def qmark(c, st):
    c.save(); c.rotate(math.sin(st.t * 3) * 0.08); text(c, "?", 0, 60, 220, RED); c.restore()


@prop("arrow_down", (-65, -90, 65, 90), "center", "thick down arrow (drop, lower). args.color")
def arrow_down(c, st):
    c.move_to(-30, -90); c.line_to(30, -90); c.line_to(30, 10); c.line_to(65, 10); c.line_to(0, 90); c.line_to(-65, 10); c.line_to(-30, 10); c.close_path()
    fillstroke(c, col(st.args.get("color")), INK, 6)


@prop("arrow_up", (-65, -90, 65, 90), "center", "thick up arrow (rise, more). args.color")
def arrow_up(c, st):
    c.move_to(-30, 90); c.line_to(30, 90); c.line_to(30, -10); c.line_to(65, -10); c.line_to(0, -90); c.line_to(-65, -10); c.line_to(-30, -10); c.close_path()
    fillstroke(c, col(st.args.get("color"), (0.15, 0.62, 0.45)), INK, 6)


@prop("clock", (-90, -90, 90, 90), "center", "wall clock with spinning hands (time, hours). args.fast true = hands race")
def clock(c, st):
    c.arc(0, 0, 85, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 8)
    for k in range(12):
        a = k * math.pi / 6; c.move_to(math.cos(a) * 66, math.sin(a) * 66); c.line_to(math.cos(a) * 74, math.sin(a) * 74); stroke(c, INK, 4)
    sp = 6 if st.args.get("fast") else 0.6
    for L, w, a in ((42, 8, st.t * sp * 0.08), (62, 5, st.t * sp)):
        c.move_to(0, 0); c.line_to(math.sin(a) * L, -math.cos(a) * L); stroke(c, INK, w)
    c.arc(0, 0, 7, 0, 2 * math.pi); c.set_source_rgb(*RED); c.fill()


@prop("calendar", (-100, -110, 100, 100), "center", "calendar page. args: top (month, short), big (day or number)")
def calendar(c, st):
    rrect(c, -95, -100, 190, 195, 16); fillstroke(c, WHITE, INK, 6)
    c.save(); rrect(c, -95, -100, 190, 55, 16); c.clip(); c.rectangle(-95, -100, 190, 55); c.set_source_rgb(*RED); c.fill(); c.restore()
    rrect(c, -95, -100, 190, 195, 16); stroke(c, INK, 6)
    for x in (-50, 50): c.move_to(x, -112); c.line_to(x, -88); stroke(c, INK, 8)
    text(c, st.args.get("top", "DAY"), 0, -60, 34, WHITE)
    text(c, str(st.args.get("big", "1")), 0, 60, 92)


@prop("phone", (-60, -110, 60, 110), "center", "smartphone with a glowing screen. args.text (short)")
def phone(c, st):
    rrect(c, -58, -108, 116, 216, 18); fillstroke(c, (0.15, 0.15, 0.18), INK, 5)
    rrect(c, -48, -92, 96, 176, 8); c.set_source_rgb(0.55, 0.80, 0.98); c.fill()
    if st.args.get("text"): text(c, st.args["text"], 0, 6, 26, NAVY)
    c.arc(0, 96, 6, 0, 2 * math.pi); c.set_source_rgb(0.5, 0.5, 0.5); c.fill()


@prop("book", (-110, -80, 110, 80), "center", "closed book. args.title (short)")
def book(c, st):
    rrect(c, -105, -75, 210, 150, 8); fillstroke(c, col(st.args.get("color"), NAVY), INK, 6)
    c.rectangle(-105, 60, 210, 12); c.set_source_rgb(0.95, 0.92, 0.85); c.fill()
    c.move_to(-80, -75); c.line_to(-80, 75); stroke(c, INK, 4)
    if st.args.get("title"): text(c, st.args["title"], 10, 12, 32, WHITE)


@prop("papyrus", (-320, -206, 320, 206), "center", "ancient Egyptian papyrus scroll that unrolls (history topics)")
def papyrus(c, st):
    k = ease_out(st.age / 0.7); w = 600 * k; h = 380
    if w < 4: return
    c.rectangle(-w / 2, -h / 2, w, h); fillstroke(c, (0.93, 0.84, 0.64), (0.55, 0.42, 0.22), 5)
    for side in (-1, 1):
        x0 = side * w / 2; c.rectangle(x0 - 18, -h / 2 - 16, 36, h + 32); fillstroke(c, (0.84, 0.70, 0.45), (0.55, 0.42, 0.22), 5)
    if k < 0.95: return
    c.save(); c.rectangle(-w / 2 + 20, -h / 2, w - 40, h); c.clip()
    pc = (0.42, 0.28, 0.12); ex, ey = -200, -80
    c.move_to(ex - 60, ey); c.curve_to(ex - 20, ey - 40, ex + 30, ey - 40, ex + 60, ey); c.curve_to(ex + 20, ey + 30, ex - 30, ey + 30, ex - 60, ey); stroke(c, pc, 7)
    c.arc(ex, ey, 14, 0, 2 * math.pi); c.set_source_rgb(*pc); c.fill()
    c.move_to(ex - 10, ey + 22); c.curve_to(ex - 14, ey + 60, ex + 20, ey + 70, ex + 26, ey + 50); stroke(c, pc, 7)
    ellipse(c, -40, -90, 22, 30); stroke(c, pc, 8)
    c.move_to(-78, -44); c.line_to(-2, -44); c.move_to(-40, -60); c.line_to(-40, 40); stroke(c, pc, 8)
    for i in range(3):
        c.move_to(60, 70 + i * 34)
        for j in range(5): c.rel_curve_to(14, -14, 28, -14, 42, 0)
        stroke(c, pc, 5)
        c.move_to(-260, 70 + i * 34); c.line_to(10 - i * 40, 70 + i * 34); stroke(c, pc, 6)
    c.restore()


# ------------------------------------------------------------------ everyday objects and places
@prop("ac_unit", (-155, -65, 155, 120), "center", "wall air conditioner blowing cold air")
def ac_unit(c, st):
    rrect(c, -150, -60, 300, 120, 22); fillstroke(c, WHITE, INK, 7)
    for i in range(5): c.move_to(-110, i * 9); c.line_to(110, i * 9); stroke(c, (0.6, 0.6, 0.6), 4)
    c.arc(118, -32, 8, 0, 2 * math.pi); c.set_source_rgb(0.2, 0.8, 0.4); c.fill()
    for i in range(4):
        ph = (st.t * 1.2 + i * 0.25) % 1
        c.move_to(-90 + i * 60, 70 + ph * 40); c.rel_curve_to(12, 14, -12, 26, 0, 40)
        c.set_source_rgba(*BLUE, 1 - ph); c.set_line_width(7); c.stroke()


@prop("hot_tub", (-150, -200, 150, 0), "ground", "steaming hot tub with bubbles")
def hot_tub(c, st):
    rrect(c, -150, -120, 300, 120, 18); fillstroke(c, (0.55, 0.40, 0.28), INK, 6)
    c.rectangle(-140, -122, 280, 18); c.set_source_rgb(0.45, 0.75, 0.95); c.fill()
    for i in range(6):
        bx = -110 + i * 44 + math.sin(st.t * 3 + i) * 6; by = -134 - (st.t * 40 + i * 13) % 30
        c.arc(bx, by, 7, 0, 2 * math.pi); c.set_source_rgb(0.45, 0.75, 0.95); c.fill()
    wavy_up(c, 0, -160, st.t, (0.6, 0.6, 0.6), gap=60, rise=70, spd=0.7)


@prop("bed", (-170, -150, 170, 0), "ground", "bed with pillow and blanket (sleep). state 'zzz' = floating Zs")
def bed(c, st):
    c.rectangle(-170, -110, 22, 110); fillstroke(c, BROWN, INK, 5)
    c.rectangle(148, -70, 22, 70); fillstroke(c, BROWN, INK, 5)
    rrect(c, -150, -80, 300, 50, 10); fillstroke(c, WHITE, INK, 5)
    rrect(c, -140, -105, 80, 34, 14); fillstroke(c, WHITE, INK, 5)
    rrect(c, -60, -95, 210, 55, 14); fillstroke(c, (0.45, 0.60, 0.90), NAVY, 5)
    if st.state == "zzz":
        for i in range(3):
            ph = (st.t * 0.6 + i / 3) % 1
            text(c, "Z", -60 + ph * 80 + i * 10, -130 - ph * 120, 40 + i * 6, (0.4, 0.4, 0.5))


@prop("sign", (-170, -330, 170, 0), "ground",
      "wooden sign on a post. args.lines (1 to 3 short lines). state 'crossed' = a red X slams onto the board (use this, not bigx)")
def sign(c, st):
    c.rectangle(-10, -180, 20, 180); fillstroke(c, BROWN, DBROWN, 4)
    rrect(c, -165, -325, 330, 160, 14); fillstroke(c, (0.93, 0.80, 0.55), DBROWN, 6)
    lines = st.args.get("lines", ["SIGN"]); n = len(lines)
    size = 40 if n > 1 else 52
    while size > 22 and max(text_w(c, ln, size) for ln in lines) > 290: size -= 2   # always fits the board
    for i, ln in enumerate(lines):
        text(c, ln, 0, -245 + (i - (n - 1) / 2) * (size + 8) + 16, size, DBROWN)
    if st.state == "crossed":
        k = clamp(st.since / 0.25); s = 1 + 0.6 * (1 - ease_out(k))
        c.save(); c.translate(0, -245); c.scale(s, s)
        c.move_to(-140, -62); c.line_to(140, 62); c.move_to(140, -62); c.line_to(-140, 62)
        c.set_source_rgba(*RED, min(0.9, k * 3)); c.set_line_width(13); c.set_line_cap(1); c.stroke(); c.restore()


@prop("bubble", (-200, -95, 200, 95), "center",
      "speech bubble. args.lines (1 to 2 short lines), args.tail 'left'|'right' (side of the speaker), color")
def bubble(c, st):
    tail = st.args.get("tail", "left"); tx = -110 if tail == "left" else 110; d = -1 if tail == "left" else 1
    rrect(c, -195, -85, 390, 150, 36)
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); stroke(c, INK, 6)
    c.move_to(tx - 20 * d, 63); c.line_to(tx + 40 * d, 92); c.line_to(tx + 20 * d, 62); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    c.move_to(tx - 20 * d, 64); c.line_to(tx + 40 * d, 92); c.line_to(tx + 22 * d, 64); stroke(c, INK, 6)
    lines = st.args.get("lines", ["..."]); n = len(lines); size = 44
    while size > 24 and max(text_w(c, ln, size) for ln in lines) > 340: size -= 2   # always fits the bubble
    for i, ln in enumerate(lines):
        text(c, ln, 0, -10 + (i - (n - 1) / 2) * (size + 8) + 14, size, col(st.args.get("color"), INK))


@prop("elevator", (-140, -700, 140, 0), "ground",
      "elevator shaft with a cabin holding the twins. state: mid|up|down (up = cold twins, down = hot twins)")
def elevator(c, st):
    top, bot = -700, 0
    c.rectangle(-140, top, 280, bot - top); fillstroke(c, (0.92, 0.90, 0.86), INK, 7)
    c.move_to(0, top); c.line_to(0, top + 30); stroke(c, INK, 4)
    ys = {"mid": (top + bot) / 2 - 90, "up": top + 40, "down": bot - 220}
    a, b = ys.get(st.prev or "mid", ys["mid"]), ys.get(st.state or "mid", ys["mid"])
    pos = a + (b - a) * ease_inout((st.since - 0.3) / 0.8)
    c.move_to(0, top + 30); c.line_to(0, pos); stroke(c, INK, 4)
    c.rectangle(-110, pos, 220, 180); fillstroke(c, WHITE, INK, 6)
    mood = {"up": "cold", "down": "hot"}.get(st.state, "happy") if st.since > 0.3 else {"up": "cold", "down": "hot"}.get(st.prev, "happy")
    c.save(); c.translate(0, pos + 100); c.scale(1.35, 1.35); twins(c, SimpleNamespace(t=st.t, state=mood)); c.restore()


ORANGE = (0.98, 0.62, 0.25); DORANGE = (0.55, 0.28, 0.08)


@prop("cat", (-150, -330, 175, 0), "ground",
      "sitting orange cat, front view. state 'puffed' (or args.puffed) = fur standing on end, wide eyes, bristly tail")
def cat(c, st):
    if st.state == "puffed": pf = ease_out(st.since / 0.35)
    elif st.prev == "puffed": pf = 1 - ease_out(st.since / 0.35)
    else: pf = 1.0 if st.args.get("puffed") else 0.0
    ow = 5
    # tail (right side), bristly when puffed
    c.move_to(55, -25); c.curve_to(150, -30, 165, -120, 120, -175 - 20 * math.sin(st.t * 2))
    c.set_line_width(26 + 22 * pf); c.set_line_cap(1); c.set_source_rgb(*DORANGE); c.stroke_preserve()
    c.set_line_width(16 + 22 * pf); c.set_source_rgb(*ORANGE); c.stroke(); c.set_line_cap(0)

    def fuzzy(cx, cy, rx, ry, n):
        if pf <= 0.01:
            ellipse(c, cx, cy, rx, ry); return
        for i in range(n * 2 + 1):
            a = i * math.pi / n; r = 1 + (0.30 * pf if i % 2 == 0 else 0)
            x, y = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r
            (c.move_to if i == 0 else c.line_to)(x, y)
        c.close_path()
    s = 1 + 0.15 * pf
    fuzzy(0, -85, 82 * s, 85 * s, 14); fillstroke(c, ORANGE, DORANGE, ow)
    ellipse(c, 0, -70, 42, 50); c.set_source_rgb(1.0, 0.86, 0.68); c.fill()
    for fx in (-35, 35):
        ellipse(c, fx, -10, 26, 14); fillstroke(c, ORANGE, DORANGE, 4)
    hy = -200 - 10 * pf
    for d in (-1, 1):
        c.move_to(d * 22, hy - 50); c.line_to(d * 62, hy - 95 - 10 * pf); c.line_to(d * 66, hy - 25); c.close_path()
        fillstroke(c, ORANGE, DORANGE, ow)
    fuzzy(0, hy, 68 * s, 60 * s, 12); fillstroke(c, ORANGE, DORANGE, ow)
    er = 9 + 9 * pf
    for d in (-1, 1):
        c.arc(d * 26, hy - 10, er + 6, 0, 2 * math.pi); fillstroke(c, WHITE, DORANGE, 3)
        c.arc(d * 26, hy - 10, er * 0.6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-9, hy + 10); c.line_to(9, hy + 10); c.line_to(0, hy + 20); c.close_path(); c.set_source_rgb(*PINK); c.fill()
    c.move_to(0, hy + 20); c.line_to(0, hy + 30); stroke(c, DORANGE, 3)
    if pf > 0.5: ellipse(c, 0, hy + 40, 12, 9); c.set_source_rgb(*INK); c.fill()
    else:
        c.move_to(-16, hy + 32); c.curve_to(-8, hy + 40, -2, hy + 36, 0, hy + 30)
        c.curve_to(2, hy + 36, 8, hy + 40, 16, hy + 32); stroke(c, DORANGE, 3)
    for d in (-1, 1):
        for k in (-1, 0, 1):
            c.move_to(d * 28, hy + 22 + k * 7); c.line_to(d * (88 + 18 * pf), hy + 14 + k * (14 + 10 * pf)); stroke(c, INK, 2.5)


@prop("guitar", (-95, -230, 95, 205), "center",
      "acoustic guitar standing upright (music, instruments). Use size 0.6 for a small one")
def guitar(c, st):
    c.rectangle(-14, -175, 28, 200); fillstroke(c, DBROWN, INK, 5)
    rrect(c, -26, -228, 52, 60, 10); fillstroke(c, DBROWN, INK, 5)
    for k in range(3):
        for d in (-1, 1):
            c.arc(d * 34, -215 + k * 18, 6, 0, 2 * math.pi); fillstroke(c, GREY, INK, 2)
    ellipse(c, 0, 140, 92, 62); fillstroke(c, (0.90, 0.62, 0.30), DBROWN, 6)
    ellipse(c, 0, 40, 70, 55); fillstroke(c, (0.90, 0.62, 0.30), DBROWN, 6)
    ellipse(c, 0, 115, 78, 50); c.set_source_rgb(0.90, 0.62, 0.30); c.fill()
    ellipse(c, 0, 0, 52, 40); c.set_source_rgb(0.90, 0.62, 0.30); c.fill()
    c.arc(0, 60, 26, 0, 2 * math.pi); fillstroke(c, (0.25, 0.14, 0.06), DBROWN, 4)
    c.rectangle(-30, 150, 60, 14); fillstroke(c, DBROWN, INK, 3)
    vib = math.sin(st.t * 60) * 2 if st.args.get("play") else 0
    for k in range(-2, 3):
        c.move_to(k * 5, -170); c.line_to(k * 5 + vib * (k % 2), 157); stroke(c, (0.95, 0.92, 0.85), 1.6)


# ------------------------------------------------------------------ props added for reels 005 to 007
@prop("ruler", (-70, -560, 70, 0), "ground",
      "tall wall height chart (measuring height). args.mark = red marker line height from the floor (0-520); state 'shrink' slides it down 40, 'grow' up 40")
def ruler(c, st):
    rrect(c, -50, -540, 100, 540, 8); fillstroke(c, (0.99, 0.88, 0.45), INK, 6)
    for k in range(1, 27):
        y = -k * 20; L = 40 if k % 5 == 0 else 22
        c.move_to(-50, y); c.line_to(-50 + L, y); stroke(c, INK, 4 if k % 5 == 0 else 2.5)
    m = st.args.get("mark")
    if m is not None:
        k = ease_inout(clamp(st.since / 0.8, 0, 1))
        m = m - 40 * k if st.state == "shrink" else (m + 40 * k if st.state == "grow" else m)
        c.move_to(-68, -m); c.line_to(68, -m); stroke(c, RED, 9)


@prop("spine", (-90, -250, 90, 250), "center",
      "cartoon spine: stacked bones with blue cushion discs. state 'squished' = discs squash flat (gravity), back to plump when the state ends")
def spine(c, st):
    n = 6; bone = 46
    k = ease_inout(clamp(st.since / 0.6, 0, 1))
    sq = k if st.state == "squished" else (1 - k if st.prev == "squished" else 0)
    disc = 30 - 16 * sq
    total = n * bone + (n - 1) * disc; y = total / 2
    for i in range(n):
        rrect(c, -80, y - bone, 160, bone, 16); fillstroke(c, (0.97, 0.95, 0.88), INK, 5)
        c.move_to(-28, y - bone / 2); c.line_to(28, y - bone / 2); stroke(c, (0.80, 0.76, 0.66), 3)
        y -= bone
        if i < n - 1:
            ellipse(c, 0, y - disc / 2, 66, disc / 2); fillstroke(c, (0.45, 0.70, 0.95), NAVY, 4)
            y -= disc


@prop("ice_cream", (-75, -150, 75, 150), "center", "ice cream cone with two scoops (cold food, brain freeze)")
def ice_cream(c, st):
    c.move_to(-62, 10); c.line_to(62, 10); c.line_to(0, 148); c.close_path(); fillstroke(c, (0.90, 0.68, 0.38), DBROWN, 6)
    for k in (-1, 1):
        c.move_to(-40 * k, 20); c.line_to(18 * k, 120); stroke(c, DBROWN, 3)
    c.arc(0, 0, 66, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, PINK, INK, 6)
    c.arc(0, -78, 56, 0, 2 * math.pi); fillstroke(c, (0.98, 0.95, 0.85), INK, 6)
    c.arc(0, -144, 12, 0, 2 * math.pi); fillstroke(c, RED, INK, 4)
    c.move_to(30, 0); c.curve_to(34, 18, 26, 24, 30, 34); stroke(c, PINK, 7)


@prop("bee", (-110, -80, 110, 80), "center", "cartoon bee flying in place, wings buzzing. state 'happy' = smile, state 'dead' = X eyes, lying still")
def bee(c, st):
    dead = st.state == "dead"
    c.save()
    if dead: c.rotate(math.pi * 0.9)
    else: c.translate(math.sin(st.t * 4) * 6, math.sin(st.t * 6) * 8)
    fl = 1.0 if dead else 0.6 + 0.4 * abs(math.sin(st.t * 40))
    for d in (-1, 1):
        c.save(); c.translate(d * 18, -38); c.scale(1, fl); ellipse(c, 0, -10, 26, 36); c.restore()
        fillstroke(c, (0.88, 0.95, 1.0), INK, 4)
    c.move_to(80, 0); c.line_to(106, 0); stroke(c, INK, 5)
    ellipse(c, 0, 0, 82, 54); fillstroke(c, YELLOW, INK, 6)
    c.save(); ellipse(c, 0, 0, 82, 54); c.clip()
    for x in (-10, 30): c.rectangle(x, -60, 20, 120); c.set_source_rgb(*INK); c.fill()
    c.restore(); ellipse(c, 0, 0, 82, 54); stroke(c, INK, 6)
    if dead:
        for ex in (-58, -34):
            c.move_to(ex - 7, -14); c.line_to(ex + 7, 0); c.move_to(ex + 7, -14); c.line_to(ex - 7, 0); stroke(c, INK, 4)
    else:
        for ex in (-58, -34):
            c.arc(ex, -8, 6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        if st.state == "happy":
            c.arc(-46, 10, 12, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 4)
    for d in (-1, 1):
        c.move_to(-60, -40); c.line_to(-70 + d * 10, -72); stroke(c, INK, 4)
    c.restore()


@prop("mirror", (-110, -330, 110, 0), "ground", "standing oval mirror on a wooden frame. state 'dim' = the glass goes grey and dull")
def mirror(c, st):
    for d in (-1, 1):
        c.move_to(d * 70, -150); c.line_to(d * 95, 0); stroke(c, DBROWN, 12)
    ellipse(c, 0, -200, 100, 128); fillstroke(c, BROWN, DBROWN, 6)
    k = ease_inout(clamp(st.since / 0.8, 0, 1)) if st.state == "dim" else 0
    glass = tuple(a + (b - a) * k for a, b in zip((0.75, 0.90, 0.98), (0.55, 0.55, 0.57)))
    ellipse(c, 0, -200, 80, 106); fillstroke(c, glass, INK, 4)
    if k < 0.9:
        c.move_to(-40, -250); c.line_to(-10, -280); c.move_to(-48, -215); c.line_to(0, -263)
        c.set_source_rgba(1, 1, 1, 1 - k); c.set_line_width(8); c.stroke()


@prop("tadpole", (-120, -150, 200, 75), "center", "cartoon tadpole facing left with little gill tufts and a wiggling tail. state 'hic' = it jolts up with a small HIC! above")
def tadpole(c, st):
    jolt = 0
    if st.state == "hic":
        ph = (st.since % 1.4)
        jolt = -28 * math.sin(math.pi * clamp(ph / 0.25, 0, 1)) if ph < 0.25 else 0
    c.save(); c.translate(0, jolt + math.sin(st.t * 3) * 5)
    w = math.sin(st.t * 9) * 18
    c.move_to(60, -22); c.curve_to(110, -26 + w * 0.4, 150, -10 - w, 195, -4 - w)
    c.curve_to(150, 10 - w * 0.6, 110, 26 + w * 0.4, 60, 22); c.close_path(); fillstroke(c, LGREEN, DGREEN, 5)
    ellipse(c, -10, 0, 82, 62); fillstroke(c, GREEN, DGREEN, 6)
    for gx in (22, 40, 58):
        sw = math.sin(st.t * 5 + gx) * 4
        c.move_to(gx - 8, -12); c.curve_to(gx - 10 + sw, -48, gx + 10 + sw, -48, gx + 8, -12); fillstroke(c, PINK, DGREEN, 4)
    c.arc(-48, -16, 15, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 4)
    c.arc(-52, -16, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(-62, 18, 10, 0.1 * math.pi, 0.9 * math.pi); stroke(c, INK, 4)
    c.restore()
    if st.state == "hic" and (st.since % 1.4) < 0.7:
        text(c, "HIC!", -10, -100, 44, RED)


def draw(c, name, st):
    PROPS[name].draw(c, st)


@prop("stomach", (-135, -155, 130, 140), "center",
      "cartoon stomach bag (pink, J-shaped) with a little face. args.acid true = bubbling green acid inside; "
      "args.coat true or state 'coat' = a thick blue mucus layer lines the wall; args.face false = no face")
def stomach(c, st):
    def outline():
        c.move_to(-58, -150); c.line_to(-26, -150); c.line_to(-26, -100)
        c.curve_to(10, -125, 128, -118, 122, -10); c.curve_to(117, 92, 40, 138, -30, 128)
        c.curve_to(-80, 122, -108, 98, -122, 72); c.line_to(-132, 40); c.line_to(-100, 30)
        c.curve_to(-72, 66, -12, 74, 8, 36); c.curve_to(26, 0, -12, -42, -58, -72); c.close_path()
    outline(); fillstroke(c, PINK, INK, 6)
    if st.args.get("acid"):
        c.save(); outline(); c.clip()
        lvl = 20 + math.sin(st.t * 2.2) * 6
        c.move_to(-140, lvl)
        for i in range(9): c.line_to(-140 + i * 35, lvl + math.sin(st.t * 3 + i) * 6)
        c.line_to(160, 160); c.line_to(-140, 160); c.close_path(); c.set_source_rgb(0.60, 0.86, 0.28); c.fill()
        for i in range(5):
            ph = (st.t * 0.7 + i / 5) % 1; bx = -40 + i * 32 + math.sin(st.t + i) * 6
            c.arc(bx, 110 - ph * 80, 6 + 3 * (i % 2), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); c.fill()
        c.restore()
    if st.args.get("coat") or st.state == "coat":
        k = ease_out((st.since if st.state == "coat" else st.age) / 0.6)
        c.save(); outline(); c.clip(); outline(); c.set_source_rgba(0.45, 0.72, 0.98, k); c.set_line_width(34); c.stroke(); c.restore()
        outline(); stroke(c, INK, 6)
    if st.args.get("face", True):
        for ex in (50, 86):
            if (st.t % 3.1) < 0.12: c.move_to(ex - 8, -40); c.line_to(ex + 8, -40); stroke(c, INK, 4)
            else: c.arc(ex, -40, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.move_to(56, -14); c.line_to(80, -14); stroke(c, INK, 4)


@prop("bone", (-115, -45, 115, 45), "center", "cartoon bone (white, dog-bone shape), lying flat. args.color")
def bone(c, st):
    c.save(); c.rotate(math.sin(st.t * 1.5) * 0.04)
    c.move_to(-75, -18); c.line_to(75, -18)
    c.arc(82, -20, 24, math.pi * 0.95, math.pi * 2.3); c.arc(82, 20, 24, math.pi * 1.7, math.pi * 3.05)
    c.line_to(-75, 18)
    c.arc(-82, 20, 24, math.pi * -0.05, math.pi * 1.3); c.arc(-82, -20, 24, math.pi * 0.7, math.pi * 2.05)
    c.close_path(); fillstroke(c, col(st.args.get("color"), (0.98, 0.95, 0.86)), INK, 6)
    c.restore()


@prop("yawn_face", (-115, -165, 150, 115), "center",
      "round yellow sleepy face that yawns over and over (contagious yawning). args.period seconds per yawn (default 3)")
def yawn_face(c, st):
    per = st.args.get("period", 3.0); ph = (st.age % per) / per
    o = math.sin(min(ph / 0.7, 1) * math.pi) ** 1.5
    c.arc(0, 0, 108, 0, 2 * math.pi); fillstroke(c, YELLOW, INK, 6)
    for ex in (-40, 40):
        c.move_to(ex - 22, -30 - o * 4); c.curve_to(ex - 8, -20 + o * 6, ex + 8, -20 + o * 6, ex + 22, -30 - o * 4); stroke(c, INK, 5)
    for ex in (-46, 46):
        c.move_to(ex - 16, -52 - o * 10); c.line_to(ex + 16, -56 - o * 6); stroke(c, INK, 4)
    ellipse(c, 0, 40, 26 + 10 * o, 8 + 42 * o); fillstroke(c, (0.55, 0.12, 0.15), INK, 5)
    if o > 0.4:
        ellipse(c, 0, 40 + 24 * o, 14 * o, 10 * o); c.set_source_rgb(*PINK); c.fill()
    for i, (zx, zy, zs) in enumerate(((95, -110, 30), (122, -145, 22))):
        if o * 1.4 - i * 0.3 > 0.5: text(c, "Z", zx, zy, zs, INK)


@prop("sleeper", (-175, -265, 175, 0), "ground",
      "stick figure asleep in bed under a blanket; the blanket rises into a small tent with a camping flag "
      "(morning wood gag, Samrit approved: implied only, nothing shown). args.rise_at = seconds after it appears (default 1.0)")
def sleeper(c, st):
    k = ease_out((st.age - st.args.get("rise_at", 1.0)) / 0.7)
    c.rectangle(-170, -110, 22, 110); fillstroke(c, BROWN, INK, 5)
    c.rectangle(148, -70, 22, 70); fillstroke(c, BROWN, INK, 5)
    rrect(c, -150, -80, 300, 50, 10); fillstroke(c, WHITE, INK, 5)
    rrect(c, -142, -112, 80, 36, 14); fillstroke(c, WHITE, INK, 5)
    c.arc(-100, -112, 27, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 5.5)          # head on the pillow
    for ex in (-110, -92):
        c.move_to(ex - 5, -116); c.curve_to(ex - 2, -111, ex + 2, -111, ex + 5, -116); stroke(c, INK, 3)
    c.move_to(-106, -101); c.line_to(-94, -101); stroke(c, INK, 3)
    h = 95 * k; bx = 40                                                              # the tent
    c.move_to(-70, -80); c.line_to(-70, -92); c.line_to(bx - 70, -92)
    c.curve_to(bx - 35, -92, bx - 15, -92 - h, bx, -92 - h); c.curve_to(bx + 15, -92 - h, bx + 35, -92, bx + 70, -92)
    c.line_to(150, -92); c.line_to(150, -80); c.close_path()
    fillstroke(c, (0.45, 0.60, 0.90), NAVY, 5)
    if k > 0.85:
        f = ease_out((st.age - st.args.get("rise_at", 1.0) - 0.6) / 0.4)
        top = -92 - h
        c.move_to(bx, top); c.line_to(bx, top - 70 * f); stroke(c, INK, 4)
        if f > 0.5:
            w = math.sin(st.t * 8) * 4
            c.move_to(bx, top - 70 * f); c.line_to(bx + 38, top - 58 * f + w); c.line_to(bx, top - 46 * f); c.close_path()
            fillstroke(c, RED, INK, 3)
    for i in range(3):
        ph = (st.t * 0.6 + i / 3) % 1
        text(c, "Z", -80 + ph * 60 + i * 8, -150 - ph * 90, 34 + i * 6, (0.4, 0.4, 0.5))


@prop("ruler_stick", (-200, -40, 200, 40), "center", "yellow wooden ruler with tick marks (length, size, measuring)")
def ruler_stick(c, st):
    c.save(); c.rotate(-0.08)
    rrect(c, -195, -35, 390, 70, 8); fillstroke(c, (0.98, 0.82, 0.30), (0.55, 0.40, 0.10), 6)
    for i in range(31):
        x = -180 + i * 12; h = 26 if i % 5 == 0 else 14
        c.move_to(x, -35); c.line_to(x, -35 + h); stroke(c, (0.35, 0.25, 0.05), 3)
    for i, n in enumerate(range(0, 31, 10)):
        text(c, str(n), -180 + n * 12, 22, 22, (0.35, 0.25, 0.05))
    c.restore()


@prop("cereal", (-120, -90, 120, 70), "center", "bowl of corn flakes with a spoon (breakfast, diet, Kellogg history)")
def cereal(c, st):
    c.move_to(-70, -40); c.line_to(80, -95); stroke(c, GREY, 10)
    for i in range(9):
        x = -80 + (i % 5) * 38 + (i // 5) * 18; y = -18 - (i // 5) * 16 + math.sin(st.t * 3 + i) * 2
        ellipse(c, x, y, 20, 10); fillstroke(c, (0.98, 0.78, 0.30), (0.70, 0.45, 0.10), 3)
    c.move_to(-115, -10); c.curve_to(-110, 60, 110, 60, 115, -10); c.close_path(); fillstroke(c, WHITE, INK, 6)
    c.move_to(-90, 18); c.curve_to(-40, 34, 40, 34, 90, 18); stroke(c, (0.25, 0.55, 0.90), 6)


@prop("internal_condom", (-80, -110, 80, 110), "center",
      "internal (female) condom: a soft clear sleeve with a ring at each end, shown upright, cartoon only")
def internal_condom(c, st):
    sw = math.sin(st.t * 2) * 3
    c.move_to(-48, -80); c.curve_to(-60 + sw, -20, -40, 50, -30, 85); c.line_to(30, 85); c.curve_to(40, 50, 60 - sw, -20, 48, -80); c.close_path()
    c.set_source_rgba(0.80, 0.92, 0.98, 0.85); c.fill_preserve(); stroke(c, (0.30, 0.55, 0.75), 5)
    ellipse(c, 0, -80, 55, 18); c.set_source_rgba(1, 1, 1, 0.9); c.fill_preserve(); stroke(c, (0.30, 0.55, 0.75), 7)
    ellipse(c, 0, 85, 32, 11); stroke(c, (0.30, 0.55, 0.75), 6)
    c.move_to(-28, -40); c.curve_to(-32, 0, -24, 40, -18, 60); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6); c.stroke()


@prop("nose", (-125, -170, 125, 125), "center",
      "cartoon nose, front view, with two nostrils. One nostril breathes (air lines), the other naps (small Zs). "
      "args.side 'left'|'right' = the working nostril (default left); state 'swap' = they swap shifts")
def nose(c, st):
    side = st.args.get("side", "left")
    if st.state == "swap": side = "right" if side == "left" else "left"
    c.move_to(-30, -160); c.curve_to(-40, -90, -70, -40, -95, 10)
    c.curve_to(-125, 60, -95, 95, -60, 90); c.curve_to(-35, 112, 35, 112, 60, 90)
    c.curve_to(95, 95, 125, 60, 95, 10); c.curve_to(70, -40, 40, -90, 30, -160); c.close_path()
    fillstroke(c, PEACH, DPEACH, 6)
    c.move_to(-60, -10); c.curve_to(-75, 20, -78, 45, -70, 60); stroke(c, DPEACH, 4)
    for sx in (-1, 1):
        work = (sx < 0) == (side == "left")
        nx = sx * 42
        ellipse(c, nx, 72, 22 if work else 13, 12 if work else 6); c.set_source_rgb(*DPEACH); c.fill()
        if work:
            for i in range(2):                                   # breath puffs curling out sideways
                ph = (st.t * 0.9 + i / 2) % 1; d = sx * (30 + ph * 50)
                c.move_to(nx + d * 0.3, 96 + ph * 10); c.curve_to(nx + d * 0.6, 120, nx + d, 90 + ph * 20, nx + d * 1.2, 112)
                c.set_source_rgba(0.55, 0.60, 0.68, 0.9 * (1 - ph)); c.set_line_width(6); c.stroke()
        else:
            ph = (st.t * 0.6) % 1
            text(c, "z", nx + sx * (30 + ph * 20), 30 - ph * 40, 46, (0.35, 0.35, 0.5))


@prop("flower", (-60, -190, 60, 0), "ground", "potted daisy (smell, nature). args.color petal colour")
def flower(c, st):
    sw = math.sin(st.t * 2) * 4
    c.move_to(0, -55); c.curve_to(sw, -100, -sw, -120, sw, -140); stroke(c, DGREEN, 7)
    c.move_to(-50, -55); c.line_to(50, -55); c.line_to(38, 0); c.line_to(-38, 0); c.close_path(); fillstroke(c, (0.80, 0.42, 0.25), INK, 5)
    for i in range(8):
        a = i * math.pi / 4 + st.t * 0.3
        ellipse(c, sw + math.cos(a) * 30, -145 + math.sin(a) * 30, 18, 18); fillstroke(c, col(st.args.get("color"), WHITE), INK, 4)
    c.arc(sw, -145, 18, 0, 2 * math.pi); fillstroke(c, YELLOW, INK, 4)


@prop("teaspoon", (-150, -40, 150, 40), "center", "metal teaspoon lying sideways (measuring, small amounts). args.fill colour of a liquid in the bowl (e.g. 'red')")
def teaspoon(c, st):
    c.save(); c.rotate(-0.15 + math.sin(st.t * 1.5) * 0.03)
    rrect(c, -140, -9, 190, 18, 9); fillstroke(c, (0.82, 0.84, 0.88), INK, 5)
    ellipse(c, 92, 0, 52, 32); fillstroke(c, (0.82, 0.84, 0.88), INK, 6)
    if st.args.get("fill"):
        ellipse(c, 92, 2, 38, 20); c.set_source_rgb(*col(st.args.get("fill"))); c.fill()
    c.move_to(60, -14); c.curve_to(70, -22, 90, -24, 104, -20); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5); c.stroke()
    c.restore()


@prop("feather", (-45, -150, 45, 150), "center", "long fluffy feather that wiggles (tickling)")
def feather(c, st):
    c.save(); c.rotate(0.35 + math.sin(st.t * 6) * 0.12)
    c.move_to(0, -140); c.curve_to(55, -90, 45, 40, 6, 110); c.line_to(-6, 110); c.curve_to(-45, 40, -55, -90, 0, -140); c.close_path()
    fillstroke(c, (0.62, 0.82, 0.96), NAVY, 5)
    for i in range(7):
        y = -100 + i * 28
        c.move_to(0, y); c.line_to(32 - abs(i - 3) * 4, y - 16); c.move_to(0, y); c.line_to(-32 + abs(i - 3) * 4, y - 16); stroke(c, NAVY, 3)
    c.move_to(0, -140); c.line_to(0, 145); stroke(c, NAVY, 5)
    c.restore()


@prop("broom", (-80, -300, 80, 0), "ground", "cleaning broom standing up, sweeping side to side (cleaning, housekeeping)")
def broom(c, st):
    c.save(); c.rotate(math.sin(st.t * 4) * 0.08)
    c.move_to(0, -295); c.line_to(0, -95); stroke(c, BROWN, 12)
    c.move_to(-30, -100); c.line_to(30, -100); c.line_to(70, 0); c.line_to(-70, 0); c.close_path(); fillstroke(c, YELLOW, (0.55, 0.40, 0.10), 5)
    for x in range(-50, 60, 20):
        c.move_to(x * 0.4, -95); c.line_to(x, -4); stroke(c, (0.55, 0.40, 0.10), 3)
    rrect(c, -34, -112, 68, 18, 6); fillstroke(c, RED, INK, 4)
    c.restore()


@prop("hand", (-120, -205, 115, 135), "center",
      "cartoon open hand, palm facing out, five fingers. args.pruney true or state 'pruney' = wrinkle lines on the fingertips")
def hand(c, st):
    pr = st.args.get("pruney") or st.state == "pruney"
    k = clamp(st.since / 0.4) if st.state == "pruney" else 1.0
    WR = (0.62, 0.36, 0.26)

    def wrinkles(top):
        for j in range(4):
            y = top + 16 + j * 15
            c.move_to(-14, y); c.curve_to(-5, y - 8 * k, 5, y + 8 * k, 14, y); stroke(c, WR, 4)
    c.save(); c.rotate(math.sin(st.t * 1.8) * 0.04)
    for fx, top, a in ((-58, -150, 0.22), (-20, -200, 0.06), (20, -205, -0.02), (58, -180, -0.12)):   # four fingers
        c.save(); c.translate(fx, -20); c.rotate(-a)
        rrect(c, -20, top + 20, 40, -top, 20); fillstroke(c, PEACH, DPEACH, 6)
        if pr: wrinkles(top + 20)
        c.restore()
    c.save(); c.translate(-80, 45); c.rotate(-0.8)                 # thumb
    rrect(c, -20, -115, 40, 120, 20); fillstroke(c, PEACH, DPEACH, 6)
    if pr: wrinkles(-115)
    c.restore()
    rrect(c, -80, -45, 160, 170, 50); fillstroke(c, PEACH, DPEACH, 6)   # palm
    c.move_to(-50, 20); c.curve_to(-10, 45, 30, 40, 60, 10); stroke(c, DPEACH, 4)
    c.restore()


@prop("tyre", (-135, -270, 135, 0), "ground", "black car tyre standing up, with chunky tread grooves, slowly rocking (grip, treads)")
def tyre(c, st):
    r, cy = 130, -135
    c.save(); c.translate(0, cy); c.rotate(math.sin(st.t * 1.5) * 0.15)
    c.arc(0, 0, r, 0, 2 * math.pi); fillstroke(c, (0.18, 0.18, 0.20), INK, 6)
    for i in range(16):                                           # tread blocks on the rim
        a = i * math.pi / 8
        c.save(); c.rotate(a); c.rectangle(-9, -r - 2, 18, 24); c.set_source_rgb(0.32, 0.32, 0.36); c.fill(); c.restore()
    c.arc(0, 0, 72, 0, 2 * math.pi); fillstroke(c, (0.80, 0.82, 0.86), INK, 5)
    c.arc(0, 0, 22, 0, 2 * math.pi); fillstroke(c, GREY, INK, 4)
    for i in range(5):
        a = i * 2 * math.pi / 5
        c.arc(math.cos(a) * 45, math.sin(a) * 45, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()


@prop("teacup", (-125, -165, 145, 60), "center", "cup of tea on a saucer with steam (tea, the consent analogy). state 'cold' = no steam, args.color = cup colour")
def teacup(c, st):
    cup = col(st.args.get("color"), (0.98, 0.97, 0.93))
    if st.state != "cold": wavy_up(c, 0, -80, st.t, (0.55, 0.55, 0.6), n=3, gap=38, rise=50, w=5)
    ellipse(c, 0, 45, 120, 18); fillstroke(c, cup, INK, 5)
    c.arc(95, -5, 34, -1.3, 1.3); stroke(c, INK, 18); c.arc(95, -5, 34, -1.3, 1.3); stroke(c, cup, 8)
    c.move_to(-95, -55); c.line_to(95, -55); c.curve_to(92, 10, 60, 40, 0, 40); c.curve_to(-60, 40, -92, 10, -95, -55); c.close_path()
    fillstroke(c, cup, INK, 6)
    ellipse(c, 0, -55, 95, 14); fillstroke(c, (0.62, 0.38, 0.18), INK, 5)
    c.move_to(-60, -10); c.line_to(60, -10); stroke(c, RED, 6)


@prop("firefly", (-120, -110, 120, 100), "center", "friendly firefly with a softly pulsing glowing tail (bioluminescence, glowing)")
def firefly(c, st):
    g = 0.5 + 0.5 * math.sin(st.t * 3)
    bob = math.sin(st.t * 2.2) * 6
    c.save(); c.translate(0, bob)
    for rr, a in ((95, 0.18), (70, 0.3)):
        c.arc(55, 15, rr * (0.8 + 0.2 * g), 0, 2 * math.pi); c.set_source_rgba(1.0, 0.92, 0.35, a * (0.5 + 0.5 * g)); c.fill()
    ellipse(c, 55, 15, 45, 38); fillstroke(c, (1.0, 0.90 + 0.06 * g, 0.40), INK, 5)
    for sx, rot in ((-10, -0.5), (25, -0.2)):                     # wings flutter
        c.save(); c.translate(sx, -35); c.rotate(rot + math.sin(st.t * 20) * 0.15)
        ellipse(c, 0, -25, 22, 40); c.set_source_rgba(0.85, 0.92, 1.0, 0.85); c.fill_preserve(); stroke(c, NAVY, 3); c.restore()
    ellipse(c, -5, 5, 50, 35); fillstroke(c, (0.35, 0.30, 0.28), INK, 5)
    c.arc(-65, -5, 28, 0, 2 * math.pi); fillstroke(c, RED, INK, 5)
    c.arc(-75, -12, 7, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(-76, -12, 3.5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-80, -30); c.curve_to(-95, -60, -100, -70, -110, -80); stroke(c, INK, 3)
    c.restore()


@prop("camera", (-135, -110, 135, 90), "center", "chunky photo camera with a big lens. args.flash true = a flash burst every couple of seconds")
def camera(c, st):
    rrect(c, -70, -105, 70, 35, 8); fillstroke(c, (0.30, 0.30, 0.34), INK, 5)
    rrect(c, -130, -75, 260, 160, 22); fillstroke(c, (0.25, 0.25, 0.28), INK, 6)
    rrect(c, -130, -40, 260, 30, 4); c.set_source_rgb(0.40, 0.40, 0.44); c.fill()
    c.arc(10, 10, 58, 0, 2 * math.pi); fillstroke(c, (0.80, 0.82, 0.86), INK, 6)
    c.arc(10, 10, 38, 0, 2 * math.pi); fillstroke(c, NAVY, INK, 5)
    c.arc(-2, -2, 10, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    rrect(c, 80, -60, 34, 20, 4); fillstroke(c, YELLOW, INK, 3)
    if st.args.get("flash") and (st.t % 2.2) < 0.15:
        for i in range(8):
            a = i * math.pi / 4
            c.move_to(97 + math.cos(a) * 30, -50 + math.sin(a) * 30); c.line_to(97 + math.cos(a) * 60, -50 + math.sin(a) * 60)
            stroke(c, YELLOW, 6)


@prop("ear", (-105, -160, 105, 160), "center",
      "cartoon ear, side view (like the nose). args.wax true = a little yellow-brown wax blob rides out of the canal on repeat, with an arrow (self-cleaning)")
def ear(c, st):
    c.move_to(-40, -150); c.curve_to(40, -175, 105, -110, 95, -30); c.curve_to(88, 30, 40, 50, 30, 95)
    c.curve_to(22, 140, -30, 165, -55, 130); c.curve_to(-75, 100, -60, 60, -55, 30)
    c.curve_to(-65, -40, -95, -130, -40, -150); c.close_path(); fillstroke(c, PEACH, DPEACH, 6)
    c.move_to(-25, -115); c.curve_to(30, -130, 70, -80, 60, -25); c.curve_to(55, 15, 20, 30, 10, 60); stroke(c, DPEACH, 5)
    ellipse(c, -15, 0, 30, 38); c.set_source_rgb(*DPEACH); c.fill()
    if st.args.get("wax"):
        ph = (st.t * 0.45) % 1
        x = -15 - ph * 70; a = 1 - clamp((ph - 0.75) / 0.25)
        ellipse(c, x, 4, 13, 10); c.set_source_rgba(0.85, 0.62, 0.20, a); c.fill_preserve(); c.set_source_rgba(*DBROWN, a); c.set_line_width(3); c.stroke()
        c.move_to(-60, -60); c.line_to(-100, -60); c.set_source_rgba(*RED, 0.9); c.set_line_width(7); c.stroke()
        c.move_to(-112, -60); c.line_to(-92, -74); c.line_to(-92, -46); c.close_path(); c.set_source_rgba(*RED, 0.9); c.fill()


@prop("cotton_swab", (-165, -40, 165, 40), "center", "cotton swab (cotton bud) lying sideways, white tips, slightly tilted")
def cotton_swab(c, st):
    c.save(); c.rotate(-0.12 + math.sin(st.t * 1.5) * 0.03)
    rrect(c, -125, -7, 250, 14, 7); fillstroke(c, (0.62, 0.80, 0.96), NAVY, 4)
    for sx in (-1, 1):
        ellipse(c, sx * 135, 0, 30, 22); fillstroke(c, WHITE, INK, 5)
    c.restore()


@prop("banjo", (-95, -425, 95, 0), "ground",
      "cartoon banjo standing on the floor ('banjo string' = the frenulum nickname). state 'snap' = middle string snaps and curls")
def banjo(c, st):
    c.rectangle(-16, -400, 32, 250); fillstroke(c, BROWN, DBROWN, 5)                       # neck
    rrect(c, -26, -425, 52, 40, 8); fillstroke(c, DBROWN, INK, 4)                          # head
    for y in (-418, -400):
        for x in (-34, 34): c.arc(x, y + 8, 7, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 3)
    c.arc(0, -85, 82, 0, 2 * math.pi); fillstroke(c, (0.85, 0.60, 0.30), DBROWN, 6)        # rim
    c.arc(0, -85, 66, 0, 2 * math.pi); fillstroke(c, (0.97, 0.94, 0.85), (0.70, 0.55, 0.35), 3)
    c.rectangle(-22, -70, 44, 8); fillstroke(c, DBROWN, INK, 2)                            # bridge
    snapped = st.state == "snap"
    for i, x in enumerate((-9, 0, 9)):
        if snapped and i == 1:
            k = ease_out(st.since / 0.3)
            c.move_to(x, -62); c.curve_to(x + 10, -90, x + 22 * k, -110, x + 30 * k, -95 - 25 * k); stroke(c, RED, 6)
            c.move_to(x, -390); c.curve_to(x - 10, -360, x - 22 * k, -340, x - 30 * k, -355 + 25 * k); stroke(c, RED, 6)
            if st.since < 0.5:
                a = 1 - st.since / 0.5
                for ang in range(0, 360, 45):
                    r = math.radians(ang); c.move_to(x + 20 * math.cos(r), -230 + 20 * math.sin(r))
                    c.line_to(x + (20 + 40 * k) * math.cos(r), -230 + (20 + 40 * k) * math.sin(r))
                    c.set_source_rgba(*RED, a); c.set_line_width(6); c.stroke()
        else:
            c.move_to(x, -62); c.line_to(x, -390); stroke(c, (0.45, 0.45, 0.50), 4)


@prop("arm", (-180, -345, 120, 0), "ground",
      "bent cartoon arm lying on the floor: blue t-shirt sleeve on the left, elbow bottom right, open hand waving up top, with the yellow ulnar nerve running past the elbow. state 'zap' = the nerve flashes and sparks fly off the elbow (funny bone)")
def arm(c, st):
    zap = st.state == "zap"
    c.save(); c.translate(0, -120)
    rrect(c, -175, 20, 230, 80, 40); fillstroke(c, PEACH, DPEACH, 6)                  # upper arm
    rrect(c, 0, -110, 80, 210, 40); fillstroke(c, PEACH, DPEACH, 6)                   # forearm
    c.arc(40, 60, 42, 0, 2 * math.pi); c.set_source_rgb(*PEACH); c.fill()             # elbow joint
    c.save(); c.translate(40, -120); c.rotate(math.sin(st.t * 3) * 0.08)              # open hand, waving
    for fx, top, a in ((-33, -95, 0.25), (-11, -115, 0.07), (11, -118, -0.03), (33, -100, -0.18)):
        c.save(); c.translate(fx, -10); c.rotate(-a); rrect(c, -10, top + 10, 20, -top, 10); fillstroke(c, PEACH, DPEACH, 5); c.restore()
    c.save(); c.translate(-48, 10); c.rotate(-0.9); rrect(c, -10, -60, 20, 62, 10); fillstroke(c, PEACH, DPEACH, 5); c.restore()
    rrect(c, -45, -30, 90, 75, 28); fillstroke(c, PEACH, DPEACH, 5)                     # palm
    c.restore()
    rrect(c, -180, 12, 70, 96, 14); fillstroke(c, BLUE, NAVY, 6)                       # t-shirt sleeve
    glow = 0.5 + 0.5 * math.sin(st.since * 25) if zap else 0
    ncol = (1.0, 0.85 + 0.15 * glow, 0.20 + 0.6 * glow) if zap else (0.95, 0.75, 0.15)
    c.move_to(-105, 75); c.line_to(20, 75); c.curve_to(55, 75, 62, 55, 58, 20); c.line_to(55, -95)
    stroke(c, ncol, 11 if zap else 8)
    if zap:
        k = ease_out(clamp(st.since / 0.25))
        for ang in (-20, 20, 60, 100):
            r = math.radians(ang); x0, y0 = 80 + 30 * math.cos(r), 70 + 30 * math.sin(r)
            x1, y1 = 80 + (30 + 35 * k) * math.cos(r), 70 + (30 + 35 * k) * math.sin(r)
            mx, my = (x0 + x1) / 2 + 8 * math.sin(r), (y0 + y1) / 2 - 8 * math.cos(r)
            c.move_to(x0, y0); c.line_to(mx, my); c.line_to(x1, y1); stroke(c, YELLOW, 7)
    c.restore()


@prop("eye", (-115, -110, 205, 110), "center",
      "cartoon eyeball, side view, looking left, with the optic nerve cable leaving the back. args.spot true = a red ring pulses where the nerve leaves (the blind spot)")
def eye(c, st):
    c.move_to(80, -18); c.curve_to(130, -25, 160, 10, 200, 5); c.line_to(200, 35); c.curve_to(160, 40, 130, 25, 80, 22); c.close_path()
    fillstroke(c, (0.98, 0.84, 0.55), (0.70, 0.50, 0.20), 5)                          # optic nerve
    c.arc(0, 0, 100, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 6)
    look = math.sin(st.t * 1.2) * 6
    ellipse(c, -72, look, 22, 46); fillstroke(c, BLUE, NAVY, 5)                         # iris (side view)
    ellipse(c, -84, look, 9, 22); c.set_source_rgb(*INK); c.fill()
    c.move_to(40, -60); c.curve_to(55, -40, 60, -20, 58, 0); stroke(c, (0.90, 0.55, 0.55), 3)
    c.move_to(30, 70); c.curve_to(48, 55, 55, 40, 58, 22); stroke(c, (0.90, 0.55, 0.55), 3)
    if st.args.get("spot"):
        ph = (st.t * 1.2) % 1
        c.arc(88, 2, 18 + 10 * ph, 0, 2 * math.pi); c.set_source_rgba(*RED, 1 - ph); c.set_line_width(6); c.stroke()
        c.arc(88, 2, 16, 0, 2 * math.pi); c.set_source_rgb(*RED); c.set_line_width(6); c.stroke()


@prop("moon", (-95, -95, 95, 95), "center", "full moon with craters and a soft glow (night, size comparisons)")
def moon(c, st):
    g = 0.5 + 0.5 * math.sin(st.t * 2)
    c.arc(0, 0, 90, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.95, 0.70, 0.25 + 0.15 * g); c.fill()
    c.arc(0, 0, 76, 0, 2 * math.pi); fillstroke(c, (0.98, 0.94, 0.78), (0.55, 0.50, 0.35), 6)
    for x, y, r in ((-25, -20, 16), (22, 18, 12), (28, -30, 9), (-20, 32, 8)):
        c.arc(x, y, r, 0, 2 * math.pi); fillstroke(c, (0.90, 0.85, 0.66), (0.70, 0.65, 0.48), 3)


@prop("shoe", (-215, -170, 215, 0), "ground",
      "big sneaker, side view, toe pointing right. state 'grow' = it swells up to about 1.25x (growth spurt, feet growing first)")
def shoe(c, st):
    k = 1 + 0.25 * ease_out(clamp(st.since / 0.6)) if st.state == "grow" else 1.0
    c.save(); c.scale(k, k)
    c.move_to(-165, -25); c.line_to(-165, -110); c.curve_to(-160, -128, -130, -132, -110, -120)
    c.curve_to(-80, -100, -40, -95, 0, -85); c.curve_to(60, -75, 150, -70, 165, -40)
    c.curve_to(172, -30, 170, -25, 165, -25); c.close_path(); fillstroke(c, RED, (0.45, 0.08, 0.08), 6)   # upper
    rrect(c, -170, -28, 342, 28, 12); fillstroke(c, WHITE, INK, 6)                      # sole
    for i in range(4):                                                                  # laces
        x = -70 + i * 24; c.move_to(x - 10, -100 + i * 3); c.line_to(x + 12, -86 + i * 3); stroke(c, WHITE, 6)
    for y in (-62, -46): c.move_to(-150, y); c.line_to(-10, y + 6); stroke(c, WHITE, 6)   # two plain stripes
    c.restore()


@prop("treasure_map", (-230, -250, 230, 165), "center",
      "old parchment treasure map: dotted trail to a big red X marked G (the G spot as a 'spot' people hunt for). args.title = big red banner text above the map (visible from frame 0). "
      "state 'zone' = the X fades and a big pulsing dashed circle (a whole zone, not one spot) grows in its place")
def treasure_map(c, st):
    paper, edge = (0.96, 0.89, 0.70), (0.62, 0.46, 0.24)
    c.move_to(-225, -150); c.line_to(-120, -160); c.line_to(0, -148); c.line_to(120, -162); c.line_to(225, -150)
    c.line_to(218, 0); c.line_to(226, 155); c.line_to(100, 162); c.line_to(-20, 150); c.line_to(-140, 162)
    c.line_to(-226, 152); c.line_to(-218, 0); c.close_path(); fillstroke(c, paper, DBROWN, 6)
    for x in (-75, 75):                                                                   # fold lines
        c.move_to(x, -155); c.line_to(x, 158); c.set_source_rgba(*edge, 0.35); c.set_line_width(3); c.stroke()
    c.move_to(-170, -105); c.curve_to(-130, -135, -95, -95, -120, -60); c.curve_to(-145, -25, -110, 10, -150, 30)
    stroke(c, (0.40, 0.65, 0.85), 8)                                                      # river
    for tx, ty in ((-150, 95), (-110, 115), (-170, 125)):                                 # little trees
        c.move_to(tx, ty - 34); c.line_to(tx + 18, ty); c.line_to(tx - 18, ty); c.close_path(); fillstroke(c, GREEN, DGREEN, 4)
    c.set_dash([4, 16]); c.set_line_cap(1)                                                # dotted trail
    c.move_to(-90, 125); c.curve_to(-20, 120, -60, 20, 10, 10); c.curve_to(60, 2, 40, -60, 85, -55)
    c.set_source_rgb(*DBROWN); c.set_line_width(9); c.stroke(); c.set_dash([]); c.set_line_cap(0)
    cx, cy = 120, -50
    zone = st.state == "zone"
    k = ease_out(clamp(st.since / 0.6)) if zone else 0.0
    if zone:
        r = 40 + 55 * k + 4 * math.sin(st.t * 4)
        c.arc(cx - 20, cy + 30, r, 0, 2 * math.pi); c.set_source_rgba(*RED, 0.18 * k); c.fill()
        c.set_dash([18, 12]); c.arc(cx - 20, cy + 30, r, 0, 2 * math.pi); c.set_source_rgba(*RED, k); c.set_line_width(7); c.stroke(); c.set_dash([])
    a = 1 - k
    if a > 0.01:
        c.move_to(cx - 32, cy - 32); c.line_to(cx + 32, cy + 32); c.move_to(cx + 32, cy - 32); c.line_to(cx - 32, cy + 32)
        c.set_source_rgba(*RED, a); c.set_line_width(14); c.set_line_cap(1); c.stroke(); c.set_line_cap(0)
        text(c, "G", cx + 62, cy - 30, 60, RED)
    if st.args.get("title"):                                                              # banner above the map
        t = st.args["title"]; size = 84
        while size > 40 and text_w(c, t, size) > 400: size -= 2
        rrect(c, -215, -248, 430, size + 34, 18); fillstroke(c, WHITE, RED, 8)
        text(c, t, 0, -248 + size / 2 + 17 + size * 0.36, size, RED)
    c.arc(175, 110, 34, 0, 2 * math.pi); fillstroke(c, paper, DBROWN, 4)                  # compass
    c.move_to(175, 82); c.line_to(185, 110); c.line_to(175, 138); c.line_to(165, 110); c.close_path(); c.set_source_rgb(*RED); c.fill()


@prop("dumbbell", (-175, -125, 175, 0), "ground",
      "heavy cartoon dumbbell lying on the floor (workout, effort, muscles). state 'lift' = it heaves up and down with sweat drops flying")
def dumbbell(c, st):
    lift = st.state == "lift"
    y = -abs(math.sin(st.since * 3.2)) * 55 if lift else 0
    c.save(); c.translate(0, y)
    if lift and y < -5: c.rotate(math.sin(st.since * 6.4) * 0.05)
    rrect(c, -110, -72, 220, 24, 10); fillstroke(c, GREY, INK, 5)                      # bar
    for sx in (-1, 1):
        rrect(c, sx * 150 - 25, -122, 50, 124, 14); fillstroke(c, (0.25, 0.25, 0.28), INK, 6)   # outer plate
        rrect(c, sx * 108 - 18, -108, 36, 96, 12); fillstroke(c, (0.38, 0.38, 0.42), INK, 5)    # inner plate
    c.restore()
    if lift:
        for i in range(3):
            ph = (st.since * 1.4 + i / 3) % 1
            sx = (-1 if i % 2 else 1) * (120 + ph * 90); sy = -150 - ph * 70 + y
            c.save(); c.translate(sx, sy); c.scale(0.7, 0.7)
            c.move_to(0, -26); c.curve_to(18, -2, 16, 18, 0, 18); c.curve_to(-16, 18, -18, -2, 0, -26)
            c.set_source_rgba(0.40, 0.70, 0.95, 1 - ph); c.fill(); c.restore()


@prop("plunger", (-80, -330, 80, 0), "ground",
      "red rubber sink plunger standing on the floor (suction). state 'suck' = it squashes down and pops back up, with a little POP line")
def plunger(c, st):
    sq = 0.0
    if st.state == "suck":
        ph = (st.since * 1.6) % 1
        sq = math.sin(ph * math.pi) ** 2
    cup_h = 95 * (1 - 0.35 * sq); cup_w = 70 * (1 + 0.25 * sq)
    c.rectangle(-11, -330 + 60 * sq, 22, 330 - cup_h - 60 * sq); fillstroke(c, (0.85, 0.65, 0.40), DBROWN, 5)   # handle
    c.move_to(-cup_w, 0); c.curve_to(-cup_w, -cup_h * 1.1, cup_w, -cup_h * 1.1, cup_w, 0); c.close_path()
    fillstroke(c, RED, (0.45, 0.08, 0.08), 6)                                                          # rubber cup
    c.move_to(-cup_w * 0.55, -cup_h * 0.55); c.curve_to(-cup_w * 0.3, -cup_h * 0.8, 0, -cup_h * 0.85, cup_w * 0.2, -cup_h * 0.8)
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(6); c.stroke()                                    # shine
    if st.state == "suck" and sq < 0.25 and ((st.since * 1.6) % 1) < 0.15:
        for ang in (-150, -110, -70, -30):
            r = math.radians(ang); c.move_to(110 * math.cos(r), -60 + 110 * math.sin(r))
            c.line_to(140 * math.cos(r), -60 + 140 * math.sin(r)); stroke(c, INK, 5)


@prop("clicker", (-110, -150, 110, 110), "center",
      "silver golf tally counter (a hand clicker for counting). args.count = number in the window; args.count_to = counts up to it. "
      "state 'click' = the top button keeps pressing")
def clicker(c, st):
    a = st.args
    press = 0.0
    if st.state == "click": press = max(0.0, math.sin(st.since * 9)) * 14
    rrect(c, -26, -150 + press, 52, 60, 12); fillstroke(c, (0.75, 0.75, 0.78), INK, 6)          # button
    c.arc(0, 10, 105, 0, 2 * math.pi); fillstroke(c, (0.82, 0.83, 0.86), INK, 8)               # body
    c.arc(0, 10, 82, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(8); c.stroke()
    rrect(c, -72, -22, 144, 64, 10); fillstroke(c, WHITE, INK, 6)                              # window
    if "count_to" in a: n = int(round(a["count_to"] * ease_out(clamp(st.age / 1.4))))
    else: n = int(a.get("count", 0))
    text(c, f"{n:04d}", 0, 26, 50, INK)
    c.arc(70, 85, 14, 0, 2 * math.pi); fillstroke(c, (0.75, 0.75, 0.78), INK, 4)               # reset knob


@prop("racket", (-110, -230, 110, 230), "center",
      "sports racket standing up, head on top. args.kind 'tennis' (round head, strings, yellow ball) or 'badminton' "
      "(small oval head, thin shaft, white shuttlecock). Gently bobs")
def racket(c, st):
    bad = st.args.get("kind", "tennis") == "badminton"
    bob = math.sin(st.t * 2.2) * 4
    c.save(); c.translate(0, bob)
    hw, hh, hy = (62, 82, -120) if bad else (92, 110, -105)
    c.rectangle(-8 if bad else -12, hy + hh - 6, 16 if bad else 24, 156 - (hy + hh))
    fillstroke(c, GREY if bad else (0.30, 0.30, 0.34), INK, 5)                                     # shaft
    rrect(c, -22, 150, 44, 75, 10); fillstroke(c, RED if bad else BLUE, INK, 5)                   # grip
    ellipse(c, 0, hy, hw, hh); fillstroke(c, (1, 1, 1) if bad else (0.95, 0.95, 0.90), INK, 8)    # head
    c.save(); ellipse(c, 0, hy, hw - 6, hh - 6); c.clip()
    step = 16 if bad else 22
    for k in range(-6, 7):
        c.move_to(k * step, hy - hh); c.line_to(k * step, hy + hh)
        c.move_to(-hw, hy + k * step); c.line_to(hw, hy + k * step)
    c.set_source_rgba(*INK, 0.35); c.set_line_width(2.5); c.stroke(); c.restore()
    ellipse(c, 0, hy, hw, hh); stroke(c, INK if bad else (0.85, 0.20, 0.20), 9)                   # frame
    if bad:                                                                                        # shuttlecock
        c.move_to(70, -205); c.line_to(110, -230); c.line_to(110, -170); c.close_path(); fillstroke(c, WHITE, INK, 4)
        c.arc(70, -200, 12, 0, 2 * math.pi); fillstroke(c, RED, INK, 4)
    else:                                                                                          # tennis ball
        c.arc(75, 60, 28, 0, 2 * math.pi); fillstroke(c, (0.85, 0.92, 0.20), INK, 5)
        c.move_to(51, 45); c.curve_to(70, 60, 70, 65, 53, 80); stroke(c, WHITE, 4)
    c.restore()


@prop("microscope", (-120, -300, 120, 0), "ground",
      "lab microscope standing on the floor, eyepiece on top, a slide on the stage (science, measuring, research). "
      "state 'look' = a little light flashes on the stage")
def microscope(c, st):
    rrect(c, -115, -40, 230, 40, 10); fillstroke(c, (0.30, 0.30, 0.34), INK, 6)                  # base
    c.move_to(30, -40); c.curve_to(110, -120, 110, -200, 40, -240); c.set_line_width(34)
    c.set_source_rgb(*INK); c.stroke_preserve(); c.set_line_width(24); c.set_source_rgb(0.45, 0.45, 0.50); c.stroke()  # arm
    c.save(); c.translate(-10, -170); c.rotate(-0.45)
    rrect(c, -24, -120, 48, 150, 10); fillstroke(c, WHITE, INK, 6)                                # tube
    rrect(c, -30, -145, 60, 30, 8); fillstroke(c, (0.30, 0.30, 0.34), INK, 5)                     # eyepiece
    rrect(c, -14, 30, 28, 30, 6); fillstroke(c, (0.30, 0.30, 0.34), INK, 5)                       # lens
    c.restore()
    rrect(c, -95, -110, 160, 18, 6); fillstroke(c, (0.30, 0.30, 0.34), INK, 5)                    # stage
    rrect(c, -70, -122, 90, 12, 3); fillstroke(c, (0.75, 0.90, 0.95), INK, 3)                     # slide
    c.arc(-25, -116, 7, 0, 2 * math.pi); c.set_source_rgb(*PINK); c.fill()
    if st.state == "look" and (st.since * 2) % 1 < 0.5:
        c.arc(-25, -116, 26, 0, 2 * math.pi); c.set_source_rgba(1, 0.95, 0.5, 0.6); c.fill()


@prop("seesaw", (-260, -190, 260, 0), "ground",
      "playground seesaw with a labelled weight on each end (balance of two things, hormones). args.left / args.right = "
      "short labels (default 'T' and 'E'), args.lcolor / args.rcolor. args.tilt -1..1 (+ = right end down); "
      "state 'wobble' = it rocks back and forth")
def seesaw(c, st):
    a = st.args
    tilt = float(a.get("tilt", 0))
    if st.state == "wobble": tilt = math.sin(st.since * 3.2) * 0.9
    ang = tilt * 0.22
    c.move_to(-50, 0); c.line_to(0, -80); c.line_to(50, 0); c.close_path(); fillstroke(c, YELLOW, INK, 6)  # pivot
    c.save(); c.translate(0, -88); c.rotate(ang)
    rrect(c, -250, -12, 500, 24, 10); fillstroke(c, BROWN, DBROWN, 6)                              # plank
    for sx, lab, cl in ((-1, a.get("left", "T"), col(a.get("lcolor", "blue"))), (1, a.get("right", "E"), col(a.get("rcolor", "pink")))):
        rrect(c, sx * 190 - 55, -100, 110, 88, 14); fillstroke(c, cl, INK, 6)
        size = 52
        while size > 22 and text_w(c, lab, size) > 96: size -= 2
        text(c, lab, sx * 190, -56 + size * 0.36, size, WHITE)
    c.restore()


@prop("bone_cell", (-110, -125, 110, 100), "center",
      "round cartoon bone cell with a face. args.role 'eat' (purple osteoclast with a chomping mouth) or 'build' "
      "(orange osteoblast in a yellow hard hat holding a little white brick). Bounces gently")
def bone_cell(c, st):
    eat = st.args.get("role", "eat") == "eat"
    by = math.sin(st.t * 3 + (0 if eat else 1.5)) * 6
    c.save(); c.translate(0, by)
    body = PURPLE if eat else (0.98, 0.60, 0.25)
    c.arc(0, 10, 90, 0, 2 * math.pi); fillstroke(c, body, INK, 7)
    for ex in (-32, 32):
        c.arc(ex, -15, 14, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 4)
        c.arc(ex + 3, -13, 6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    if eat:
        op = abs(math.sin(st.t * 7)) * 30 + 6
        c.move_to(-40, 35); c.curve_to(-20, 35 + op, 20, 35 + op, 40, 35); c.close_path(); fillstroke(c, (0.35, 0.05, 0.12), INK, 5)
        for tx in (-24, 0, 24):
            c.move_to(tx - 8, 36); c.line_to(tx, 36 + min(op, 14)); c.line_to(tx + 8, 36); c.close_path(); fillstroke(c, WHITE, INK, 2)
    else:
        c.move_to(-28, 38); c.curve_to(-12, 55, 12, 55, 28, 38); stroke(c, INK, 6)
        c.move_to(-80, -50); c.curve_to(-75, -125, 75, -125, 80, -50); c.close_path(); fillstroke(c, YELLOW, INK, 6)   # hard hat
        rrect(c, -95, -58, 190, 18, 8); fillstroke(c, YELLOW, INK, 5)
        rrect(c, 55, 40, 50, 32, 4); fillstroke(c, WHITE, INK, 5)                                    # brick
    c.restore()


@prop("seal_animal", (-170, -190, 170, 0), "ground",
      "cute grey cartoon seal (the animal) sitting on the floor, flippers out, ball balanced on its nose. Pun prop: 'it is not a seal'")
def seal_animal(c, st):
    bob = math.sin(st.t * 3) * 4
    c.save(); c.translate(0, bob * 0.3)
    c.move_to(-160, 0); c.curve_to(-170, -40, -120, -70, -60, -70); c.curve_to(-10, -70, 10, -120, 40, -140)
    c.curve_to(80, -165, 130, -140, 125, -105); c.curve_to(120, -70, 90, -50, 80, -20); c.curve_to(70, 0, 20, 0, -160, 0)
    c.close_path(); fillstroke(c, (0.62, 0.66, 0.72), INK, 7)                                  # body
    c.move_to(-40, -10); c.curve_to(-60, 20, -10, 25, 0, -5); fillstroke(c, (0.52, 0.56, 0.62), INK, 5)  # flipper
    c.move_to(-150, -10); c.curve_to(-185, -30, -185, 10, -160, 0); fillstroke(c, (0.52, 0.56, 0.62), INK, 5)  # tail
    c.arc(95, -125, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()                       # eye
    c.arc(124, -110, 9, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()                      # nose
    for sgn in (-1, 1):
        c.move_to(118, -104 + sgn * 4); c.line_to(150, -100 + sgn * 14); stroke(c, INK, 3)     # whiskers
    c.restore()
    c.arc(132, -150 + bob, 26, 0, 2 * math.pi); fillstroke(c, RED, INK, 5)                     # ball
    c.move_to(112, -158 + bob); c.curve_to(125, -172 + bob, 145, -170 + bob, 155, -160 + bob); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6); c.stroke()


@prop("elastic_band", (-190, -110, 190, 110), "center",
      "orange rubber band loop (stretchy, flexible). state 'stretch' = it stretches wide and springs back, over and over; state 'snap' = it tears into two curled ends with a red pop")
def elastic_band(c, st):
    k = 0.0
    if st.state == "snap":                                                                 # torn: two curled ends + pop lines
        a = clamp(st.since / 0.25)
        for sgn in (-1, 1):
            c.save(); c.translate(sgn * (60 + 40 * a), 0)
            c.arc(0, 0, 70, math.radians(100 if sgn < 0 else -80), math.radians(260 if sgn < 0 else 80))
            c.set_source_rgb(*INK); c.set_line_width(30); c.stroke()
            c.arc(0, 0, 70, math.radians(100 if sgn < 0 else -80), math.radians(260 if sgn < 0 else 80))
            c.set_source_rgb(0.95, 0.55, 0.20); c.set_line_width(20); c.stroke(); c.restore()
        if st.since < 0.6:
            for ang in range(0, 360, 45):
                r = math.radians(ang); c.move_to(40 * math.cos(r), 40 * math.sin(r))
                c.line_to(75 * math.cos(r), 75 * math.sin(r)); stroke(c, RED, 7)
        return
    if st.state == "stretch": k = (math.sin(st.since * 3.5 - math.pi / 2) + 1) / 2
    rx = 110 + 70 * k; ry = 80 - 30 * k
    c.save(); c.scale(rx / 100, ry / 100); c.arc(0, 0, 100, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(30); c.stroke()
    c.save(); c.scale(rx / 100, ry / 100); c.arc(0, 0, 100, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.95, 0.55, 0.20); c.set_line_width(20); c.stroke()


@prop("bouncy_balls", (-150, -230, 150, 0), "ground",
      "two shiny blue rubber bouncy balls (toy balls) bouncing on the floor, taking turns. args.color = 'blue' (default) or 'grey'")
def bouncy_balls(c, st):
    col = (0.30, 0.55, 0.95) if st.args.get("color", "blue") == "blue" else (0.70, 0.70, 0.72)
    dark = tuple(x * 0.6 for x in col)
    for i, x in enumerate((-70, 70)):
        ph = (st.t * 1.6 + i * 0.5) % 1
        h = 120 * (1 - (2 * ph - 1) ** 2)
        squash = max(0.0, 1 - h / 12) * 0.18
        r = 62
        c.save(); c.translate(x, -r * (1 - squash) - h); c.scale(1 + squash, 1 - squash)
        c.arc(0, 0, r, 0, 2 * math.pi); fillstroke(c, col, INK, 7)
        c.arc(0, 0, r - 4, math.radians(200), math.radians(250)); c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(9); c.stroke()
        c.move_to(-r + 8, 6); c.curve_to(-20, 30, 20, 30, r - 8, 6); c.set_source_rgb(*dark); c.set_line_width(5); c.stroke()
        c.restore()
        c.save(); c.translate(x, 2); c.scale(1, 0.2); c.arc(0, 0, 50 - h * 0.2, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0, 0, 0, 0.12); c.fill()


@prop("clown_shoe", (-200, -150, 200, 0), "ground",
      "giant red cartoon clown shoe lying on the floor, big round toe, yellow laces (silly 'big shoe'). args.color = 'red' (default) or 'blue'")
def clown_shoe(c, st):
    col = RED if st.args.get("color", "red") == "red" else (0.30, 0.55, 0.95)
    dark = tuple(x * 0.6 for x in col)
    c.move_to(-190, 0); c.line_to(-190, -95); c.curve_to(-190, -140, -110, -145, -80, -110)
    c.curve_to(-40, -120, 40, -150, 120, -135); c.curve_to(205, -120, 215, -10, 170, 0); c.close_path()
    fillstroke(c, col, INK, 8)                                                                 # shoe body
    c.move_to(-120, -112); c.curve_to(-140, -175, -60, -175, -70, -112); fillstroke(c, (0.98, 0.95, 0.88), INK, 6)  # sock
    for i in range(3):
        x = -55 + i * 32
        c.move_to(x, -110 - i * 4); c.line_to(x + 30, -88 - i * 4); stroke(c, YELLOW, 8)
        c.move_to(x + 30, -110 - i * 4); c.line_to(x, -88 - i * 4); stroke(c, YELLOW, 8)       # laces
    c.move_to(110, -112); c.curve_to(150, -112, 175, -90, 170, -60); c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(10); c.stroke()
    c.rectangle(-190, -14, 375, 14); c.set_source_rgb(*dark); c.fill()                        # sole


@prop("cartoon_bone", (-170, -60, 170, 60), "center",
      "classic white cartoon bone (dog-bone shape). state 'fade' = it fades away (something lost)")
def cartoon_bone(c, st):
    a = 1.0 - (clamp(st.since / 1.0) if st.state == "fade" else 0.0)
    if a <= 0.01: return
    c.push_group()
    for sx in (-1, 1):
        for sy in (-1, 1):
            c.arc(sx * 135, sy * 28, 38, 0, 2 * math.pi); fillstroke(c, (0.98, 0.96, 0.90), INK, 7)
    c.rectangle(-140, -30, 280, 60); c.set_source_rgb(0.98, 0.96, 0.90); c.fill()
    c.move_to(-120, -30); c.line_to(120, -30); c.move_to(-120, 30); c.line_to(120, 30); stroke(c, INK, 7)
    c.pop_group_to_source(); c.paint_with_alpha(a)


@prop("walrus", (-210, -260, 210, 0), "ground",
      "big brown cartoon walrus sitting on the floor with white tusks and whiskers, looking smug")
def walrus(c, st):
    body, dark = (0.62, 0.44, 0.32), (0.45, 0.30, 0.20)
    c.move_to(-200, 0); c.curve_to(-210, -90, -150, -170, -60, -190); c.curve_to(20, -205, 90, -170, 110, -120)
    c.curve_to(150, -100, 200, -60, 200, 0); c.close_path(); fillstroke(c, body, INK, 8)
    c.arc(40, -195, 68, 0, 2 * math.pi); fillstroke(c, body, INK, 8)                           # head
    for sx in (-1, 1):
        c.arc(40 + sx * 26, -165, 30, 0, 2 * math.pi); fillstroke(c, (0.75, 0.58, 0.45), INK, 5)  # muzzle
        c.move_to(40 + sx * 18, -150); c.curve_to(40 + sx * 22, -100, 40 + sx * 16, -80, 40 + sx * 10, -70)
        c.line_to(40 + sx * 2, -85); c.curve_to(40 + sx * 6, -110, 40 + sx * 6, -135, 40 + sx * 6, -150)
        fillstroke(c, (0.99, 0.98, 0.94), INK, 5)                                               # tusks
    for sx in (-1, 1):
        c.arc(40 + sx * 26, -222, 8, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()         # eyes
        c.move_to(40 + sx * 18, -232); c.line_to(40 + sx * 36, -236); stroke(c, INK, 5)        # smug brows
    c.move_to(-120, -10); c.curve_to(-140, 20, -60, 20, -70, -10); fillstroke(c, dark, INK, 5)  # flipper


# ------------------------------------------------------------------ Dec 11 2026 run: awards, screens
@prop("trophy", (-120, -300, 120, 0), "ground",
      "gold trophy cup on a dark base, with a little sparkle (prize, award). args.label = short text on the base")
def trophy(c, st):
    gold, dgold = (0.98, 0.76, 0.20), (0.62, 0.42, 0.06)
    rrect(c, -100, -70, 200, 70, 10); fillstroke(c, (0.30, 0.22, 0.16), INK, 7)                  # base
    lab = st.args.get("label")
    if lab: text(c, lab, 0, -24, 30, WHITE)
    c.rectangle(-26, -130, 52, 60); fillstroke(c, gold, INK, 7)                                   # stem
    for sx in (-1, 1):                                                                            # handles
        c.move_to(sx * 70, -250); c.curve_to(sx * 125, -250, sx * 125, -170, sx * 55, -160); stroke(c, INK, 18)
        c.move_to(sx * 70, -250); c.curve_to(sx * 125, -250, sx * 125, -170, sx * 55, -160); stroke(c, gold, 8)
    c.move_to(-90, -290); c.line_to(90, -290); c.curve_to(90, -180, 40, -130, 0, -130)
    c.curve_to(-40, -130, -90, -180, -90, -290); c.close_path(); fillstroke(c, gold, INK, 7)      # cup
    c.move_to(-55, -270); c.curve_to(-55, -220, -40, -185, -20, -165); stroke(c, (1, 0.93, 0.6), 8)  # shine
    tw = 0.5 + 0.5 * math.sin(st.t * 5)
    c.save(); c.translate(70, -280); c.scale(0.6 + 0.4 * tw, 0.6 + 0.4 * tw)
    for a in range(4):
        c.save(); c.rotate(a * math.pi / 2); c.move_to(0, 0); c.line_to(0, -26); c.restore()
    stroke(c, (1, 0.95, 0.7), 6); c.restore()


@prop("tv", (-170, -290, 170, 0), "ground",
      "old cartoon TV on little legs, with rabbit-ear antenna and a flickering blue screen (watching TV, the couch)")
def tv(c, st):
    for sx in (-1, 1):
        c.move_to(sx * 100, -40); c.line_to(sx * 120, 0); stroke(c, INK, 10)                      # legs
        c.move_to(0, -235); c.line_to(sx * 70, -290); stroke(c, INK, 6)                           # antenna
    rrect(c, -165, -240, 330, 205, 26); fillstroke(c, (0.55, 0.36, 0.20), INK, 8)                 # cabinet
    fl = 0.85 + 0.15 * math.sin(st.t * 9) * math.sin(st.t * 3.1)
    rrect(c, -140, -215, 220, 155, 20); fillstroke(c, (0.35 * fl, 0.62 * fl, 0.92 * fl), INK, 6)  # screen
    c.move_to(-110, -190); c.line_to(-70, -190); stroke(c, (0.85, 0.93, 1), 6)                     # glare
    for y in (-180, -130):
        c.arc(122, y, 14, 0, 2 * math.pi); fillstroke(c, (0.9, 0.85, 0.7), INK, 5)               # knobs


@prop("countdown", (-150, -150, 150, 150), "center",
      "3-2-1 countdown timer: a ring that drains while big digits tick 3, 2, 1, then a red '?' (for 'comment your guess' moments). args.secs = 3 (default)")
def countdown(c, st):
    """Ticks 3-2-1 so it hits zero right as the scene ends (the reveal), so the silent guess pause never looks frozen."""
    secs = st.args.get("secs", 3); t = st.age
    end = getattr(st, "scene_end", None)
    left = max(0.0, (end - 0.25 - st.t) if end is not None else secs - t)
    c.arc(0, 0, 135, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 8)
    if left > secs:                                   # still talking: full ring, gentle pulse, waiting to start
        c.set_line_width(22); c.set_source_rgb(*RED); c.arc(0, 0, 112, 0, 2 * math.pi); c.stroke()
        p = 1 + 0.05 * math.sin(st.t * 6)
        c.save(); c.scale(p, p); text(c, str(secs), 0, 42, 130, INK); c.restore()
    elif left > 0:
        c.set_line_width(22); c.set_source_rgb(*RED)
        c.arc(0, 0, 112, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (left / secs)); c.stroke()
        n = int(math.ceil(left)); frac = n - left
        pop = 1 + 0.25 * max(0.0, 1 - frac * 5)
        c.save(); c.scale(pop, pop); text(c, str(n), 0, 42, 130, INK); c.restore()
    else:
        k = ease_out(clamp((0.25 - ((end - st.t) if end is not None else 0)) / 0.25)) if end is not None else ease_out(clamp((t - secs) / 0.3))
        c.save(); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k); text(c, "?", 0, 45, 140, RED); c.restore()


# ------------------------------------------------------------------ Dec 13 2026 run: gum, winter hat, cow
@prop("gum_pack", (-150, -170, 150, 0), "ground",
      "pack of chewing gum standing up, one pink stick poking out of the top (gum, chewing, swallowing gum myths). state 'chew' = a pink bubble blows and pops on repeat above it")
def gum_pack(c, st):
    rrect(c, -55, -170, 50, 90, 8); fillstroke(c, (0.99, 0.75, 0.82), INK, 6)                   # pink stick
    c.move_to(-45, -150); c.line_to(-15, -150); stroke(c, WHITE, 5)
    rrect(c, -140, -120, 280, 120, 16); fillstroke(c, (0.30, 0.72, 0.62), INK, 8)              # pack
    rrect(c, -120, -95, 240, 70, 12); fillstroke(c, WHITE, INK, 5)                             # label
    text(c, "GUM", 0, -42, 46, (0.95, 0.40, 0.58))
    if st.state == "chew":
        ph = (st.since % 2.0) / 2.0
        if ph < 0.8:
            r = 20 + 70 * ease_out(ph / 0.8)
            c.arc(90, -200 - r, r, 0, 2 * math.pi); fillstroke(c, (0.99, 0.62, 0.75), INK, 6)
            c.arc(90 - r * 0.4, -200 - r * 1.4, r * 0.18, 0, 2 * math.pi); c.set_source_rgb(1, 0.9, 0.94); c.fill()
        else:
            k = (ph - 0.8) / 0.2
            for a in range(6):
                ang = a * math.pi / 3
                c.move_to(90 + math.cos(ang) * (50 + 40 * k), -290 + math.sin(ang) * (50 + 40 * k))
                c.line_to(90 + math.cos(ang) * (70 + 50 * k), -290 + math.sin(ang) * (70 + 50 * k))
            stroke(c, (0.99, 0.62, 0.75), 8)


@prop("beanie", (-130, -190, 130, 0), "ground",
      "red knitted winter hat (beanie) with a white folded brim and a bobble on top, sitting on the floor (cold, winter, keeping warm). Bobble wobbles")
def beanie(c, st):
    red, dred = (0.86, 0.22, 0.20), (0.62, 0.12, 0.12)
    c.move_to(-110, -45); c.curve_to(-110, -150, 110, -150, 110, -45); c.close_path(); fillstroke(c, red, INK, 8)
    for x in (-60, -20, 20, 60):                                                                # knit ribs
        c.move_to(x, -55); c.curve_to(x * 0.9, -90, x * 0.6, -120, x * 0.4, -130); stroke(c, dred, 5)
    rrect(c, -125, -55, 250, 55, 18); fillstroke(c, (0.98, 0.96, 0.92), INK, 8)                 # brim
    for x in range(-100, 101, 25):
        c.move_to(x, -45); c.line_to(x, -10); stroke(c, (0.85, 0.82, 0.78), 4)
    wob = 6 * math.sin(st.t * 4)
    c.arc(wob, -160, 30, 0, 2 * math.pi); fillstroke(c, (0.98, 0.96, 0.92), INK, 7)            # bobble


@prop("cow", (-250, -315, 215, 0), "ground",
      "friendly black and white cartoon cow standing side-on, facing left, with a pink nose and a bell (farm animals, livestock studies). Tail swishes")
def cow(c, st):
    wht, pnk = (0.99, 0.98, 0.95), (0.96, 0.66, 0.70)
    for x in (-120, -70, 80, 130):                                                              # legs
        c.rectangle(x - 15, -90, 30, 90); fillstroke(c, wht, INK, 6)
        c.rectangle(x - 15, -20, 30, 20); fillstroke(c, INK, INK, 6)
    rrect(c, -160, -220, 330, 140, 60); fillstroke(c, wht, INK, 8)                              # body
    c.save(); rrect(c, -160, -220, 330, 140, 60); c.clip()
    for (x, y, r) in ((-60, -190, 38), (60, -120, 45), (130, -200, 30)):
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.restore()
    sw = 0.25 * math.sin(st.t * 3)
    c.save(); c.translate(168, -190); c.rotate(sw)
    c.move_to(0, 0); c.curve_to(30, 20, 30, 70, 20, 100); stroke(c, INK, 7)
    c.arc(20, 108, 12, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill(); c.restore()         # tail
    c.arc(-185, -235, 62, 0, 2 * math.pi); fillstroke(c, wht, INK, 8)                           # head
    for sx in (-1, 1):
        c.move_to(-185 + sx * 35, -285); c.line_to(-185 + sx * 50, -310); stroke(c, (0.90, 0.80, 0.55), 12)  # horns
    rrect(c, -228, -215, 86, 50, 24); fillstroke(c, pnk, INK, 6)                                 # nose
    for sx in (-1, 1):
        c.arc(-185 + sx * 18, -192, 6, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.arc(-185 + sx * 22, -255, 8, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()       # eyes
    c.arc(-150, -150, 18, 0, 2 * math.pi); fillstroke(c, YELLOW, INK, 5)                        # bell

@prop("tissue_box", (-150, -250, 150, 0), "ground",
      "blue tissue box on the floor with a white tissue sticking out. state 'sneeze' = the tissue flaps wildly and a puff of little dots bursts out")
def tissue_box(c, st):
    rrect(c, -140, -120, 280, 120, 14); fillstroke(c, (0.45, 0.70, 0.95), INK, 7)
    rrect(c, -70, -126, 140, 22, 10); fillstroke(c, (0.30, 0.50, 0.75), INK, 5)
    for x in (-95, 95):
        c.arc(x, -60, 18, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.5); c.fill()        # polka dots
    flap = math.sin(st.t * (14 if st.state == "sneeze" else 2)) * (18 if st.state == "sneeze" else 4)
    c.move_to(-75, -118)                                                                   # flat wavy tissue
    pts = [(-90, -165), (-55, -150), (-25, -180), (5, -158), (35, -185), (65, -160), (90, -172)]
    for i, (x, y) in enumerate(pts): c.line_to(x + flap * (0.4 + 0.1 * i), y + (flap * 0.5 if i % 2 else -flap * 0.3))
    c.line_to(75, -118); c.close_path(); fillstroke(c, WHITE, INK, 6)
    if st.state == "sneeze" and st.since < 1.2:
        k = st.since / 1.2
        for i in range(10):
            ang = math.radians(-160 + i * 16); r = 60 + 160 * k
            c.arc(r * math.cos(ang), -200 + r * math.sin(ang) * 0.6, 9 * (1 - k) + 2, 0, 2 * math.pi)
            c.set_source_rgba(0.45, 0.70, 0.95, 1 - k); c.fill()


@prop("greek_bust", (-120, -330, 120, 0), "ground",
      "white marble ancient Greek bust (curly-haired head and shoulders, no body) on a fluted column plinth. state 'crack' = a crack line runs across the plinth")
def greek_bust(c, st):
    marble, shade = (0.96, 0.95, 0.92), (0.82, 0.80, 0.76)
    rrect(c, -95, -20, 190, 20, 4); fillstroke(c, shade, INK, 6)                             # base
    c.rectangle(-70, -190, 140, 170); fillstroke(c, marble, INK, 6)                          # column
    for x in (-40, -13, 13, 40):
        c.move_to(x, -180); c.line_to(x, -30); stroke(c, shade, 6)                           # flutes
    rrect(c, -95, -210, 190, 22, 4); fillstroke(c, shade, INK, 6)                            # capital
    c.move_to(-80, -210); c.curve_to(-80, -250, -40, -258, 0, -258); c.curve_to(40, -258, 80, -250, 80, -210)
    c.close_path(); fillstroke(c, marble, INK, 6)                                            # shoulders
    c.arc(0, -290, 42, 0, 2 * math.pi); fillstroke(c, marble, INK, 6)                        # head
    for i in range(7):
        a = math.radians(200 + i * 23); c.arc(48 * math.cos(a), -290 + 48 * math.sin(a), 13, 0, 2 * math.pi)
        fillstroke(c, marble, INK, 4)                                                        # curls
    for sx in (-1, 1):
        c.move_to(sx * 18, -292); c.line_to(sx * 8, -292); stroke(c, INK, 4)                 # blank eyes
    c.move_to(-10, -270); c.curve_to(-4, -266, 4, -266, 10, -270); stroke(c, INK, 4)
    if st.state == "crack":
        k = clamp(st.since / 0.3)
        c.move_to(-70, -150); pts = [(-40, -120), (-20, -140), (10, -100), (35, -118), (70, -80)]
        for (x, y) in pts[:max(1, int(len(pts) * k))]: c.line_to(x, y)
        stroke(c, INK, 6)


@prop("tongue", (-170, -260, 170, 0), "ground",
      "big pink cartoon tongue sticking up from the floor, tip on top, with little taste-bud dots all over. "
      "args.map true = the old school 'tongue map': four coloured zones labelled SWEET (tip), SALTY, SOUR (sides), BITTER (back). "
      "state 'all' = every taste bud dot pulses yellow everywhere (all tastes, all over)")
def tongue(c, st):
    pink, dpink = (0.95, 0.52, 0.58), (0.62, 0.22, 0.30)
    def shape():
        c.move_to(-150, 0); c.curve_to(-160, -120, -120, -250, 0, -250)
        c.curve_to(120, -250, 160, -120, 150, 0); c.close_path()
    shape(); fillstroke(c, pink, INK, 8)
    if st.args.get("map") and st.state != "all":
        c.save(); shape(); c.clip()
        zones = [((-170, -270, 340, 80), (0.99, 0.85, 0.30), "SWEET", (0, -205)),
                 ((-170, -190, 110, 120), (0.55, 0.80, 0.95), "SALTY", (-92, -130)),
                 ((60, -190, 110, 120), (0.62, 0.86, 0.45), "SOUR", (95, -130)),
                 ((-170, -70, 340, 70), (0.75, 0.62, 0.90), "BITTER", (0, -25))]
        for (x, y, w, h), fc, _, _ in zones:
            c.rectangle(x, y, w, h); c.set_source_rgb(*fc); c.fill()
        c.restore(); shape(); stroke(c, INK, 8)
        for _, _, lab, (lx, ly) in zones:
            text(c, lab, lx, ly + 10, 26, INK)
        return
    c.move_to(0, -215); c.line_to(0, -40); stroke(c, dpink, 6)                              # middle groove
    on = st.state == "all"
    for i, (x, y) in enumerate([(-90, -60), (-60, -110), (-100, -150), (-40, -175), (40, -175), (100, -150), (60, -110),
                                (90, -60), (-45, -40), (45, -40), (-30, -210), (30, -210), (-110, -100), (110, -100)]):
        pul = 0.5 + 0.5 * math.sin(st.t * 6 + i)
        r = 11 + (5 * pul if on else 0)
        c.arc(x, y, r, 0, 2 * math.pi)
        fillstroke(c, YELLOW if on else (0.99, 0.72, 0.76), INK if on else dpink, 4)


@prop("polygraph", (-190, -300, 190, 0), "ground",
      "cartoon lie detector (polygraph) machine on a little table: a box with a paper strip and a needle scribbling a zigzag line, "
      "and a cable with a plug lying on the floor (NOT plugged in, the 'fake lie detector' gag). state 'beep' = a red light blinks on top")
def polygraph(c, st):
    c.rectangle(-150, -120, 22, 120); fillstroke(c, BROWN, INK, 5)                          # table legs
    c.rectangle(128, -120, 22, 120); fillstroke(c, BROWN, INK, 5)
    rrect(c, -175, -140, 350, 30, 8); fillstroke(c, BROWN, INK, 6)                           # table top
    rrect(c, -150, -270, 300, 130, 16); fillstroke(c, (0.75, 0.78, 0.82), INK, 7)            # box
    rrect(c, -125, -250, 200, 90, 8); fillstroke(c, WHITE, INK, 5)                           # paper strip
    c.save(); rrect(c, -125, -250, 200, 90, 8); c.clip()
    c.move_to(-125, -205)
    for i in range(26):
        x = -125 + i * 8; y = -205 + 26 * math.sin(i * 1.7 + st.t * 9) * (0.4 + 0.6 * abs(math.sin(i * 0.9)))
        c.line_to(x, y)
    stroke(c, RED, 4); c.restore()
    nx = 75; ny = -205 + 26 * math.sin(25 * 1.7 + st.t * 9) * 0.6
    c.move_to(125, -215); c.line_to(nx, ny); stroke(c, INK, 5)                                # needle
    c.arc(125, -215, 9, 0, 2 * math.pi); fillstroke(c, INK, INK, 3)
    on = st.state == "beep" and (st.t % 0.8) < 0.4
    c.arc(110, -285, 14, 0, 2 * math.pi); fillstroke(c, RED if on else (0.55, 0.25, 0.25), INK, 5)
    c.move_to(150, -180); c.curve_to(200, -170, 180, -20, 120, -12); stroke(c, INK, 6)       # cable
    rrect(c, 90, -26, 34, 24, 5); fillstroke(c, (0.3, 0.3, 0.32), INK, 4)                     # unplugged plug
    for dy in (-20, -8):
        c.move_to(90, dy); c.line_to(76, dy); stroke(c, (0.7, 0.7, 0.7), 4)


@prop("dust_bunny", (-140, -190, 140, 0), "ground",
      "big fluffy grey dust bunny (a ball of house dust) sitting on the floor with two dot eyes and a little smug mouth. Fluff wobbles gently")
def dust_bunny(c, st):
    grey, dgrey = (0.72, 0.72, 0.74), (0.40, 0.40, 0.43)
    wob = math.sin(st.t * 2.5) * 3
    c.move_to(-120, -10)
    n = 22
    for i in range(n + 1):
        a = math.pi - math.pi * i / n
        r = 120 + (14 if i % 2 else 0) + wob * (1 if i % 3 else -1)
        c.line_to(r * math.cos(a), -10 - 1.35 * r * math.sin(a) * 0.95)
    c.close_path(); fillstroke(c, grey, INK, 7)
    for (x, y) in ((-60, -60), (30, -110), (70, -50), (-30, -140), (-80, -110)):
        c.move_to(x, y); c.curve_to(x + 10, y - 12, x + 22, y + 4, x + 30, y - 6); stroke(c, dgrey, 4)
    for sx in (-1, 1):
        c.arc(sx * 32, -95, 10, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-14, -66); c.curve_to(-4, -58, 10, -58, 18, -68); stroke(c, INK, 5)


@prop("razor", (-120, -330, 120, 0), "ground",
      "blue disposable razor standing upright on its handle, wide head on top with a silver blade (shaving, hair removal). state 'shave' = it wiggles side to side and little hair bits fly off the blade")
def razor(c, st):
    wig = 10 * math.sin(st.since * 10) if st.state == "shave" else 0
    c.save(); c.translate(wig, 0)
    rrect(c, -22, -240, 44, 240, 18); fillstroke(c, BLUE, INK, 8)                              # handle
    for y in (-190, -150, -110, -70):                                                           # grip ridges
        c.move_to(-12, y); c.line_to(12, y); stroke(c, NAVY, 5)
    c.move_to(-14, -245); c.line_to(-30, -265); c.line_to(30, -265); c.line_to(14, -245); c.close_path()
    fillstroke(c, BLUE, INK, 7)                                                                 # neck
    rrect(c, -110, -320, 220, 60, 14); fillstroke(c, BLUE, INK, 8)                             # head
    rrect(c, -95, -308, 190, 18, 5); fillstroke(c, (0.86, 0.88, 0.92), INK, 5)                 # blade
    c.restore()
    if st.state == "shave":
        for i in range(6):
            ph = (st.since * 1.2 + i / 6) % 1
            x = -90 + i * 36 + 30 * ph * (1 if i % 2 else -1); y = -330 - 90 * ph
            c.save(); c.translate(x, y); c.rotate(ph * 3 + i)
            c.move_to(-9, 0); c.line_to(9, 0); c.set_source_rgba(*INK, 1 - ph); c.set_line_width(5); c.stroke(); c.restore()


@prop("hair_strand", (-40, -340, 40, 0), "ground",
      "one big brown hair standing up out of a little skin bump (close-up of a single hair). args.tip 'tapered' (default, fine pointed tip like a pencil) or 'blunt' (cut flat straight across, shorter)")
def hair_strand(c, st):
    brown = (0.40, 0.24, 0.12)
    c.move_to(-40, 0); c.curve_to(-30, -30, 30, -30, 40, 0); c.close_path(); fillstroke(c, PEACH, DPEACH, 6)   # skin bump
    if st.args.get("tip") == "blunt":
        c.move_to(-14, -18); c.line_to(-14, -230); c.line_to(14, -230); c.line_to(14, -18); c.close_path()
        fillstroke(c, brown, INK, 6)
    else:
        c.move_to(-14, -18); c.line_to(-14, -200); c.curve_to(-12, -270, -3, -320, 0, -338)
        c.curve_to(3, -320, 12, -270, 14, -200); c.line_to(14, -18); c.close_path(); fillstroke(c, brown, INK, 6)


@prop("face_mite", (-210, -90, 210, 90), "center",
      "cartoon Demodex face mite: long tan worm-like body with ring lines, a round head on the left with two dot eyes and "
      "a little smile, eight stubby legs under the front. Legs paddle and the body wiggles gently (face mites, skin). args.size_label = optional tiny text under it")
def face_mite(c, st):
    tan, dtan = (0.93, 0.83, 0.62), (0.45, 0.33, 0.18)
    wig = math.sin(st.t * 4) * 6
    for i in range(4):                                                                 # 4 pairs of stubby legs
        x = -120 + i * 34; ph = math.sin(st.t * 10 + i * 1.3) * 8
        for sy in (1,):
            c.move_to(x, 30); c.line_to(x - 10 + ph, 70); stroke(c, dtan, 12)
            c.move_to(x + 8, 28); c.line_to(x + 2 - ph, 64); stroke(c, dtan, 8)
    c.move_to(-150, -48); c.curve_to(-40, -60, 100, -40 + wig, 205, -6 + wig)          # tapering body
    c.curve_to(208, 2 + wig, 205, 8 + wig, 198, 10 + wig); c.curve_to(100, 46 + wig, -40, 52, -150, 46); c.close_path()
    fillstroke(c, tan, INK, 7)
    for k in range(7):                                                                 # ring lines on the tail
        x = -10 + k * 28; h = 42 - k * 5
        c.move_to(x, -h + wig * k / 7); c.curve_to(x + 6, -h / 2, x + 6, h / 2, x, h + wig * k / 7); stroke(c, dtan, 3)
    c.arc(-150, 0, 52, 0, 2 * math.pi); fillstroke(c, tan, INK, 7)                    # head
    for ex in (-172, -140):
        c.arc(ex, -12, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(-156, 10, 14, 0.2, math.pi - 0.2); stroke(c, INK, 4)                          # smile
    if st.args.get("size_label"):
        text(c, st.args["size_label"], 0, 86, 30, INK)


@prop("pig", (-235, -265, 215, 0), "ground",
      "big pink cartoon pig (a farm hog) standing side-on, facing left, round snout, floppy ear, curly tail that wiggles. state 'hic' = it jolts up with a small HIC! above")
def pig(c, st):
    pk, dpk = (0.97, 0.70, 0.74), (0.80, 0.42, 0.50)
    jolt = 0
    if st.state == "hic":
        ph = (st.since % 1.2); jolt = -18 * max(0, 1 - ph / 0.25) if ph < 0.25 else 0
    c.save(); c.translate(0, jolt)
    for x in (-110, -60, 70, 120):
        rrect(c, x - 16, -80, 32, 80, 8); fillstroke(c, pk, INK, 6)
    ellipse(c, 10, -150, 175, 95); fillstroke(c, pk, INK, 8)                            # body
    tw = math.sin(st.t * 5) * 0.3
    c.save(); c.translate(182, -175); c.rotate(tw); c.move_to(0, 0)
    c.curve_to(30, -20, 40, 10, 20, 15); c.curve_to(5, 18, 10, -10, 28, -14); stroke(c, INK, 6); c.restore()  # curly tail
    c.arc(-165, -165, 72, 0, 2 * math.pi); fillstroke(c, pk, INK, 8)                    # head
    c.move_to(-150, -230); c.line_to(-110, -262); c.line_to(-112, -205); c.close_path(); fillstroke(c, dpk, INK, 6)  # ear
    ellipse(c, -222, -150, 22, 30); fillstroke(c, dpk, INK, 6)                          # snout
    for sy in (-162, -138):
        c.arc(-224, sy, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(-180, -190, 8, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()            # eye
    c.restore()
    if st.state == "hic" and (st.since % 1.2) < 0.6:
        text(c, "HIC!", -150, -290, 44, RED)


@prop("preg_test", (-235, -70, 235, 70), "center",
      "white home pregnancy test stick lying sideways: a blue cap on the right, a result window with one control line. "
      "args.second 'none' (default) | 'faint' | 'strong' = the second line; state 'wait' = a little hourglass ticks above the window")
def preg_test(c, st):
    c.save(); c.rotate(-0.08)
    rrect(c, -230, -48, 380, 96, 40); fillstroke(c, WHITE, INK, 7)                      # body
    rrect(c, 120, -40, 110, 80, 30); fillstroke(c, (0.45, 0.70, 0.95), INK, 7)          # cap
    rrect(c, -110, -26, 150, 52, 12); fillstroke(c, (0.93, 0.93, 0.95), INK, 5)         # window
    c.rectangle(-70, -20, 12, 40); c.set_source_rgb(0.85, 0.25, 0.45); c.fill()        # control line
    sec = st.args.get("second", "none")
    if sec != "none":
        c.rectangle(-10, -20, 12, 40); c.set_source_rgba(0.85, 0.25, 0.45, 0.3 if sec == "faint" else 1); c.fill()
    c.arc(-180, 0, 16, 0, 2 * math.pi); fillstroke(c, (0.93, 0.93, 0.95), INK, 4)      # sample hole
    c.restore()
    if st.state == "wait":
        rot = (st.since * 1.5) % 2 * math.pi / 2
        c.save(); c.translate(-35, -70); c.rotate(rot)
        c.move_to(-18, -24); c.line_to(18, -24); c.line_to(-18, 24); c.line_to(18, 24); c.close_path()
        fillstroke(c, YELLOW, INK, 4); c.restore()


@prop("wallet", (-175, -125, 175, 125), "center",
      "brown leather bifold wallet, front view, stitched edge, a card peeking out. args.ring true = a worn round ring "
      "imprint in the leather (the old condom-in-the-wallet circle). state 'sit' = it squashes flat and pops back, over and over (being sat on)")
def wallet(c, st):
    sq = 1.0
    if st.state == "sit":
        ph = st.since % 1.0; sq = 1 - 0.25 * math.sin(math.pi * clamp(ph / 0.5))
    c.save(); c.scale(1, sq)
    rrect(c, -110, -118, 130, 60, 8); fillstroke(c, (0.45, 0.70, 0.95), INK, 5)          # card peeking
    rrect(c, -170, -90, 340, 210, 22); fillstroke(c, BROWN, INK, 8)
    c.set_dash([10, 8]); rrect(c, -150, -70, 300, 170, 14); stroke(c, (0.85, 0.70, 0.45), 3); c.set_dash([])
    c.move_to(0, -90); c.line_to(0, 120); stroke(c, DBROWN, 5)                           # fold
    if st.args.get("ring"):
        c.arc(85, 15, 42, 0, 2 * math.pi); stroke(c, DBROWN, 9)
        c.arc(85, 15, 30, 0, 2 * math.pi); stroke(c, (0.68, 0.48, 0.28), 4)
    c.restore()


@prop("skeleton_slab", (-140, -245, 140, 245), "center",
      "friendly cartoon skeleton lying on its back on a grey stone slab, seen from above (head at the top), arms along "
      "its sides, a sheet up to the waist (no gore). state 'drift' = both arms slowly swing out away from the body over 2.5 s and stay out")
def skeleton_slab(c, st):
    BONE = (0.97, 0.95, 0.88); SHEET = (0.80, 0.88, 0.95)
    rrect(c, -135, -240, 270, 480, 26); fillstroke(c, (0.72, 0.72, 0.74), INK, 7)
    rrect(c, -115, -220, 230, 440, 18); stroke(c, (0.62, 0.62, 0.64), 3)
    k = 0.0
    if st.state == "drift": k = ease_inout(clamp(st.since / 2.5))
    elif st.state == "out": k = 1.0
    # arms (drawn first, under the sheet edge): pivot at the shoulders, swing outward
    for side in (-1, 1):
        c.save(); c.translate(side * 52, -105); c.rotate(-side * k * 0.75)
        c.move_to(0, 0); c.line_to(side * 8, 150); stroke(c, INK, 22); c.move_to(0, 0); c.line_to(side * 8, 150); stroke(c, BONE, 12)
        c.arc(side * 8, 162, 15, 0, 2 * math.pi); fillstroke(c, BONE, INK, 5)
        c.restore()
    # ribcage + spine
    ellipse(c, 0, -60, 52, 62); fillstroke(c, BONE, INK, 6)
    for y in (-95, -72, -49, -26):
        c.move_to(-40, y); c.curve_to(-15, y + 10, 15, y + 10, 40, y); stroke(c, INK, 4)
    c.move_to(0, -118); c.line_to(0, 10); stroke(c, INK, 5)
    # skull
    c.arc(0, -165, 46, 0, 2 * math.pi); fillstroke(c, BONE, INK, 6)
    for x in (-17, 17): c.arc(x, -170, 11, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(-14, -142); c.line_to(14, -142); stroke(c, INK, 4)
    for x in (-7, 0, 7): c.move_to(x, -147); c.line_to(x, -137); stroke(c, INK, 3)
    # sheet from the waist down
    rrect(c, -100, 15, 200, 200, 20); fillstroke(c, SHEET, INK, 6)
    for x in (-45, 0, 45): c.move_to(x, 40); c.curve_to(x + 8, 100, x - 8, 150, x, 200); stroke(c, (0.60, 0.70, 0.82), 3)
    for side in (-1, 1):
        ellipse(c, side * 35, 222, 20, 14); fillstroke(c, BONE, INK, 5)          # toes peeking out


@prop("tampon", (-175, -45, 205, 45), "center",
      "white tampon lying sideways: a rounded cotton cylinder with a little blue string trailing out to the right (period products). state 'wiggle' = it rocks gently")
def tampon(c, st):
    rot = 0.08 * math.sin(st.since * 4) if st.state == "wiggle" else 0
    c.save(); c.rotate(rot)
    c.move_to(110, 0); c.curve_to(150, 10, 160, -25, 200, 12); stroke(c, (0.25, 0.45, 0.85), 6)   # string
    rrect(c, -170, -40, 290, 80, 40); fillstroke(c, WHITE, INK, 7)
    for x in (-110, -60, -10, 40): c.move_to(x, -30); c.line_to(x + 12, 30); stroke(c, (0.82, 0.82, 0.86), 4)
    c.restore()


@prop("half_brain", (-100, -85, 100, 75), "center",
      "cartoon brain with only its left half: pink lobes on the left, a dashed grey outline where the right half would be. "
      "state 'glow' = yellow connection lines pulse across the remaining half (rewiring)")
def half_brain(c, st):
    DARK = (0.55, 0.20, 0.30)
    c.set_dash([12, 10]); c.arc(50, -20, 45, -2.2, 2.2); stroke(c, (0.62, 0.62, 0.64), 5)
    c.arc(30, 25, 42, -0.6, 2.4); stroke(c, (0.62, 0.62, 0.64), 5); c.set_dash([])
    c.save(); c.rectangle(-200, -200, 200, 400); c.clip()
    for (x, y, r) in ((-50, -20, 45), (0, -40, 48), (-30, 25, 42)):
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*PINK); c.fill()
    for (x, y, r) in ((-50, -20, 45), (0, -40, 48), (-30, 25, 42)):
        c.arc(x, y, r, 0, 2 * math.pi); stroke(c, DARK, 5)
    for (x, y) in ((-50, -25), (-25, 30), (-20, -50)):
        c.move_to(x - 15, y); c.curve_to(x - 5, y - 12, x + 5, y + 12, x + 15, y); stroke(c, DARK, 4)
    c.restore()
    c.move_to(0, -88); c.line_to(0, 66); stroke(c, DARK, 6)
    if st.state == "glow":
        a = 0.5 + 0.5 * math.sin(st.since * 6)
        pts = [(-70, -30), (-35, -60), (-15, -10), (-55, 30), (-20, 40)]
        c.set_source_rgba(0.99, 0.80, 0.20, 0.4 + 0.6 * a); c.set_line_width(6)
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                c.move_to(*pts[i]); c.line_to(*pts[j])
        c.stroke()
        for p in pts: c.arc(p[0], p[1], 7, 0, 2 * math.pi); c.set_source_rgb(0.99, 0.80, 0.20); c.fill()


@prop("pill_pack", (-155, -110, 155, 110), "center",
      "contraceptive pill blister pack, front view: a lilac card with 4 rows of 7 round pills, the first few popped out (empty dimples). Everyday prop, no labels")
def pill_pack(c, st):
    rrect(c, -150, -105, 300, 210, 20); fillstroke(c, (0.80, 0.74, 0.92), INK, 7)
    n = 0
    for r in range(4):
        for k in range(7):
            x = -114 + k * 38; y = -63 + r * 42
            c.arc(x, y, 14, 0, 2 * math.pi)
            if n < 5: fillstroke(c, (0.90, 0.88, 0.95), (0.55, 0.50, 0.65), 3)
            else: fillstroke(c, WHITE, INK, 4)
            n += 1


@prop("heart_backpack", (-190, -210, 215, 200), "center",
      "grey backpack with two tubes, a blinking green light and a beating heart badge (portable driver of an artificial heart)")
def heart_backpack(c, st):
    k = 1 + 0.10 * max(0.0, math.sin(st.t * 7)) ** 3
    for d in (0, 34):
        c.move_to(120, 40 + d); c.curve_to(200, 40 + d, 170 + d * 0.6, -120, 185 + d * 0.5, -180); stroke(c, INK, 20)
        c.move_to(120, 40 + d); c.curve_to(200, 40 + d, 170 + d * 0.6, -120, 185 + d * 0.5, -180); stroke(c, (0.75, 0.85, 0.92), 10)
    c.arc(0, -165, 38, math.pi, 2 * math.pi); stroke(c, INK, 16)
    rrect(c, -140, -165, 280, 350, 70); fillstroke(c, (0.55, 0.58, 0.64), INK, 8)
    rrect(c, -108, 30, 216, 125, 24); fillstroke(c, (0.44, 0.47, 0.53), INK, 6)
    c.move_to(-80, 62); c.line_to(80, 62); stroke(c, INK, 5)
    c.save(); c.translate(0, -62); c.scale(k, k)
    c.move_to(0, 55); c.curve_to(-85, -5, -52, -68, 0, -28); c.curve_to(52, -68, 85, -5, 0, 55); c.close_path(); fillstroke(c, RED, INK, 6); c.restore()
    c.arc(78, 112, 12, 0, 2 * math.pi); fillstroke(c, (0.35, 0.85, 0.40) if st.t % 0.9 < 0.5 else (0.20, 0.42, 0.24), INK, 4)


@prop("basketball", (-130, -290, 130, 8), "ground", "orange basketball bouncing on the floor")
def basketball(c, st):
    h = abs(math.sin(st.t * 4.2)); q = 1 - 0.12 * max(0.0, 1 - h * 6)
    c.save(); c.translate(0, -104 * q - 70 * h); c.scale(2 - q, q); c.rotate(0.35 * math.sin(st.t * 1.4))
    c.arc(0, 0, 100, 0, 2 * math.pi); fillstroke(c, (0.93, 0.52, 0.20), INK, 8)
    c.move_to(-100, 0); c.line_to(100, 0); c.move_to(0, -100); c.line_to(0, 100); stroke(c, INK, 6)
    for d in (-1, 1): c.move_to(d * 68, -73); c.curve_to(d * 22, -35, d * 22, 35, d * 68, 73); stroke(c, INK, 6)
    c.restore()


@prop("boxing_glove", (-125, -165, 150, 150), "center", "red boxing glove with a white cuff, jabbing gently")
def boxing_glove(c, st):
    c.save(); c.translate(0, -8 * abs(math.sin(st.t * 5))); c.rotate(0.06 * math.sin(st.t * 5))
    c.move_to(-70, 70); c.curve_to(-125, 0, -115, -140, -10, -145); c.curve_to(80, -148, 105, -80, 88, 0); c.curve_to(82, 40, 70, 55, 66, 70); c.close_path(); fillstroke(c, RED, INK, 8)
    c.move_to(60, -45); c.curve_to(125, -60, 140, 5, 100, 32); c.curve_to(75, 48, 40, 40, 20, 18); c.close_path(); fillstroke(c, RED, INK, 8)
    rrect(c, -80, 66, 156, 66, 16); fillstroke(c, (1, 1, 1), INK, 8); c.move_to(-60, 99); c.line_to(56, 99); stroke(c, RED, 9); c.restore()


@prop("dna", (-75, -165, 75, 165), "center", "slowly turning cartoon DNA double helix, blue and red strands")
def dna(c, st):
    ys = [-150 + 10 * i for i in range(31)]; f = lambda y, d: d * 58 * math.sin(y * 0.026 + st.t * 1.8)
    for i in range(0, 31, 3):
        y = ys[i]; c.move_to(f(y, 1), y); c.line_to(f(y, -1), y); stroke(c, INK, 11); c.move_to(f(y, 1), y); c.line_to(f(y, -1), y); stroke(c, YELLOW, 5)
    for d, col in ((1, BLUE), (-1, RED)):
        for w, k in ((24, INK), (13, col)):
            c.move_to(f(ys[0], d), ys[0]); [c.line_to(f(y, d), y) for y in ys[1:]]; stroke(c, k, w)


@prop("baby_boy", (-125, -150, 125, 150), "center", "cute swaddled baby with a little blue cap, rocking gently")
def baby_boy(c, st):
    c.save(); c.rotate(0.07 * math.sin(st.t * 2.4))
    c.move_to(-78, -20); c.curve_to(-112, 60, -60, 142, 0, 142); c.curve_to(60, 142, 112, 60, 78, -20); c.close_path(); fillstroke(c, (0.72, 0.86, 0.97), INK, 8)
    c.move_to(-88, 20); c.curve_to(-30, 60, 30, 60, 70, 105); stroke(c, INK, 5)
    c.arc(0, -55, 72, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 8)
    c.arc(0, -66, 76, math.pi, 2 * math.pi); c.close_path(); fillstroke(c, BLUE, INK, 7); c.arc(0, -138, 11, 0, 2 * math.pi); fillstroke(c, WHITE, INK, 5)
    for d in (-1, 1):
        if st.t % 2.9 < 0.12: c.move_to(d * 26 - 8, -42); c.line_to(d * 26 + 8, -42); stroke(c, INK, 5)
        else: c.arc(d * 26, -42, 8, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        ellipse(c, d * 44, -22, 11, 7); c.set_source_rgba(*PINK, 0.6); c.fill()
    c.arc(0, -26, 14, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 5); c.restore()


@prop("tshirt", (-150, -265, 150, 135), "center",
      "plain short-sleeve t-shirt, front view, gently swaying (clothes, a smell test). args.color (default blue), "
      "args.label = short text on the chest; state 'smell' = wavy smell lines rise off it")
def tshirt(c, st):
    body = col(st.args.get("color"), BLUE) if st.args.get("color") else BLUE
    c.save(); c.rotate(0.04 * math.sin(st.t * 2.2))
    c.move_to(-50, -125); c.curve_to(-25, -100, 25, -100, 50, -125)                     # collar dip
    c.line_to(145, -85); c.line_to(118, -10); c.line_to(85, -25); c.line_to(85, 130)
    c.line_to(-85, 130); c.line_to(-85, -25); c.line_to(-118, -10); c.line_to(-145, -85); c.close_path()
    fillstroke(c, body, INK, 8)
    c.move_to(-50, -125); c.curve_to(-25, -92, 25, -92, 50, -125); stroke(c, INK, 6)  # collar
    c.move_to(-85, -25); c.line_to(-85, -60); stroke(c, INK, 4); c.move_to(85, -25); c.line_to(85, -60); stroke(c, INK, 4)
    if st.args.get("label"):
        c.select_font_face("Sans", 0, 1); c.set_font_size(34)
        lab = str(st.args["label"]); e = c.text_extents(lab)
        c.move_to(-e.width / 2 - e.x_bearing, 30); c.set_source_rgb(*WHITE); c.show_text(lab)
    c.restore()
    if st.state == "smell":
        wavy_up(c, 0, -135, st.t, GREEN, n=3, gap=50, rise=50, w=6)


# ------------------------------------------------------------------ Dec 27 2026 run: weight, graphs
@prop("bathroom_scale", (-150, -95, 150, 0), "ground",
      "white bathroom scale on the floor, seen from the front-top: a flat platform with a round dial window and a red needle. "
      "args.label = short text under the dial; state 'wobble' = the needle swings back and forth, then settles")
def bathroom_scale(c, st):
    rrect(c, -145, -60, 290, 60, 22); fillstroke(c, (0.88, 0.90, 0.92), INK, 7)                 # platform side
    rrect(c, -135, -92, 270, 50, 20); fillstroke(c, WHITE, INK, 7)                             # top surface
    rrect(c, -50, -86, 100, 38, 10); fillstroke(c, (0.98, 0.96, 0.86), INK, 5)                 # dial window
    for k in range(-3, 4):
        c.move_to(k * 12, -86); c.line_to(k * 12, -78); stroke(c, INK, 3)
    sw = 0.0
    if st.state == "wobble":
        sw = 0.6 * math.sin(st.since * 9) * math.exp(-st.since * 1.2)
    c.move_to(0, -50); c.line_to(math.sin(sw) * 34, -50 - math.cos(sw) * 34); stroke(c, RED, 5)
    c.arc(0, -50, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    lab = st.args.get("label")
    if lab: text(c, lab, 0, -18, 26, INK)


@prop("plateau_graph", (-210, -170, 210, 170), "center",
      "simple line graph that draws itself: the line rises, then goes flat (more is not better past a point). "
      "args: xlabel, ylabel (short axis labels), mark (short label at the bend, e.g. '1x A WEEK'), color")
def plateau_graph(c, st):
    rrect(c, -205, -165, 410, 330, 20); fillstroke(c, WHITE, INK, 6)                            # card
    x0, y0, x1, y1 = -150, 105, 175, -125
    c.move_to(x0, y1); c.line_to(x0, y0); c.line_to(x1, y0); stroke(c, INK, 6)                 # axes
    if st.args.get("ylabel"):
        c.save(); c.translate(-178, (y0 + y1) / 2); c.rotate(-math.pi / 2); text(c, st.args["ylabel"], 0, 0, 24, INK); c.restore()
    if st.args.get("xlabel"): text(c, st.args["xlabel"], (x0 + x1) / 2, 140, 24, INK)
    knee = (-5, -75)
    pts = [(x0 + 5, y0 - 10), knee, (x1 - 5, -75)]
    prog = clamp(st.age / 1.6, 0, 1)
    seg1 = math.hypot(knee[0] - pts[0][0], knee[1] - pts[0][1]); seg2 = pts[2][0] - knee[0]
    d = prog * (seg1 + seg2)
    col_ = col(st.args.get("color"), RED) if st.args.get("color") else RED
    c.move_to(*pts[0])
    if d <= seg1:
        f = d / seg1; c.line_to(pts[0][0] + (knee[0] - pts[0][0]) * f, pts[0][1] + (knee[1] - pts[0][1]) * f)
    else:
        c.line_to(*knee); c.line_to(knee[0] + (d - seg1), knee[1])
    stroke(c, col_, 10)
    if d >= seg1:
        c.arc(knee[0], knee[1], 11, 0, 2 * math.pi); fillstroke(c, col_, INK, 4)
        if st.args.get("mark"): text(c, st.args["mark"], knee[0], knee[1] - 38, 26, INK)


@prop("frozen_stream", (-230, -110, 230, 0), "ground",
      "flat pale-blue slab of stream ice seen from the side, with a dark jagged hole in the middle and a pair of red skis "
      "lying abandoned beside it (fell through the ice, nobody shown). Ripples pulse gently in the hole")
def frozen_stream(c, st):
    ICE, DICE = (0.82, 0.92, 0.98), (0.35, 0.55, 0.72)
    rrect(c, -225, -60, 450, 60, 16); fillstroke(c, (0.55, 0.75, 0.90), INK, 6)                  # water under the ice
    c.move_to(-225, -60); c.line_to(225, -60); c.line_to(210, -90); c.line_to(-210, -90); c.close_path()
    fillstroke(c, ICE, INK, 6)                                                                  # ice top
    c.move_to(-60, -75); pts = [(-35, -86), (-5, -80), (20, -88), (55, -76), (30, -66), (0, -70), (-30, -64)]
    for p in pts: c.line_to(*p)
    c.close_path(); fillstroke(c, (0.10, 0.20, 0.32), INK, 5)                                    # the hole
    r = 8 + 6 * (0.5 + 0.5 * math.sin(st.t * 3))
    c.save(); c.translate(-3, -76); c.scale(1, 0.35); c.arc(0, 0, r * 2, 0, 2 * math.pi); c.restore()
    stroke(c, (0.55, 0.75, 0.90), 3)                                                            # ripple
    for x in (-150, 120):
        c.move_to(x - 30, -84); c.line_to(x + 20, -82); stroke(c, WHITE, 5)                     # shine
    for dy, rot in ((0, -0.06), (14, 0.04)):                                                    # skis
        c.save(); c.translate(150, -98 + dy); c.rotate(rot)
        c.move_to(-75, 0); c.line_to(55, 0); c.curve_to(70, 0, 78, -8, 80, -18); c.line_to(72, -18)
        c.curve_to(68, -10, 62, -8, 55, -8); c.line_to(-75, -8); c.close_path(); fillstroke(c, RED, INK, 4)
        c.restore()
    for x in (-110, -60, 70):
        c.move_to(x, -45); c.line_to(x + 18, -45); stroke(c, WHITE, 4)                          # bubbles in the water


@prop("yarn_ball", (-110, -170, 110, 0), "ground",
      "ball of pink knitting yarn on the floor with two wooden knitting needles stuck in it, a loose strand trailing. "
      "state 'drop' = the needles fall out and lie on the floor (knitting abandoned)")
def yarn_ball(c, st):
    YARN, DYARN = (0.95, 0.60, 0.72), (0.62, 0.25, 0.38)
    c.move_to(60, -12); c.curve_to(90, 0, 120, -6, 110, -2); stroke(c, YARN, 6)                 # strand
    c.arc(0, -75, 75, 0, 2 * math.pi); fillstroke(c, YARN, INK, 6)
    for k in range(5):
        a = -0.9 + k * 0.45
        c.save(); c.translate(0, -75); c.rotate(a); c.scale(1, 0.45); c.arc(0, 0, 68, math.pi * 1.05, math.pi * 1.95); c.restore()
        stroke(c, DYARN, 4)
    if st.state == "drop":
        k = ease_out(st.since / 0.5)
        for i, x in enumerate((-60, 30)):
            c.save(); c.translate(x, -6 * (1 - k)); c.rotate(0.05 * (i - 0.5))
            rrect(c, -50, -6, 100, 10, 5); fillstroke(c, (0.85, 0.65, 0.40), INK, 4)
            c.arc(-50, -1, 9, 0, 2 * math.pi); fillstroke(c, (0.85, 0.65, 0.40), INK, 4); c.restore()
    else:
        for ang in (-0.5, 0.45):
            c.save(); c.translate(0, -90); c.rotate(ang)
            rrect(c, -5, -95, 10, 120, 5); fillstroke(c, (0.85, 0.65, 0.40), INK, 4)
            c.arc(0, -95, 9, 0, 2 * math.pi); fillstroke(c, (0.85, 0.65, 0.40), INK, 4); c.restore()


@prop("tamping_iron", (-260, -60, 260, 0), "ground",
      "long dark iron rod (a 1840s railroad tamping iron) lying on the floor: thick blunt end on the right, tapering "
      "to a point on the left, a small shine line. state 'drop' = it falls in from above and bounces once (clang lines)")
def tamping_iron(c, st):
    IRON, LIRON = (0.36, 0.38, 0.42), (0.62, 0.64, 0.68)
    dy = 0
    if st.state == "drop":
        k = st.since
        if k < 0.35: dy = -260 * (1 - k / 0.35) ** 2
        elif k < 0.6: dy = -30 * math.sin((k - 0.35) / 0.25 * math.pi)
    c.save(); c.translate(0, dy)
    c.move_to(-255, -22); c.line_to(-180, -34); c.line_to(235, -40); c.curve_to(250, -40, 255, -36, 255, -22)
    c.curve_to(255, -8, 250, -4, 235, -4); c.line_to(-180, -10); c.close_path()
    fillstroke(c, IRON, INK, 6)
    c.move_to(-150, -26); c.line_to(200, -32); stroke(c, LIRON, 4)
    c.restore()
    if st.state == "drop" and 0.3 < st.since < 1.0:
        a = 1 - (st.since - 0.3) / 0.7
        for sx in (-1, 1):
            for i in range(3):
                c.move_to(sx * (270 + i * 4), -20 - i * 22); c.line_to(sx * (300 + i * 10), -30 - i * 30)
                c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()


@prop("storm_cloud", (-170, -190, 170, 90), "center",
      "dark grey storm cloud with a cross face; every few seconds a yellow zig-zag lightning bolt shoots down out of it "
      "and flashes. args.period seconds between bolts (default 2.2). state 'calm' = no bolts, sleepy face")
def storm_cloud(c, st):
    CL, DCL = (0.55, 0.57, 0.62), (0.25, 0.26, 0.30)
    per = st.args.get("period", 2.2); ph = (st.t % per) / per
    calm = st.state == "calm"
    if not calm and ph < 0.22:
        a = 1 - ph / 0.22
        c.move_to(-10, -40); c.line_to(-45, 20); c.line_to(-5, 20); c.line_to(-35, 88); c.line_to(45, 0)
        c.line_to(5, 0); c.line_to(30, -40); c.close_path()
        c.set_source_rgba(*YELLOW, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for (x, y, r) in ((-95, -80, 65), (-20, -125, 75), (70, -100, 70), (115, -60, 50), (0, -60, 80)):
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for (x, y, r) in ((-95, -80, 65), (-20, -125, 75), (70, -100, 70), (115, -60, 50), (0, -60, 80)):
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*CL); c.fill()
    c.move_to(-150, -40); c.line_to(150, -40); stroke(c, DCL, 4)
    if calm:
        for x in (-40, 40):
            c.move_to(x - 15, -90); c.line_to(x + 15, -90); stroke(c, INK, 6)
    else:
        for x, s in ((-40, 1), (40, -1)):
            c.arc(x, -85, 9, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
            c.move_to(x - 20 * s, -112); c.line_to(x + 14 * s, -102); stroke(c, INK, 6)
        c.move_to(-25, -55); c.curve_to(-10, -65, 10, -65, 25, -55); stroke(c, INK, 6)


@prop("ranger_hat", (-150, -110, 150, 0), "ground",
      "park ranger's flat-brimmed campaign hat (tan felt, pinched 'Montana' crown, dark band) sitting on the floor. "
      "state 'smoke' = a little wisp of smoke rises from the top and the crown is singed dark at the tip")
def ranger_hat(c, st):
    FELT, DFELT = (0.80, 0.66, 0.42), (0.45, 0.33, 0.18)
    c.save(); c.translate(0, -18); c.scale(1, 0.22); c.arc(0, 0, 145, 0, 2 * math.pi); c.restore()
    fillstroke(c, FELT, INK, 6)
    c.move_to(-70, -26); c.line_to(-55, -92); c.line_to(-18, -82); c.line_to(0, -104); c.line_to(18, -82)
    c.line_to(55, -92); c.line_to(70, -26); c.close_path(); fillstroke(c, FELT, INK, 6)
    c.move_to(-68, -32); c.line_to(68, -32); c.line_to(65, -46); c.line_to(-65, -46); c.close_path()
    fillstroke(c, DBROWN, INK, 4)
    if st.state == "smoke":
        c.move_to(-16, -86); c.line_to(0, -104); c.line_to(16, -86); c.close_path(); c.set_source_rgb(*INK); c.fill()
        wavy_up(c, 0, -108, st.t, GREY, n=1, rise=70, w=6)


@prop("tapeworm", (-260, -130, 260, 130), "center",
      "long cream-white cartoon tapeworm folded in three S-shaped loops, a flat ribbon with segment lines, a tiny round "
      "head on the left with two dot eyes and a smug smile; the loops ripple slowly (tapeworms, parasites). Not anatomical, not gory")
def tapeworm(c, st):
    CR, DCR = (0.97, 0.94, 0.82), (0.62, 0.56, 0.40)
    rip = math.sin(st.t * 2.2) * 6
    pts = []
    for i in range(121):                                                               # snake path: 3 loops left to right
        u = i / 120
        x = -200 + u * 440
        y = math.sin(u * math.pi * 3) * (95 - u * 25) + math.sin(st.t * 2.2 + u * 9) * 6
        pts.append((x, y))
    def path():
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
    path(); c.set_line_cap(1); stroke(c, INK, 46 + 0 * rip)                                # outline
    path(); stroke(c, CR, 32)                                                          # ribbon
    for i in range(6, 120, 5):                                                         # segment lines
        (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]
        dx, dy = x1 - x0, y1 - y0; n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n; x, y = pts[i]
        c.move_to(x - nx * 15, y - ny * 15); c.line_to(x + nx * 15, y + ny * 15); stroke(c, DCR, 3)
    hx, hy = pts[0][0] - 22, pts[0][1]
    c.arc(hx, hy, 30, 0, 2 * math.pi); fillstroke(c, CR, INK, 7)                        # head
    for ex in (-10, 8):
        c.arc(hx + ex, hy - 7, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(hx - 10, hy + 9); c.curve_to(hx - 3, hy + 16, hx + 6, hy + 16, hx + 12, hy + 6); stroke(c, INK, 4)


@prop("wedding_cake", (-150, -360, 150, 0), "ground",
      "three-tier white wedding cake on a silver stand: pink icing trim on each tier, little piped dots, a red heart on top "
      "(marriage, weddings). The heart bobs gently")
def wedding_cake(c, st):
    ICE, DICE = (1.0, 0.98, 0.95), (0.80, 0.78, 0.74)
    c.move_to(-140, 0); c.line_to(140, 0); c.line_to(120, -18); c.line_to(-120, -18); c.close_path()
    fillstroke(c, (0.80, 0.82, 0.86), INK, 6)                                          # stand
    tiers = ((-120, -118, 240, 100), (-88, -208, 176, 90), (-58, -288, 116, 80))
    for (x, y, w, h) in tiers:
        rrect(c, x, y, w, h, 10); fillstroke(c, ICE, INK, 7)
        c.move_to(x + 4, y + 18)
        n = int(w / 30)
        for k in range(n):                                                             # pink scallop trim
            x0 = x + 4 + k * (w - 8) / n; x1 = x + 4 + (k + 1) * (w - 8) / n
            c.curve_to(x0, y + 34, x1, y + 34, x1, y + 18)
        stroke(c, PINK, 7)
        for k in range(n):
            c.arc(x + 15 + k * (w - 30) / max(1, n - 1), y + h - 14, 5, 0, 2 * math.pi); c.set_source_rgb(*DICE); c.fill()
    b = math.sin(st.t * 3) * 5; hy = -318 + b
    c.move_to(0, hy + 30); c.curve_to(-40, hy, -30, hy - 28, 0, hy - 12)
    c.curve_to(30, hy - 28, 40, hy, 0, hy + 30); c.close_path(); fillstroke(c, RED, INK, 5)


@prop("airliner", (-270, -120, 270, 95), "center",
      "white cartoon passenger jet, side view, nose pointing left, blue cheat line and round windows, swept tail and a "
      "wing with an engine; it bobs gently as if flying (planes, flights, altitude). Whole and undamaged")
def airliner(c, st):
    bob = math.sin(st.t * 2.0) * 6
    c.save(); c.translate(0, bob)
    # tail fin
    c.move_to(150, -20); c.line_to(205, -112); c.line_to(250, -112); c.line_to(235, -20); c.close_path()
    fillstroke(c, BLUE, INK, 6)
    # far wing
    c.move_to(20, -10); c.line_to(95, -70); c.line_to(125, -70); c.line_to(90, -10); c.close_path()
    fillstroke(c, (0.85, 0.87, 0.90), INK, 5)
    # body
    c.move_to(-230, 10); c.curve_to(-230, -40, -190, -45, -150, -45); c.line_to(200, -45)
    c.curve_to(245, -45, 262, -20, 262, -5); c.curve_to(262, 20, 235, 40, 200, 40); c.line_to(-150, 40)
    c.curve_to(-200, 40, -230, 30, -230, 10); c.close_path(); fillstroke(c, WHITE, INK, 7)
    # cheat line
    c.rectangle(-205, 8, 455, 12); c.set_source_rgb(*BLUE); c.fill()
    # cockpit window
    c.move_to(-212, -8); c.line_to(-188, -25); c.line_to(-170, -25); c.line_to(-172, -8); c.close_path()
    fillstroke(c, NAVY, INK, 4)
    for i in range(9):
        c.arc(-135 + i * 36, -14, 8, 0, 2 * math.pi); fillstroke(c, (0.55, 0.78, 0.95), INK, 3)
    # near wing + engine
    c.move_to(-10, 22); c.line_to(95, 88); c.line_to(130, 88); c.line_to(80, 22); c.close_path()
    fillstroke(c, (0.85, 0.87, 0.90), INK, 6)
    rrect(c, 15, 48, 70, 30, 14); fillstroke(c, GREY, INK, 5)
    c.restore()
