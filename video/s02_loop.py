from common import *


def node(content, color=WHITE):
    box = panel(content, color=color, buff=0.25, stroke=3)
    return VGroup(box, content)


class S02Loop(Base):
    scene_label = "2  循環の正体"

    def construct(self):
        self.show_header()

        legend = J(r"A $\longrightarrow$ B ：A を使って B を示す", size=26, color=DIM)
        legend.to_edge(UP, buff=0.35)

        center = np.array([0, 0.25, 0])
        rx, ry = 4.6, 2.35

        def pos(deg):
            a = np.deg2rad(deg)
            return center + np.array([rx * np.cos(a), ry * np.sin(a), 0])

        n1 = node(M(r"\lim_{\tht\to0}\frac{\sin\tht}{\tht}=1", size=36), THETA_C)
        n2 = node(M(r"(\sin\theta)'=\cos\theta", size=36), SIN_C)
        n3 = node(J(r"置換積分\\[2pt] $x=\sin t,\ dx=\cos t\,dt$", size=30), DIM)
        n4 = node(J(r"円の面積\\[2pt] $\displaystyle\int_{-1}^{1}\!\sqrt{1-x^2}\,dx=\frac{\pi}{2}$", size=30), DIM)
        n5 = node(J(r"扇形の面積 $=\dfrac{\tht}{2}$", size=34), AREA_C)
        nodes = [n1, n2, n3, n4, n5]
        for n, d in zip(nodes, [128, 52, -12, -90, 192]):
            n.move_to(pos(d))

        def conn(a, b, angle=-0.35):
            s = a.get_center()
            e = b.get_center()
            # ボックスの縁から縁へ
            arc = ArcBetweenPoints(s, e, angle=angle)
            # 両端をボックスの外側で切る（同じ円の上で）
            props = np.linspace(0, 1, 200)
            ps = [arc.point_from_proportion(p) for p in props]

            def inside(p, box):
                return (abs(p[0] - box.get_center()[0]) < box.width / 2 + 0.08 and
                        abs(p[1] - box.get_center()[1]) < box.height / 2 + 0.08)
            i0 = next(i for i, p in enumerate(ps) if not inside(p, a[0]))
            i1 = max(i for i, p in enumerate(ps) if not inside(p, b[0]))
            frac = (i1 - i0) / (len(ps) - 1)
            path = ArcBetweenPoints(ps[i0], ps[i1], angle=angle * frac)
            arrow = CurvedArrow(ps[i0], ps[i1], angle=angle * frac, color=WARN_C,
                                stroke_width=5, tip_length=0.25)
            return path, arrow

        p51, a51 = conn(n5, n1)
        p45, a45 = conn(n4, n5)
        p34, a34 = conn(n3, n4)
        p23, a23 = conn(n2, n3)
        p12, a12 = conn(n1, n2)

        self.sub("教科書の証明は「扇形の面積 = θ/2」を使って極限を示した。")
        self.play(FadeIn(legend), FadeIn(n5), run_time=0.8)
        self.play(Create(a51), FadeIn(n1), run_time=1.2)

        self.sub("では扇形の面積は？ 円の面積から求めるとして、それを積分で確かめてみる。")
        self.play(FadeIn(n4), Create(a45), run_time=1.2)

        self.sub("∫√(1−x²) dx は、置換 x = sin t で計算する。")
        self.play(FadeIn(n3), Create(a34), run_time=1.2)

        self.sub("dx = cos t dt と書き換えるには、(sin t)′ = cos t が必要。")
        self.play(FadeIn(n2), Create(a23), run_time=1.2)

        self.sub("そして sin の微分は、最初の極限 sinθ/θ → 1 から導くのだった。")
        self.play(Create(a12), run_time=1.2)

        self.sub("スタートの極限から矢印をたどると、1周して戻ってくる。これが循環。")
        dot = Dot(radius=0.12, color=THETA_C).move_to(p12.get_start())
        glow = dot.copy().set_opacity(0.3).scale(2.2)
        dg = VGroup(glow, dot)
        self.play(FadeIn(dg), run_time=0.3)
        for _ in range(2):
            for path in [p12, p23, p34, p45, p51]:
                self.play(MoveAlongPath(dg, path), run_time=0.75, rate_func=linear)
        self.play(FadeOut(dg), run_time=0.3)

        self.sub("置換積分を使わなければ、この輪は切れる。")
        cross = Cross(a34, stroke_color=WHITE, stroke_width=6).scale(0.4)
        self.play(Create(cross), a34.animate.set_opacity(0.25), run_time=1.0)

        self.sub("でもそれなら、扇形の面積（円の面積）を別の方法で示す必要がある。")
        q = T("？", size=60, color=WARN_C, weight=BOLD).next_to(n4, LEFT, buff=0.25)
        self.play(FadeIn(q, scale=1.5), Indicate(n5, color=AREA_C), run_time=1.0)
        self.finish()
