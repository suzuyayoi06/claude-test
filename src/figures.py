"""図形パーツ。頂点の座標を持ち回れるようにして、辺のハイライトを楽にする。"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Angle,
    Line,
    Polygon,
    RightAngle,
    VGroup,
)

from theme import C_CLAIM, C_MUTED, C_RESULT, C_TEXT, FS_REASON, JP_FONT


def _label(s: str, size: int = FS_REASON, color: str = C_TEXT):
    from manim import Text

    return Text(s, font=JP_FONT, font_size=size, color=color)


class RightTriangle(VGroup):
    """∠C = 90°、∠A = θ の直角三角形。

    A = θ の頂点（左下）、C = 直角の頂点（右下）、B = 上
    """

    def __init__(
        self,
        theta_deg: float = 34.0,
        adj: float = 3.0,
        names: tuple[str, str, str] = ("A", "B", "C"),
        color: str = C_TEXT,
        stroke: float = 3.0,
        show_theta: bool = True,
        theta_label: str = "θ",
    ):
        super().__init__()
        th = np.radians(theta_deg)
        self.A = np.array([0.0, 0.0, 0.0])
        self.C = self.A + np.array([adj, 0.0, 0.0])
        self.B = self.C + np.array([0.0, adj * np.tan(th), 0.0])

        self.poly = Polygon(
            self.A,
            self.B,
            self.C,
            stroke_color=color,
            stroke_width=stroke,
            fill_color=color,
            fill_opacity=0.05,
        )
        self.add(self.poly)

        # 角の印
        self.angle_a = Angle(
            Line(self.A, self.C), Line(self.A, self.B), radius=0.5, color=C_CLAIM, stroke_width=3
        )
        self.angle_c = RightAngle(
            Line(self.C, self.A), Line(self.C, self.B), length=0.3, color=C_MUTED, stroke_width=2.5
        )
        self.add(self.angle_a, self.angle_c)

        if show_theta:
            self.theta = _label(theta_label, color=C_CLAIM).move_to(
                self.A + np.array([0.82, 0.28, 0.0])
            )
            self.add(self.theta)

        # 頂点名
        na, nb, nc = names
        self.label_a = _label(na).next_to(self.A, LEFT + DOWN, buff=0.14)
        self.label_b = _label(nb).next_to(self.B, RIGHT + UP, buff=0.14)
        self.label_c = _label(nc).next_to(self.C, RIGHT + DOWN, buff=0.14)
        self.add(self.label_a, self.label_b, self.label_c)

    # ── 辺を取り出す（強調表示のため毎回作り直す）──────────
    def side_hyp(self, color: str = C_RESULT, width: float = 6.0) -> Line:
        """斜辺 AB"""
        return Line(self.A, self.B, stroke_color=color, stroke_width=width)

    def side_opp(self, color: str = C_RESULT, width: float = 6.0) -> Line:
        """θ の対辺 CB"""
        return Line(self.C, self.B, stroke_color=color, stroke_width=width)

    def side_adj(self, color: str = C_RESULT, width: float = 6.0) -> Line:
        """θ の隣辺 AC"""
        return Line(self.A, self.C, stroke_color=color, stroke_width=width)
