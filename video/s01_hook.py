from common import *


class S01Hook(Base):
    scene_label = "1  フック"

    def construct(self):
        # ---------------- タイトル
        t1 = J(r"$\displaystyle\lim_{\tht\to 0}\frac{\sin\tht}{\tht}=1$ の証明は", size=54)
        t2 = J(r"\textbf{循環している？}", size=72, color=WARN_C)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.5).move_to(UP * 0.4)
        st = T("定義・面積・内積の話", size=28, color=DIM).next_to(title, DOWN, buff=0.7)
        self.say("title", gap=1.0)
        self.play(Write(t1), run_time=1.6)
        self.play(FadeIn(t2, scale=1.2), run_time=0.8)
        self.play(FadeIn(st), run_time=0.6)
        self.wait(1.0)
        self.flush()
        self.play(FadeOut(VGroup(title, st)), run_time=0.7)

        self.show_header()

        # ---------------- 教科書の図
        th = 0.75
        s, c, tn = np.sin(th), np.cos(th), np.tan(th)
        R = 4.7
        P = to_pt((-5.9, -2.45), R)
        O, A, Pp, Tt = P(0, 0), P(1, 0), P(c, s), P(1, tn)

        xaxis = Line(P(-0.03, 0), P(1.12, 0), color=DIM, stroke_width=2)
        yaxis = Line(P(0, -0.03), P(0, 1.02), color=DIM, stroke_width=2)
        quarter = VMobject(color=WHITE, stroke_width=3).set_points_smoothly(arc_pts(P, 0, PI / 2))
        rOP = Line(O, Pp, color=WHITE, stroke_width=3)
        lO = M("O", size=30).next_to(O, DL, buff=0.1)
        lA = M("A", size=30).next_to(A, DR, buff=0.1)
        lP = M("P", size=30).next_to(Pp, LEFT, buff=0.15).shift(UP * 0.12)
        ang = Arc(radius=0.75, start_angle=0, angle=th, arc_center=O, color=THETA_C, stroke_width=3)
        lth = M(r"\theta", size=32, color=THETA_C).move_to(O + 1.05 * np.array([np.cos(th / 2), np.sin(th / 2), 0]))

        self.sub("高校で習う sinθ/θ → 1 の証明を思い出そう。")
        self.play(Create(xaxis), Create(yaxis), run_time=0.8)
        self.play(Create(quarter), run_time=1.0)
        self.play(Create(rOP), FadeIn(lO, lA, lP), Create(ang), FadeIn(lth), run_time=1.0)

        self.sub("単位円の中心角 θ の扇形を、2つの三角形ではさむ。")
        triS = Polygon(O, A, Pp, stroke_color=SIN_C, stroke_width=3, fill_color=SIN_C, fill_opacity=0.35)
        sec = sector(P, R, 0, th, color=AREA_C, opacity=0.4)
        triL = Polygon(O, A, Tt, stroke_color=TAN_C, stroke_width=3, fill_color=TAN_C, fill_opacity=0.22)
        lT = M("T", size=30).next_to(Tt, UR, buff=0.08)

        # 右側の式
        f1 = J(r"\cl{4EA8DE}{$\triangle$OAP} $=\dfrac12\sin\tht$", size=34)
        f2 = J(r"\cl{2EC4B6}{扇形OAP} $=\dfrac12\tht$", size=34)
        f3 = J(r"\cl{B392F0}{$\triangle$OAT} $=\dfrac12\tan\tht$", size=34)
        col = VGroup(f1, f2, f3).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        col.move_to(RIGHT * 3.3).to_edge(UP, buff=0.55)

        self.play(FadeIn(triS), run_time=0.8)
        hgt = Line(Pp, P(c, 0), color=SIN_C, stroke_width=5)
        lsin = M(r"\sin\theta", size=32, color=SIN_C).next_to(hgt, RIGHT, buff=0.08).shift(DOWN * 0.3)
        self.play(Create(hgt), FadeIn(lsin), Write(f1), run_time=1.2)

        self.sub("小さい三角形 OAP の面積は ½ sinθ、扇形 OAP の面積は ½ θ。")
        self.play(FadeIn(sec), Write(f2), run_time=1.2)

        self.sub("大きい三角形 OAT の面積は ½ tanθ。")
        ATl = Line(A, Tt, color=TAN_C, stroke_width=5)
        ltan = M(r"\tan\theta", size=32, color=TAN_C).next_to(ATl, RIGHT, buff=0.1)
        self.play(FadeIn(triL), Create(Line(Pp, Tt, color=WHITE, stroke_width=3)), FadeIn(lT), run_time=1.0)
        self.play(Create(ATl), FadeIn(ltan), Write(f3), run_time=1.0)

        self.sub("面積の大小から不等式をつくり、はさみうちで sinθ/θ → 1。")
        ineq = M(r"\frac12\sin\tht", r"<", r"\frac12\tht", r"<", r"\frac12\tan\tht", size=38)
        ineq.next_to(col, DOWN, buff=0.45).align_to(col, LEFT)
        ineq2 = M(r"\cos\tht<\frac{\sin\tht}{\tht}<1", size=38).next_to(ineq, DOWN, buff=0.3).align_to(ineq, LEFT)
        ineq3 = M(r"\therefore\ \lim_{\tht\to+0}\frac{\sin\tht}{\tht}=1", size=38).next_to(ineq2, DOWN, buff=0.3).align_to(ineq, LEFT)
        self.play(Write(ineq), run_time=1.4)
        self.play(Write(ineq2), run_time=1.2)
        self.play(Write(ineq3), run_time=1.2)

        self.sub("……でも、扇形の面積が ½ θ になるのは、どうしてだっけ？")
        box = SurroundingRectangle(f2, color=WARN_C, buff=0.12, stroke_width=4)
        box2 = SurroundingRectangle(ineq[2], color=WARN_C, buff=0.08, stroke_width=4)
        q = T("？", size=72, color=WARN_C, weight=BOLD).next_to(f2, RIGHT, buff=0.3)
        self.play(Create(box), Create(box2), Indicate(sec, color=WARN_C, scale_factor=1.0), run_time=1.2)
        self.play(FadeIn(q, scale=1.5), run_time=0.5)

        self.sub("実はここに、循環論法がひそんでいる。")
        self.finish()
