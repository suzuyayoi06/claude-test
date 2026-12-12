from common import *


class S04Labels(Base):
    scene_label = "4  高校での整理：定義・認める・示す"

    def construct(self):
        self.show_header()

        rows_data = [
            ("定義", DEF_C, r"単位円上で弧長 $\tht$ の点の座標を $(\cos\tht,\ \sin\tht)$ とする"),
            ("認める", ADMIT_C, r"扇形の面積は $\dfrac12 r^2\tht$"),
            ("示す", SHOW_C, r"$\displaystyle\lim_{\tht\to0}\frac{\sin\tht}{\tht}=1$（はさみうち）"),
            ("示す", SHOW_C, r"$(\sin\tht)'=\cos\tht$"),
            ("示す", SHOW_C, r"置換積分で円の面積が $\pi r^2$"),
        ]
        rows = VGroup()
        ys = [2.35, 1.3, 0.2, -0.9, -1.95]
        for i, ((lab, col, txt), y) in enumerate(zip(rows_data, ys)):
            num = T(str(i + 1), size=34, color=DIM, weight=BOLD).move_to(np.array([-5.9, y, 0]))
            lb = label_box(lab, col, size=26, width=1.55).move_to(np.array([-4.65, y, 0]))
            ct = J(txt, size=32)
            ct.move_to(np.array([0, y, 0])).align_to(np.array([-3.6, 0, 0]), LEFT)
            rows.add(VGroup(num, lb, ct))

        flow = VGroup()
        for i in range(1, 4):
            a = Arrow(np.array([-5.9, ys[i] - 0.22, 0]), np.array([-5.9, ys[i + 1] + 0.22, 0]),
                      buff=0.05, color=DIM, stroke_width=3, max_tip_length_to_length_ratio=0.3)
            flow.add(a)

        self.sub("高校ではどう整理すればいいか。定義は教科書のもの一つに固定して、各ステップにラベルを付ける。")
        self.flush()
        self.sub("定義：単位円上で弧長 θ の点の座標を (cosθ, sinθ) とする。")
        self.play(FadeIn(rows[0], shift=RIGHT * 0.3), run_time=0.8)
        self.sub("認める：扇形の面積は ½r²θ。ここは証明せずに使う、と宣言する。")
        self.play(FadeIn(rows[1], shift=RIGHT * 0.3), run_time=0.8)
        self.sub("示す：はさみうちで極限、そこから sin の微分、さらに置換積分で円の面積。")
        for k in range(2, 5):
            self.play(FadeIn(rows[k], shift=RIGHT * 0.3), GrowArrow(flow[k - 2]), run_time=0.7)
        self.wait(0.5)

        # 5 → 2 の矢印
        xr = max(rows[1][2].get_right()[0], rows[4][2].get_right()[0]) + 0.35
        st = np.array([xr, ys[4], 0])
        en = np.array([xr, ys[1], 0])
        back = CurvedArrow(st, en, angle=1.2, color=WHITE, stroke_width=4, tip_length=0.25)
        mid = back.point_from_proportion(0.5)
        lab_proof = T("証明？", size=32, color=WARN_C, weight=BOLD).next_to(mid, RIGHT, buff=0.25)
        self.sub("ポイントは 5 から 2 への矢印。5 は 2 の「証明」なのか？")
        self.play(Create(back), FadeIn(lab_proof), run_time=1.0)

        self.sub("いいえ。5 は 2 の証明ではなく、「2 と矛盾しないことの確認」。")
        cr = Cross(lab_proof, stroke_color=WARN_C, stroke_width=5)
        self.play(Create(cr), run_time=0.5)
        lab_check = J(r"確認\\[-2pt]{\small（矛盾しない）}", size=32, color=DEF_C)
        lab_check.next_to(lab_proof, DOWN, buff=0.3).align_to(lab_proof, LEFT)
        self.play(back.animate.set_color(DEF_C), FadeIn(lab_check), run_time=0.8)

        self.sub("循環になるのは、5 を 2 の証明だと言い張ったときだけ。")
        self.play(Indicate(rows[4], color=WARN_C, scale_factor=1.03), run_time=1.0)

        self.sub("「認める」の箱があること自体は問題ない。問題は、それを隠すこと。")
        hl = SurroundingRectangle(rows[1], color=ADMIT_C, buff=0.12, stroke_width=4)
        self.play(Create(hl), run_time=0.8)

        self.sub("では、その「認める」の箱を開けてみよう。ここから先は〈おまけ〉。")
        others = VGroup(rows[0], rows[2], rows[3], rows[4], flow, back, lab_proof, cr, lab_check)
        self.play(FadeOut(others), run_time=0.8)
        self.play(VGroup(rows[1], hl).animate.move_to(ORIGIN).scale(1.4), run_time=1.0)
        self.finish()
