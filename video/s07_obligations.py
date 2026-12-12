from common import *


def spring(top, bottom, coils=9, width=0.28):
    pts = [top, top + (bottom - top) * 0.12]
    n = coils * 2
    for i in range(1, n):
        f = 0.12 + 0.76 * i / n
        side = width if i % 2 else -width
        pts.append(top + (bottom - top) * f + RIGHT * side)
    pts += [top + (bottom - top) * 0.88, bottom]
    return VMobject(stroke_color=GREY_B, stroke_width=3).set_points_as_corners(pts)


class S07Obligations(Base):
    scene_label = "7  定義はどれでもいい、ただし義務がある"
    badge_text = "おまけ（大学の入口）"
    badge_color = TAN_C

    def construct(self):
        self.show_header()

        # ---------------- 定義を選ぶとは
        st = J(r"定義を選ぶ $=$ どの性質を\textbf{タダ}にして、\\どの性質に\textbf{証明の義務}を負わせるかを決めること", size=40)
        self.sub("実は、sin の定義のしかたは一つではない。")
        self.play(FadeIn(st), run_time=0.8)
        self.sub("定義を選ぶとは、どの性質をタダにして、どの性質に証明の義務を負わせるかを決めること。")
        self.flush()
        self.play(FadeOut(st), run_time=0.5)

        # ---------------- 比較表
        W = [3.9, 4.2, 4.7]
        x0 = -sum(W) / 2
        xs = [x0, x0 + W[0], x0 + W[0] + W[1], x0 + sum(W)]
        yt = 2.75
        hh, rh = 0.7, 1.5
        heads = ["出発点", "すぐ出る", "証明が要る"]
        hcols = [WHITE, DEF_C, ADMIT_C]
        cells = [
            [r"arcsin の積分\\$\displaystyle\int_0^y\frac{ds}{\sqrt{1-s^2}}$",
             r"弧長との関係\\$\sin'=\cos$",
             r"実数全体への延長\\加法定理"],
            [r"微分方程式\\$s'=c,\ c'=-s$\\$s(0)=0,\ c(0)=1$",
             r"$\sin'=\cos$\\加法定理（一意性から）",
             r"解の存在と一意性\\$\pi$ の存在（$\cos$ の零点）"],
            [r"べき級数\\$x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots$",
             r"存在\\項別微分",
             r"$\pi$ の存在\\弧長との関係"],
        ]
        table = VGroup()
        hrow = VGroup()
        for j, (h, hc) in enumerate(zip(heads, hcols)):
            t = T(h, size=28, color=hc, weight=BOLD).move_to(np.array([(xs[j] + xs[j + 1]) / 2, yt - hh / 2, 0]))
            hrow.add(t)
        lines = VGroup()
        lines.add(Line(np.array([xs[0], yt - hh, 0]), np.array([xs[3], yt - hh, 0]), color=DIM, stroke_width=2))
        rows = VGroup()
        for i, r in enumerate(cells):
            row = VGroup()
            yc = yt - hh - rh * (i + 0.5)
            for j, c in enumerate(r):
                m = J(c, size=29)
                if m.width > W[j] - 0.25:
                    m.scale_to_fit_width(W[j] - 0.25)
                if m.height > rh - 0.12:
                    m.scale_to_fit_height(rh - 0.12)
                m.move_to(np.array([(xs[j] + xs[j + 1]) / 2, yc, 0]))
                row.add(m)
            rows.add(row)
            lines.add(Line(np.array([xs[0], yt - hh - rh * (i + 1), 0]),
                           np.array([xs[3], yt - hh - rh * (i + 1), 0]), color=DIM, stroke_width=1))
        for x in xs[1:3]:
            lines.add(Line(np.array([x, yt, 0]), np.array([x, yt - hh - rh * 3, 0]), color=DIM, stroke_width=1))
        table.add(hrow, lines, rows)

        self.sub("たとえば出発点を、arcsin の積分・微分方程式・べき級数の 3 通りで比べてみる。")
        self.play(FadeIn(hrow), Create(lines), run_time=1.0)
        self.sub("arcsin の積分から入れば、弧長との関係と sin′ = cos はすぐ出るが、延長と加法定理は示す必要がある。")
        self.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.7)
        self.sub("微分方程式から入れば、加法定理は一意性からすぐ出るが、解の存在と一意性、π の存在が要る。")
        self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.7)
        self.sub("べき級数なら存在はタダだが、π の存在と弧長との関係を示す必要がある。")
        self.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.7)
        self.flush()
        self.clear_body()

        # ---------------- 2 つの義務
        oh = T("どれを定義にしても残る 2 つの義務", size=36, color=THETA_C, weight=BOLD)
        o1 = J(r"\textbf{1. 存在と一意性}：定義したものが本当にあって、一つに決まること", size=32)
        o1s = J(r"（べき級数で解を具体的に作れば、それが無矛盾の証明になる）", size=26, color=DIM)
        o2 = J(r"\textbf{2. 図形の sin との一致}：単位円上で弧長 $\tht$ の点の $y$ 座標と同じになること", size=32)
        og = VGroup(oh, o1, o1s, o2).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to(UP * 0.4)
        o1s.shift(RIGHT * 0.5)
        self.sub("どれを定義にしても、2 つの義務は残る。")
        self.play(FadeIn(oh), run_time=0.6)
        self.sub("1. 存在と一意性。べき級数で解を具体的に作れば、それが無矛盾の証明になる。")
        self.play(FadeIn(o1), FadeIn(o1s), run_time=0.8)
        self.sub("2. 図形の sin との一致。単位円上で弧長 θ の点の y 座標と同じになること。")
        self.play(FadeIn(o2), run_time=0.8)
        self.flush()
        self.clear_body()

        # ---------------- 微分方程式ルートの「一致」
        self.sub("微分方程式ルートなら、図形との一致は短く示せる。")
        de = M(r"s'=c,\quad c'=-s,\quad s(0)=0,\ \ c(0)=1", size=38)
        de.move_to(np.array([3.0, 2.55, 0]))
        Cc = np.array([-4.6, 0.25, 0])
        Rr = 1.9
        circ = Circle(radius=Rr, color=GREY_B, stroke_width=2).move_to(Cc)
        axh = Line(Cc + LEFT * (Rr + 0.3), Cc + RIGHT * (Rr + 0.3), color=DIM, stroke_width=1.5)
        axv = Line(Cc + DOWN * (Rr + 0.3), Cc + UP * (Rr + 0.3), color=DIM, stroke_width=1.5)
        tt = ValueTracker(0.0)
        xs_ = Cc[0] + Rr + 1.0   # 影（ばね）の位置
        topY = Cc[1] + Rr + 0.6

        def pt():
            t = tt.get_value()
            return Cc + Rr * np.array([np.cos(t), np.sin(t), 0])

        def mover():
            t = tt.get_value()
            p = pt()
            g = VGroup()
            g.add(Line(Cc, p, color=WHITE, stroke_width=2))
            v = 0.55 * Rr * np.array([-np.sin(t), np.cos(t), 0])
            g.add(Arrow(p, p + v, buff=0, color=THETA_C, stroke_width=4, tip_length=0.18))
            g.add(DashedLine(p, np.array([xs_, p[1], 0]), color=SIN_C, stroke_width=1.5, dash_length=0.08))
            mass = np.array([xs_, p[1], 0])
            g.add(spring(np.array([xs_, topY, 0]), mass + UP * 0.18))
            g.add(Square(0.36, fill_color=SIN_C, fill_opacity=1, stroke_width=0).move_to(mass))
            g.add(Dot(p, radius=0.08, color=WHITE))
            return g

        ceil = Line(np.array([xs_ - 0.4, topY, 0]), np.array([xs_ + 0.4, topY, 0]), color=GREY_B, stroke_width=4)
        ax = Axes(x_range=[0, 4 * PI, PI], y_range=[-1.2, 1.2, 1], x_length=5.4, y_length=2.0,
                  tips=False, axis_config={"color": DIM, "stroke_width": 1.5})
        ax.move_to(np.array([3.75, -1.85, 0]))
        axlab = M("s(t)", size=26, color=SIN_C).next_to(ax.y_axis.get_top(), LEFT, buff=0.12)
        axt = M("t", size=26, color=DIM).next_to(ax.x_axis.get_end(), RIGHT, buff=0.1)
        graph = always_redraw(lambda: ax.plot(np.sin, x_range=[0, max(0.01, min(tt.get_value(), 4 * PI))],
                                              color=SIN_C, stroke_width=4))
        mv = always_redraw(mover)
        self.play(FadeIn(de), Create(circ), FadeIn(axh, axv, ceil), run_time=1.0)
        self.play(FadeIn(mv), Create(ax), FadeIn(axlab, axt), run_time=0.6)
        self.add(graph)
        tt.add_updater(lambda m, dt: m.increment_value(0.55 * dt))
        self.add(tt)

        self.sub("(c² + s²)′ = 2c(−s) + 2s·c = 0。だから点 (c, s) はずっと単位円の上にいる。")
        e1 = M(r"(c^2+s^2)'=2c(-s)+2s\,c=0", size=36).next_to(de, DOWN, buff=0.4)
        self.play(Write(e1), run_time=1.2)
        self.sub("速さは √(c′² + s′²) = √(s² + c²) = 1。だからパラメータ t がそのまま弧長、つまり図形の θ。")
        e2 = M(r"\sqrt{c'^2+s'^2}=\sqrt{s^2+c^2}=1", size=36).next_to(e1, DOWN, buff=0.3)
        self.play(Write(e2), run_time=1.2)
        self.sub("そしてその影は s″ = −s をみたす。ばねの単振動だ。")
        e3 = M(r"s''=-s", size=36, color=SIN_C).next_to(e2, DOWN, buff=0.3)
        self.play(Write(e3), run_time=0.8)
        self.flush(pad=1.0)
        tt.clear_updaters()
        graph.clear_updaters()
        mv.clear_updaters()
        self.end_sub()
        self.clear_body()

        # ---------------- 注意：sin' = cos だけでは決まらない
        self.sub("注意：「sin′ = cos を定義にする」だけでは、sin は一つに決まらない。")
        w1 = J(r"$s=e^t,\ c=e^t$ も $s'=c$ をみたす", size=36)
        w2 = J(r"$s=2\sin t,\ c=2\cos t$ は $s'=c,\ c'=-s$ をみたすが $c(0)=2$", size=36)
        wg = VGroup(w1, w2).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to(UP * 0.9)
        self.play(FadeIn(w1), run_time=0.7)
        self.sub("初期条件と c′ = −s まで付けた、微分方程式の形にして初めて一つに決まる。")
        self.play(FadeIn(w2), run_time=0.7)
        need = M(r"s'=c,\quad c'=-s,\quad s(0)=0,\ \ c(0)=1", size=40, color=DEF_C).next_to(wg, DOWN, buff=0.6)
        bn = SurroundingRectangle(need, color=DEF_C, buff=0.15)
        self.play(Write(need), Create(bn), run_time=1.0)
        self.flush()
        self.clear_body()

        # ---------------- 循環論法の正体
        self.sub("こうして見ると、循環論法の正体がはっきりする。")
        h = T("循環論法の正体", size=40, color=WARN_C, weight=BOLD)
        body = J(r"sin を\textbf{図形}で定義しておきながら、\\\textbf{別の定義}から出る性質を、\\\textbf{一致を示さずに}借りてくること", size=40)
        g = VGroup(h, body).arrange(DOWN, buff=0.5).move_to(UP * 0.4)
        p = panel(g, color=WARN_C, buff=0.45)
        self.play(FadeIn(p), FadeIn(h), run_time=0.6)
        self.play(Write(body), run_time=2.0)
        self.sub("sin を図形で定義しておきながら、別の定義から出る性質を、一致を示さずに借りてくること。")
        self.finish()
