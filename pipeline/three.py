"""Tiny toon 3D for Doc Stick: meshes drawn with cairo (flat bands of light, ink outline) so they sit in his 2D world."""
import math
import numpy as np
import cairo
from base import INK

L = np.array([-0.45, -0.65, -0.62]); L = L / np.linalg.norm(L)      # towards the light (y down, viewer at -z)


def rot(rx=0, ry=0, rz=0):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]); Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Z @ X @ Y


class Mesh:
    """faces: (4x3 corner array, colour). Each face is wound so its normal points away from `ref`."""
    def __init__(self): self.q, self.col = [], []

    def add(self, pts, col, ref):
        p = np.array(pts, float); n = np.cross(p[2] - p[0], p[3] - p[1])      # diagonals: also right for triangles (two equal corners)
        if np.dot(n, p.mean(0) - np.array(ref, float)) < 0: p = p[::-1]
        self.q.append(p); self.col.append(col); return self

    def move(self, d):
        m = Mesh(); m.q = [p + np.array(d, float) for p in self.q]; m.col = list(self.col); return m

    def __add__(self, o):
        m = Mesh(); m.q = self.q + o.q; m.col = self.col + o.col; return m


def tube(path, r, colour, sides=16):
    """Round tube along a path in the xy plane; colour(k 0..1) -> rgb. Flat caps on both ends."""
    m = Mesh(); P = np.array(path, float); n = len(P); rings = []
    for i in range(n):
        d = P[min(n - 1, i + 1)] - P[max(0, i - 1)]; d /= np.linalg.norm(d); u = np.array([-d[1], d[0], 0.0]); v = np.array([0, 0, 1.0])
        rings.append([P[i] + r * (math.cos(a) * u + math.sin(a) * v) for a in np.linspace(0, 2 * math.pi, sides, endpoint=False)])
    for i in range(n - 1):
        for j in range(sides):
            k = (j + 1) % sides
            m.add([rings[i][j], rings[i][k], rings[i + 1][k], rings[i + 1][j]], colour((i + 0.5) / (n - 1)), (P[i] + P[i + 1]) / 2)
    for end, inner, k in ((0, 1, 0.0), (n - 1, n - 2, 1.0)):
        for j in range(0, sides, 1):
            m.add([P[end], rings[end][j], rings[end][(j + 1) % sides], rings[end][(j + 1) % sides]], colour(k), P[inner])
    return m


def box(w, h, d, col, div=1):
    m = Mesh(); a, b, e = w / 2, h / 2, d / 2
    for s in (-1, 1):
        m.add([(-a, -b, s * e), (a, -b, s * e), (a, b, s * e), (-a, b, s * e)], col, (0, 0, 0))
        m.add([(-a, s * b, -e), (a, s * b, -e), (a, s * b, e), (-a, s * b, e)], col, (0, 0, 0))
        m.add([(s * a, -b, -e), (s * a, b, -e), (s * a, b, e), (s * a, -b, e)], col, (0, 0, 0))
    return m


def draw(c, mesh, x, y, scale, R, persp=7.0, outline=16, shine=True):
    q = np.array(mesh.q) @ R.T; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    f = persp / (persp + q[:, :, 2:3]) if persp else np.ones_like(q[:, :, 2:3])
    s = q[:, :, :2] * f * scale + np.array([x, y])
    eye = np.array([0, 0, -persp if persp else -1e6]); vis = np.einsum("ij,ij->i", n, eye - q.mean(1)) > 0
    idx = np.nonzero(vis)[0]; idx = idx[np.argsort(-q[idx].mean(1)[:, 2])]
    def path(p):
        c.move_to(*p[0]); [c.line_to(*v) for v in p[1:]]; c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(outline)
    for i in idx: path(s[i])
    c.set_fill_rule(cairo.FILL_RULE_WINDING); c.stroke()
    lam = n @ L; half = L + np.array([0, 0, -1.0]); half /= np.linalg.norm(half); sp = n @ half
    c.set_line_width(1.6)
    for i in idx:
        l = lam[i]; k = 0.66 if l < 0.05 else (0.84 if l < 0.45 else 1.0); col = np.array(mesh.col[i]) * k
        if shine and sp[i] > 0.975: col = col * 0.25 + 0.75
        path(s[i]); c.set_source_rgb(*np.clip(col, 0, 1)); c.fill_preserve(); c.stroke()


# ---- models
def magnet(col, open_dir=1):
    """Horseshoe magnet, tips at x=0, opening towards +x (open_dir=1) or -x."""
    a = [(-1.15 + 1.0 * math.cos(t), math.sin(t), 0) for t in np.linspace(math.pi / 2, 1.5 * math.pi, 15)]
    p = [(x, 1.0, 0) for x in np.linspace(0, -1.0, 7)] + a + [(x, -1.0, 0) for x in np.linspace(-1.0, 0, 7)]
    if open_dir < 0: p = [(-x, y, z) for x, y, z in p]
    return tube(p, 0.36, lambda k: (0.86, 0.88, 0.90) if k < 0.075 or k > 0.925 else col, 18)


def padlock(lift):
    """lift 0 = shut, 1 = popped open."""
    up = -0.55 * lift
    a = [(0.55 * math.cos(t), -1.15 + 0.55 * math.sin(t) + up, 0) for t in np.linspace(math.pi, 2 * math.pi, 15)]
    p = [(-0.55, y + up, 0) for y in np.linspace(-0.45 - up, -1.1, 5)] + a + [(0.55, y + up, 0) for y in np.linspace(-1.1, -0.45, 5)]
    body = box(1.9, 1.55, 0.75, (0.96, 0.72, 0.16)).move((0, 0.3, 0))
    key = Mesh(); z = -0.39
    for j in range(16):
        t0, t1 = 2 * math.pi * j / 16, 2 * math.pi * (j + 1) / 16
        key.add([(0, 0.2, z), (0.2 * math.cos(t0), 0.2 + 0.2 * math.sin(t0), z), (0.2 * math.cos(t1), 0.2 + 0.2 * math.sin(t1), z)] * 1 +
                [(0.2 * math.cos(t1), 0.2 + 0.2 * math.sin(t1), z)], (0.13, 0.13, 0.13), (0, 0, 1))
    key.add([(-0.08, 0.3, z), (0.08, 0.3, z), (0.15, 0.72, z), (-0.15, 0.72, z)], (0.13, 0.13, 0.13), (0, 0, 1))
    return tube(p, 0.17, lambda k: (0.74, 0.78, 0.83), 14), body, key
