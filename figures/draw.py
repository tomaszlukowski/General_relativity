"""Small drawing helpers used by make_figures.py.

Coordinates are in points with the y-axis pointing DOWN, like in an image
editor, so (0, 0) is the top-left corner of the picture.
"""
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, PathPatch, Polygon
from matplotlib.path import Path

plt.rcParams.update({
    "font.family": ["cmr10", "STIXGeneral"],  # same look as the formulae in the notes
    "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True,
    "svg.hashsalt": "general-relativity",  # reproducible output
})

BLACK, RED, GREEN = "#111111", "#d8301f", "#2f8f2f"
BLUE, PURPLE = "#1667d9", "#8a1fb0"
DASH, DOT = (0, (6, 4)), (0, (1.2, 2))
LW = 1.5


def smooth(points, n=24):
    """Catmull-Rom curve through the given points."""
    p = np.asarray(points, float)
    if len(p) < 3:
        return p
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    t = np.linspace(0, 1, n, endpoint=False)[:, None]
    out = [0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2
                  + (3 * b - a - 3 * c + d) * t**3)
           for a, b, c, d in zip(p, p[1:], p[2:], p[3:])]
    return np.vstack(out + [p[-2:-1]])


def along(path, frac):
    """Point and unit tangent at a fraction of the length of a path."""
    path = np.asarray(path, float)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(path, axis=0).T))]
    at = lambda f: np.array([np.interp(np.clip(f, 0, 1) * s[-1], s, path[:, i]) for i in (0, 1)])
    d = at(frac + 0.01) - at(frac - 0.01)
    return at(frac), d / np.hypot(*d)


def polar(centre, r, deg):
    """Point at distance r and angle deg (anticlockwise from the right)."""
    a = np.radians(deg)
    return np.stack([centre[0] + r * np.cos(a), centre[1] - r * np.sin(a)], axis=-1)


class Canvas:
    def __init__(self, width, height):
        self.fig = plt.figure(figsize=(width / 72, height / 72), facecolor="white")
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set(xlim=(0, width), ylim=(height, 0))
        self.ax.axis("off")

    # --- lines -----------------------------------------------------------
    def line(self, points, color=BLACK, ls="-", lw=LW):
        p = np.asarray(points, float)
        self.ax.plot(p[:, 0], p[:, 1], color=color, ls=ls, lw=lw,
                     solid_capstyle="round", solid_joinstyle="round")

    def curve(self, points, color=BLACK, ls="-", lw=LW):
        self.line(smooth(points), color, ls, lw)

    def head(self, tip, direction, color=BLACK, size=9):
        d = np.asarray(direction, float) / np.hypot(*direction)
        n, tip = np.array([-d[1], d[0]]), np.asarray(tip, float)
        self.ax.add_patch(Polygon([tip, tip - size * d + 0.38 * size * n, tip - 0.75 * size * d,
                                   tip - size * d - 0.38 * size * n], color=color, lw=0, zorder=3))

    def arrow(self, points, color=BLACK, ls="-", lw=LW, both=False, size=9):
        """Arrow through the points; smooth if there are more than two."""
        p = smooth(points)
        tip, tail = p[-1], p[0]
        if len(p) == 2:
            p = np.linspace(p[0], p[1], 200)
        keep = np.hypot(*(p - tip).T) > 0.75 * size
        if both:
            keep &= np.hypot(*(p - tail).T) > 0.75 * size
        q = p[keep]
        self.line(q, color, ls, lw)
        self.head(tip, tip - q[-1], color, size)
        if both:
            self.head(tail, tail - q[0], color, size)

    def mid(self, path, frac=0.5, color=BLACK, size=10):
        """Arrow head in the middle of an (already smooth) path."""
        p, d = along(path, frac)
        self.head(p + 0.5 * size * d, d, color, size)

    def wave(self, path, color=BLACK, amp=2.5, length=11, head=False, lw=LW):
        """Wavy line along a path."""
        p = np.asarray(path, float)
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        end = s[-1] - (10 if head else 0)
        t = np.linspace(0, end, int(end * 2) + 2)
        q = np.c_[np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]
        d = np.gradient(q, axis=0)
        d /= np.hypot(*d.T)[:, None]
        q += (amp * np.sin(2 * np.pi * t / length) * np.minimum(1, (end - t) / 4))[:, None] * np.c_[-d[:, 1], d[:, 0]]
        if head:
            q = np.vstack([q, p[-1] - 6 * d[-1]])
            self.head(p[-1], d[-1], color)
        self.line(q, color, lw=lw)

    def brace(self, p, q, color=BLACK, h=5):
        """Curly bracket from p to q, pointing to the left of the direction p->q."""
        p, q = np.asarray(p, float), np.asarray(q, float)
        u = (q - p) / np.hypot(*(q - p))
        n, m = np.array([u[1], -u[0]]) * h, (p + q) / 2
        u = u * h
        v = [p, p + n, p + n + u, m + n - u, m + n, m + 2 * n, m + n, m + n + u, q + n - u, q + n, q]
        k = [1, 3, 3, 2, 3, 3, 3, 3, 2, 3, 3]
        self.ax.add_patch(PathPatch(Path(v, k), fc="none", ec=color, lw=LW))

    # --- shapes ----------------------------------------------------------
    def dot(self, p, color=BLACK, r=3):
        self.ax.add_patch(Ellipse(p, 2 * r, 2 * r, color=color, lw=0, zorder=4))

    def arc(self, centre, a, b=None, start=0, end=360, color=BLACK, ls="-", lw=LW):
        """Part of an ellipse with half-axes a and b."""
        t = np.radians(np.linspace(start, end, 181))
        self.line(np.c_[centre[0] + a * np.cos(t), centre[1] - (a if b is None else b) * np.sin(t)], color, ls, lw)

    def hatch(self, centre, a, b=None, color=BLACK, step=8, deg=62):
        """Hand-drawn style hatching of an ellipse."""
        b = a if b is None else b
        d = np.array([np.cos(np.radians(deg)), -np.sin(np.radians(deg))])
        n = np.array([-d[1], d[0]])
        for o in np.arange(-a + step / 2, a, step) / a:
            w = 0.96 * np.sqrt(1 - o * o)
            self.line([(centre[0] + a * v[0], centre[1] + b * v[1]) for v in (o * n - w * d, o * n + w * d)],
                      color, lw=1)

    def ball(self, centre, r, color=BLACK, step=8):
        self.arc(centre, r, color=color)
        self.hatch(centre, r, color=color, step=step)

    def globe(self, centre, r, b, color=BLACK, eq=None):
        """Sphere with the equator; its far side is dashed."""
        self.arc(centre, r, color=color)
        self.arc(centre, r, b, 180, 360, eq or color)
        self.arc(centre, r, b, 0, 180, eq or color, DASH)

    def box(self, x0, y0, x1, y1, color=BLACK):
        self.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], color)

    # --- text and axes ---------------------------------------------------
    def text(self, x, y, s, color=BLACK, size=15, ha="center", va="center", rot=0, **kw):
        self.ax.text(x, y, s, color=color, fontsize=size, ha=ha, va=va, rotation=rot,
                     rotation_mode="anchor", linespacing=1.15, **kw)

    def axes(self, o, right, top, xlabel="", ylabel="", left=20, down=14, color=BLACK,
             ycolor=None, heads=True, dx=(2, 14), dy=(-14, 3)):
        """Coordinate axes through o; dx and dy shift the labels from the tips."""
        yc = ycolor or color
        draw = self.arrow if heads else self.line
        draw([(o[0] - left, o[1]), (right, o[1])], color)
        draw([(o[0], o[1] + down), (o[0], top)], yc)
        self.text(right + dx[0], o[1] + dx[1], xlabel, color)
        self.text(o[0] + dy[0], top + dy[1], ylabel, yc)
