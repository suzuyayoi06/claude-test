"""サムネイル案（静止画）。 manim -qh -s thumbnail.py Thumbnail"""
from common import *


class Thumbnail(Scene):
    def construct(self):
        th = 0.8
        R = 5.2
        P = to_pt((-6.6, -3.3), R)
        O, A = P(0, 0), P(1, 0)
        Pp, Tt = P(np.cos(th), np.sin(th)), P(1, np.tan(th))
        quarter = VMobject(color=WHITE, stroke_width=4).set_points_smoothly(arc_pts(P, 0, PI / 2))
        triS = Polygon(O, A, Pp, stroke_color=SIN_C, stroke_width=4, fill_color=SIN_C, fill_opacity=0.35)
        sec = sector(P, R, 0, th, color=AREA_C, opacity=0.45)
        triL = Polygon(O, A, Tt, stroke_color=TAN_C, stroke_width=4, fill_color=TAN_C, fill_opacity=0.2)
        loop = Arc(radius=0.9, start_angle=PI / 2 + 0.3, angle=TAU - 0.6, color=WARN_C, stroke_width=12)
        loop.add_tip(tip_length=0.45, tip_width=0.45)
        loop.move_to(P(0.45, 0.31))
        self.add(triL, sec, triS, quarter, loop)

        t1 = M(r"\lim_{\tht\to0}\frac{\sin\tht}{\tht}=1", size=88)
        t2 = J(r"\textbf{その証明、}", size=64)
        t3 = J(r"\textbf{循環してない？}", size=84, color=WARN_C)
        t4 = J(r"本質は\textbf{内積（計量）}", size=44, color=THETA_C)
        g = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.35, aligned_edge=RIGHT).to_edge(RIGHT, buff=0.5)
        self.add(g)
