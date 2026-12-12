from common import *


class S06Arcsin(Base):
    scene_label = "6  実は arcsin を定義していた"
    badge_text = "おまけ（数III）"
    badge_color = ADMIT_C

    def construct(self):
        self.show_header()

        # ---------------- θ = arcsin y
        f1 = M(r"\tht=L(y)=\int_0^y\frac{ds}{\sqrt{1-s^2}}", r"=\arcsin y", size=50).move_to(UP * 1.6)
        self.sub("ところで、この θ の定義をよく見ると……")
        self.play(Write(f1[0]), run_time=1.4)
        self.sub("これは arcsin y そのもの。弧長を定義した時点で、arcsin を定義していた。")
        self.play(Write(f1[1]), run_time=1.0)
        self.play(Indicate(f1[1], color=THETA_C), run_time=0.8)

        ylab = M("y", size=56, color=SIN_C).move_to(LEFT * 2.6 + DOWN * 0.7)
        tlab = M(r"\theta", size=56, color=THETA_C).move_to(RIGHT * 2.6 + DOWN * 0.7)
        top = CurvedArrow(ylab.get_top() + UP * 0.15, tlab.get_top() + UP * 0.15, angle=-0.6, color=WHITE)
        bot = CurvedArrow(tlab.get_bottom() + DOWN * 0.15, ylab.get_bottom() + DOWN * 0.15, angle=-0.6, color=WHITE)
        tl = J(r"$L=\arcsin$（弧長）", size=30).next_to(top, UP, buff=0.1)
        bl = J(r"$\sin$（その逆関数）", size=30).next_to(bot, DOWN, buff=0.1)
        self.sub("sin は、その逆関数になっている。（arcsin は高校では名前を習わないだけ）")
        self.play(FadeIn(ylab), FadeIn(tlab), run_time=0.5)
        self.play(Create(top), FadeIn(tl), run_time=0.8)
        self.play(Create(bot), FadeIn(bl), run_time=0.8)
        self.flush()
        self.clear_body()

        # ---------------- 極限が一発
        self.sub("こう見ると、極限は一発で出る。はさみうちも図形も要らない。")
        g1 = M(r"\frac{\sin\tht}{\tht}=\frac{y}{L(y)}=\frac{1}{\dfrac{L(y)-L(0)}{y-0}}", size=46)
        g2 = M(r"\xrightarrow{\ y\to0\ }\ \frac{1}{L'(0)}", size=46)
        row = VGroup(g1, g2).arrange(RIGHT, buff=0.3).move_to(UP * 1.5)
        self.play(Write(g1), run_time=1.6)
        self.play(Write(g2), run_time=1.0)
        self.sub("微積分の基本定理で L′(y) = 1/√(1−y²)。だから L′(0) = 1。")
        g3 = M(r"L'(y)=\frac{1}{\sqrt{1-y^2}}\quad\Longrightarrow\quad L'(0)=1", size=44).move_to(DOWN * 0.3)
        self.play(Write(g3), run_time=1.4)
        g4 = M(r"\therefore\ \lim_{\tht\to0}\frac{\sin\tht}{\tht}=1", size=48).move_to(DOWN * 1.9)
        b4 = SurroundingRectangle(g4, color=THETA_C, buff=0.15)
        self.play(Write(g4), Create(b4), run_time=1.2)
        self.sub("（θ → 0 と y → 0 は同じこと。L は連続で狭義単調増加だから。）")
        self.flush()
        self.clear_body()

        # ---------------- 図形的な中身：A にズーム
        self.sub("図形的な中身は？ 点 A の近くを拡大してみよう。")
        H = 3.6
        Apos = np.array([1.2, -2.35, 0])
        lyv = ValueTracker(np.log(0.9))

        def yv():
            return float(np.exp(lyv.get_value()))

        def zoom_fig():
            y = yv()
            k = H / y
            c = np.sqrt(1 - y * y)
            ctr = Apos - np.array([k, 0, 0])
            th = np.arcsin(y)
            g = VGroup()
            # 横軸
            g.add(Line(Apos + LEFT * 6.5, Apos + RIGHT * 1.2, color=DIM, stroke_width=2))
            # 接線（縦）
            g.add(DashedLine(Apos + DOWN * 0.2, Apos + UP * (H + 0.6), color=GREY_B, stroke_width=2, dash_length=0.1))
            # 円の一部（P より上も少し）
            th2 = min(np.pi / 2, th * 1.35)
            ext = [ctr + k * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(0, th2, 80)]
            g.add(VMobject(color=GREY_B, stroke_width=2).set_points_smoothly(ext))
            arc = [ctr + k * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(0, th, 80)]
            g.add(VMobject(color=THETA_C, stroke_width=7).set_points_smoothly(arc))
            Pp = ctr + k * np.array([c, y, 0])
            foot = np.array([Pp[0], Apos[1], 0])
            g.add(Line(foot, Pp, color=SIN_C, stroke_width=6))
            g.add(Dot(Pp, radius=0.06), Dot(Apos, radius=0.06))
            return g

        zf = always_redraw(zoom_fig)
        lA = M("A", size=32).next_to(Apos, DR, buff=0.1)
        lP = always_redraw(lambda: M("P", size=32).move_to(
            Apos - np.array([(H / yv()) * (1 - np.sqrt(1 - yv() ** 2)), 0, 0]) + np.array([-0.3, H + 0.1, 0])))
        tang = J("接線は縦向き", size=28, color=GREY_B).next_to(Apos + UP * (H + 0.6), RIGHT, buff=0.15)

        ratio_lab = J(r"$\dfrac{\text{弧 AP}\ (\tht)}{\text{高さ}\ (y)}=$", size=36)
        ratio_num = always_redraw(lambda: DecimalNumber(np.arcsin(yv()) / yv(), num_decimal_places=4,
                                                        font_size=44, color=WHITE))
        ratio_grp_pos = np.array([-4.2, 1.6, 0])
        ratio_lab.move_to(ratio_grp_pos)
        ratio_num.add_updater(lambda m: m.next_to(ratio_lab, RIGHT, buff=0.2))
        ylab2 = J(r"$y=$", size=36, color=SIN_C).next_to(ratio_lab, DOWN, buff=0.5).align_to(ratio_lab, LEFT)
        ynum = always_redraw(lambda: DecimalNumber(yv(), num_decimal_places=3, font_size=40, color=SIN_C)
                             .next_to(ylab2, RIGHT, buff=0.15))
        mag = always_redraw(lambda: T(f"拡大率 ×{1 / yv():.0f}", size=26, color=DIM)
                            .next_to(ylab2, DOWN, buff=0.45).align_to(ylab2, LEFT))

        self.play(FadeIn(zf), FadeIn(lA), FadeIn(lP), FadeIn(tang), run_time=0.8)
        self.play(FadeIn(ratio_lab), FadeIn(ratio_num), FadeIn(ylab2), FadeIn(ynum), FadeIn(mag), run_time=0.6)
        self.sub("点 A での円の接線は縦向き。だから A の近くでは、弧の長さと高さがほとんど同じになる。")
        self.play(lyv.animate.set_value(np.log(0.01)), run_time=7.0, rate_func=smooth)
        self.sub("一次の近似で ds = dy、つまり ds/dy = 1。これが sinθ/θ → 1 の図形的な意味。")
        self.flush()
        zf.clear_updaters()
        lP.clear_updaters()
        ratio_num.clear_updaters()
        ynum.clear_updaters()
        mag.clear_updaters()
        self.clear_body()

        # ---------------- sin の微分
        self.sub("sin の微分も、逆関数の微分で出る。")
        d1 = M(r"(\sin)'(\tht)=\frac{1}{(\arcsin)'(y)}=\sqrt{1-y^2}=\cos\tht", size=44).move_to(UP * 1.9)
        self.play(Write(d1), run_time=1.6)
        self.sub("cos の微分は合成関数の微分で −sinθ。")
        d2 = M(r"(\cos\tht)'=\Big(\sqrt{1-\sin^2\tht}\Big)'=\frac{-\sin\tht\cos\tht}{\sqrt{1-\sin^2\tht}}=-\sin\tht",
               size=40).move_to(UP * 0.4)
        self.play(Write(d2), run_time=1.8)
        self.sub("よって sin″ = −sin。ばねの単振動の方程式が出てくる。")
        d3 = M(r"(\sin\tht)''=-\sin\tht", size=48).move_to(DOWN * 1.1)
        d3l = J("（単振動・ばねの方程式）", size=30, color=DIM).next_to(d3, RIGHT, buff=0.3)
        b3 = SurroundingRectangle(d3, color=SIN_C, buff=0.15)
        self.play(Write(d3), Create(b3), FadeIn(d3l), run_time=1.2)
        self.flush()
        self.clear_body()

        # ---------------- π の定義
        self.sub("π もここで定義できる：π/2 := lim(y→1) arcsin y。")
        p1 = M(r"\frac{\pi}{2}:=\lim_{y\to1}\arcsin y=\int_0^1\frac{ds}{\sqrt{1-s^2}}", size=44).move_to(UP * 1.9)
        self.play(Write(p1), run_time=1.6)
        self.sub("1 − s² = (1−s)(1+s) ≥ 1 − s なので、この広義積分は ∫₀¹ ds/√(1−s) = 2 で抑えられて収束する。")
        p2 = M(r"1-s^2=(1-s)(1+s)\ge1-s\quad(0\le s<1)", size=38).move_to(UP * 0.4)
        p3 = M(r"\int_0^1\frac{ds}{\sqrt{1-s^2}}\le\int_0^1\frac{ds}{\sqrt{1-s}}=2", size=42).move_to(DOWN * 1.0)
        self.play(Write(p2), run_time=1.2)
        self.play(Write(p3), run_time=1.4)
        self.sub("ついでに π ≤ 4 も出る。")
        p4 = M(r"\Longrightarrow\ \pi\le4", size=46, color=THETA_C).next_to(p3, RIGHT, buff=0.4)
        if p4.get_right()[0] > 6.9:
            p4.next_to(p3, DOWN, buff=0.3)
        self.play(Write(p4), run_time=0.8)
        self.flush()
        self.clear_body()

        # ---------------- この先の課題
        self.sub("この先にも課題はある。ここでは触れるだけにしておこう。")
        head = T("この先の課題（触れるだけ）", size=34, color=THETA_C, weight=BOLD)
        it1 = J(r"\textbf{端点} $\pm\frac{\pi}{2}$：$(\arcsin)'$ が発散 $\Rightarrow$ $\sin'=\cos\to0$ と平均値の定理で $\sin'(\frac{\pi}{2})=0$", size=30)
        it2 = J(r"\textbf{実数全体へ}：$\sin(\tht+\pi):=-\sin\tht$ \ （継ぎ目で値も微分係数もつながる）", size=30)
        it3 = J(r"\textbf{加法定理}：$g(\tht)=\sin(\tht+a)-(\sin\tht\cos a+\cos\tht\sin a)$ とおく", size=30)
        it4 = J(r"$g''=-g,\ g(0)=g'(0)=0$。$E=g'^2+g^2$ は $E'=0$（エネルギー保存）$\Rightarrow\ g\equiv0$", size=30)
        lst = VGroup(head, it1, it2, it3, it4).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(UP * 0.3)
        it4.shift(RIGHT * 0.6)
        if lst.width > 13.4:
            lst.scale_to_fit_width(13.4)
        self.play(FadeIn(head), run_time=0.5)
        self.sub("端点 ±π/2 では逆関数の微分が使えないので、平均値の定理で微分係数を求める。")
        self.play(FadeIn(it1, shift=RIGHT * 0.2), run_time=0.7)
        self.sub("実数全体へは sin(θ+π) := −sinθ で延ばす。継ぎ目で値も微分係数もつながる。")
        self.play(FadeIn(it2, shift=RIGHT * 0.2), run_time=0.7)
        self.sub("加法定理は「ずれ」g が g″ = −g をみたし、エネルギー g′² + g² が保存されることから g ≡ 0。")
        self.play(FadeIn(it3, shift=RIGHT * 0.2), run_time=0.7)
        self.play(FadeIn(it4, shift=RIGHT * 0.2), run_time=0.7)
        self.finish()
