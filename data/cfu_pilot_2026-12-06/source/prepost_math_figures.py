#!/usr/bin/env python3
"""Black-and-white sketches for the Maths pre/post v3 question booklets.

Teacher reply r3 #8 ("Priority 2_ Check CFU and Pre_Post Assessments.docx", Mathematics teachers ticked Change: "Use simple
clear sketches / diagrams"; Mark approved 2026-12-14). Each figure supports a stem that already describes it in words: the
stem text is unchanged, and a figure shows only what the stem gives (the quantity asked for is left blank or marked "?").

Drawn with Pillow (in the venv) at 600 dpi, pure black on white, labels in Carlito (the metric twin of Calibri, the booklet
font) at 11 pt when printed at the stated width. Deterministic: the same code gives the same PNG bytes.

Used by the four Maths pre/post engines (prepost_v3_math_engine.py, prepost_v3_maths_engine.py, prepost_v3_maths_lib.py,
prepost_v3_math_lib.py): after a question's stem they call add(d, MODULE, code). Modules with no figures (and every
Essential Mathematics essmath_* unit) get nothing, so their booklets are unchanged.

Kept out of the unit builder files on purpose: the answer-letter pass (scripts/reletter/) parses those files.

Review copies:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_math_figures.py --out DIR   (writes every PNG)
"""
import io, math, os, sys
from PIL import Image, ImageDraw, ImageFont

DPI = 600
PX_PER_MM = DPI / 25.4
LW = 0.32        # main line width, mm
TW = 0.18        # thin line width (guides, dimension lines, grid), mm
PT = 11          # label size, points (booklet body text is Calibri 11)
_FONT_DIRS = ["/home/markk/.fonts/carlito/", "/usr/share/fonts/truetype/crosextra/"]
_FALLBACK = {"Regular": "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
             "Italic": "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf",
             "Bold": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"}
_fcache = {}


def font(style="Regular", pt=PT):
    k = (style, pt)
    if k not in _fcache:
        path = next((d + f"Carlito-{style}.ttf" for d in _FONT_DIRS if os.path.exists(d + f"Carlito-{style}.ttf")), _FALLBACK[style])
        _fcache[k] = ImageFont.truetype(path, round(pt * DPI / 72))
    return _fcache[k]


class Fig:
    """World coordinates (y up) mapped onto a canvas w_mm wide; height follows the aspect ratio."""

    def __init__(self, w_mm, xr, yr, margin=(6, 6, 5, 5), ky=1.0):
        ml, mr, mt, mb = margin
        self.s = (w_mm - ml - mr) / (xr[1] - xr[0])            # mm per world unit
        self.ky = ky                                           # vertical stretch (graphs only; 1 = same scale both ways)
        self.h_mm = mt + mb + self.s * ky * (yr[1] - yr[0])
        self._texts = []                                       # labels, drawn last on a white halo (see png)
        self.w_mm = w_mm
        self.x0, self.y1, self.ml, self.mt = xr[0], yr[1], ml, mt
        self.im = Image.new("L", (round(w_mm * PX_PER_MM), round(self.h_mm * PX_PER_MM)), 255)
        self.dr = ImageDraw.Draw(self.im)

    # --- coordinates
    def P(self, x, y):
        return ((self.ml + (x - self.x0) * self.s) * PX_PER_MM, (self.mt + (self.y1 - y) * self.s * self.ky) * PX_PER_MM)

    @staticmethod
    def px(mm):
        return mm * PX_PER_MM

    def wu(self, mm):   # mm -> world units
        return mm / self.s

    def wuy(self, mm):  # mm -> world units, vertical
        return mm / (self.s * self.ky)

    # --- lines
    def _poly_px(self, pts_px, w, dash):
        w = max(1, round(self.px(w)))
        if not dash:
            self.dr.line(pts_px, fill=0, width=w, joint="curve")
            r = w / 2
            for x, y in (pts_px[0], pts_px[-1]):
                self.dr.ellipse((x - r, y - r, x + r, y + r), fill=0)
            return
        on, off = self.px(dash[0]), self.px(dash[1])
        segs, cur, d, state = [], [pts_px[0]], 0.0, True
        for (xa, ya), (xb, yb) in zip(pts_px, pts_px[1:]):
            L = math.hypot(xb - xa, yb - ya); t = 0.0
            while L - t > 1e-9:
                lim = on if state else off
                step = min(lim - d, L - t)
                t += step; d += step
                p = (xa + (xb - xa) * t / L, ya + (yb - ya) * t / L)
                if state: cur.append(p)
                if d >= lim - 1e-9:
                    if state: segs.append(cur)
                    state = not state; d = 0.0; cur = [p]
        if state and len(cur) > 1: segs.append(cur)
        for sgm in segs:
            if len(sgm) > 1: self.dr.line(sgm, fill=0, width=w, joint="curve")

    def line(self, pts, w=LW, dash=None):
        self._poly_px([self.P(*p) for p in pts], w, dash)

    def poly(self, pts, w=LW, dash=None):
        self.line(list(pts) + [pts[0]], w, dash)

    def arc_pts(self, c, r, a0, a1, n=None):
        n = n or max(8, int(abs(a1 - a0) / 2))
        return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

    def arc(self, c, r, a0, a1, w=LW, dash=None):
        self.line(self.arc_pts(c, r, a0, a1), w, dash)

    def circle(self, c, r, w=LW, dash=None):
        self.arc(c, r, 0, 360, w, dash)

    def ellipse(self, c, rx, ry, a0=0, a1=360, w=LW, dash=None):
        n = max(16, int(abs(a1 - a0) / 2))
        pts = [(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        self.line(pts, w, dash)

    def dot(self, p, r_mm=0.7):
        x, y = self.P(*p); r = self.px(r_mm)
        self.dr.ellipse((x - r, y - r, x + r, y + r), fill=0)

    def arrow(self, p1, p2, w=LW, head_mm=2.2, dash=None):
        self.line([p1, p2], w, dash)
        (x1, y1), (x2, y2) = self.P(*p1), self.P(*p2)
        a = math.atan2(y2 - y1, x2 - x1); h = self.px(head_mm)
        pts = [(x2, y2), (x2 - h * math.cos(a - 0.38), y2 - h * math.sin(a - 0.38)), (x2 - h * math.cos(a + 0.38), y2 - h * math.sin(a + 0.38))]
        self.dr.polygon(pts, fill=0)

    # --- text
    def text(self, s, p, dx=0.0, dy=0.0, anchor="mm", style="Regular", pt=PT, halo=True):
        """Labels are stored and drawn last, each on a small white patch, so no line runs through a label."""
        x, y = self.P(*p)
        self._texts.append(((x + self.px(dx), y - self.px(dy)), s, font(style, pt), anchor, halo))

    def leader(self, s, target, at, pt=PT, style="Regular"):
        """Label s at the world point 'at' with a thin line to the world point 'target' (for regions too small to hold a label)."""
        self.line([at, target], TW)
        self.dot(target, 0.35)
        self.text(s, at, pt=pt, style=style)

    def tsize_mm(self, s, style="Regular", pt=PT):
        b = font(style, pt).getbbox(s)
        return (b[2] - b[0]) / PX_PER_MM, (b[3] - b[1]) / PX_PER_MM

    def label_out(self, s, p, direction, gap=1.4, style="Regular", pt=PT):
        """Label s next to point p, on the side given by direction (a world vector), clear of the point by gap mm."""
        L = math.hypot(*direction) or 1
        nx, ny = direction[0] / L, direction[1] / L
        w, h = self.tsize_mm(s, style, pt)
        d = gap + abs(nx) * w / 2 + abs(ny) * h / 2
        self.text(s, p, nx * d, ny * d, style=style, pt=pt)

    def side(self, a, b, s, away, gap=1.4, style="Regular"):
        """Label the side ab at its midpoint, on the side away from the point 'away'."""
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        nx, ny = -(b[1] - a[1]), b[0] - a[0]
        if (away[0] - m[0]) * nx + (away[1] - m[1]) * ny > 0: nx, ny = -nx, -ny
        self.label_out(s, m, (nx, ny), gap, style)

    def vertex(self, s, p, centroid, gap=1.2, style="Regular"):
        self.label_out(s, p, (p[0] - centroid[0], p[1] - centroid[1]), gap, style)

    # --- marks
    def right_angle(self, v, d1, d2, size_mm=2.4):
        k = self.wu(size_mm)
        u1 = _unit(d1); u2 = _unit(d2)
        a = (v[0] + u1[0] * k, v[1] + u1[1] * k); b = (v[0] + u2[0] * k, v[1] + u2[1] * k)
        c = (a[0] + u2[0] * k, a[1] + u2[1] * k)
        self.line([a, c, b], TW + 0.04)

    def angle(self, v, a0, a1, s=None, r_mm=5.0, label_mm=None, w=TW + 0.04):
        """Arc at vertex v from direction a0 to a1 (degrees, anticlockwise), with an optional label in the middle."""
        self.arc(v, self.wu(r_mm), a0, a1, w)
        if s:
            am = math.radians((a0 + a1) / 2)
            lr = label_mm if label_mm is not None else r_mm + 1.2
            self.label_out(s, (v[0] + self.wu(lr) * math.cos(am), v[1] + self.wu(lr) * math.sin(am)), (math.cos(am), math.sin(am)), gap=0.2)

    def dim(self, a, b, s, off_mm, gap=1.0, style="Regular"):
        """Dimension line parallel to ab, offset off_mm (positive = left of a->b), with end ticks and a label."""
        ux, uy = _unit((b[0] - a[0], b[1] - a[1])); nx, ny = -uy, ux
        o = self.wu(off_mm)
        a2 = (a[0] + nx * o, a[1] + ny * o); b2 = (b[0] + nx * o, b[1] + ny * o)
        self.arrow(a2, b2, TW, 1.6); self.arrow(b2, a2, TW, 1.6)
        t = self.wu(1.2)
        for p, q in ((a, a2), (b, b2)):
            self.line([(p[0] + nx * self.wu(0.6) * (1 if off_mm > 0 else -1), p[1] + ny * self.wu(0.6) * (1 if off_mm > 0 else -1)),
                       (q[0] + nx * t * (1 if off_mm > 0 else -1), q[1] + ny * t * (1 if off_mm > 0 else -1))], TW)
        m = ((a2[0] + b2[0]) / 2, (a2[1] + b2[1]) / 2)
        self.label_out(s, m, (nx * (1 if off_mm > 0 else -1), ny * (1 if off_mm > 0 else -1)), gap, style)

    def png(self):
        pad = self.px(0.35)
        for (xy, s, fnt, anchor, halo) in self._texts:
            if halo:
                l, t, r, btm = self.dr.textbbox(xy, s, font=fnt, anchor=anchor)
                self.dr.rectangle((l - pad, t - pad, r + pad, btm + pad), fill=255)
            self.dr.text(xy, s, fill=0, font=fnt, anchor=anchor)
        self._texts = []
        b = io.BytesIO()
        self.im.save(b, format="PNG", dpi=(DPI, DPI), optimize=False)
        return b.getvalue()


def _unit(v):
    L = math.hypot(*v) or 1
    return (v[0] / L, v[1] / L)


def _cen(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def _pol(c, r, a):
    return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))


# =========================================================================== shared drawings
def right_triangle(w, legs, labels, sides, mark=None, right_at=1):
    """Right-angled triangle; vertices V0 (top of vertical leg), V1 (right angle), V2 (end of horizontal leg).
    legs = (vertical, horizontal) in world units; labels = names of V0, V1, V2; sides = (V0V1, V1V2, V0V2) labels or None;
    mark = index of a vertex to mark with an angle arc (no label)."""
    a, b = legs
    V = [(0, a), (0, 0), (b, 0)]
    f = Fig(w, (-0.18 * b, 1.18 * b), (-0.22 * a, 1.16 * a))
    f.poly(V)
    c = _cen(*V)
    f.right_angle(V[1], (0, 1), (1, 0))
    for nm, p in zip(labels, V):
        f.vertex(nm, p, c, style="Regular")
    for s, (i, j) in zip(sides, ((0, 1), (1, 2), (0, 2))):
        if s: f.side(V[i], V[j], s, c)
    if mark is not None:
        p = V[mark]
        if mark == 0: f.angle(p, 270, 270 + math.degrees(math.atan2(b, a)), r_mm=4.0)
        if mark == 2: f.angle(p, 180 - math.degrees(math.atan2(a, b)), 180, r_mm=4.0)
    return f


def elevation(w, dist, ang, dist_lab, h_lab, ang_lab, tower="mast", obs_lab=None):
    """Vertical mast on level ground; observer at distance dist; line of sight to the top at angle ang."""
    h = dist * math.tan(math.radians(ang))
    F, T, O = (dist, 0), (dist, h), (0, 0)
    f = Fig(w, (-0.12 * dist, 1.22 * dist), (-0.2 * h - 0.1 * dist, 1.08 * h))
    f.line([(-0.08 * dist, 0), (1.12 * dist, 0)])          # ground
    f.line([F, T], LW + 0.15)                              # mast
    f.line([O, T], TW + 0.06)                              # line of sight
    f.right_angle(F, (0, 1), (-1, 0))
    f.angle(O, 0, ang, ang_lab, r_mm=7)
    f.side(O, F, dist_lab, (dist / 2, h))
    if h_lab: f.label_out(h_lab, (dist, h / 2), (1, 0), style="Italic" if len(h_lab) == 1 else "Regular")
    f.dot(O, 0.6)
    if obs_lab: f.label_out(obs_lab, O, (-1, 0.2))
    return f


# =========================================================================== figures by unit
def m2_4_R1():
    # right angle at B, AB = 3 cm, BC = 4 cm, AC = 5 cm
    return right_triangle(48, (3, 4), ("A", "B", "C"), ("3 cm", "4 cm", "5 cm"))


def m2_4_R3():
    # 3-4-5 triangle and a copy with every side twice as long; A is opposite the shortest side
    f = Fig(100, (-1, 17.5), (-1.8, 6.9))
    for x0, k in ((0, 1), (6.6, 2)):
        V = [(x0, 3 * k), (x0, 0), (x0 + 4 * k, 0)]
        f.poly(V); c = _cen(*V)
        f.right_angle(V[1], (0, 1), (1, 0))
        f.side(V[0], V[1], f"{3 * k} cm", c); f.side(V[1], V[2], f"{4 * k} cm", c); f.side(V[0], V[2], f"{5 * k} cm", c)
        f.angle(V[2], 180 - math.degrees(math.atan2(3, 4)), 180, r_mm=4.5)
        f.label_out("A", V[2], (1, 0.15))
    return f


def m2_4_E1():
    # right angle at Q; angle P marked
    V = [(0, 3), (0, 0), (4.2, 0)]   # R (top), Q (right angle), P
    f = Fig(46, (-0.9, 5.1), (-0.8, 3.6))
    f.poly(V); c = _cen(*V)
    f.right_angle(V[1], (0, 1), (1, 0))
    for nm, p in zip("RQP", V): f.vertex(nm, p, c)
    f.angle(V[2], 180 - math.degrees(math.atan2(3, 4.2)), 180, r_mm=4.0)
    return f


def m2_4_E2():
    # right angle at M, LM = 5 cm, MN = 12 cm, LN = 13 cm
    return right_triangle(62, (5, 12), ("L", "M", "N"), ("5 cm", "12 cm", "13 cm"))


def m2_4_A1():
    return elevation(58, 25, 35, "25 m", "h", "35°", obs_lab="P")   # the stem names the point P


def m2_4_A2():
    # angle 35°, side opposite it 7 cm, hypotenuse x cm
    hyp = 7 / math.sin(math.radians(35)); adj = hyp * math.cos(math.radians(35))
    V = [(adj, 7), (adj, 0), (0, 0)]        # top, right angle, the 35° vertex
    f = Fig(60, (-1.2, adj + 2.8), (-1.6, 8.0))
    f.poly(V); c = _cen(*V)
    f.right_angle(V[1], (0, 1), (-1, 0))
    f.angle(V[2], 0, 35, "35°", r_mm=7)
    f.side(V[0], V[1], "7 cm", c)
    f.side(V[0], V[2], "x cm", c)
    return f


def m2_4_A3():
    # cliff, boat, angle of depression 40° at the top; the angle at the boat is not marked
    h, ang = 6.0, 40
    d = h / math.tan(math.radians(ang))
    T, Fo, B = (0, h), (0, 0), (d, 0)
    f = Fig(66, (-2.6, d + 2.4), (-1.6, h + 1.4))
    f.line([(-2.2, 0), (d + 2.0, 0)])                      # sea level
    f.line([(-2.2, h), T, Fo], LW)                         # top of the cliff and its face
    f.line([(-2.2, 0), (-2.2, h)], TW, dash=(0.8, 0.8))
    f.line([T, (d + 1.6, h)], TW, dash=(1.6, 1.0))         # horizontal from the top
    f.line([T, B], TW + 0.06)                              # line of sight
    f.angle(T, -ang, 0, "40°", r_mm=8)
    f.text("horizontal", (d + 1.6, h), dy=2.4, anchor="rm", pt=9.5)
    f.text("cliff", (-1.1, h / 2), pt=10)
    f.dot(B, 0.6); f.text("boat", B, dy=-3.6, pt=10)
    return f


def m2_4_A4():
    # ladder 6 m at 30° to the ground; how high up the wall is asked
    L, ang = 6, 30
    top = (L * math.cos(math.radians(ang)), L * math.sin(math.radians(ang)))
    W0 = (top[0], 0)
    f = Fig(60, (-0.8, top[0] + 1.6), (-1.0, top[1] + 0.6))
    f.line([(-0.6, 0), (top[0] + 1.2, 0)])                 # ground
    f.line([W0, (top[0], top[1] + 0.4)], LW + 0.15)        # wall
    f.line([(0, 0), top], LW)                              # ladder
    f.right_angle(W0, (0, 1), (-1, 0))
    f.angle((0, 0), 0, ang, "30°", r_mm=8)
    f.side((0, 0), top, "6 m", (top[0], 0))
    f.label_out("?", (top[0], top[1] / 2), (1, 0))
    f.text("wall", (top[0], top[1] + 0.4), dx=1.0, dy=-1.6, anchor="lm", pt=10)
    return f


def m2_4_A5():
    return elevation(38, 20, 60, "20 m", "?", "60°")


def m2_4_W1():
    return elevation(50, 40, 50, "40 m", "h", "50°")


def m2_5_A1():
    # base 12 m, sloping side 10 m, perpendicular height 8 m (apex above the base, 6 m along)
    V = [(0, 0), (12, 0), (6, 8)]
    f = Fig(58, (-2.2, 14.2), (-2.2, 9.2))
    f.poly(V); c = _cen(*V)
    f.line([(6, 8), (6, 0)], TW + 0.04, dash=(1.0, 0.7)); f.right_angle((6, 0), (0, 1), (1, 0), 2.0)
    f.side(V[0], V[1], "12 m", c); f.side(V[0], V[2], "10 m", c)
    f.text("8 m", (6, 3.6), dx=1.2, anchor="lm")
    return f


def m2_5_A2():
    # two sides 8 m and 6 m with 30° between them
    B = (6 * math.cos(math.radians(30)), 6 * math.sin(math.radians(30)))
    V = [(0, 0), (8, 0), B]
    f = Fig(58, (-1.0, 9.4), (-1.6, 3.9))
    f.poly(V); c = _cen(*V)
    f.angle((0, 0), 0, 30, "30°", r_mm=8)
    f.side(V[0], V[1], "8 m", c); f.side(V[0], V[2], "6 m", c)
    return f


def m2_5_A3():
    # sides 5 cm, 5 cm, 6 cm (isosceles)
    V = [(0, 0), (6, 0), (3, 4)]
    f = Fig(42, (-1.9, 7.9), (-1.6, 4.7))
    f.poly(V); c = _cen(*V)
    f.side(V[0], V[1], "6 cm", c); f.side(V[0], V[2], "5 cm", c); f.side(V[1], V[2], "5 cm", c)
    return f


def m2_5_D2():
    # base 20 m, perpendicular height 15 m
    V = [(0, 0), (20, 0), (7, 15)]
    f = Fig(50, (-2.5, 22.5), (-3.6, 16.4))
    f.poly(V); c = _cen(*V)
    f.line([(7, 15), (7, 0)], TW + 0.04, dash=(1.0, 0.7)); f.right_angle((7, 0), (0, 1), (1, 0), 2.0)
    f.side(V[0], V[1], "20 m", c)
    f.text("15 m", (7, 6.5), dx=1.2, anchor="lm")
    return f


def m2_5_B1():
    # parallel sides 9 m and 5 m, 4 m apart, sloping side 5 m
    V = [(0, 0), (9, 0), (8, 4), (3, 4)]
    f = Fig(58, (-1.8, 10.6), (-1.8, 5.4))
    f.poly(V); c = _cen(*V)
    f.line([(3, 4), (3, 0)], TW + 0.04, dash=(1.0, 0.7)); f.right_angle((3, 0), (0, 1), (1, 0), 2.0)
    f.side(V[0], V[1], "9 m", c); f.side(V[3], V[2], "5 m", c); f.side(V[0], V[3], "5 m", c)
    f.text("4 m", (3, 1.9), dx=1.1, anchor="lm")
    return f


def m2_5_B2():
    # base 10 cm, sloping side 6 cm, perpendicular height 5 cm
    o = math.sqrt(36 - 25)
    V = [(0, 0), (10, 0), (10 + o, 5), (o, 5)]
    f = Fig(62, (-2.0, 14.6), (-1.8, 6.4))
    f.poly(V); c = _cen(*V)
    f.line([(o, 5), (o, 0)], TW + 0.04, dash=(1.0, 0.7)); f.right_angle((o, 0), (0, 1), (1, 0), 2.0)
    f.side(V[0], V[1], "10 cm", c); f.side(V[0], V[3], "6 cm", c)
    f.text("5 cm", (o, 2.4), dx=1.1, anchor="lm")
    return f


def m2_5_E1():
    # adjacent sides 10 cm and 6 cm, 30° between them
    o, hh = 6 * math.cos(math.radians(30)), 6 * math.sin(math.radians(30))
    V = [(0, 0), (10, 0), (10 + o, hh), (o, hh)]
    f = Fig(66, (-1.4, 16.6), (-1.6, 4.0))
    f.poly(V); c = _cen(*V)
    f.angle((0, 0), 0, 30, "30°", r_mm=8)
    f.side(V[0], V[1], "10 cm", c); f.side(V[0], V[3], "6 cm", c)
    return f


def m2_5_E3():
    # rhombus, sides 13 cm, perpendicular height 12 cm
    V = [(0, 0), (13, 0), (18, 12), (5, 12)]
    f = Fig(54, (-2.6, 20.0), (-2.6, 13.4))
    f.poly(V); c = _cen(*V)
    f.line([(5, 12), (5, 0)], TW + 0.04, dash=(1.0, 0.7)); f.right_angle((5, 0), (0, 1), (1, 0), 2.0)
    f.side(V[0], V[1], "13 cm", c)
    f.text("12 cm", (5, 5.6), dx=1.1, anchor="lm")
    return f


def _regular(f, n, side, apothem=None, ang_mark=False, side_lab=None, apo_lab=None):
    R = side / (2 * math.sin(math.pi / n))
    rot = -90 - 180 / n        # a flat side at the bottom
    V = [_pol((0, 0), R, rot + 360 * i / n) for i in range(n)]
    f.poly(V)
    for p in V: f.line([(0, 0), p], TW + 0.02)
    m = ((V[0][0] + V[1][0]) / 2, (V[0][1] + V[1][1]) / 2)
    if side_lab: f.side(V[0], V[1], side_lab, (0, 0))
    if apo_lab:
        f.line([(0, 0), m], TW + 0.04, dash=(0.9, 0.6)); f.right_angle(m, (0, 1), (1, 0), 1.6)
        f.leader(apo_lab, (0, m[1] * 0.55), (R * 1.12, m[1] * 1.12))
    if ang_mark:
        a0 = math.degrees(math.atan2(V[0][1], V[0][0])); a1 = math.degrees(math.atan2(V[1][1], V[1][0]))
        f.angle((0, 0), a0, a1, None, r_mm=3.2)
        f.text("?", (0, 0), dy=-5.6)
    f.dot((0, 0), 0.5)
    return V


def m2_5_C2():
    # regular octagon, sides 5 m, apothem 6 m, 8 triangles from the centre
    f = Fig(54, (-7.3, 10.3), (-8.4, 7.0))
    _regular(f, 8, 5, side_lab="5 m", apo_lab="6 m")
    return f


def m2_5_C3():
    # regular octagon divided into 8 equal triangles; the angle at the centre is asked
    f = Fig(44, (-7.0, 7.0), (-7.0, 7.0))
    _regular(f, 8, 5, ang_mark=True)
    return f


def m2_5_E2():
    # regular hexagon, sides 4 cm, apothem 3.5 cm, 6 triangles from the centre
    f = Fig(54, (-5.0, 7.8), (-5.4, 4.4))
    _regular(f, 6, 4, side_lab="4 cm", apo_lab="3.5 cm")
    return f


def m2_5_C4():
    # rectangle 20 m by 14 m with a rectangular corner 8 m by 5 m removed (top right)
    V = [(0, 0), (20, 0), (20, 9), (12, 9), (12, 14), (0, 14)]
    f = Fig(56, (-3.4, 22.4), (-2.6, 16.2))
    f.poly(V)
    f.line([(12, 14), (20, 14), (20, 9)], TW, dash=(1.0, 0.8))
    f.side((0, 0), (20, 0), "20 m", (10, 7)); f.side((0, 0), (0, 14), "14 m", (10, 7))
    f.side((12, 14), (20, 14), "8 m", (16, 5)); f.side((20, 9), (20, 14), "5 m", (10, 7))
    f.text("removed", (16, 11.5), pt=9.5)
    return f


def m2_5_W1():
    # rhombus with diagonals 10 cm and 24 cm
    V = [(-12, 0), (0, -5), (12, 0), (0, 5)]
    f = Fig(62, (-13.2, 20.0), (-10.0, 6.4))
    f.poly(V)
    f.line([(-12, 0), (12, 0)], TW + 0.04, dash=(1.0, 0.7)); f.line([(0, -5), (0, 5)], TW + 0.04, dash=(1.0, 0.7))
    f.right_angle((0, 0), (1, 0), (0, 1), 1.6)
    # the diagonals' lengths as dimension lines outside the rhombus (labels inside would cross its sides)
    f.dim((-12, 0), (12, 0), "24 cm", -(5 * f.s + 3.0))
    f.dim((0, -5), (0, 5), "10 cm", -(12 * f.s + 3.0))
    return f


def m2_6_D1():
    f = Fig(36, (-8.2, 8.2), (-8.2, 8.2))
    f.circle((0, 0), 7); f.line([(-7, 0), (7, 0)], TW + 0.06); f.dot((0, 0), 0.5)
    f.text("14 cm", (0, 0), dy=2.4)
    return f


def _sector(f, r, ang, r_lab, a_lab, start=0):
    O = (0, 0)
    f.line([_pol(O, r, start), O, _pol(O, r, start + ang)]); f.arc(O, r, start, start + ang)
    f.angle(O, start, start + ang, a_lab, r_mm=4.0)
    f.side(O, _pol(O, r, start), r_lab, _pol(O, r, start + ang))


def m2_6_D2():
    # sector, radius 28 cm, central angle 90°
    f = Fig(38, (-6.5, 30.5), (-6.0, 30.0))
    O = (0, 0)
    f.line([(28, 0), O, (0, 28)]); f.arc(O, 28, 0, 90)
    f.right_angle(O, (1, 0), (0, 1), 3.0)
    f.text("90°", O, dx=6.2, dy=6.0)
    f.side(O, (28, 0), "28 cm", (0, 28))
    return f


def m2_6_D4():
    # sprinkler arm 21 m sweeping through 120°
    f = Fig(48, (-13.5, 23.0), (-3.5, 20.5))
    _sector(f, 21, 120, "21 m", "120°")
    return f


def m2_6_N1():
    # circular bed radius 21 m with a circular pond radius 14 m in the middle
    f = Fig(54, (-22.5, 31.0), (-22.5, 22.5), margin=(3, 3, 3, 3))
    f.circle((0, 0), 21); f.circle((0, 0), 14); f.dot((0, 0), 0.5)
    f.line([(0, 0), _pol((0, 0), 21, 30)], TW + 0.06); f.line([(0, 0), _pol((0, 0), 14, 235)], TW + 0.06)
    f.leader("21 m", _pol((0, 0), 17.5, 30), (26.0, 19.0))
    f.label_out("14 m", _pol((0, 0), 7.0, 235), (0.82, -0.57), gap=0.8)
    f.text("pond", (-6.0, 5.0), pt=9.5)
    return f


def m2_6_N3():
    # annular sector between radii 14 m and 7 m, central angle 180°
    f = Fig(54, (-15.5, 15.5), (-5.5, 15.5))
    O = (0, 0)
    f.arc(O, 14, 0, 180); f.arc(O, 7, 0, 180)
    f.line([(-14, 0), (-7, 0)]); f.line([(7, 0), (14, 0)])
    f.line([(-7, 0), (7, 0)], TW, dash=(0.8, 0.6)); f.dot(O, 0.5)
    f.dim((0, 0), (14, 0), "14 m", -3.2)
    f.dim((0, 0), (-7, 0), "7 m", 3.2)
    f.text("180°", O, dy=4.4, pt=10)
    return f


def m2_6_G1():
    # circle radius 14 cm; a chord makes 90° at the centre
    f = Fig(40, (-16.5, 16.5), (-16.5, 16.5), margin=(3, 3, 3, 3))
    O = (0, 0); A = _pol(O, 14, -45); B = _pol(O, 14, 45)
    f.circle(O, 14); f.line([A, O, B], TW + 0.06); f.line([A, B])
    f.right_angle(O, _unit(A), _unit(B), 2.4)
    f.text("90°", O, dx=-4.2)
    f.side(O, B, "14 cm", A)
    return f


def m2_6_G3():
    # circular lid radius 7 cm; a straight crack cuts off a minor segment of area 14 cm²
    f = Fig(40, (-8.5, 10.5), (-10.5, 8.5), margin=(3, 3, 3, 3))
    O = (0, 0)
    f.circle(O, 7); f.dot(O, 0.5)
    A, B = _pol(O, 7, -50), _pol(O, 7, 50)
    f.line([A, B])
    f.line([O, _pol(O, 7, 160)], TW + 0.06); f.label_out("7 cm", _pol(O, 3.5, 160), (0.34, 0.94), gap=0.6)
    f.leader("14 cm²", (5.6, -0.6), (7.4, -9.0), pt=10)
    return f


def m2_6_L1():
    # two overlapping circular ponds; the common chord splits the common region into segments of 48 m² and 40 m²
    r1, r2, dd = 10.0, 11.0, 14.0
    xc = (dd * dd + r1 * r1 - r2 * r2) / (2 * dd)          # chord line x (from the first centre)
    yc = math.sqrt(r1 * r1 - xc * xc)
    f = Fig(66, (-11.5, dd + 12.5), (-15.5, 12.0), margin=(3, 3, 3, 3))
    f.circle((0, 0), r1); f.circle((dd, 0), r2)
    f.line([(xc, -yc), (xc, yc)])
    # the piece between the chord and the first circle's arc is a segment of the first circle (right of the chord)
    f.leader("48 m²", ((xc + r1) / 2, -1.0), (15.0, -14.0), pt=10)
    f.leader("40 m²", ((xc + dd - r2) / 2, -1.0), (-3.0, -14.0), pt=10)
    return f


def m2_6_E2():
    # circle of area 308 cm²; a chord cuts off a minor segment of area 40 cm²
    f = Fig(40, (-8.5, 10.5), (-10.5, 8.5), margin=(3, 3, 3, 3))
    O = (0, 0)
    f.circle(O, 7)
    A, B = _pol(O, 7, -60), _pol(O, 7, 60)
    f.line([A, B])
    f.leader("40 cm²", (5.3, -0.6), (7.4, -9.0), pt=10)
    return f


def m2_6_W1():
    # sector, radius 21 cm, central angle 60°
    f = Fig(42, (-3.0, 24.0), (-4.0, 20.5))
    _sector(f, 21, 60, "21 cm", "60°")
    return f


# ---- solids (oblique / simple perspective sketches)
def _cuboid(f, x0, l, h, dpt, labs, k=0.45, ang=35):
    ox, oy = dpt * k * math.cos(math.radians(ang)), dpt * k * math.sin(math.radians(ang))
    A, B, C, D = (x0, 0), (x0 + l, 0), (x0 + l, h), (x0, h)
    A2, B2, C2, D2 = [(p[0] + ox, p[1] + oy) for p in (A, B, C, D)]
    f.poly([A, B, C, D]); f.line([B, B2, C2, D2, D]); f.line([C, C2])
    f.line([A, A2], TW, dash=(0.9, 0.7)); f.line([A2, B2], TW, dash=(0.9, 0.7)); f.line([A2, D2], TW, dash=(0.9, 0.7))
    cen = (x0 + l / 2 + ox / 2, h / 2 + oy / 2)
    if labs[0]: f.side(A, B, labs[0], cen)
    if labs[1]: f.side(B, B2, labs[1], cen)
    if labs[2]: f.side(D, A, labs[2], cen)
    return ox, oy


def m2_7_SA1():
    # closed box 6 cm by 4 cm by 3 cm
    f = Fig(56, (-2.6, 9.6), (-1.6, 5.2))
    _cuboid(f, 0, 6, 3, 4, ("6 cm", "4 cm", "3 cm"))
    return f


def _cone(f, c, r, h, ry_k=0.32, slant=None, vert=None, rad=None, dash_axis=True):
    ry = r * ry_k
    A = (c[0], c[1] + h)
    f.ellipse(c, r, ry, 180, 360)                          # front half of the base
    f.ellipse(c, r, ry, 0, 180, TW, dash=(0.9, 0.7))        # back half, hidden
    f.line([(c[0] - r, c[1]), A, (c[0] + r, c[1])])
    if rad:   # radius label below the front of the base
        f.line([c, (c[0] + r, c[1])], TW + 0.04, dash=(0.9, 0.6)); f.label_out(rad, (c[0] + r / 2, c[1] - 0.87 * ry), (0, -1), gap=0.8)
    if vert:  # dashed axis inside; its length shown by a dimension line outside on the left
        f.line([c, A], TW + 0.04, dash=(0.9, 0.6)); f.right_angle(c, (0, 1), (1, 0), 1.6)
        xd = c[0] - r - f.wu(2.6)
        f.line([A, (xd - f.wu(0.8), A[1])], TW, dash=(0.4, 0.6)); f.line([(c[0] - r - f.wu(0.6), c[1]), (xd - f.wu(0.8), c[1])], TW, dash=(0.4, 0.6))
        f.dim((xd, c[1]), (xd, A[1]), vert, 0.01)
    if slant:
        f.side((c[0] + r, c[1]), A, slant, c)
    f.dot(c, 0.45)
    return A


def m2_7_SA2():
    # square-based pyramid roof: base side 10 m, vertical height 12 m, slant height 13 m
    return _pyramid(10, 12, "10 m", "12 m", "13 m", 54)


def _pyramid(b, h, blab, hlab, slab, w):
    k, ang = 0.5, 30
    ox, oy = b * k * math.cos(math.radians(ang)), b * k * math.sin(math.radians(ang))
    A, B, C, D = (0, 0), (b, 0), (b + ox, oy), (ox, oy)
    O = ((b + ox) / 2, oy / 2); T = (O[0], O[1] + h); M = (b / 2, 0)
    f = Fig(w, (-0.25 * b, 1.62 * b + ox * 0.2), (-0.25 * b, h + oy * 0.2 + 0.08 * b))
    f.line([A, B, C]); f.line([A, T, B]); f.line([T, C])
    f.line([A, D], TW, dash=(0.9, 0.7)); f.line([D, C], TW, dash=(0.9, 0.7)); f.line([D, T], TW, dash=(0.9, 0.7))
    f.line([O, T], TW + 0.04, dash=(0.9, 0.6)); f.line([M, T], TW + 0.04)      # vertical height (hidden, dashed); slant height (on the front face)
    f.dot(O, 0.45)
    f.side(A, B, blab, T)
    f.leader(hlab, (O[0], O[1] + h * 0.3), (1.42 * b, h * 0.85))
    f.leader(slab, ((M[0] * 0.6 + T[0] * 0.4), (M[1] * 0.6 + T[1] * 0.4)), (-0.12 * b, h * 0.62))
    return f


def m2_7_SA3():
    # cone, base radius 7 cm, slant height 10 cm
    h = math.sqrt(100 - 49)
    f = Fig(40, (-9.0, 12.6), (-5.0, h + 1.0))
    _cone(f, (0, 0), 7, h, slant="10 cm", rad="7 cm")
    return f


def _sphere(f, c, r, lab):
    f.circle(c, r); f.ellipse(c, r, r * 0.28, 180, 360, TW); f.ellipse(c, r, r * 0.28, 0, 180, TW, dash=(0.9, 0.7))
    f.line([c, (c[0] + r, c[1])], TW + 0.06); f.dot(c, 0.45)
    f.label_out(lab, (c[0] + r / 2, c[1]), (0, 1), gap=0.8)


def m2_7_SA4():
    f = Fig(36, (-8.5, 8.5), (-8.5, 8.5), margin=(3, 3, 3, 3))
    _sphere(f, (0, 0), 7, "7 cm")
    return f


def m2_7_SV1():
    f = Fig(34, (-7.5, 7.5), (-7.5, 7.5), margin=(3, 3, 3, 3))
    _sphere(f, (0, 0), 6, "6 cm")
    return f


def _cylinder(f, r, h, ry_k=0.3, rlab=None, hlab=None, top_hidden_back=True):
    ry = r * ry_k
    f.ellipse((0, 0), r, ry, 180, 360); f.ellipse((0, 0), r, ry, 0, 180, TW, dash=(0.9, 0.7))
    f.line([(-r, 0), (-r, h)]); f.line([(r, 0), (r, h)])
    if rlab:
        f.line([(0, 0), (r, 0)], TW + 0.04, dash=(0.9, 0.6)); f.dot((0, 0), 0.45)
        f.label_out(rlab, (r / 2, -0.87 * ry), (0, -1), gap=0.8)
    if hlab:
        f.label_out(hlab, (r, h / 2), (1, 0))
    return ry


def m2_7_SA5():
    # cylinder radius 7 cm, height 8 cm, hemisphere of radius 7 cm on top, base closed
    f = Fig(40, (-9.5, 14.0), (-4.4, 16.2))
    ry = _cylinder(f, 7, 8, rlab="7 cm", hlab="8 cm")
    f.ellipse((0, 8), 7, ry, 180, 360, TW); f.ellipse((0, 8), 7, ry, 0, 180, TW, dash=(0.9, 0.7))
    f.arc((0, 8), 7, 0, 180)
    return f


def m2_7_CV1():
    # cylinder radius 7 cm, height 10 cm, cone of the same radius and height 6 cm on top
    f = Fig(46, (-16.0, 14.4), (-4.4, 17.2))
    ry = _cylinder(f, 7, 10, rlab="7 cm", hlab="10 cm")
    f.ellipse((0, 10), 7, ry, 180, 360, TW); f.ellipse((0, 10), 7, ry, 0, 180, TW, dash=(0.9, 0.7))
    f.line([(-7, 10), (0, 16), (7, 10)])
    f.line([(0, 10), (0, 16)], TW + 0.04, dash=(0.9, 0.6))
    xd = -7 - f.wu(2.6)
    f.line([(0, 16), (xd - f.wu(0.8), 16)], TW, dash=(0.4, 0.6)); f.line([(-7 - f.wu(0.6), 10), (xd - f.wu(0.8), 10)], TW, dash=(0.4, 0.6))
    f.dim((xd, 10), (xd, 16), "6 cm", 0.01)
    return f


def m2_7_V1():
    f = Fig(42, (-15.5, 8.6), (-4.6, 10.0))
    _cone(f, (0, 0), 7, 9, vert="9 cm", rad="7 cm")
    return f


def m2_7_V2():
    return _pyramid(12, 8, "12 m", "8 m", "10 m", 56)


def m2_7_V4():
    f = Fig(44, (-7.8, 6.2), (-2.3, 4.6))
    _cone(f, (0, 0), 3, 4, vert="4 cm", rad="3 cm", slant="5 cm")
    return f


def m2_7_V5():
    # cone height 12 cm, base radius 6 cm; a small cone of height 4 cm and base radius 2 cm cut off its top
    f = Fig(52, (-11.4, 11.6), (-3.8, 13.0))
    r, h, ry_k = 6, 12, 0.3
    f.ellipse((0, 0), r, r * ry_k, 180, 360); f.ellipse((0, 0), r, r * ry_k, 0, 180, TW, dash=(0.9, 0.7))
    f.line([(-r, 0), (-2, 8)]); f.line([(r, 0), (2, 8)])
    f.ellipse((0, 8), 2, 2 * ry_k, 0, 360, TW + 0.06)
    f.line([(-2, 8), (0, 12), (2, 8)], TW, dash=(0.9, 0.7))   # the small cone that is cut off
    f.line([(0, 0), (0, 12)], TW, dash=(0.6, 0.6))
    f.line([(0, 0), (r, 0)], TW + 0.04, dash=(0.9, 0.6)); f.label_out("6 cm", (3, -0.87 * r * ry_k), (0, -1), gap=0.8)
    f.line([(0, 8), (2, 8)], TW + 0.04)
    f.leader("2 cm", (1.0, 8), (4.6, 9.6), pt=10)
    f.dim((r + 1.2, 0), (r + 1.2, 12), "12 cm", -2.0)
    f.dim((-r - 0.6, 8), (-r - 0.6, 12), "4 cm", 2.0)
    f.line([(-r - 0.6 - 0.2, 12), (0, 12)], TW, dash=(0.4, 0.6))
    f.line([(-r - 0.6 - 0.2, 8), (-2, 8)], TW, dash=(0.4, 0.6))
    f.line([(0, 12), (r + 1.2 + 0.4, 12)], TW, dash=(0.4, 0.6))
    return f


def m2_7_E3():
    f = Fig(40, (-16.5, 8.6), (-4.6, 16.0))
    _cone(f, (0, 0), 7, 15, vert="15 cm", rad="7 cm")
    return f


def m2_7_W1():
    # Box A, a cube of edge 6 cm; Box B, a closed box 4 cm by 4 cm by 11.5 cm
    f = Fig(84, (-2.4, 23.0), (-3.2, 14.0))
    _cuboid(f, 0, 6, 6, 6, ("6 cm", "6 cm", "6 cm"))
    _cuboid(f, 14, 4, 11.5, 4, ("4 cm", "4 cm", "11.5 cm"))
    f.text("Box A", (3.5, -2.6), style="Bold"); f.text("Box B", (15.5, -2.6), style="Bold")
    return f


def m2_8_V6():
    # Kamau: 3 km east and 2 km north, then 1 km east and 4 km north (no grid; the resultant is not drawn)
    f = Fig(62, (-3.6, 7.0), (-1.2, 7.2))
    P = [(0, 0), (3, 0), (3, 2), (4, 2), (4, 6)]
    for a, b in zip(P, P[1:]): f.arrow(a, b, LW, 2.0)
    f.dot((0, 0), 0.6); f.text("Start", (0, 0), dx=-1.4, anchor="rm", pt=10)
    f.text("3 km", (1.5, 0), dy=-3.0, pt=10); f.text("2 km", (3, 1.0), dx=1.2, anchor="lm", pt=10)
    f.text("1 km", (3.25, 2), dy=2.6, pt=10); f.text("4 km", (4, 4), dx=1.2, anchor="lm", pt=10)
    f.arrow((-2.4, 4.4), (-2.4, 6.4), TW + 0.06, 1.6); f.text("N", (-2.4, 6.4), dy=2.4, style="Bold", pt=10)
    return f


def m2_8_V11():
    # boat: 9 km east, then 12 km north; the straight-line distance from the start is asked
    f = Fig(50, (-6.4, 13.4), (-2.6, 13.2))
    f.arrow((0, 0), (9, 0), LW, 2.0); f.arrow((9, 0), (9, 12), LW, 2.0)
    f.line([(0, 0), (9, 12)], TW + 0.06, dash=(1.2, 0.8))
    f.right_angle((9, 0), (-1, 0), (0, 1), 2.0)
    f.dot((0, 0), 0.6); f.text("Start", (0, 0), dx=-1.4, anchor="rm", pt=10)
    f.label_out("9 km", (4.5, 0), (0, -1), gap=0.9); f.label_out("12 km", (9, 6), (1, 0), gap=0.9)
    f.label_out("?", (4.5, 6), (-0.8, 0.6), gap=0.8)
    f.arrow((-4.0, 8.6), (-4.0, 11.4), TW + 0.06, 1.6); f.text("N", (-4.0, 11.4), dy=2.4, style="Bold", pt=10)
    return f


# ---- graphs
def _axes(f, xmax, ymax, xt, yt, xlab, ylab, grid=True, xtl=None, ytl=None):
    if grid:
        for x in xt:
            if x: f.line([(x, 0), (x, ymax)], 0.08)
        for y in yt:
            if y: f.line([(0, y), (xmax, y)], 0.08)
    f.arrow((0, 0), (xmax * 1.06, 0), TW + 0.08, 1.8); f.arrow((0, 0), (0, ymax * 1.08), TW + 0.08, 1.8)
    for x in xt:
        f.line([(x, 0), (x, -f.wuy(1.0))], TW); f.text(str(x) if xtl is None else xtl(x), (x, 0), dy=-3.0, pt=9.5)
    for y in yt:
        if y == 0: continue
        f.line([(0, y), (-f.wu(1.0), y)], TW); f.text(str(y) if ytl is None else ytl(y), (0, y), dx=-1.8, anchor="rm", pt=9.5)
    f.text(xlab, (xmax / 2, 0), dy=-7.6, pt=10)
    f.text(ylab, (0, ymax * 1.08), dy=3.6, dx=-2.0, anchor="lm", pt=10)


def m2_9_I9():
    # displacement from Nakuru: 0 km at 0 min, 6 km at 10 min, 10 km at 20 min, 12 km at 30 min, joined by straight lines
    f = Fig(74, (0, 34), (0, 14.4), margin=(12, 5, 9, 13), ky=1.3)
    _axes(f, 32, 13, [0, 10, 20, 30], [0, 2, 4, 6, 8, 10, 12], "Time (minutes)", "Displacement from Nakuru (km)")
    pts = [(0, 0), (10, 6), (20, 10), (30, 12)]
    f.line(pts, LW)
    for p in pts: f.dot(p, 0.75)
    return f


def m2_9_I10():
    # a straight line through (20 min, 12 km) and (40 min, 22 km)
    f = Fig(74, (0, 54), (0, 28), margin=(12, 5, 9, 13))
    _axes(f, 50, 26, [0, 10, 20, 30, 40, 50], [0, 5, 10, 15, 20, 25], "Time (minutes)", "Displacement (km)", grid=False)
    g = 0.5
    f.line([(14, 12 - 6 * g), (46, 22 + 6 * g)], LW)
    for (x, y) in ((20, 12), (40, 22)):
        f.dot((x, y), 0.8)
        f.line([(x, 0), (x, y)], TW, dash=(0.7, 0.6)); f.line([(0, y), (x, y)], TW, dash=(0.7, 0.6))
    f.text("(20, 12)", (20, 12), dx=1.6, dy=-2.2, anchor="lm", pt=9.5)
    f.text("(40, 22)", (40, 22), dx=1.6, dy=-2.2, anchor="lm", pt=9.5)
    return f


def m2_9_I12():
    # velocity rises steadily from 0 m/s to 12 m/s in 4 s, then stays at 12 m/s for 6 s
    f = Fig(72, (0, 11.6), (0, 15), margin=(12, 5, 9, 13), ky=0.36)
    _axes(f, 11, 14, list(range(0, 11, 2)), [0, 4, 8, 12], "Time (s)", "Velocity (m/s)")
    f.line([(0, 0), (4, 12), (10, 12)], LW)
    f.line([(10, 0), (10, 12)], TW, dash=(0.7, 0.6))
    return f


# ---- statistics tables (printed as figures; the stems refer to "the table in I2" / "the table in I10")
def _table_fig(rows, colw, w_mm, rowh=6.4):
    W = sum(colw); H = rowh * len(rows)
    f = Fig(w_mm, (0, W), (0, H), margin=(1, 1, 1, 1))
    f.poly([(0, 0), (W, 0), (W, H), (0, H)], TW + 0.08)
    for i in range(1, len(rows)): f.line([(0, H - i * rowh), (W, H - i * rowh)], TW + 0.04)
    x = 0
    for j, cw in enumerate(colw[:-1]):
        x += cw; f.line([(x, 0), (x, H)], TW + 0.04)
    for i, r in enumerate(rows):
        x = 0
        for j, (cw, s) in enumerate(zip(colw, r)):
            y = H - (i + 0.5) * rowh
            if j == 0: f.text(s, (x + 1.6, y), anchor="lm", style="Bold", pt=10)
            else: f.text(s, (x + cw / 2, y), pt=10)
            x += cw
    return f


def m3_1_I2():
    return _table_fig([["Days absent", "1", "2", "3", "4", "5"], ["Number of learners", "6", "5", "4", "3", "2"]],
                      [38, 11, 11, 11, 11, 11], 95)


def m3_1_I10():
    return _table_fig([["Waiting time (minutes)", "0 to <10", "10 to <20", "20 to <30", "30 to <40"], ["Number of patients", "5", "6", "1", "8"]],
                      [42, 21, 21, 21, 21], 128)


def m3_1_W1():
    # the W1 intro says "The table shows the goals scored ... in 10 matches"; printed as a table (teacher reply r3 #8)
    return _table_fig([["Goals in a match", "1", "2", "3", "4", "5"], ["Number of matches", "3", "3", "2", "1", "1"]],
                      [38, 11, 11, 11, 11, 11], 95)


def m3_1_I13():
    # the two classes on the time axis with their numbers of patients; column heights are what is asked, so none is drawn
    f = Fig(78, (0, 36), (0, 13), margin=(12, 5, 6, 13), ky=0.8)
    f.arrow((0, 0), (34, 0), TW + 0.08, 1.8); f.arrow((0, 0), (0, 12.5), TW + 0.08, 1.8)
    for x in (0, 10, 20, 30):
        f.line([(x, 0), (x, -f.wuy(1.0))], TW); f.text(str(x), (x, 0), dy=-3.0, pt=9.5)
    f.text("Waiting time (minutes)", (16, 0), dy=-7.6, pt=10)
    # no label on the vertical axis: the stem does not name frequency density, and naming it would cue the answer
    for a, b, s in ((0, 10, "8 patients"), (10, 30, "12 patients")):
        y = 2.2
        f.line([(a, 0), (a, y + 0.8)], TW, dash=(0.6, 0.5)); f.line([(b, 0), (b, y + 0.8)], TW, dash=(0.6, 0.5))
        f.arrow(((a + b) / 2, y), (a + 0.15, y), TW, 1.4); f.arrow(((a + b) / 2, y), (b - 0.15, y), TW, 1.4)
        f.text(s, ((a + b) / 2, y), dy=2.6, pt=10)
    f.text("?", (5, 7.5)); f.text("?", (20, 7.5))
    return f


def m3_2_T1():
    # two independent days, rain 3/5 each day; 'No rain' branches and the outcome probabilities are left blank
    f = Fig(80, (0, 30), (-8, 8.4), margin=(3, 3, 6, 2))
    S0 = (0, 0); D1 = [(12, 4.4), (12, -4.4)]
    f.text("Day 1", (12, 8.4), dy=1.2, style="Bold", pt=10); f.text("Day 2", (26.5, 8.4), dy=1.2, style="Bold", pt=10)
    f.dot(S0, 0.6)
    for (p, nm, pr) in ((D1[0], "Rain", "3/5"), (D1[1], "No rain", "")):
        f.line([(0.4, 0), (p[0] - 0.2, p[1])], TW + 0.08)
        f.text(nm, p, dx=1.0, anchor="lm", pt=10)
        if pr: f.text(pr, ((p[0]) / 2, p[1] / 2), dy=3.0 if p[1] > 0 else -3.0, pt=10)
        bx = p[0] + f.wu(1.0) + f.tsize_mm(nm, pt=10)[0] / f.s + 0.8
        for (dy2, nm2, pr2) in ((2.2, "Rain", "3/5"), (-2.2, "No rain", "")):
            q = (bx + 6.5, p[1] + dy2)
            f.line([(bx, p[1]), (q[0] - 0.2, q[1])], TW + 0.08)
            f.text(nm2, q, dx=1.0, anchor="lm", pt=10)
            if pr2: f.text(pr2, ((bx + q[0]) / 2, (p[1] + q[1]) / 2), dx=-1.2, dy=2.4, pt=10)
    return f


def m2_1_I2():
    # a side of 6 cm in the small triangle matches a side of 15 cm in the similar large triangle
    f = Fig(76, (-1, 25.0), (-3.4, 9.6))
    for x0, k, s in ((0, 1, "6 cm"), (8.0, 2.5, "15 cm")):
        V = [(x0, 0), (x0 + 6 * k, 0), (x0 + 2 * k, 3.6 * k)]
        f.poly(V); f.side(V[0], V[1], s, _cen(*V))
    return f


def m2_2_I6():
    # point P, 3 cm from a mirror line (the image is asked, so it is not drawn)
    f = Fig(48, (-4.6, 3.8), (-2.4, 2.4))
    f.line([(0, -2.2), (0, 2.2)], LW)
    f.text("mirror line", (0, 2.2), dx=1.0, dy=-1.6, anchor="lm", pt=9.5)
    P = (-3, 0); f.dot(P, 0.7); f.text("P", P, dx=-1.6, anchor="rm")
    f.dim(P, (0, 0), "3 cm", -3.0)
    f.line([P, (0, 0)], TW, dash=(0.6, 0.5))
    return f


def m1_3_E5():
    # path of width w all round a plot 12 m long and 8 m wide (the outer length is asked, so it is not labelled)
    w = 1.6
    f = Fig(62, (-w - 1.2, 12 + w + 4.2), (-w - 2.2, 8 + w + 1.4))
    f.poly([(-w, -w), (12 + w, -w), (12 + w, 8 + w), (-w, 8 + w)])
    f.poly([(0, 0), (12, 0), (12, 8), (0, 8)])
    f.text("plot", (6, 4.6), pt=10)
    f.text("12 m", (6, 0), dy=2.6); f.text("8 m", (0, 4), dx=1.2, anchor="lm")
    f.dim((12, 4), (12 + w, 4), "w", 0.01, style="Italic")
    f.dim((6, 8), (6, 8 + w), "w", 0.01, style="Italic")
    f.leader("path", (12 + w / 2, -w / 2), (12 + w + 1.6, -w - 1.0), pt=10)
    return f


# module -> {code: (drawing function, printed width in cm)}; the width is the canvas width (labels print at 11 pt)
FIGS = {
    "math_1_3": {"E5": m1_3_E5},
    "math_2_1": {"I2": m2_1_I2},
    "math_2_2": {"I6": m2_2_I6},
    "math_2_4": {"R1": m2_4_R1, "R2": m2_4_R1, "R3": m2_4_R3, "E1": m2_4_E1, "E2": m2_4_E2, "A1": m2_4_A1, "A2": m2_4_A2, "A3": m2_4_A3,
                 "A4": m2_4_A4, "A5": m2_4_A5, "W1": m2_4_W1},
    "math_2_5": {"A1": m2_5_A1, "A2": m2_5_A2, "A3": m2_5_A3, "D2": m2_5_D2, "B1": m2_5_B1, "B2": m2_5_B2, "E1": m2_5_E1,
                 "E3": m2_5_E3, "C2": m2_5_C2, "C3": m2_5_C3, "E2": m2_5_E2, "C4": m2_5_C4, "W1": m2_5_W1},
    "math_2_6": {"D1": m2_6_D1, "D2": m2_6_D2, "D4": m2_6_D4, "N1": m2_6_N1, "N3": m2_6_N3, "G1": m2_6_G1, "G3": m2_6_G3,
                 "L1": m2_6_L1, "E2": m2_6_E2, "W1": m2_6_W1},
    "math_2_7": {"SA1": m2_7_SA1, "SA2": m2_7_SA2, "SA3": m2_7_SA3, "SA4": m2_7_SA4, "SA5": m2_7_SA5, "V1": m2_7_V1,
                 "V2": m2_7_V2, "V4": m2_7_V4, "V5": m2_7_V5, "SV1": m2_7_SV1, "CV1": m2_7_CV1, "E3": m2_7_E3, "W1": m2_7_W1},
    "math_2_8": {"V6": m2_8_V6, "V11": m2_8_V11},
    "math_2_9": {"I9": m2_9_I9, "I10": m2_9_I10, "I12": m2_9_I12},
    "math_3_1": {"I2": m3_1_I2, "I10": m3_1_I10, "I13": m3_1_I13, "W1": m3_1_W1},
    "math_3_2": {"T1": m3_2_T1, "T2": m3_2_T1},
}
_cache = {}


def figure(module, code):
    """-> (png bytes, width_mm) or None."""
    fn = FIGS.get(module, {}).get(code)
    if fn is None: return None
    k = (module, code)
    if k not in _cache:
        f = fn(); _cache[k] = (f.png(), f.w_mm)
    return _cache[k]


def add(d, module, code, indent_twips=500):
    """Insert the figure for (module, code), if any, as its own paragraph (kept with the options below it)."""
    fg = figure(module, code)
    if fg is None: return None
    from docx.shared import Pt, Emu, Mm
    data, w_mm = fg
    p = d.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(2); pf.space_after = Pt(4); pf.keep_with_next = True; pf.left_indent = Emu(indent_twips * 635)
    p.add_run().add_picture(io.BytesIO(data), width=Mm(w_mm))
    return p


def count(module):
    return len(FIGS.get(module, {}))


# One line for the booklet's title box, only in booklets that carry sketches (module has figures).
NOTE = "The diagrams are sketches and are not drawn to scale. Use the measurements given in the question."


def note(module, codes=None):
    """The title-box line, only for a booklet that carries at least one sketch (codes = the codes printed in that paper)."""
    have = FIGS.get(module, {})
    if codes is not None: return NOTE if any(c in have for c in codes) else None
    return NOTE if have else None


def buildlog_line(module, default):
    """Build Log 'diagrams' bullet: the old text for a unit without sketches, else a list of the sketched items."""
    have = FIGS.get(module, {})
    if not have: return default
    return (f"Sketches (teacher reply r3 #8, Priority 2 #8; Mark 2026-12-14): {len(have)} small black-and-white sketches, each printed "
            f"after its stem: {', '.join(have)}. A sketch shows only what its stem already gives (the quantity asked for is not drawn, "
            "or is marked ?, h or x); stems, options and keys are unchanged. The booklet says the sketches are not drawn to scale. "
            "Black and white only; no colour-dependent item.")


# =========================================================================== column vectors (teacher reply r3 #8)
# The unit files keep writing a column vector as "(x over y)" (the answer-letter pass and the checks read that text).
# When a paragraph is written, each "(x over y)" is printed as a stacked column: a Word equation (OMML) with a
# two-row matrix in round brackets. A hidden run with the original "(x over y)" text sits just before each column, so
# every text-reading tool (prepost_check_maths.py, scripts/reletter/key_integrity.py, the question register) still reads
# the same text as before; hidden text is not printed or exported to PDF.
import re as _re
VEC = _re.compile(r"\(([^()]+?) over ([^()]+?)\)")
_M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def has_vector(text):
    return bool(text) and " over " in text and VEC.search(text) is not None


def _el(tag, ns=_M, **attrs):
    from lxml import etree
    e = etree.Element("{%s}%s" % (ns, tag))
    for k, v in attrs.items(): e.set("{%s}%s" % (ns, k), v)
    return e


def _rpr(size_pt, bold):
    rpr = _el("rPr", _W)
    f = _el("rFonts", _W, ascii="Cambria Math", hAnsi="Cambria Math")
    rpr.append(f)
    if bold: rpr.append(_el("b", _W))
    if size_pt:
        rpr.append(_el("sz", _W, val=str(round(size_pt * 2)))); rpr.append(_el("szCs", _W, val=str(round(size_pt * 2))))
    return rpr


def column_omml(top, bottom, size_pt=11, bold=False):
    """<m:oMath> with ( top / bottom ) as a 2 x 1 matrix in round brackets."""
    om = _el("oMath"); dd = _el("d"); dpr = _el("dPr"); cp = _el("ctrlPr"); cp.append(_rpr(size_pt, bold)); dpr.append(cp); dd.append(dpr)
    e = _el("e"); m = _el("m"); mpr = _el("mPr"); mcs = _el("mcs"); mc = _el("mc"); mcpr = _el("mcPr")
    mcpr.append(_el("count", val="1")); mcpr.append(_el("mcJc", val="center")); mc.append(mcpr); mcs.append(mc); mpr.append(mcs)
    cp2 = _el("ctrlPr"); cp2.append(_rpr(size_pt, bold)); mpr.append(cp2); m.append(mpr)
    for s in (top, bottom):
        mr = _el("mr"); me = _el("e"); r = _el("r"); r.append(_rpr(size_pt, bold))
        t = _el("t"); t.text = s.strip(); r.append(t); me.append(r); mr.append(me); m.append(mr)
    e.append(m); dd.append(e); om.append(dd)
    return om


def write_with_vectors(p, text, mk_run, size_pt=11, bold=False):
    """Write text into paragraph p with mk_run(segment) for the plain parts; every "(x over y)" becomes a hidden text run
    plus a stacked column equation. Returns the last run made."""
    pos, last = 0, None
    for mt in VEC.finditer(text):
        if mt.start() > pos: last = mk_run(text[pos:mt.start()])
        h = mk_run(mt.group(0)); h.font.hidden = True; last = h
        p._p.append(column_omml(mt.group(1), mt.group(2), size_pt or 11, bold))
        pos = mt.end()
    if pos < len(text): last = mk_run(text[pos:])
    return last


if __name__ == "__main__":
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]; os.makedirs(out, exist_ok=True); n = 0
        for m in FIGS:
            for c in FIGS[m]:
                data, _ = figure(m, c)
                open(os.path.join(out, f"{m}_{c}.png"), "wb").write(data); n += 1
        print("wrote", n, "figures to", out)
