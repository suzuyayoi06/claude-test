from common import *


class S08Metric(Base):
    scene_label = "8  本質は内積（計量）"
    badge_text = "おまけ（大学の入口）"
    badge_color = TAN_C

    def construct(self):
        self.show_header()

        # ---------------- 導入
        self.sub("どの定義から入っても、その中にはユークリッドの内積が組み込まれている。")
        intro = J(r"三角関数 $=$ \textbf{ユークリッド計量}で測った\\単位円の\textbf{弧長パラメータ表示}", size=44)
        self.play(FadeIn(intro), run_time=0.8)
        self.flush()
        self.play(FadeOut(intro), run_time=0.5)

        # ---------------- 内積 → 長さ・角度 → 面積
        xs = [-5.2, -1.75, 1.75, 5.2]
        titles = ["内積", "長さ・角度", "三角形の面積", "一般の図形"]
        tcols = [THETA_C, SIN_C, AREA_C, TAN_C]
        heads = VGroup()
        for x, t, c in zip(xs, titles, tcols):
            heads.add(T(t, size=30, color=c, weight=BOLD).move_to(np.array([x, 2.3, 0])))
        arrows = VGroup(*[Arrow(heads[i].get_right(), heads[i + 1].get_left(), buff=0.2, color=DIM,
                                stroke_width=3, max_tip_length_to_length_ratio=0.25) for i in range(3)])
        f_ip = M(r"\langle u,v\rangle", r"=u_1v_1+u_2v_2", size=34)
        f_len = VGroup(M(r"|u|=\sqrt{\langle u,u\rangle}", size=32),
                       M(r"\cos\tht=\frac{\langle u,v\rangle}{|u|\,|v|}", size=32)).arrange(DOWN, buff=0.35)
        f_tri = M(r"\triangle=\frac12\sqrt{|a|^2|b|^2-\langle a,b\rangle^2}", size=30)
        fan = VGroup()
        nf = 14
        for k in range(nf):
            a0, a1 = TAU * k / nf, TAU * (k + 1) / nf
            fan.add(Polygon(ORIGIN, np.array([np.cos(a0), np.sin(a0) * 0.8, 0]),
                            np.array([np.cos(a1), np.sin(a1) * 0.8, 0]),
                            stroke_color=TAN_C, stroke_width=1.5, fill_color=TAN_C, fill_opacity=0.25))
        fan.scale(0.9)
        f_gen = VGroup(fan, J(r"細かい三角形に\\分けて足す（区分求積）", size=24)).arrange(DOWN, buff=0.25)
        bodies = [f_ip, f_len, f_tri, f_gen]
        for x, b in zip(xs, bodies):
            if b.width > 3.2:
                b.scale_to_fit_width(3.2)
            b.move_to(np.array([x, 0.65, 0]))

        self.sub("内積 ⟨u, v⟩ を決めると……")
        self.play(FadeIn(heads[0]), Write(f_ip), run_time=1.0)
        self.sub("長さ |u| = √⟨u, u⟩ と、角度の cos が決まる。")
        self.play(GrowArrow(arrows[0]), FadeIn(heads[1]), Write(f_len), run_time=1.2)
        self.sub("三角形の面積も決まる。ベクトルの面積公式は、内積だけで書けている。")
        self.play(GrowArrow(arrows[1]), FadeIn(heads[2]), Write(f_tri), run_time=1.2)
        self.sub("一般の図形の面積は、細かい三角形に分けて足せばいい（区分求積）。")
        self.play(GrowArrow(arrows[2]), FadeIn(heads[3]), FadeIn(f_gen), run_time=1.2)

        note = J(r"内積だけで決まるのは \textbf{長さ} と \textbf{$\cos\tht$ の値} まで。\\"
                 r"ラジアンの $\tht$ そのものは「その内積で\textbf{円周を測る}」ところから出る", size=30)
        npn = panel(note, color=THETA_C, buff=0.25)
        ng = VGroup(npn, note).move_to(DOWN * 1.9)
        self.sub("細かく言うと、内積だけで決まるのは長さと cosθ の値まで。ラジアンの θ そのものは、その内積で円周を測ると出てくる。")
        self.play(FadeIn(ng), run_time=0.8)
        self.flush()
        self.clear_body()

        # ---------------- 各定義に隠れている内積
        self.sub("それぞれの定義に、内積がどう隠れているか見てみよう。")
        h1 = J(r"\textbf{arcsin}：", size=34, color=THETA_C)
        e1 = M(r"\frac{ds}{\sqrt{1-s^2}}=\sqrt{du^2+ds^2}\qquad\big(u=\sqrt{1-s^2}\big)", size=36)
        r1 = VGroup(h1, e1).arrange(RIGHT, buff=0.3).move_to(UP * 1.6)
        c1 = J(r"$dx^2+dy^2$ で単位円を測った弧長", size=30, color=DIM).next_to(r1, DOWN, buff=0.3)
        self.play(FadeIn(r1), run_time=0.8)
        self.sub("arcsin の被積分関数 1/√(1−s²) は、dx² + dy² で単位円を測った弧長そのもの。")
        self.play(FadeIn(c1), run_time=0.6)
        h3 = J(r"\textbf{べき級数}：", size=34, color=TAN_C)
        e3 = M(r"\sin x=\sum_{n\ge0}\cl{FF5A5F}{(-1)^n}\frac{x^{2n+1}}{(2n+1)!}", size=36)
        r3 = VGroup(h3, e3).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.6)
        c3 = J(r"$(-1)^n$ が、微分方程式 $c'=-s$ のマイナスと同じ役割", size=30, color=DIM).next_to(r3, DOWN, buff=0.3)
        self.sub("べき級数では (−1)ⁿ が、微分方程式 c′ = −s のマイナスと同じ役割をしている。")
        self.play(FadeIn(r3), FadeIn(c3), run_time=0.8)
        self.flush()
        self.clear_body()

        # 円と双曲線
        U = 1.45
        O = np.array([-3.9, -0.55, 0])

        def Q(x, y):
            return O + U * np.array([x, y, 0])

        axx = Line(Q(-1.3, 0), Q(2.3, 0), color=DIM, stroke_width=1.5)
        axy = Line(Q(0, -1.3), Q(0, 1.75), color=DIM, stroke_width=1.5)
        circ = Circle(radius=U, color=AREA_C, stroke_width=3).move_to(O)
        hyp = VMobject(color=TAN_C, stroke_width=3).set_points_smoothly(
            [Q(np.cosh(t), np.sinh(t)) for t in np.linspace(-1.25, 1.25, 60)])
        th = 0.95
        secC = Polygon(*([Q(0, 0)] + [Q(np.cos(a), np.sin(a)) for a in np.linspace(0, th, 30)]),
                       stroke_width=0, fill_color=AREA_C, fill_opacity=0.45)
        tt = 0.95
        secH = Polygon(*([Q(0, 0)] + [Q(np.cosh(a), np.sinh(a)) for a in np.linspace(0, -tt, 30)]),
                       stroke_width=0, fill_color=TAN_C, fill_opacity=0.35)
        lc = J(r"$x^2+y^2=1$", size=28, color=AREA_C).next_to(Q(-0.7, 0.75), UL, buff=0.05)
        lh = J(r"$x^2-y^2=1$", size=28, color=TAN_C).next_to(Q(np.cosh(1.2), np.sinh(1.2)), UP, buff=0.1)
        rc = M(r"c'=-s\ \Longrightarrow\ (c^2+s^2)'=0", size=36)
        rc_l = J(r"$\cos,\ \sin$：円（ユークリッドの $x^2+y^2$）", size=28, color=AREA_C)
        rh = M(r"c'=+s\ \Longrightarrow\ (c^2-s^2)'=0", size=36)
        rh_l = J(r"$\cosh,\ \sinh$：双曲線（ミンコフスキーの $x^2-y^2$）", size=28, color=TAN_C)
        rgrp = VGroup(rc, rc_l, rh, rh_l).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        rh.shift(DOWN * 0.3)
        rh_l.shift(DOWN * 0.3)
        rgrp.move_to(np.array([3.5, 1.0, 0]))

        self.sub("微分方程式ルートでは、c² + s² が保存され、速さが 1。ここにユークリッドの x² + y² がいる。")
        self.play(FadeIn(axx, axy), Create(circ), FadeIn(lc), run_time=1.0)
        self.play(Write(rc), FadeIn(rc_l), FadeIn(secC), run_time=1.2)
        self.sub("符号を c′ = +s に変えると、保存されるのは c² − s²。これが cosh と sinh（ミンコフスキーの x² − y²）。")
        self.play(Create(hyp), FadeIn(lh), run_time=1.0)
        self.play(Write(rh), FadeIn(rh_l), run_time=1.2)
        hist = J(r"双曲線関数の変数は、昔から\\「\textbf{双曲扇形の面積の 2 倍}」で定義されている", size=30)
        hist.next_to(rgrp, DOWN, buff=0.55)
        ah = M(r"\tfrac{t}{2}", size=34, color=TAN_C).move_to(Q(0.72, -0.27))
        ac = M(r"\tfrac{\theta}{2}", size=34, color=THETA_C).move_to(Q(0.5, 0.33))
        self.sub("実は双曲線関数の変数は、昔から「双曲扇形の面積の 2 倍」で定義されている。")
        self.play(FadeIn(secH), FadeIn(ah), FadeIn(ac), FadeIn(hist), run_time=1.0)
        self.flush()
        self.clear_body()

        # ---------------- 内積を変える
        self.sub("では内積を変えてみよう：⟨u, v⟩ = u₁v₁ + 4u₂v₂。")
        U2 = 1.4
        O2 = np.array([-3.8, -0.6, 0])

        def G(x, y):
            return O2 + U2 * np.array([x, y, 0])

        f_new = M(r"\langle u,v\rangle=u_1v_1+4u_2v_2", size=38).move_to(np.array([3.0, 2.85, 0]))
        view_lab = T("外から（普通の目で）見ると", size=26, color=DIM).move_to(np.array([-3.8, 2.75, 0]))

        grid = VGroup()
        for i in range(-3, 4):
            x = 0.5 * i
            grid.add(Line(G(x, -0.6), G(x, 1.0), color=GREY_D, stroke_width=1))
        for j in range(-2, 5):
            y = 0.25 * j
            grid.add(Line(G(-1.5, y), G(1.5, y), color=GREY_D, stroke_width=1))
        axes2 = VGroup(Line(G(-1.5, 0), G(1.5, 0), color=DIM, stroke_width=2),
                       Line(G(0, -0.6), G(0, 1.0), color=DIM, stroke_width=2))
        e1v = Arrow(G(0, 0), G(1, 0), buff=0, color=COS_C, stroke_width=5, tip_length=0.2)
        e2v = Arrow(G(0, 0), G(0, 1), buff=0, color=SIN_C, stroke_width=5, tip_length=0.2)
        le1 = M(r"|e_1|=1", size=28, color=COS_C).next_to(G(1, 0), DOWN, buff=0.15)
        le2 = M(r"|e_2|=2", size=28, color=SIN_C).next_to(G(0, 1), LEFT, buff=0.15)
        unit_c = Circle(radius=U2, color=WHITE, stroke_width=3).move_to(O2)
        ell = Ellipse(width=2 * U2, height=U2, color=THETA_C, stroke_width=4).move_to(O2)
        sq = Polygon(G(0, 0), G(1, 0), G(1, 1), G(0, 1), stroke_width=0, fill_color=AREA_C, fill_opacity=0.25)
        lsq = J(r"面積 2", size=26, color=AREA_C).move_to(G(0.62, 0.72))
        lell = J(r"$x^2+4y^2=1$", size=26, color=THETA_C).next_to(G(-0.8, -0.45), LEFT, buff=0.05)

        fig = VGroup(grid, axes2, sq, ell)

        # 表
        rows = [
            ("量", "普通の内積", "新しい内積"),
            (r"$e_1=(1,0)$ の長さ", "1", "1"),
            (r"$e_2=(0,1)$ の長さ", "1", "2"),
            ("単位正方形の面積", "1", "2"),
            ("「単位円」の形（普通の目で）", r"円 $x^2+y^2=1$", r"楕円 $x^2+4y^2=1$"),
            ("単位円の周（その内積で）", r"$2\pi$", r"$2\pi$"),
            ("単位円の面積（その内積で）", r"$\pi$", r"$\pi$"),
        ]
        cw = [3.45, 1.85, 2.15]
        tx0 = -0.55
        cx = [tx0 + cw[0] / 2, tx0 + cw[0] + cw[1] / 2, tx0 + cw[0] + cw[1] + cw[2] / 2]
        rows[4] = (r"「単位円」の形\\（普通の目で）", r"円\\$x^2+y^2=1$", r"楕円\\$x^2+4y^2=1$")
        rows[5] = (r"単位円の周\\（その内積で）", r"$2\pi$", r"$2\pi$")
        rows[6] = (r"単位円の面積\\（その内積で）", r"$\pi$", r"$\pi$")
        hts = [0.55, 0.55, 0.55, 0.55, 0.85, 0.85, 0.85]
        ty = 2.35
        tbl = VGroup()
        for i, r in enumerate(rows):
            yc = ty - hts[i] / 2
            row = VGroup()
            for j, cell in enumerate(r):
                col = WHITE if i > 0 else [WHITE, GREY_B, THETA_C][j]
                m = J(cell, size=27 if i > 0 else 28, color=col)
                if m.width > cw[j] - 0.12:
                    m.scale_to_fit_width(cw[j] - 0.12)
                if m.height > hts[i] - 0.08:
                    m.scale_to_fit_height(hts[i] - 0.08)
                m.move_to(np.array([cx[j], yc, 0]))
                row.add(m)
            tbl.add(row)
            ty -= hts[i]
        tline = Line(np.array([tx0, 2.35 - hts[0], 0]), np.array([tx0 + sum(cw), 2.35 - hts[0], 0]),
                     color=DIM, stroke_width=2)
        hl_rows = VGroup(*[SurroundingRectangle(tbl[i], color=THETA_C, buff=0.05, stroke_width=0,
                                                fill_color=THETA_C, fill_opacity=0.12) for i in (5, 6)])

        self.play(FadeIn(f_new), FadeIn(view_lab), FadeIn(grid), FadeIn(axes2), run_time=0.8)
        self.play(FadeIn(tbl[0]), Create(tline), run_time=0.6)
        self.sub("e₁ = (1, 0) の長さは 1 のまま。でも e₂ = (0, 1) の長さは √4 = 2 になる。")
        self.play(GrowArrow(e1v), GrowArrow(e2v), FadeIn(le1), FadeIn(le2), run_time=1.0)
        self.play(FadeIn(tbl[1]), FadeIn(tbl[2]), run_time=0.6)
        self.sub("だから単位正方形の面積は 2。")
        self.play(FadeIn(sq), FadeIn(lsq), FadeIn(tbl[3]), run_time=0.8)
        self.sub("そして「単位円」|u| = 1 は、普通の目には楕円 x² + 4y² = 1 に見える。")
        self.play(Create(ell), FadeIn(lell), FadeIn(tbl[4]), run_time=1.2)
        self.sub("でもこの内積で測ると、その周は 2π、面積は π。何も変わっていない。")
        self.play(FadeIn(tbl[5]), FadeIn(tbl[6]), FadeIn(hl_rows), run_time=0.8)

        self.sub("中の人の目で見ると……物差しごと縦に 2 倍すれば、楕円は円に、長方形のマス目は正方形に戻る。")
        view2 = T("中の人の目で見ると", size=26, color=THETA_C).move_to(view_lab)
        self.play(FadeOut(le1), FadeOut(le2), FadeOut(lsq), FadeOut(lell), run_time=0.4)
        e2new = Arrow(G(0, 0), G(0, 2), buff=0, color=SIN_C, stroke_width=5, tip_length=0.2)
        self.play(ApplyMatrix(np.array([[1, 0], [0, 2]]), fig, about_point=O2),
                  Transform(e2v, e2new),
                  ReplacementTransform(view_lab, view2), run_time=2.5)
        le1b = M(r"|e_1|=1", size=28, color=COS_C).next_to(G(1, 0), DOWN, buff=0.15)
        le2b = M(r"|e_2|=2", size=28, color=SIN_C).next_to(G(0, 2), LEFT, buff=0.15)
        lcirc = J(r"ふつうの単位円", size=26, color=THETA_C).next_to(G(-0.7, -0.75), LEFT, buff=0.05)
        self.play(FadeIn(le1b), FadeIn(le2b), FadeIn(lcirc), run_time=0.6)

        self.sub("外から見ると形も大きさも変わるのに、中の人には何も変わらない。物差しを替えただけ。")
        self.sub("だから一定の内積に替えても、扇形の面積 = θ/2 はそのまま成り立つ。")
        self.sub("これが崩れるのは、内積が場所ごとに変わり、空間が「曲がっている」ときだけ。たとえば地球の上の円の面積は、πr² より少し小さい。")
        self.flush()
        self.clear_body()

        # ---------------- 長さ・角度から内積を戻す
        self.sub("逆に、長さや角度から内積を取り戻せるだろうか。")
        lt = T("長さがわかれば", size=32, color=SIN_C, weight=BOLD)
        lf = M(r"\langle u,v\rangle=\frac{|u+v|^2-|u-v|^2}{4}", size=36)
        ln_ = J(r"内積が\textbf{完全に}戻る（偏極恒等式）", size=28)
        tri = Polygon(ORIGIN, RIGHT * 1.6, np.array([0.5, 1.1, 0]), color=SIN_C, stroke_width=3,
                      fill_color=SIN_C, fill_opacity=0.2)
        tri2 = tri.copy().rotate(0.9).shift(RIGHT * 2.2)
        tris = VGroup(tri, tri2)
        lc_ = J(r"$\leftrightarrow$ 三辺相等（\textbf{合同}）", size=28, color=SIN_C)
        left = VGroup(lt, lf, ln_, tris, lc_).arrange(DOWN, buff=0.35).move_to(np.array([-3.5, 0.15, 0]))

        at = T("角度だけなら", size=32, color=TAN_C, weight=BOLD)
        af = J(r"内積の\textbf{定数倍}までしか戻らない", size=30)
        tA = Polygon(ORIGIN, RIGHT * 1.6, np.array([0.5, 1.1, 0]), color=TAN_C, stroke_width=3,
                     fill_color=TAN_C, fill_opacity=0.2)
        tB = tA.copy().scale(0.55).next_to(tA, RIGHT, buff=0.6, aligned_edge=DOWN)
        trisB = VGroup(tA, tB)
        ac_ = J(r"$\leftrightarrow$ 二角相等（\textbf{相似}）", size=28, color=TAN_C)
        right = VGroup(at, af, trisB, ac_).arrange(DOWN, buff=0.38).move_to(np.array([3.4, 0.6, 0]))

        self.sub("長さがわかれば、偏極恒等式で内積は完全に戻る。これは三角形の合同条件「三辺相等」に対応する。")
        self.play(FadeIn(lt), Write(lf), run_time=1.2)
        self.play(FadeIn(ln_), FadeIn(tris), FadeIn(lc_), run_time=1.0)
        self.sub("角度だけなら、内積の定数倍までしか戻らない。これは相似条件「二角相等」に対応する。")
        self.play(FadeIn(at), FadeIn(af), run_time=0.8)
        self.play(FadeIn(trisB), FadeIn(ac_), run_time=0.8)

        # メルカトル風：緯度とともに大きくなる円
        merc = VGroup()
        mw = 3.0
        my0 = -2.55
        lat = np.deg2rad([0, 30, 50, 62])
        ys = [np.log(np.tan(np.pi / 4 + p / 2)) for p in lat]
        sc = 0.75
        for x in np.linspace(-mw / 2, mw / 2, 6):
            merc.add(Line(np.array([x, my0, 0]), np.array([x, my0 + sc * 1.25, 0]), color=GREY_D, stroke_width=1))
        for p, y in zip(lat, ys):
            merc.add(Line(np.array([-mw / 2, my0 + sc * y, 0]), np.array([mw / 2, my0 + sc * y, 0]),
                          color=GREY_D, stroke_width=1))
            for x in (-0.9, 0.0, 0.9):
                merc.add(Circle(radius=0.07 / np.cos(p), color=TAN_C, stroke_width=2,
                                fill_color=TAN_C, fill_opacity=0.4).move_to(np.array([x, my0 + sc * y, 0])))
        merc.move_to(np.array([3.4, -1.95, 0]))
        mlab = J(r"倍率が場所ごとに変わる\\$\Rightarrow$ ごく小さい図形だけ相似\\（メルカトル図法）", size=24, color=DIM)
        mlab.next_to(merc, LEFT, buff=0.3)
        self.sub("場所ごとに倍率が変わる場合は、ごく小さい図形だけが相似になる。メルカトル図法がそれだ。")
        self.play(FadeIn(merc), FadeIn(mlab), run_time=1.0)
        self.flush()
        self.end_sub()
        self.clear_body()

        # ---------------- 一言メッセージ
        k1 = J(r"$\sin\cdot\cos$ を定義にしても、$\arcsin$ を定義にしてもいい。", size=44)
        k2 = J(r"本質は \textbf{内積（計量）を決めること}。", size=56, color=THETA_C)
        kg = VGroup(k1, k2).arrange(DOWN, buff=0.7).move_to(UP * 0.3)
        self.say("key1", gap=0.6)
        self.play(FadeIn(k1, shift=UP * 0.2), run_time=1.0)
        self.say("key2", gap=2.5)
        self.play(FadeIn(k2, scale=1.08), run_time=1.0)
        self.wait(1.0)
        self.flush()
        self.finish()
