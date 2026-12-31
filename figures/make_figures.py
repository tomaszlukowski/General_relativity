"""Draw all figures of the lecture notes.

    pip install -r figures/requirements.txt
    python figures/make_figures.py                 # all figures
    python figures/make_figures.py week8           # names starting with week8
    python figures/make_figures.py week8 --png DIR # PNG previews instead

Every function draws one picture and is named after the file it creates in
Lectures/figures.
"""
import argparse
import pathlib

import numpy as np

from draw import BLACK, BLUE, DASH, DOT, GREEN, PURPLE, RED, Canvas, along, plt, polar, smooth

OUT = pathlib.Path(__file__).resolve().parent.parent / "Lectures" / "figures"
FIGURES = {}


def figure(width, height):
    def register(f):
        FIGURES[f.__name__] = (f, width, height)
        return f
    return register


# ======================================================================
# Week 1
# ======================================================================
@figure(647, 306)
def week1_picture1(c):
    v = 0.6
    ray = lambda o, v, up, down: [(o[0] - v * down, o[1] + down), (o[0] + v * up, o[1] - up)]
    o = (61, 242)
    c.axes(o, 225, 76, "$x$", "$t$", ycolor=RED, down=36)
    c.line(ray(o, v, 180, 45), GREEN, DASH)
    c.text(192, 52, "$x'=0$", GREEN)
    c.text(158, 150, "$x=vt$", GREEN)
    o = (398, 242)
    c.axes(o, 602, 76, "$x'$", "$t'$", ycolor=GREEN)
    c.line(ray(o, -v, 180, 45), RED, DASH)
    c.text(290, 48, "$x=0$", RED)


@figure(720, 350)
def week1_picture2(c):
    v = 0.45
    o = (65, 247)
    c.axes(o, 275, 55, "$x$", "$t$")
    c.arrow([(o[0] - v * 18, o[1] + 18), (o[0] + v * 195, o[1] - 195)], RED, DASH)
    c.arrow([(o[0] - 22, o[1] + v * 22), (o[0] + 205, o[1] - v * 205)], RED, DASH)
    c.text(166, 38, "$(x'=0)$", RED)
    c.text(306, 146, "$(t'=0)$", RED)
    o = (438, 235)
    c.axes(o, 648, 43, "$x'$", "$t'$", color=RED)
    c.arrow([(o[0] + v * 18, o[1] + 18), (o[0] - v * 195, o[1] - 195)], BLACK, DASH)
    c.arrow([(o[0] - 22, o[1] - v * 22), (o[0] + 205, o[1] + v * 205)], BLACK, DASH)
    c.text(346, 24, "$(x=0)$")
    c.text(674, 334, "$(t=0)$")


@figure(302, 288)
def week1_picture3(c):
    c.axes((52, 240), 242, 23, "$x$", "$t$")
    p, q = (108, 202), (217, 59)
    a = smooth([p, (100, 155), (127, 108), (165, 88), (205, 74), q])
    b = smooth([p, (125, 188), (170, 174), (207, 150), (224, 120), (221, 85), q])
    for path, col, f in ((a, GREEN, 0.45), (b, RED, 0.5)):
        c.line(path, col)
        c.mid(path, f, col)
    c.dot(p), c.dot(q)
    c.text(110, 96, "$A$", GREEN)
    c.text(234, 146, "$B$", RED)
    c.text(118, 219, "$(x_1,t_1)$")
    c.text(251, 55, "$(x_2,t_2)$")


@figure(330, 285)
def week1_picture4(c):
    o, d = (128, 141), 112
    c.line([(o[0] - d, o[1] - d), (o[0] + d, o[1] + d)], GREEN, DASH)
    c.line([(o[0] - d, o[1] + d), (o[0] + d, o[1] - d)], GREEN, DASH)
    c.dot(o)
    c.text(148, 142, "$x_1$")
    c.text(128, 40, r"$\Delta s^2<0$", GREEN)
    c.text(245, 141, r"$\Delta s^2>0$", GREEN)
    c.text(291, 24, r"$\Delta s^2=0$", GREEN)
    c.arrow([(260, 25), (238, 34)], GREEN)


@figure(717, 320)
def week1_picture5(c):
    c.arrow([(65, 233), (325, 233)], RED)
    p, q = (157, 233), (237, 233)
    c.dot(p, GREEN), c.dot(q, GREEN)
    c.text(150, 251, r"$\lambda$", GREEN)
    c.text(245, 251, r"$\lambda+\delta\lambda$", GREEN)
    c.axes((397, 268), 632, 83, r"$\vec{x}$", "$t$")
    c.curve([(417, 309), (430, 270), (470, 228), (540, 186), (594, 153), (649, 98)], RED)
    a, b = (540, 186), (594, 153)
    c.arrow([p, (180, 203), (240, 186), (340, 188), (460, 171), (510, 169), a], GREEN)
    c.arrow([q, (260, 210), (310, 204), (400, 215), (500, 226), (560, 218), (598, 195), b], GREEN)
    c.arrow([a, b], BLACK, lw=2.4, size=11)
    c.dot(a, GREEN), c.dot(b, GREEN)
    c.text(556, 150, r"$\delta x^\mu$")
    c.text(556, 203, r"$x^\mu(\lambda)$", GREEN)
    c.text(608, 160, r"$x^\mu(\lambda+\delta\lambda)$", GREEN, ha="left")


@figure(357, 272)
def week1_picture6(c):
    c.axes((81, 232), 317, 46, "$x$", "$t$")
    c.line([(158, 42), (158, 264)], GREEN, lw=2)
    c.arrow([(240, 34), (163, 80)])
    c.brace((254, 60), (254, 8))
    c.text(262, 20, "$x=x_0$", ha="left")
    c.text(262, 48, r"$t=\lambda$", ha="left")


@figure(698, 291)
def week1_picture7(c):
    c.axes((68, 241), 280, 36, "$x$", "$t$")
    p = (210, 138)
    s = np.linspace(-65, 85, 80)
    c.line(np.c_[p[0] - 0.62 * s + 0.0035 * s * abs(s), p[1] - s], RED)
    c.line(np.c_[p[0] + s, p[1] - 0.42 * s - 0.0035 * s * abs(s)], GREEN)
    c.arrow([p, (p[0] - 0.62 * 50, p[1] - 50)], RED, lw=2.4)
    c.arrow([p, (p[0] + 75, p[1] - 0.42 * 75)], GREEN, lw=2.4)
    c.dot(p, r=4)
    c.text(164, 92, r"$v^\mu$", RED)
    c.text(301, 110, r"$p^\mu$", GREEN)
    c.axes((429, 241), 640, 36, "$x'$", "$t'$")
    p = (537, 140)
    c.line(np.c_[p[0] - 0.0065 * s**2, p[1] - s], RED)
    c.line(np.c_[p[0] + s, p[1] - 0.3 * s - 0.0035 * s * abs(s)], GREEN)
    c.arrow([p, (537, 84)], RED, lw=2.4)
    c.arrow([p, (p[0] + 75, p[1] - 0.3 * 75)], GREEN, lw=2.4)
    c.dot(p, r=4)
    c.text(555, 88, r"$v'^\mu$", RED)
    c.text(630, 124, r"$p'^\mu$", GREEN)


@figure(336, 291)
def week1_picture8(c):
    c.axes((48, 251), 259, 46, "$x$", "$t$")
    path = smooth([(76, 283), (95, 245), (150, 195), (215, 145), (255, 100), (271, 56)])
    c.line(path, RED)
    c.mid(path, 0.66, RED)


@figure(712, 327)
def week1_picture9(c):
    t, k = np.linspace(-60, 172, 100), 0.0045
    frame = dict(bbox=dict(boxstyle="square,pad=0.35", fc="white", ec=BLACK, lw=1.2))
    o = (68, 248)
    c.axes(o, 290, 44, "$x$", "$t$")
    c.line(np.c_[o[0] + k * t**2, o[1] - t], RED)
    c.text(185, 38, "Inertial frame", **frame)
    o = (475, 251)
    c.axes(o, 680, 47, "$x'$", "$t'$")
    c.line(np.c_[o[0] - k * t**2, o[1] - t], PURPLE)
    c.text(592, 44, "Constantly accelerating\nframe", **frame)


@figure(681, 335)
def week1_picture10(c):
    x0, v, k = 45, 1.2, 0.0081
    t = np.linspace(-45, 195, 120)
    o = (74, 257)
    c.axes(o, 300, 53, "$x$", "$t$", left=40, down=24)
    c.line([(o[0] + x0 + v * s, o[1] - s) for s in (-45, 145)], RED)
    c.text(196, 212, "$x=x_0+vt$", RED, ha="left")
    o = (430, 254)
    c.axes(o, 620, 50, "$x'$", "$t'$", left=40, down=24)
    c.line(np.c_[o[0] + x0 + v * t - k * t**2, o[1] - t], RED)
    c.text(520, 306, r"$x'=x_0+vt'-\frac{1}{2}at'^2$", RED)


# ======================================================================
# Week 2
# ======================================================================
@figure(390, 288)
def week2_picture1(c):
    centre, a, b = np.array((160, 216)), np.array((72, 42)), np.array((248, 42))
    c.ball(centre, 47, RED)
    c.text(222, 220, "$M$", RED, 17)
    for p in (a, b):
        c.line([p, centre], RED, DASH)
        c.arrow([p, p + 0.36 * (centre - p)], RED, lw=2)
        c.dot(p)
    c.text(62, 24, r"$\vec{x}_1$")
    c.text(258, 24, r"$\vec{x}_2$")
    c.arrow([(80, 42), (240, 42)], BLUE, both=True)
    c.text(160, 24, r"$\vec{y}$", BLUE)
    c.text(340, 62, "not parallel", GREEN)
    c.arrow([(300, 60), (260, 66), (150, 68), (101, 84)], GREEN)
    c.arrow([(300, 66), (270, 82), (238, 86)], GREEN)


def cabin(c, x, y, photon, label):
    """Freely-falling cabin with a photon and the vertical direction."""
    c.box(x, y, x + 152, y + 152)
    c.arrow([(x + 183, y + 152), (x + 183, y)])
    c.text(x + 199, y + 6, "$x$")
    c.dot(photon, BLUE)
    c.wave([photon, (photon[0], photon[1] + 46)], BLUE, head=True)
    c.text(photon[0] + 15, photon[1] + label, r"$\nu$", BLUE)


@figure(309, 213)
def week2_picture2(c):
    cabin(c, 66, 28, (146, 28), 24)
    c.arrow([(50, 28), (50, 180)], GREEN, both=True)
    c.text(26, 104, r"$\Delta h$", GREEN)


@figure(549, 285)
def week2_picture3(c):
    cabin(c, 17, 40, (93, 40), 24)
    cabin(c, 314, 40, (390, 192), 24)
    c.text(93, 20, "$A$", RED, 18)
    c.text(390, 20, "$B$", RED, 18)
    c.text(93, 260, "$t=0$")
    c.text(390, 260, r"$t\approx\frac{\Delta h}{c}$", size=17)


@figure(492, 382)
def week2_picture4(c):
    o, d = (198, 188), 93          # d stands for c^2/a
    c.axes(o, 375, 58, "$x$", "$ct$", left=132, down=125, dy=(18, 3))
    y = np.linspace(-165, 165, 200)
    c.line(np.c_[o[0] - d + np.hypot(d, y), o[1] + y], BLUE)
    c.dot((o[0] - d, o[1]))
    c.text(o[0] - d - 3, 212, r"$-\frac{c^2}{a}$", size=17)
    c.text(362, 268, r"$\left(x+\frac{c^2}{a}\right)^2-c^2t^2=\frac{c^4}{a^2}$", BLUE, 16)


@figure(492, 375)
def week2_picture5(c):
    o, d = (203, 187), 93
    p = np.array((o[0] - d, o[1]))
    c.axes(o, 395, 50, "$x$", "$ct$", left=133, down=125, dy=(-17, 3))
    for s in (-1, 1):
        c.line([p, p + (172, s * 172)], RED, DASH)
        c.line([p, p + (300, s * 105)], RED)
    y = np.linspace(-172, 172, 200)
    for r, col in ((60, GREEN), (d, BLUE), (150, GREEN)):
        c.line(np.c_[p[0] + np.hypot(r, y), p[1] + y], col)
    c.dot(p)
    c.text(p[0] - 22, 212, r"$-\frac{c^2}{a}$", size=17)
    c.text(377, 264, r"constant $\tau$", RED, 14, rot=-19.3)
    c.text(328, 85, r"constant $\rho$", GREEN, 14, rot=54)


@figure(292, 205)
def week2_picture6(c):
    o, r = np.array((160, 112)), 74
    c.globe(o, r, 22)
    p = polar(o, r, 149)
    u, v = np.array((29, 0)), np.array((19, -27))
    for s in (-1, 0, 1):
        c.line([p + s * u - v, p + s * u + v], RED)
        c.line([p + s * v - u, p + s * v + u], RED)
    c.dot(p, RED)


@figure(447, 285)
def week2_picture7(c):
    o, angles, radii = (190, 208), (45, 63, 81, 99, 117, 135), (100, 128, 158)
    c.arc(o, 68)
    for a in angles:
        c.line([polar(o, 68, a), polar(o, 192, a)], RED)
    for r in radii:
        c.arc(o, r, start=45, end=135, color=RED)
        for a in angles:
            c.dot(polar(o, r, a), RED, 3.8)
    c.text(392, 40, "clocks", RED)
    for a, mid in ((81, (300, 26)), (63, (320, 50)), (45, (345, 72))):
        q = polar(o, 158, a)
        c.arrow([(368, 40), mid, q + np.array((8, -2))], RED)


def tube(c, x0, x1, y, r, ls="-"):
    for x in (x0, x1):
        c.arc((x, y), 8, r, ls=ls)
    for s in (-r, r):
        c.line([(x0, y + s), (x1, y + s)], ls=ls)


@figure(660, 245)
def week2_picture8(c):
    c.text(150, 88, "Local inertial frame")
    tube(c, 57, 243, 145, 20)
    c.wave([(35, 145), (292, 145)], RED, length=20, head=True)
    c.text(462, 24, "Free-falling frame")
    x0, x1, y0, fall = 370, 555, 75, 125
    for s, ls in ((0, DASH), (0.72, DASH), (1, "-")):   # position after a fraction s of the time
        tube(c, x0, x1, y0 + fall * s**2, 19, ls)
    s = np.linspace(-0.06, 1.15, 80)
    c.wave(np.c_[x0 + (x1 - x0) * s, y0 + fall * s * abs(s)], RED, length=20, head=True)
    c.arc((630, 66), 9, color=BLUE)
    c.line([(630, 75), (630, 105)], BLUE)
    for q in ((-10, 13), (10, 13)):
        c.line([(630, 83), (630 + q[0], 83 + q[1])], BLUE)
        c.line([(630, 105), (630 + q[0], 105 + q[1])], BLUE)
    c.arrow([(612, 70), (575, 75)], BLUE)
    c.arrow([(612, 84), (577, 131)], BLUE)
    c.arrow([(616, 100), (585, 184)], BLUE)


# ======================================================================
# Week 3
# ======================================================================
@figure(683, 247)
def week3_picture1(c):
    for x in (107, 424):
        c.line([(x, 50), (x, 232)])
        c.line([(x - 60, 200), (x + 170, 200)])
    p = (179, 124)
    c.arrow([p, (217, 86)], GREEN)
    c.dot(p)
    c.text(222, 68, r"$V^\mu$", GREEN)
    c.text(207, 156, "$x_0$", RED)
    c.arrow([(196, 152), (186, 146), (181, 131)], RED)
    p = (506, 124)
    c.arrow([p, (512, 74)], GREEN)
    c.dot(p)
    c.text(524, 66, r"$V'^\mu=\Lambda^\mu_{\;\;\nu}V^\nu$", GREEN, ha="left")
    c.text(530, 154, r"$x_0'=\Lambda\cdot x_0$", RED, ha="left")
    c.arrow([(525, 152), (513, 146), (508, 131)], RED)


@figure(715, 250)
def week3_picture2(c):
    o, p, q = (102, 173), (190, 100), (232, 52)
    c.axes(o, 285, 22, "$x$", "$y$", left=60, down=30)
    c.line([(o[0], p[1]), p, (p[0], o[1])], ls=DASH)
    c.line([p, (q[0], p[1]), q], RED, DASH)
    c.arrow([p, q], lw=2)
    c.dot(p), c.dot(q)
    c.text(90, 100, "$y$")
    c.text(190, 186, "$x$")
    c.text(166, 114, "$(x,y)$")
    c.text(240, 38, r"$(x+\delta x,y+\delta y)$", ha="left", size=14)
    c.text(211, 113, r"$\delta x$", RED)
    c.text(247, 78, r"$\delta y$", RED)
    c.text(187, 230, "Cartesian")
    o, t1, t2, r1, r2 = (440, 173), 28, 47, 118, 165
    c.line([(o[0], 22), (o[0], 203)])
    c.line([(380, o[1]), (625, o[1])])
    p, q = polar(o, r1, t1), polar(o, r2, t2)
    c.line([o, p], ls=DASH)
    c.line([o, q], RED, DASH)
    for r in (r1, r2):
        c.arc(o, r, start=8, end=64, color=RED, ls=DASH)
    c.arc(o, 34, start=0, end=t1)
    c.arc(o, 58, start=t1, end=t2, color=RED)
    c.text(*polar(o, 46, 13), r"$\theta$", size=14)
    c.text(*polar(o, 74, 37.5), r"$\delta\theta$", RED, 13)
    c.text(*polar(o, 86, 18), "$r$", size=14)
    c.arrow([polar(o, r1, 57), polar(o, r2, 57)], RED, both=True)
    c.text(*polar(o, 142, 65), r"$\delta r$", RED, 14)
    c.dot(p), c.dot(q)
    c.text(590, 200, r"$(r,\theta)$")
    c.arrow([(578, 188), (560, 160), p + np.array((3, 7))])
    c.text(592, 22, r"$(r+\delta r,\theta+\delta\theta)$", ha="left", size=14)
    c.arrow([(590, 24), (572, 30), q + np.array((6, -4))])
    c.text(520, 230, "Polar")


@figure(492, 336)
def week3_picture3(c):
    o = (247, 168)
    c.line([(59, o[1]), (435, o[1])])
    c.line([(o[0], 22), (o[0], 314)])
    for r in (42, 85, 130):
        c.arc(o, r, color=GREEN)
    for a in (22, 45, 68, 112, 135, 158, 202, 225, 248, 292, 315, 338):
        c.line([o, polar(o, 160, a)], RED)


@figure(472, 279)
def week3_picture4(c):
    c.axes((67, 244), 400, 35, "$r$", r"$\theta$")
    for y in (84, 116, 148, 180, 212):
        c.line([(67, y), (375, y)], RED)
    for x in range(107, 370, 36):
        c.line([(x, 84), (x, 244)], GREEN)
    c.text(48, 84, r"$2\pi$")


@figure(443, 256)
def week3_picture5(c):
    c.line([(88, 22), (88, 246)])
    c.line([(45, 230), (373, 230)])
    p = (222, 114)
    c.arrow([p, (276, 114)])
    c.arrow([p, (222, 60)])
    c.dot(p)
    c.text(300, 114, r"$\hat{e}_x\delta x$")
    c.text(222, 42, r"$\hat{e}_y\delta y$")


@figure(390, 262)
def week3_picture6(c):
    o, a, r = np.array((50, 232)), 26, 222
    c.line([(o[0], 25), (o[0], 247)])
    c.line([(34, o[1]), (345, o[1])])
    p = polar(o, r, a)
    er, et = polar((0, 0), 1, a), polar((0, 0), 1, a + 90)
    c.line([o, polar(o, 335, a)], ls=DOT)
    c.line([o, p + 42 * et], GREEN, DOT, 2)
    c.arrow([p, p + 56 * er], lw=2)
    c.arrow([p, p + 42 * et], lw=2)
    c.dot(p)
    c.text(*(p + 34 * er - 20 * et), r"$\hat{e}_r\delta r$")
    c.text(300, 45, r"$\hat{e}_\theta\delta\theta$")
    c.arrow([(278, 52), (262, 78), p + 24 * et + 5 * er])
    b = np.degrees(np.arctan2(42, r))
    c.arc(o, 62, start=a, end=a + b, color=RED)
    c.text(*polar(o, 112, a + b / 2), r"$\delta\theta$", RED, 12)


@figure(611, 298)
def week3_picture7(c):
    o = (74, 250)
    c.axes(o, 296, 56, r"$\theta$", r"$\phi$")
    for y in (124, 155.5, 187, 218.5):
        c.line([(o[0], y), (240, y)], RED)
    for x in (104.6, 135.2, 165.8, 196.4, 227):
        c.line([(x, 124), (x, o[1])], GREEN)
    c.text(54, 124, r"$2\pi$")
    c.text(227, 266, r"$\pi$")
    centre, r, tilt = (450, 150), 84, np.radians(20)

    def curve(lat, lon, col, back=False):
        x, y, z = np.cos(lat) * np.sin(lon), np.sin(lat), np.cos(lat) * np.cos(lon)
        up, depth = y * np.cos(tilt) - z * np.sin(tilt), y * np.sin(tilt) + z * np.cos(tilt)
        q = np.c_[centre[0] + r * x, centre[1] - r * up]
        front = depth >= -1e-9
        c.line(np.where(front[:, None], q, np.nan), col)
        if back:
            c.line(np.where(front[:, None], np.nan, q), col, DASH)

    s = np.linspace(-np.pi, np.pi, 721)
    for lon in np.radians(np.arange(0, 180, 22.5) + 6):
        curve(s, 0 * s + lon, RED)
    for lat in np.radians((-50, -25, 25, 50, 70)):
        curve(0 * s + lat, s, GREEN)
    curve(0 * s, s, BLACK, True)
    c.arc(centre, r)


@figure(600, 276)
def week3_picture8(c):
    c.axes((48, 225), 235, 46, "$x'^1$", "$x'^2$", dx=(4, 16), dy=(-20, 3))
    c.axes((365, 225), 560, 46, "$x^1$", "$x^2$", dx=(4, 16), dy=(-20, 3))
    p, q = (130, 125), (464, 117)
    c.arrow([p, (185, 73)], RED)
    c.arrow([q, (525, 91)], RED)
    c.text(162, 72, r"$V'^\mu$", RED)
    c.text(545, 88, r"$V^\mu$", RED)
    c.arrow([(137, 124), (200, 117), (380, 120), (457, 117)], GREEN, both=True)
    c.dot(p), c.dot(q)
    c.text(122, 145, r"$(x'^\mu_0)$")
    c.text(470, 137, r"$(x^\mu_0)$")
    c.text(280, 106, "correspond", GREEN, 13)
    c.text(280, 143, "to same physical\npoint", GREEN, 13)


@figure(601, 230)
def week3_picture9(c):
    y = 160
    c.arrow([(20, y), (244, y)])
    c.line([(54, y), (158, y)], RED, lw=2.4)
    for x, s in ((54, r"$\lambda_1$"), (158, r"$\lambda_2$")):
        c.line([(x, y - 7), (x, y + 7)])
        c.text(x, y + 20, s)
    c.text(246, y + 15, r"$\lambda$")
    blob = [(410, 13), (470, 14), (535, 32), (578, 80), (572, 140), (520, 185), (450, 210),
            (375, 212), (325, 180), (317, 130), (330, 75), (360, 30)]
    n = 24
    c.line(smooth(blob[-2:] + blob + blob[:2])[2 * n:-n], BLUE)
    path = smooth([(410, 142), (425, 126), (470, 110), (505, 97), (523, 88)])
    c.line(path, RED)
    c.dot(path[0], RED), c.dot(path[-1], RED)
    c.arrow([(98, y), (112, 130), (150, 112), (240, 92), (340, 66), (400, 68), (468, 106)], RED)
    c.text(205, 74, r"$x^\mu=x^\mu(\lambda)$")


# ======================================================================
# Week 6
# ======================================================================
@figure(405, 250)
def week6_picture1(c):
    def surface(s, t):
        return np.stack(np.broadcast_arrays(84 + 207 * s + (88 - 32 * s) * t - 10 * np.sin(2 * np.pi * t),
                                            205 + 20 * s - 148 * t + 5 * np.sin(2 * np.pi * s)), axis=-1)
    u = np.linspace(0, 1, 80)
    for v in np.linspace(0, 1, 5):
        c.line(surface(v, u))
        c.line(surface(u, v), RED)
    c.arrow([(40, 160), (62, 138), (82, 98)])
    c.text(46, 118, r"$\tau$", size=18)
    c.arrow([(230, 40), (278, 44)], RED)
    c.text(292, 44, "$s$", RED, 17)


@figure(303, 200)
def week6_picture2(c):
    path = smooth([(78, 166), (100, 140), (150, 117), (200, 92), (240, 60)])
    c.line(path)
    c.dot(path[0]), c.dot(path[-1])
    c.arrow([path[0], (62, 92)], GREEN)
    c.text(74, 82, r"$W^\mu|_{\lambda=0}$", GREEN, ha="left")
    c.text(84, 184, r"$\lambda=0$")
    q = np.array((200, 92))
    c.arrow([q, (204, 36)], RED)
    c.text(212, 28, r"$W^\mu(\lambda)$", RED, ha="left")


@figure(311, 220)
def week6_picture3(c):
    p, q = (63, 192), (218, 66)
    c.curve([p, (90, 148), (150, 113), (195, 87), q])
    c.curve([p, (110, 184), (160, 172), (195, 145), (212, 105), q])
    c.arrow([p, (39, 143)])
    c.arrow([q, (215, 15)], GREEN)
    c.arrow([q, (264, 42)], RED)
    c.dot(p), c.dot(q)
    c.text(28, 172, r"$W^\mu_0$")
    c.text(194, 22, r"$W^\mu_A$", GREEN)
    c.text(270, 62, r"$W^\mu_B$", RED)
    c.arrow([(98, 128), (156, 93)], GREEN)
    c.text(118, 98, "path $A$", GREEN, 14, rot=31)
    c.arrow([(130, 196), (170, 188), (202, 168), (218, 142)], RED)
    c.text(206, 194, "path $B$", RED, 14, rot=30)


@figure(250, 228)
def week6_picture4(c):
    o, r, b = (131, 125), 86, 18
    c.arc(o, r)
    c.arc(o, r, b, ls=DASH)
    pole = (o[0], o[1] - r)
    on = lambda x: (o[0] + x, o[1] + b * np.sqrt(1 - (x / r) ** 2))
    left, right = on(-48), on(48)
    c.curve([pole, (105, 66), (89, 105), left], RED)
    c.curve([pole, (157, 66), (173, 105), right], RED)
    c.arrow([left, (87, 109)], GREEN, lw=2.4)
    c.arrow([right, (175, 109)], BLUE, lw=2.4)
    c.arrow([pole, (155, 14)], GREEN, lw=2.4)
    c.arrow([pole, (107, 14)], BLUE, lw=2.4)
    c.curve([(110, 60), (131, 68), (152, 60)], RED)
    c.text(131, 55, r"$\theta$", RED, 14)


@figure(369, 194)
def week6_picture5(c):
    def flow(i):
        t = np.linspace(0, 1, 100)
        return np.c_[78 + 24 * i + (72 - 4 * i) * t - 9 * np.sin(2 * np.pi * t), 172 - 146 * t]
    for i in range(8):
        c.line(flow(i), BLUE)
    for i, f in ((0, 0.35), (2, 0.6), (4, 0.45), (5, 0.25), (7, 0.45)):
        p, d = along(flow(i), f)
        c.arrow([p, p + 40 * d], GREEN, lw=2.2)
    c.text(306, 76, r"$X^\mu$", GREEN)


@figure(308, 245)
def week6_picture6(c):
    sw, se, ne, nw = (116, 178), (214, 178), (214, 80), (116, 80)
    c.arrow([sw, se], GREEN), c.arrow([se, ne], GREEN)
    c.arrow([sw, nw], RED), c.arrow([nw, ne], RED)
    c.arrow([sw, (81, 134)], BLUE)
    c.arrow([ne, (268, 50)], GREEN)
    c.arrow([ne, (240, 28)], RED)
    c.text(82, 164, r"$Z^\mu$", BLUE)
    c.text(268, 72, r"$Z^\mu_1$", GREEN)
    c.text(218, 30, r"$Z^\mu_2$", RED)
    c.arrow([(150, 225), (182, 225)], BLUE)
    c.text(166, 207, r"$X^\mu$", BLUE)
    c.arrow([(28, 136), (28, 104)], BLUE)
    c.text(46, 120, r"$Y^\mu$", BLUE)


# ======================================================================
# Week 7
# ======================================================================
@figure(492, 307)
def week7_picture1(c):
    for p in ((154, 50), (326, 58), (70, 112), (420, 128), (74, 206), (207, 214), (354, 222), (232, 276)):
        c.text(*p, "Vacuum", RED, 16)
    c.arc((218, 134), 40, 31, color=BLUE)
    c.hatch((218, 134), 40, 31, BLUE)
    c.text(312, 160, "Matter", BLUE, 16)
    c.arrow([(284, 157), (236, 141)], BLUE)


@figure(403, 250)
def week7_picture2(c):
    o, r = np.array((203, 128)), 72
    c.globe(o, r, 18)
    c.line([(o[0], 22), (o[0], 234)], ls=DASH)
    c.line([(85, o[1]), (321, o[1])], ls=DASH)
    c.line([o - (88, -78), o + (88, -78)], ls=DASH)
    p, q = o + (38, -50), o + (38, 10)
    c.line([o, p], RED, lw=2)
    c.line([p, q], RED, DASH)
    c.line([o, q], RED, DOT)
    c.dot(p, RED), c.dot(q, RED)
    c.arc(o, 34, start=np.degrees(np.arctan2(50, 38)), end=90, color=GREEN)
    c.text(o[0] + 15, o[1] - 45, r"$\theta$", GREEN)
    c.curve([o + (-17, 15), o + (0, 23), o + (18, 18), o + (24, 7)], GREEN)
    c.text(o[0] + 11, o[1] + 36, r"$\phi$", GREEN)


@figure(371, 160)
def week7_picture3(c):
    a, b = (66, 88), (290, 88)
    c.ball(a, 50, GREEN)
    c.globe(a, 21, 6, RED)
    c.ball(b, 27, GREEN, 6)
    c.globe(b, 60, 15, RED)
    c.text(172, 30, "$r=2M$", RED)
    c.arrow([(144, 33), (120, 44), (84, 73)], RED)
    c.arrow([(200, 30), (225, 34), (247, 45)], RED)


@figure(330, 125)
def week7_picture4(c):
    c.ball((63, 62), 45)
    c.dot((180, 62), GREEN), c.dot((270, 62), RED)
    c.text(180, 82, "$r=r_1$", GREEN)
    c.text(270, 82, "$r=r_2$", RED)


@figure(416, 256)
def week7_picture5(c):
    o = (84, 218)
    c.axes(o, 372, 28, "$r$", "$t$")
    x1, x2, dt = 236, 316, 44
    c.line([(160, 36), (160, 226)], ls=DASH)
    c.line([(x1, 36), (x1, 226)], GREEN)
    c.line([(x2, 36), (x2, 226)], RED)
    # exact light ray t(r) = r + 2M log(r/2M - 1)
    r, h = np.linspace(x1, x2, 60) - o[0], 160 - o[0]
    t = r + h * np.log(r / h - 1)
    t = 0.62 * (t - t[0])
    for s in (0, dt):
        c.line(np.c_[r + o[0], 182 - t - s], BLUE)
    c.brace((x1 - 2, 182), (x1 - 2, 182 - dt), BLUE)
    c.brace((x2 + 2, 182 - t[-1] - dt), (x2 + 2, 182 - t[-1]), BLUE)
    c.text(x1 - 28, 182 - dt / 2, r"$\Delta t$", BLUE)
    c.text(x2 + 28, 182 - t[-1] - dt / 2, r"$\Delta t$", BLUE)
    c.text(160, 240, "$r=2M$", size=14)
    c.text(x1, 240, "$r=r_1$", GREEN, 14)
    c.text(x2, 240, "$r=r_2$", RED, 14)


@figure(535, 242)
def week7_picture6(c):
    o = (80, 121)
    c.ball(o, 42)
    c.arc(o, 112, start=-72, end=72, color=RED, ls=DASH)
    c.text(252, 34, "$r=2M$", RED)
    c.arrow([(224, 38), polar(o, 114, 38)], RED)
    c.arrow([(300, 121), (245, 121)], GREEN)
    c.dot((300, 121), GREEN)
    c.dot((440, 121), RED)
    c.text(440, 98, "Observer", RED)
    c.text(440, 144, "fixed at $r=r_0$", RED)


# ======================================================================
# Week 8
# ======================================================================
@figure(400, 170)
def week8_picture1(c):
    o = (150, 85)
    c.arc(o, 68)
    c.hatch(o, 68, 16, RED, 7)
    c.arc(o, 68, 16, 180, 360, RED)
    c.arc(o, 68, 16, 0, 180, RED, DASH)
    c.text(300, 42, r"$\theta=\frac{\pi}{2}$", RED, 18)
    c.arrow([(268, 48), (244, 60), (221, 82)], RED)


@figure(497, 107)
def week8_picture2(c):
    y, o = 18, (227, 80)
    c.line([(462, y), (33, y)], RED)
    for f in (0.12, 0.35, 0.62, 0.88):
        c.mid([(462, y), (33, y)], f, RED)
    c.line([(26, o[1]), (470, o[1])], ls=DASH)
    c.ball(o, 17, step=5)
    tip = np.array((290, y))
    c.arrow([o, tip], GREEN)
    c.text(248, 40, "$r$", GREEN)
    c.arc(o, 36, start=0, end=np.degrees(np.arctan2(o[1] - y, tip[0] - o[0])), color=GREEN)
    c.text(276, 63, r"$\phi$", GREEN)
    c.arrow([(430, y), (430, o[1])], BLUE, both=True)
    c.text(442, 49, "$b$", BLUE)


@figure(480, 215)
def week8_picture3(c):
    o = (235, 114)
    x = np.linspace(-200, 200, 100)
    c.line(np.c_[o[0] + x, 16 + 0.0027 * x**2], GREEN)
    c.line([(25, 62), (445, 62)], RED, DASH)
    c.ball(o, 18, step=5)
    c.text(o[0], 197, "symmetric", GREEN)
    c.arrow([(o[0] - 25, 183), (o[0] - 130, 143)], GREEN)
    c.arrow([(o[0] + 25, 183), (o[0] + 130, 143)], GREEN)


@figure(542, 183)
def week8_picture4(c):
    x0, top, m, h = 271, 14, 0.55, 36       # hyperbola with slopes +-m at infinity
    x = np.linspace(-240, 240, 200)
    c.line(np.c_[x0 + x, top + np.hypot(h, m * x)], GREEN)
    y = 34
    c.line([(40, y), (502, y)], RED, DASH)
    c.dot((x0, 92), r=5)
    a = np.degrees(np.arctan(m))
    for s in (-1, 1):
        c.line([(x0 + s * 8, top + m * 8), (x0 + s * 252, top + m * 252)], GREEN, DASH)
        corner = (x0 + s * (y - top) / m, y)
        c.arc(corner, 75, start=0 if s > 0 else 180, end=-a if s > 0 else 180 + a, color=GREEN)
        c.text(*polar(corner, 97, -a / 2 if s > 0 else 180 + a / 2), r"$\frac{1}{2}\delta$", GREEN, 17)


def ellipse(centre, a, b):
    """Kepler orbit as a path, and the position of the right focus."""
    t = np.radians(np.linspace(0, 360, 361))
    return np.c_[centre[0] + a * np.cos(t), centre[1] - b * np.sin(t)], (centre[0] + np.sqrt(a * a - b * b), centre[1])


@figure(405, 212)
def week8_picture5(c):
    orbit, focus = ellipse((202, 106), 140, 92)
    c.line(orbit, RED)
    c.mid(orbit, 0.25, RED), c.mid(orbit, 0.75, RED)
    c.ball(focus, 16, step=5)


def rosette(centre, l, e, first, shift, turns):
    """Precessing orbit; the furthest points are at first, first+shift, ..."""
    psi = np.linspace(*np.radians(turns), 900)
    return polar(centre, l / (1 - e * np.cos(psi)), first + np.degrees(psi) * (1 + shift / 360))


@figure(336, 255)
def week8_picture6(c):
    o, l, e, first, shift = (112, 145), 72, 0.52, -12, 36
    c.line(rosette(o, l, e, first, shift, (-60, 780)), RED, DASH)
    c.ball(o, 17, step=5)
    for i in range(3):
        c.arrow([o, polar(o, l / (1 - e), first + i * shift)], BLUE)
    c.arc(o, 52, start=first, end=first + shift, color=BLUE)
    c.text(*polar(o, 72, first + shift / 2), r"$\Delta\phi$", BLUE, 14)


@figure(500, 215)
def week8_picture7(c):
    orbit, focus = ellipse((240, 98), 143, 90)
    c.line([(80, 98), (400, 98)], BLUE, DASH)
    c.line(orbit, RED)
    c.mid(orbit, 0.25, RED), c.mid(orbit, 0.75, RED)
    c.ball(focus, 16, step=5)
    c.dot((383, 98), BLUE), c.dot((97, 98), BLUE)
    c.text(436, 42, r"$\phi=0$", BLUE)
    c.brace((414, 92), (414, 58), BLUE, 4)
    c.text(420, 66, "max $u$", BLUE, 14, ha="left")
    c.text(420, 84, "min $r$", BLUE, 14, ha="left")
    c.arrow([(410, 44), (396, 62), (386, 90)], BLUE)
    c.text(50, 136, r"$\phi=\pi$", BLUE)
    c.brace((28, 188), (28, 154), BLUE, 4)
    c.text(34, 162, "min $u$", BLUE, 14, ha="left")
    c.text(34, 180, "max $r$", BLUE, 14, ha="left")
    c.arrow([(70, 124), (92, 104)], BLUE)


@figure(322, 184)
def week8_picture8(c):
    o, r = (100, 92), 70
    c.arc(o, r, color=RED)
    a = np.linspace(0, 360, 400)
    c.line(polar(o, r + 7 * np.cos(np.radians(5 * a - 60)), a), PURPLE, DASH)
    c.dot(o, r=7)
    c.text(222, 34, "solution\nnear $r=l$", PURPLE, ha="left")
    c.arrow([(216, 36), polar(o, r + 6, 32)], PURPLE)


@figure(208, 149)
def week8_picture9(c):
    o, l, e, shift = (100, 78), 57, 0.16, 28
    c.line(rosette(o, l, e, 0, shift, (-25, 385)), RED)
    r = l / (1 - e)
    for a in (0, shift):
        c.line([o, polar(o, r, a)], RED)
    c.arc(o, 28, start=0, end=shift, color=RED)
    c.text(*polar(o, 45, shift / 2), r"$\Delta\phi$", RED, 13)
    c.dot(o, r=5)


# ======================================================================
# Week 9
# ======================================================================
@figure(465, 170)
def week9_picture1(c):
    t = np.linspace(0, 8.6 * np.pi, 500)
    c.line(polar((70, 90), 1.6 * t, np.degrees(t)))
    for p in ((135, 52), (166, 60), (128, 78), (156, 88), (140, 112)):
        c.dot(p, r=1.8)
    c.arrow([(205, 95), (292, 95)])
    c.text(248, 80, "zoom out")
    x, a, b, top, water, bottom = 382, 34, 10, 30, 78, 138
    c.arc((x, top), a, b)
    c.line([(x - a, top), (x - a, bottom)])
    c.line([(x + a, top), (x + a, bottom)])
    for y in (water, bottom):
        c.arc((x, y), a, b, 180, 360)
        c.arc((x, y), a, b, 0, 180, ls=DASH)
    for i in range(6):
        for j in range(4):
            c.dot((x - 27 + 10.8 * i + 3 * np.sin(5 * j + i), 95 + 11 * j + 3 * np.sin(3 * i + j)), r=1.5)


@figure(430, 232)
def week9_picture2(c):
    c.axes((97, 196), 330, 26, "$x$", "$t$")
    c.line([(50, 104), (330, 104)], ls=DASH)
    for x, s in ((165, "$(t,x_1)$"), (265, "$(t,x_2)$")):
        c.dot((x, 104))
        c.text(x, 84, s)
    c.text(384, 124, "$t=const$")
    c.arrow([(352, 122), (340, 118), (329, 108)])


@figure(372, 256)
def week9_picture3(c):
    c.axes((82, 180), 312, 24, "$x$", "$t$")
    for i in range(7):
        c.line([(124 + 23 * i, 24), (124 + 23 * i, 200)], RED)
    c.brace((268, 206), (118, 206), RED, 6)
    c.text(193, 236, "Hubble flow", RED, 16)


@figure(337, 256)
def week9_picture4(c):
    c.axes((62, 206), 290, 26, "$x$", r"$\sigma$")
    c.arrow([(76, 236), (266, 46)], PURPLE)
    c.arrow([(266, 236), (76, 46)], PURPLE)


@figure(360, 315)
def week9_picture5(c):
    o, d = (111, 220), 135
    c.axes(o, 320, 14, "$x$", r"$\sigma$", dy=(-16, 6))
    g = o[0] + d
    c.line([(g, 32), (g, 250)], BLUE)
    for y in (180, 204):
        ray = [(g, y), (o[0], y - d)]
        c.line(ray, PURPLE)
        c.mid(ray, 0.5, PURPLE)
        c.dot(ray[0], PURPLE), c.dot(ray[1], PURPLE)
    c.arrow([(g + 11, 180), (g + 11, 204)], PURPLE, both=True, size=7)
    c.arrow([(o[0] - 11, 180 - d), (o[0] - 11, 204 - d)], PURPLE, both=True, size=7)
    c.text(g + 34, 192, r"$\Delta\sigma_g$", PURPLE)
    c.text(o[0] - 34, 192 - d + 6, r"$\Delta\sigma_g$", PURPLE)
    c.text(80, 284, "Observer\nat $x=0$", BLUE)
    c.arrow([(82, 262), (90, 244), (108, 226)], BLUE)
    c.text(g, 278, "$x=x_g$\n(Galaxy)", BLUE)


# ======================================================================
# Week 10
# ======================================================================
def stripes(c, apex, heights, color=PURPLE):
    """Horizontal shading of a light cone; positive heights are below the apex."""
    for h in heights:
        w = abs(h) - 5
        c.line([(apex[0] - w, apex[1] + h), (apex[0] + w, apex[1] + h)], color)


@figure(590, 211)
def week10_picture1(c):
    x, now, bang = 63, 73, 173
    c.arrow([(x, 188), (x, 26)])
    c.text(46, 32, r"$\sigma$")
    c.text(44, now, r"$\sigma_0$")
    c.text(36, bang, r"$\sigma=0$", size=14)
    c.line([(x, now), (480, now)], ls=DASH)
    c.wave([(x, bang), (530, bang)], BLUE, 1.5, 24)
    p = (290, now)
    stripes(c, p, range(22, 96, 14))
    for s in (-1, 1):
        c.line([p, (p[0] + s * (bang - now), bang)], RED, DASH)
    c.dot(p, r=4)
    c.text(362, 34, "(us today)")
    c.arrow([(322, 38), (304, 48), (294, 66)])
    c.text(124, 116, "$45^\\circ$ lines\nin conformal\ntime", RED, 14)
    c.arrow([(170, 112), (205, 108), (243, 116)], RED)
    c.text(462, 116, "light rays coming\nradially towards us", RED, 14)
    c.arrow([(396, 112), (366, 108), (337, 116)], RED)
    c.text(340, 198, "singularity", BLUE, 14)
    c.arrow([(300, 197), (290, 192), (284, 179)], BLUE)


@figure(400, 240)
def week10_picture2(c):
    o, s = (79, 190), 120
    c.axes(o, 330, 22, "$x$", r"$\sigma$", dx=(4, 14))
    c.line([(o[0] - 30, o[1] - s - 30), (o[0] + s + 32, o[1] + 32)], RED)
    c.dot((o[0], o[1] - s), RED), c.dot((o[0] + s, o[1]), RED)
    c.text(60, o[1] - s + 8, r"$\sigma_0$", RED)
    c.text(o[0] + s - 6, o[1] + 17, "$x_0$", RED)
    c.text(170, 50, r"$x=x_0-\sigma=\sigma_0-\sigma$", RED, ha="left")
    c.arrow([(166, 54), (146, 76), (137, 121)], RED)
    p = (260, o[1])
    c.wave([p, (p[0] - 34, p[1] - 34)], PURPLE, 2, 9, True)
    c.dot(p, PURPLE)
    c.text(335, 128, "we cannot\nsee this\nat $\\sigma_0$", PURPLE, 14)
    c.arrow([(302, 140), (280, 158), p + np.array((4, -8))], PURPLE)


@figure(342, 205)
def week10_picture3(c):
    y, x = 114, 113
    c.line([(12, y), (235, y)])
    for h, col in ((66, RED), (96, PURPLE)):
        c.line([(x - h, y), (x, y - h), (x + h, y)], col, DASH)
    c.line([(x, y - 5), (x, y + 5)], RED)
    c.line([(x + 66, y - 5), (x + 66, y + 5)], RED)
    c.text(x, 127, "$0$", RED)
    c.text(x + 68, 127, r"$\sigma_0$", RED)
    c.arrow([(x, 141), (x + 66, 141)], RED, both=True)
    c.text(x + 33, 174, "furthest\ndistance we see\nat $\\sigma=\\sigma_0$", RED, 14)
    c.text(252, 24, "particle horizon", RED)
    c.arrow([(200, 28), (170, 40), (143, 74)], RED)


@figure(430, 285)
def week10_picture4(c):
    x, top, h = 117, 32, 110
    plus, minus, space = (x, top), (x, top + 2 * h), (x + h, top + h)
    mid = (x, top + h)
    c.line([plus, minus, space, plus])
    path = smooth([minus, (143, 200), (152, top + h), (143, 84), plus])
    c.line(path, RED)
    c.mid(path, 0.5, RED)
    a, b = (x + h / 2, top + 1.5 * h), (x + h / 2, top + h / 2)
    c.line([a, mid, b], PURPLE)
    c.mid([a, mid], 0.72, PURPLE), c.mid([mid, b], 0.35, PURPLE)
    for p in (plus, minus, space):
        c.dot(p, PURPLE)
    c.text(162, 14, r"$t=+\infty$", PURPLE)
    c.arrow([(130, 17), (120, 27)], PURPLE)
    c.text(170, 262, r"$t=-\infty$", PURPLE)
    c.arrow([(138, 261), (123, 254)], PURPLE)
    c.text(282, 112, r"$r=\infty$", PURPLE)
    c.arrow([(256, 116), (232, 137)], PURPLE)
    c.text(230, 30, "outgoing light ray", PURPLE, ha="left")
    c.arrow([(226, 32), (180, 46), (154, 98)], PURPLE)
    c.text(248, 72, "timelike geodesic", RED, ha="left")
    c.arrow([(244, 74), (200, 98), (155, 126)], RED)
    c.text(236, 192, "incoming light ray", PURPLE, ha="left")
    c.arrow([(232, 192), (200, 202), (161, 191)], PURPLE)
    c.arrow([(48, 156), (48, 118)], BLUE)
    c.text(34, 136, "$T$", BLUE)
    c.arrow([(48, 188), (86, 188)], BLUE)
    c.text(66, 176, "$R$", BLUE)
    c.text(74, 220, "$r=0$", BLUE)
    c.arrow([(96, 218), (112, 210)], BLUE)


@figure(610, 235)
def week10_picture5(c):
    y, p, h = 40, (292, 40), 120
    c.wave([(126, y), (470, y)], BLUE, 1.5, 24)
    c.text(508, y - 2, r"$t=\infty$", BLUE)
    c.text(481, y - 2, "“", BLUE)
    c.text(535, y - 2, "”", BLUE)
    stripes(c, p, range(22, 119, 16))
    for s in (-1, 1):
        c.line([p, (p[0] + s * h, y + h)], RED, DASH)
    path = smooth([(292, 188), (285, 150), (281, 110), (289, 70), p])
    c.line(path, BLUE)
    c.mid(path, 0.5, BLUE)
    q = (112, 150)
    c.wave([q, (q[0] + 110, y)], PURPLE, 2, 14)
    c.dot(q, PURPLE)
    c.text(80, 190, "we will\nnever see\nthis event", PURPLE)
    c.text(500, 98, "future event\nhorizon", RED)
    c.arrow([(452, 96), (420, 98), (380, 122)], RED)
    c.text(394, 204, "observer on\na timelike geodesic", BLUE)
    c.arrow([(330, 194), (312, 190), (297, 178)], BLUE)


@figure(525, 201)
def week10_picture6(c):
    y, p, h = 172, (245, 172), 145
    c.wave([(63, y), (430, y)], BLUE, 1.5, 24)
    c.text(475, y - 2, r"$t=-\infty$", BLUE)
    c.text(442, y - 2, "“", BLUE)
    c.text(508, y - 2, "”", BLUE)
    stripes(c, p, range(-140, -20, 19))
    for s in (-1, 1):
        c.line([p, (p[0] + s * h, y - h)], RED, DASH)
    path = smooth([p, (243, 135), (247, 95), (262, 55), (272, 22)])
    c.line(path, BLUE)
    c.mid(path, 0.5, BLUE)
    c.text(92, 122, "past event\nhorizon", RED)
    c.arrow([(110, 102), (125, 88), (153, 86)], RED)


@figure(489, 234)
def week10_picture7(c):
    o, t0, s = (232, 200), 55, 160
    c.axes(o, 432, 34, "$x$", "$t$", left=185, down=26, color=BLUE)
    x = np.linspace(-182, 182, 100)
    c.line(np.c_[o[0] + x, o[1] - t0 * np.exp(-x / s)], RED)
    c.line(np.c_[o[0] + x, o[1] - t0 * np.exp(x / s)], PURPLE)
    c.text(o[0] - 196, 22, "$-$", RED, 18)
    c.text(o[0] + 196, 22, "$+$", PURPLE, 18)


@figure(575, 262)
def week10_picture8(c):
    o, x0, t0, d = (150, 218), 315, 85, 75     # d stands for 1/t_0
    c.axes(o, 545, 26, "$x$", "$t$", left=115, down=24, color=BLUE)
    c.line([(35, o[1] - t0), (530, o[1] - t0)], PURPLE, DASH)
    for x, col, s in ((x0 - d, RED, r"$x_0-\frac{1}{t_0}$"), (x0, PURPLE, "$x_0$"), (x0 + d, BLACK, r"$x_0+\frac{1}{t_0}$")):
        c.line([(x, 22), (x, o[1] + 5)], col, DASH)
        c.text(x, o[1] + 22, s, col)
    for s, col in ((1, BLACK), (-1, RED)):
        u = np.linspace(-215 if s < 0 else -280, d * (1 - t0 / 195), 300)
        c.line(np.c_[x0 + s * u, o[1] - t0 / (1 - u / d)], col)
    c.dot((x0, o[1] - t0))
    c.text(o[0] - 14, o[1] - t0 - 13, "$t_0$", PURPLE)


@figure(535, 200)
def week10_picture9(c):
    o, x, k = (90, 142), 235, 1500
    c.axes(o, 400, 30, "$x$", "$t$")
    c.line([(x, 22), (x, 172)], ls=DASH)
    h = np.linspace(18, 116, 80)
    for s in (-1, 1):                          # exact rays x = x_0 -+ 1/t
        path = np.c_[x + s * k / h, o[1] - h]
        c.line(path, RED)
        c.mid(path, 0.55, RED)
    g = np.linspace(58, 116, 40)
    path = np.c_[330 + 2.2 * k / g - 2.2 * k / 58, o[1] - g]
    c.arrow(path[::8].tolist() + [path[-1].tolist()], PURPLE)
    c.dot(path[0], PURPLE)
    c.text(450, 72, "light rays from\nthis event never\nreach the observer", PURPLE, 14)
    c.arrow([(388, 74), (362, 74), (337, 82)], PURPLE)
    c.text(286, 172, "Observer at\nfixed $x$", size=14)


@figure(542, 222)
def week10_picture10(c):
    o = (50, 130)
    c.axes(o, 190, 30, "$t$", r"$\sigma$", down=80)
    u = np.linspace(0.15, 4, 200)
    c.line(np.c_[o[0] + 30 * u, o[1] - 42 * np.log(u)], PURPLE)
    c.text(168, 56, r"$\sigma=\log t$", PURPLE, ha="right")
    o = (375, 130)
    c.axes(o, 510, 24, "$x$", r"$\sigma$", left=122, down=76)
    c.line([(o[0] - 45, o[1] + 75), (o[0] + 105, o[1] - 75)], PURPLE)
    c.line([(o[0] - 45, o[1] - 75), (o[0] + 105, o[1] + 75)], RED)


@figure(571, 231)
def week10_picture11(c):
    o, u1 = (55, 140), 70                       # u1 is the height of sigma = 1
    c.axes(o, 245, 22, "$t$", r"$\sigma$", down=72, left=40)
    c.line([(15, o[1] - u1), (240, o[1] - u1)], ls=DASH)
    u = np.linspace(0.5, 4.6, 200)
    c.line(np.c_[o[0] + 40 * u, o[1] - u1 * (1 - 1 / u)], RED)
    c.dot((o[0] + 40, o[1]), RED)
    c.text(o[0] + 48, o[1] + 14, "$1$", RED)
    c.text(222, o[1] - u1 - 14, r"$\sigma=1$")
    o = (375, 140)
    c.axes(o, 530, 22, "$x$", r"$\sigma$", left=65, down=72)
    c.line([(305, o[1] - u1), (545, o[1] - u1)], RED, DASH)
    c.text(346, o[1] - u1 - 14, r"$\sigma=1$", RED)
    c.line([(320, 200), (450, 70)], PURPLE)
    c.line([(388, 70), (522, 204)])


# ======================================================================
# Week 11
# ======================================================================
@figure(419, 246)
def week11_picture1(c):
    c.axes((74, 215), 377, 26, "$x$", "$y$")
    x0, y0, x1, y1 = 163, 80, 263, 135
    c.box(x0, y0, x1, y1, BLUE)
    rng = np.random.default_rng(3)
    for i in range(10):
        for j in range(5):
            c.dot((x0 + 9.5 + 9 * i + rng.uniform(-3, 3), y0 + 9 + 9.3 * j + rng.uniform(-3, 3)), RED, 1.4)
    c.arrow([(x1, 107), (x1 + 52, 107)], BLUE)
    c.text(x1 + 26, 90, r"$\vec{v}$", BLUE)


@figure(420, 175)
def week11_picture2(c):
    c.line([(130, 60), (341, 60), (265, 152), (54, 152), (130, 60)], BLUE)
    o = (197, 106)
    c.arrow([o, (197, 18)], PURPLE)
    c.arrow([o, (372, 106)], RED)
    c.text(218, 20, "$j^{th}$", PURPLE, 16)
    c.text(392, 104, "$i^{th}$", RED, 16)


# ======================================================================
def main():
    ap = argparse.ArgumentParser(description="Draw the figures of the lecture notes.")
    ap.add_argument("prefix", nargs="*", help="only draw figures whose names start with this")
    ap.add_argument("--png", metavar="DIR", help="write PNG previews to DIR instead of SVG files")
    args = ap.parse_args()
    out = pathlib.Path(args.png) if args.png else OUT
    out.mkdir(parents=True, exist_ok=True)
    names = [n for n in FIGURES if not args.prefix or n.startswith(tuple(args.prefix))]
    for name in names:
        draw, width, height = FIGURES[name]
        canvas = Canvas(width, height)
        draw(canvas)
        if args.png:
            canvas.fig.savefig(out / f"{name}.png", dpi=108)
        else:
            canvas.fig.savefig(out / f"{name}.svg", metadata={"Date": None})
        plt.close(canvas.fig)
    print(f"{len(names)} figures written to {out}")


if __name__ == "__main__":
    main()
