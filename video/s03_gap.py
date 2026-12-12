from common import *


def unrolled_ring(anchor, rho, kappa_scale, n=90):
    """長さ 2πρ の曲線。曲率 = kappa_scale/ρ（1 で円、0 で線分）。
    anchor から右向きに出発して、反時計回りに曲がる。"""
    L = TAU * rho
    s = np.linspace(0, L, n)
    if kappa_scale < 1e-4:
        pts = [anchor + np.array([si, 0, 0]) for si in s]
    else:
        k = kappa_scale / rho
        c = anchor + np.array([0, 1 / k, 0])
        pts = [c + (1 / k) * np.array([np.sin(k * si), -np.cos(k * si), 0]) for si in s]
    return pts


class S03Gap(Base):
    scene_label = "3  よくある解説の穴"

    def construct(self):
        self.show_header()

        # ---------------- よくある解説
        quote = J(r"「三角関数を使わずに扇形の面積を求めれば、循環しない」", size=34)
        qp = panel(quote, color=DIM, buff=0.35)
        qg = VGroup(qp, quote).move_to(UP * 0.6)
        self.sub("よくある解説：「三角関数を使わずに面積を求めればいい」。")
        self.play(FadeIn(qg), run_time=0.8)
        self.sub("でもそれは、穴の場所を移しているだけで、埋めてはいない。順に見てみよう。")
        bad = T("穴を移しただけ", size=40, color=WARN_C, weight=BOLD).next_to(qg, DOWN, buff=0.6)
        self.play(FadeIn(bad, shift=UP * 0.2), run_time=0.6)
        self.flush()
        self.play(FadeOut(qg), FadeOut(bad), run_time=0.6)

        # ---------------- 比例まで
        C = np.array([-3.9, 0.15, 0])
        r = 2.25
        circ = Circle(radius=r, color=WHITE, stroke_width=3).move_to(C)
        n = 8
        base = Sector(radius=r, angle=TAU / n, start_angle=0, arc_center=C,
                      fill_color=AREA_C, fill_opacity=0.75, stroke_color=WHITE, stroke_width=2)

        s1 = J(r"\cl{2EC4B6}{\textbf{1.}} 同じ中心角の扇形は合同 $\Rightarrow$ 面積が等しい", size=30)
        s2 = J(r"\cl{2EC4B6}{\textbf{2.}} 加法性 $\Rightarrow$ 有理数倍で比例", size=30)
        s3 = J(r"\cl{2EC4B6}{\textbf{3.}} 単調性ではさむ $\Rightarrow$ 実数倍でも比例", size=30)
        steps = VGroup(s1, s2, s3).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        steps.move_to(np.array([3.3, 2.0, 0]))

        self.sub("① 同じ中心角の扇形は、回転すればぴったり重なる（合同）。")
        self.play(Create(circ), FadeIn(base), run_time=1.0)
        self.play(Write(s1), run_time=1.0)
        copies = []
        for k in range(1, n):
            cp = base.copy()
            cp.set_fill(AREA_C if k % 2 == 0 else SIN_C, opacity=0.75)
            self.play(Rotate(cp, angle=TAU / n * k, about_point=C), run_time=0.35)
            copies.append(cp)
        allsec = [base] + copies

        self.sub("8 個で円全体だから 1 個は円の 1/8。3 個なら 3/8（加法性）。")
        self.play(*[s.animate.set_fill(opacity=0.12) for s in allsec[3:]], run_time=0.8)
        f_rat = M(r"S\!\left(\tfrac38\cdot2\pi\right)=\tfrac38\times(\text{円の面積})", size=34)
        f_rat.next_to(steps, DOWN, buff=0.5).align_to(steps, LEFT)
        self.play(Write(s2), Write(f_rat), run_time=1.4)

        self.sub("これで有理数倍の角は比例。あいだの角は単調性ではさんで、実数倍まで伸ばせる。")
        self.play(Write(s3), run_time=1.0)
        f_prop = M(r"S=\frac{\tht}{2\pi}\times(\text{円の面積})", size=40)
        f_prop.next_to(f_rat, DOWN, buff=0.55).align_to(steps, LEFT)
        fpb = SurroundingRectangle(f_prop, color=AREA_C, buff=0.15)
        self.play(Write(f_prop), Create(fpb), run_time=1.2)

        self.sub("でも比例から出るのは、ここまで。θ/2 にするには「円の面積 = π」が要る。")
        f_goal = M(r"S=\frac{\tht}{2}", size=40)
        f_goal.next_to(f_prop, DOWN, buff=0.9).align_to(steps, LEFT).shift(RIGHT * 0.3)
        arr = Arrow(f_prop.get_bottom() + LEFT * 0.9, f_goal.get_top() + LEFT * 0.0 + LEFT * 0.4,
                    buff=0.12, color=WARN_C, stroke_width=4)
        need = J(r"円の面積 $=\pi$ \ ？", size=30, color=WARN_C).next_to(arr, RIGHT, buff=0.25)
        self.play(GrowArrow(arr), FadeIn(need), run_time=0.8)
        self.play(Write(f_goal), run_time=0.8)

        self.sub("ところが π は「円周の半分」として、長さで定義された数。")
        pi_def = J(r"$\pi:=$（単位円の円周）$\div\,2$", size=32, color=THETA_C)
        pi_def.next_to(f_goal, RIGHT, buff=0.7)
        if pi_def.get_right()[0] > 6.9:
            pi_def.next_to(f_goal, DOWN, buff=0.3).align_to(steps, LEFT)
        self.play(FadeIn(pi_def), Indicate(circ, color=THETA_C, scale_factor=1.03), run_time=1.0)

        self.sub("だから「円の面積 = π」は、長さと面積をつなぐ主張。これが本当の中身。")
        self.flush()
        self.clear_body()

        # ---------------- アルキメデス（玉ねぎの皮むき）
        self.sub("アルキメデス：円の面積 = ½ × 円周 × 半径。円を細い輪に分けて、ほどいて並べる。")
        rr = 1.4
        N = 14
        Cc = np.array([-4.9, 0.35, 0])
        x0, yb = -2.6, -1.55
        sw = rr / N * 100
        rings = VGroup()
        rhos = [(k - 0.5) * rr / N for k in range(1, N + 1)]
        cols = color_gradient([AREA_C, SIN_C], N)
        for rho, col in zip(rhos, cols):
            ring = VMobject(stroke_color=col, stroke_width=sw)
            ring.set_points_as_corners(unrolled_ring(Cc - np.array([0, rho, 0]), rho, 1.0))
            rings.add(ring)
        rr_lab = M("r", size=32).move_to(Cc + np.array([0.35, 0.25, 0]))
        rad = Line(Cc, Cc + np.array([rr, 0, 0]), color=WHITE, stroke_width=3)
        self.play(FadeIn(rings), Create(rad), FadeIn(rr_lab), run_time=1.0)
        self.play(FadeOut(rad), FadeOut(rr_lab), run_time=0.4)

        def upd(mob, alpha):
            a = smooth(alpha)
            for ring, rho in zip(mob, rhos):
                start = Cc - np.array([0, rho, 0])
                end = np.array([x0, yb + (rr - rho), 0])
                anchor = start + (end - start) * a
                ring.set_points_as_corners(unrolled_ring(anchor, rho, 1.0 - a))

        self.play(UpdateFromAlphaFunc(rings, upd), run_time=4.0, rate_func=linear)

        tri = Polygon([x0, yb, 0], [x0 + TAU * rr, yb, 0], [x0, yb + rr, 0],
                      stroke_color=WHITE, stroke_width=3)
        b1 = Brace(Line([x0, yb, 0], [x0 + TAU * rr, yb, 0]), DOWN, buff=0.1)
        b1l = J(r"円周 $2\pi r$", size=30).next_to(b1, DOWN, buff=0.1)
        b2 = Brace(Line([x0, yb, 0], [x0, yb + rr, 0]), LEFT, buff=0.1)
        b2l = J(r"半径 $r$", size=30).next_to(b2, LEFT, buff=0.1)
        self.play(Create(tri), run_time=0.8)
        self.play(GrowFromCenter(b1), FadeIn(b1l), GrowFromCenter(b2), FadeIn(b2l), run_time=1.0)
        area = M(r"\text{円の面積}=\frac12\times2\pi r\times r=\pi r^2", size=40)
        area.move_to(np.array([2.0, 2.1, 0]))
        self.play(Write(area), run_time=1.4)

        self.sub("「長さで定義した π が面積にもなる」。これを ∫√(1−x²) dx で示そうとすると……")
        self.flush()
        self.clear_body()

        integ = M(r"\int_{-1}^{1}\sqrt{1-x^2}\,dx", size=48).move_to(LEFT * 3.5 + UP * 0.8)
        arr2 = Arrow(integ.get_right(), integ.get_right() + RIGHT * 3.0, buff=0.2, color=WARN_C)
        sublab = M(r"x=\sin t", size=36, color=WARN_C).next_to(arr2, UP, buff=0.1)
        loop = Arc(radius=0.7, start_angle=PI / 2 + 0.3, angle=TAU - 0.6, color=WARN_C, stroke_width=6)
        loop.add_tip(tip_length=0.3, tip_width=0.3)
        loop.next_to(arr2, RIGHT, buff=0.3)
        loopl = T("また循環", size=34, color=WARN_C, weight=BOLD).next_to(loop, RIGHT, buff=0.3)
        self.sub("……また置換 x = sin t が要る。振り出しに戻ってしまう。")
        self.play(Write(integ), run_time=1.0)
        self.play(GrowArrow(arr2), FadeIn(sublab), run_time=0.8)
        self.play(Create(loop), FadeIn(loopl), run_time=1.0)

        self.sub("角度を面積で定義する流儀（θ := 2S）でも、「その θ が弧長と一致する」ことを示す義務が残る。")
        alt = J(r"$\tht:=2S$ と定義しても $\Rightarrow$ 「$\tht$ = 弧長」を示す義務", size=34)
        alt.move_to(DOWN * 0.9)
        self.play(FadeIn(alt, shift=UP * 0.2), run_time=0.8)

        self.sub("結局どのルートでも、「長さと面積の関係」を一度はちゃんと証明する必要がある。")
        concl = J(r"\textbf{長さ} と \textbf{面積} の関係を、一度はちゃんと証明する", size=38, color=THETA_C)
        cp_ = panel(concl, color=THETA_C, buff=0.3)
        cg = VGroup(cp_, concl).move_to(DOWN * 2.2)
        self.play(FadeIn(cg, scale=1.05), run_time=0.8)
        self.finish()
