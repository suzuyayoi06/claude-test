from common import *


class S05Proof(Base):
    scene_label = "5  認めた部分を証明する"
    badge_text = "おまけ（数III）"
    badge_color = ADMIT_C

    def construct(self):
        self.show_header()

        # ---------------- 図
        y0 = 0.6
        c0 = np.sqrt(1 - y0 ** 2)          # 0.8
        th0 = np.arcsin(y0)
        R = 4.35
        P = to_pt((-6.25, -2.45), R)
        O, A = P(0, 0), P(1, 0)

        uax = Arrow(P(-0.03, 0), P(1.13, 0), buff=0, color=DIM, stroke_width=2, tip_length=0.18)
        sax = Arrow(P(0, -0.03), P(0, 1.08), buff=0, color=DIM, stroke_width=2, tip_length=0.18)
        lu = M("u", size=28, color=DIM).next_to(uax.get_end(), DOWN, buff=0.1)
        ls = M("s", size=28, color=DIM).next_to(sax.get_end(), LEFT, buff=0.1)
        quarter = VMobject(color=GREY_B, stroke_width=2).set_points_smoothly(arc_pts(P, 0, PI / 2))
        lO = M("O", size=28).next_to(O, DL, buff=0.08)
        lA = M("A", size=28).next_to(A, DOWN, buff=0.12)
        one = M("1", size=26, color=DIM).next_to(A, DR, buff=0.08)

        def pt_elems(yv, with_labels=True):
            cv = np.sqrt(1 - yv ** 2)
            Pp = P(cv, yv)
            g = VGroup()
            g.add(Line(O, Pp, color=WHITE, stroke_width=3))
            g.add(DashedLine(Pp, P(0, yv), color=SIN_C, stroke_width=2, dash_length=0.08))
            g.add(DashedLine(Pp, P(cv, 0), color=COS_C, stroke_width=2, dash_length=0.08))
            g.add(Dot(Pp, radius=0.06))
            if with_labels:
                g.add(M("P", size=28).next_to(Pp, UR, buff=0.06))
                g.add(M("y", size=28, color=SIN_C).next_to(P(0, yv), LEFT, buff=0.12))
                g.add(M("c", size=28, color=COS_C).next_to(P(cv, 0), DOWN, buff=0.12))
            return g

        pts = pt_elems(y0)
        arcAP = VMobject(color=THETA_C, stroke_width=6).set_points_smoothly(arc_pts(P, 0, th0, 40))

        # ---------------- 右側のレイアウト
        XL = -0.9  # 右カラムの左端

        def place(mob, y):
            mob.move_to(np.array([0, y, 0])).align_to(np.array([XL, 0, 0]), LEFT)
            return mob

        chips = VGroup()

        def add_chip(tex, color):
            m = M(tex, size=32, color=WHITE)
            p = panel(m, color=color, buff=0.15, stroke=3)
            chip = VGroup(p, m)
            if len(chips) == 0:
                chip.move_to(np.array([0, -2.45, 0])).align_to(np.array([XL, 0, 0]), LEFT)
            else:
                chip.next_to(chips[-1], RIGHT, buff=0.35)
            chips.add(chip)
            self.play(FadeIn(chip, shift=UP * 0.2), run_time=0.6)
            return chip

        # ---------------- 0. 設定
        self.sub("設定：単位円上に O、A = (1, 0)、P = (c, y)。ただし c = √(1−y²)、0 < y < 1。")
        self.play(Create(uax), Create(sax), FadeIn(lu, ls), run_time=0.8)
        self.play(Create(quarter), FadeIn(lO, lA), run_time=0.8)
        self.play(FadeIn(pts), run_time=0.8)
        f_set = place(M(r"P=(c,\,y),\qquad c=\sqrt{1-y^2}", size=36), 2.6)
        self.play(Write(f_set), run_time=1.0)

        self.sub("縦軸を s とすると、弧 AP は曲線 u = √(1−s²)（0 ≤ s ≤ y）と見られる。")
        f_arc = place(J(r"弧 AP：$u=g(s)=\sqrt{1-s^2}\quad(0\le s\le y)$", size=32), 1.75)
        self.play(Create(arcAP), Write(f_arc), run_time=1.4)

        # ---------------- 1. 弧長で θ を作る
        self.sub("数IIIの弧長公式（ここだけは「認める」）で、弧 AP の長さを計算する。")
        f_len = place(J(r"\cl{F4A261}{\textbf{認める}}：弧長 $=\displaystyle\int\!\sqrt{1+g'(s)^2}\,ds$", size=32), 0.85)
        self.play(FadeIn(f_len), run_time=0.8)
        f_g = place(M(r"g'(s)=\frac{-s}{\sqrt{1-s^2}},\qquad 1+g'(s)^2=\frac{1}{1-s^2}", size=34), -0.15)
        self.play(Write(f_g), run_time=1.4)

        self.sub("この弧の長さを θ と定義する。これが角度（ラジアン）の定義。")
        f_th = place(M(r"\tht:=L(y)=\int_0^y\frac{ds}{\sqrt{1-s^2}}", size=40), -1.3)
        b_th = SurroundingRectangle(f_th, color=THETA_C, buff=0.12)
        lth = M(r"\theta", size=32, color=THETA_C).move_to(P(np.cos(th0 / 2), np.sin(th0 / 2)) + np.array([0.3, 0.12, 0]))
        self.play(Write(f_th), Create(b_th), FadeIn(lth), Indicate(arcAP, color=THETA_C), run_time=1.4)

        self.sub("そして sinθ := y、cosθ := c と定める。")
        f_sc = M(r"\sin\tht:=\cl{4EA8DE}{y},\qquad\cos\tht:=\cl{EF6F6C}{c}", size=36)
        f_sc.next_to(b_th, RIGHT, buff=0.35)
        if f_sc.get_right()[0] > 6.9:
            f_sc.next_to(b_th, DOWN, buff=0.25).align_to(b_th, LEFT)
        self.play(Write(f_sc), run_time=1.0)

        self.sub("L は連続・狭義単調増加で L(0) = 0。だから θ を決めれば y はただ一つに決まる。")
        self.flush()

        # 定義をコンパクトにして上に残す
        defs = M(r"\tht=L(y)=\int_0^y\frac{ds}{\sqrt{1-s^2}},\quad \sin\tht=y,\quad \cos\tht=c", size=30)
        dp = panel(defs, color=THETA_C, buff=0.12, stroke=2)
        dgrp = VGroup(dp, defs)
        dgrp.move_to(np.array([0, 2.55, 0])).align_to(np.array([XL, 0, 0]), LEFT)
        self.play(FadeOut(VGroup(f_set, f_arc, f_len, f_g)),
                  ReplacementTransform(VGroup(f_th, b_th, f_sc), dgrp), run_time=1.0)

        # ---------------- 2. sinθ ≤ θ
        self.sub("まず sinθ ≤ θ。被積分関数は 1 以上なので、L(y) ≥ y。")
        f2 = place(M(r"\frac{1}{\sqrt{1-s^2}}\ge1\ \Longrightarrow\ \tht=L(y)\ge y=\sin\tht", size=36), 1.2)
        hseg = Line(O, P(0, y0), color=SIN_C, stroke_width=7)
        self.play(Write(f2), run_time=1.2)
        self.play(Create(hseg), Indicate(arcAP, color=THETA_C, scale_factor=1.0), run_time=1.0)
        add_chip(r"\sin\tht\le\tht", SIN_C)
        self.play(FadeOut(f2), FadeOut(hseg), run_time=0.5)

        # ---------------- 3. 扇形の面積を横に切って求める
        self.sub("次に扇形 OAP の面積 S(y)。高さ s で横に切ると、切り口は線分 OP 上の点から弧まで。")
        sv = ValueTracker(0.02)

        def slice_line():
            s = sv.get_value()
            return Line(P(c0 * s / y0, s), P(np.sqrt(1 - s ** 2), s), color=WHITE, stroke_width=5)

        sl = always_redraw(slice_line)
        l_left = always_redraw(lambda: M(r"\tfrac{c}{y}s", size=26, color=COS_C).next_to(
            P(c0 * sv.get_value() / y0, sv.get_value()), LEFT, buff=0.1))
        l_right = always_redraw(lambda: M(r"\sqrt{1-s^2}", size=26, color=WHITE).next_to(
            P(np.sqrt(1 - sv.get_value() ** 2), sv.get_value()), RIGHT, buff=0.12))
        self.play(FadeIn(sl), FadeIn(l_left), FadeIn(l_right), run_time=0.5)
        self.play(sv.animate.set_value(y0 - 0.02), run_time=2.5, rate_func=there_and_back_with_pause)
        self.play(sv.animate.set_value(0.32), run_time=0.8)
        self.play(FadeOut(sl), FadeOut(l_left), FadeOut(l_right), run_time=0.4)

        nsl = 18
        strips = VGroup()
        for k in range(nsl):
            s_a, s_b = y0 * k / nsl, y0 * (k + 1) / nsl
            sm = (s_a + s_b) / 2
            ul, ur = c0 * sm / y0, np.sqrt(1 - sm ** 2)
            strips.add(Polygon(P(ul, s_a), P(ur, s_a), P(ur, s_b), P(ul, s_b),
                               stroke_color=BG, stroke_width=1, fill_color=AREA_C, fill_opacity=0.6))
        self.play(LaggedStart(*[FadeIn(st) for st in strips], lag_ratio=0.08), run_time=1.6)
        sec = sector(P, R, 0, th0, color=AREA_C, opacity=0.45)
        self.play(ReplacementTransform(strips, sec), run_time=0.8)
        self.add(pts, arcAP)

        f3a = place(M(r"S(y)=\int_0^y\left(\sqrt{1-s^2}-\frac{c}{y}\,s\right)ds", size=36), 1.35)
        f3b = place(M(r"=\int_0^y\sqrt{1-s^2}\,ds-\frac12\,y\sqrt{1-y^2}", size=36), 0.15).shift(RIGHT * 0.95)
        self.play(Write(f3a), run_time=1.4)
        self.sub("第 2 項は三角形の面積 ½·y·c。こうして S(y) が三角関数なしで書けた。")
        self.play(Write(f3b), run_time=1.4)

        # ---------------- 4. 微分して S = L/2
        self.sub("S を y で微分する。使うのは √ の微分と、微積分の基本定理だけ。")
        self.play(FadeOut(f3a), f3b.animate.move_to(np.array([0, 1.45, 0])).align_to(np.array([XL, 0, 0]), LEFT).shift(RIGHT * 0.0), run_time=0.8)
        f3b_label = M(r"S(y)", size=36).next_to(f3b, LEFT, buff=0.12)
        # f3b は "=..." から始まるので左に S(y) を足す
        grpS = VGroup(f3b_label, f3b)
        self.play(FadeIn(f3b_label), grpS.animate.align_to(np.array([XL, 0, 0]), LEFT), run_time=0.6)
        f4a = place(M(r"S'(y)=\sqrt{1-y^2}-\frac12\left(\sqrt{1-y^2}-\frac{y^2}{\sqrt{1-y^2}}\right)", size=34), 0.2)
        f4b = place(M(r"=\frac{1}{2\sqrt{1-y^2}}=\frac12\,L'(y)", size=38), -1.05).shift(RIGHT * 0.95)
        self.play(Write(f4a), run_time=1.6)
        self.play(Write(f4b), run_time=1.2)

        self.sub("S − L/2 は導関数が 0、しかも y = 0 で 0。だから S = L/2。")
        self.flush()
        self.play(FadeOut(grpS), FadeOut(f4a), FadeOut(f4b), run_time=0.5)
        f4c = place(M(r"\Big(S-\tfrac{L}{2}\Big)'=0,\qquad \Big(S-\tfrac{L}{2}\Big)(0)=0", size=36), 1.3)
        f4d = place(M(r"\therefore\ S(y)=\frac{L(y)}{2}=\frac{\tht}{2}", size=46), 0.0)
        b4 = SurroundingRectangle(f4d, color=AREA_C, buff=0.15)
        self.play(Write(f4c), run_time=1.0)
        self.play(Write(f4d), Create(b4), run_time=1.2)

        self.sub("「扇形の面積 = θ/2」が証明できた！ y を動かしても、S と L/2 はぴったり重なる。")
        add_chip(r"S=\frac{\tht}{2}", AREA_C)
        self.play(FadeOut(f4c), FadeOut(f4d), FadeOut(b4), run_time=0.5)

        # ミニグラフ
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 0.8, 0.4], x_length=4.4, y_length=2.6,
                  tips=False, axis_config={"color": DIM, "stroke_width": 2, "include_numbers": False})
        ax.move_to(np.array([2.6, 0.55, 0]))
        axl_x = M("y", size=28, color=SIN_C).next_to(ax.x_axis.get_end(), RIGHT, buff=0.1)
        ticks = VGroup(M("0", size=22, color=DIM).next_to(ax.c2p(0, 0), DL, buff=0.06),
                       M("1", size=22, color=DIM).next_to(ax.c2p(1, 0), DOWN, buff=0.1))
        gS = ax.plot(lambda t: 0.5 * np.arcsin(t), x_range=[0, 0.999], color=AREA_C, stroke_width=7)
        gL = DashedVMobject(ax.plot(lambda t: 0.5 * np.arcsin(t), x_range=[0, 0.999],
                                    color=THETA_C, stroke_width=3), num_dashes=40)
        legS = M(r"S(y)", size=28, color=AREA_C)
        legL = M(r"L(y)/2", size=28, color=THETA_C)
        leg = VGroup(legS, legL).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(ax, LEFT, buff=0.3).shift(UP * 0.6)
        self.play(Create(ax), FadeIn(axl_x, ticks, leg), run_time=0.8)
        self.play(Create(gS), Create(gL), run_time=1.4)

        yv = ValueTracker(y0)
        self.remove(sec, pts, lth)
        dyn_sec = always_redraw(lambda: sector(P, R, 0, np.arcsin(yv.get_value()), color=AREA_C, opacity=0.45))
        dyn_pts = always_redraw(lambda: pt_elems(yv.get_value(), with_labels=False))
        dyn_arc = always_redraw(lambda: VMobject(color=THETA_C, stroke_width=6).set_points_smoothly(
            arc_pts(P, 0, np.arcsin(yv.get_value()), 40)))
        dS = always_redraw(lambda: Dot(ax.c2p(yv.get_value(), 0.5 * np.arcsin(yv.get_value())), color=AREA_C, radius=0.09))
        dL = always_redraw(lambda: Dot(ax.c2p(yv.get_value(), 0.5 * np.arcsin(yv.get_value())), color=THETA_C, radius=0.05))
        self.remove(arcAP)
        self.add(dyn_sec, dyn_arc, dyn_pts, dS, dL)
        self.play(yv.animate.set_value(0.15), run_time=1.6)
        self.play(yv.animate.set_value(0.95), run_time=2.4)
        self.play(yv.animate.set_value(y0), run_time=1.4)
        self.remove(dyn_sec, dyn_arc, dyn_pts, dS, dL)
        self.add(sec, arcAP, pts, lth)
        self.play(FadeOut(VGroup(ax, axl_x, ticks, gS, gL, leg)), run_time=0.6)

        # ---------------- 5. θ ≤ tanθ
        self.sub("最後に θ ≤ tanθ。切り口の右端を、縦線 u = 1 まで伸ばすと面積は増える。")
        Tt = P(1, y0 / c0)
        vline = Line(A, Tt, color=TAN_C, stroke_width=4)
        reg1 = Polygon(O, A, P(1, y0), P(c0, y0), stroke_width=0, fill_color=TAN_C, fill_opacity=0.25)
        reg2 = Polygon(P(c0, y0), P(1, y0), Tt, stroke_width=0, fill_color=TAN_C, fill_opacity=0.25)
        ext = Line(P(c0, y0), Tt, color=WHITE, stroke_width=3)
        lT = M("T", size=28).next_to(Tt, RIGHT, buff=0.1)
        self.play(Create(vline), FadeIn(reg1), run_time=1.0)
        f5a = place(M(r"S(y)\le\int_0^{y}\Big(1-\frac{c}{y}\,s\Big)ds", size=36), 1.35)
        self.play(Write(f5a), run_time=1.2)

        self.sub("さらに上の T = (1, y/c) まで伸ばすと、三角形 OAT になる。")
        self.play(Create(ext), FadeIn(reg2), FadeIn(lT), run_time=1.0)
        f5b = place(M(r"\le\int_0^{y/c}\Big(1-\frac{c}{y}\,s\Big)ds=\frac{y}{2c}", size=36), 0.1).shift(RIGHT * 1.1)
        self.play(Write(f5b), run_time=1.2)

        self.sub("右端は三角形 OAT の面積 ½·(y/c)。よって θ/2 ≤ y/(2c)、つまり θ ≤ tanθ。")
        f5c = place(M(r"\frac{\tht}{2}\le\frac{y}{2c}\ \Longrightarrow\ \tht\le\frac{\sin\tht}{\cos\tht}=\tan\tht", size=36), -1.2)
        self.play(Write(f5c), run_time=1.2)
        add_chip(r"\tht\le\tan\tht", TAN_C)

        # ---------------- 6. はさみうち
        self.sub("3 つをまとめると y ≤ θ ≤ y/c。割り算すると cosθ ≤ sinθ/θ ≤ 1。")
        self.play(FadeOut(VGroup(f5a, f5b, f5c)), run_time=0.5)
        f6a = place(M(r"y\le\tht\le\frac{y}{c}", size=40), 1.4)
        f6b = place(M(r"\cos\tht\le\frac{\sin\tht}{\tht}\le1", size=44), 0.2)
        self.play(Write(f6a), run_time=1.0)
        self.play(TransformFromCopy(f6a, f6b), run_time=1.2)

        self.sub("θ → +0 のとき y ≤ θ → 0 なので cosθ = √(1−y²) → 1。はさみうちで sinθ/θ → 1。")
        f6c = place(M(r"\therefore\ \lim_{\tht\to+0}\frac{\sin\tht}{\tht}=1", size=44), -1.15)
        b6 = SurroundingRectangle(f6c, color=THETA_C, buff=0.15)
        self.play(Write(f6c), Create(b6), run_time=1.4)

        self.sub("負の側は sin(−θ) := −sinθ と定めれば、sinθ/θ は偶関数なので同じ。")
        self.flush()
        self.end_sub()
        self.clear_body()

        # ---------------- 7. 使ったもの
        used = VGroup(
            J(r"\cl{7BD389}{\checkmark} \ $\sqrt{x}$ の微分", size=32),
            J(r"\cl{7BD389}{\checkmark} \ 微分積分学の基本定理", size=32),
            J(r"\cl{7BD389}{\checkmark} \ 積分の大小比較", size=32),
            J(r"\cl{7BD389}{\checkmark} \ 逆関数", size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        uh = T("使ったもの", size=30, color=DEF_C, weight=BOLD)
        ug = VGroup(uh, used).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        notused = VGroup(
            J(r"\cl{FF5A5F}{$\times$} \ 三角関数の微分", size=32),
            J(r"\cl{FF5A5F}{$\times$} \ 置換積分", size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        nh = T("使っていない", size=30, color=WARN_C, weight=BOLD)
        ng = VGroup(nh, notused).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        adm = J(r"\cl{F4A261}{\textbf{認めた}}：弧長公式 $\displaystyle\int\!\sqrt{1+g'^2}\,ds$ だけ", size=30)
        cols = VGroup(ug, ng).arrange(RIGHT, buff=2.0, aligned_edge=UP).move_to(UP * 0.8)
        adm.next_to(cols, DOWN, buff=0.6)
        p1 = panel(ug, color=DEF_C, buff=0.35)
        p2 = panel(ng, color=WARN_C, buff=0.35)

        self.sub("使ったのは √ の微分、微積分の基本定理、積分の大小比較、逆関数。認めたのは弧長公式だけ。")
        self.play(FadeIn(p1), FadeIn(ug), run_time=0.8)
        self.play(FadeIn(adm), run_time=0.6)
        self.sub("三角関数の微分も、置換積分も使っていない。")
        self.play(FadeIn(p2), FadeIn(ng), run_time=0.8)
        self.sub("教科書の順番（極限 → 微分 → 積分 → 曲線の長さ）とは入れ替わるが、論理は壊れない。")
        order = J(r"教科書：極限 $\to$ 微分 $\to$ 積分 $\to$ 曲線の長さ", size=28, color=DIM)
        order.next_to(adm, DOWN, buff=0.45)
        self.play(FadeIn(order), run_time=0.6)
        self.sub("根号や多項式の微積分は、三角関数に頼らずにできるからだ。")
        self.finish()
