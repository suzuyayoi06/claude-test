from common import *

# YouTube の終了画面は最後の 5〜20 秒。右半分を空けておき、
# アップロード時にそこへ「チャンネル登録」や「おすすめ動画」の要素を置けるようにする。
END_SCREEN = 20.0


class S09Ending(Base):
    scene_label = "9  まとめ"

    def construct(self):
        self.show_header()

        # ---------------- まとめ
        def item(main, note=None):
            a = J(main, size=34)
            if note is None:
                return VGroup(a)
            b = J(note, size=26, color=GREY_B)
            b.next_to(a, DOWN, buff=0.14, aligned_edge=LEFT).shift(RIGHT * 0.48)
            return VGroup(a, b)

        head = T("まとめ", size=46, color=THETA_C, weight=BOLD)
        p1 = item(r"\textbf{1.} 教科書の証明は「扇形の面積 $=\tht/2$」を\cl{F4A261}{\textbf{認めて}}使っている",
                  r"それを隠さなければ、循環ではない")
        p2 = item(r"\textbf{2.} 弧長を積分で定義すれば、その「認める」も\cl{4EA8DE}{\textbf{証明できる}}",
                  r"そのとき実は $\arcsin$ を定義している（数III）")
        p3 = item(r"\textbf{3.} 定義はどれでもいい。ただし一致を示す\cl{FF5A5F}{\textbf{義務}}がつく",
                  r"本質は\cl{B392F0}{\textbf{内積（計量）}}を決めること")
        pts = VGroup(p1, p2, p3).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        if pts.width > 12.6:
            pts.scale_to_fit_width(12.6)
        g = VGroup(head, pts).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to(UP * 0.4)

        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.6)
        self.sub("まとめ。教科書の証明は、扇形の面積 = θ/2 を「認めて」使っている。それを隠さなければ、循環ではない。")
        self.play(FadeIn(p1, shift=RIGHT * 0.2), run_time=0.7)
        self.sub("弧長を積分で定義すれば、その「認める」も証明できる。そのとき実は arcsin を定義している。")
        self.play(FadeIn(p2, shift=RIGHT * 0.2), run_time=0.7)
        self.sub("定義はどれでもいい。ただし、ほかの定義との一致を示す義務がつく。")
        self.play(FadeIn(p3[0], shift=RIGHT * 0.2), run_time=0.7)
        self.sub("そして本質は、内積（計量）を決めること。")
        self.play(FadeIn(p3[1], shift=RIGHT * 0.2), run_time=0.7)
        self.flush(pad=0.8)
        self.end_sub()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
        self.remove(*self.mobjects)

        # ---------------- 終了画面（チャンネル登録・クレジット）
        t_start = self.now()

        # 右半分：飾りの単位円（終了画面の要素を置くと隠れる）
        Cc = np.array([3.6, 0.0, 0])
        Rr = 2.3
        circ = Circle(radius=Rr, color=GREY_D, stroke_width=2).move_to(Cc)
        tt = ValueTracker(0.0)
        tt.add_updater(lambda m, dt: m.increment_value(0.6 * dt))

        def deco():
            t = tt.get_value()
            p = Cc + Rr * np.array([np.cos(t), np.sin(t), 0])
            g = VGroup()
            g.add(sector(lambda x, y: Cc + Rr * np.array([x, y, 0]), Rr, 0, t % TAU,
                         color=AREA_C, opacity=0.12))
            g.add(Line(Cc, p, color=GREY_B, stroke_width=2, stroke_opacity=0.6))
            g.add(Line(p, np.array([p[0], Cc[1], 0]), color=SIN_C, stroke_width=3, stroke_opacity=0.6))
            g.add(Dot(p, radius=0.06, color=THETA_C, fill_opacity=0.8))
            return g

        dec = always_redraw(deco)

        thanks = T("ご視聴ありがとうございました", size=36, weight=BOLD)
        btn_t = T("チャンネル登録", size=34, color=WHITE, weight=BOLD)
        btn = RoundedRectangle(corner_radius=0.18, width=btn_t.width + 0.9, height=btn_t.height + 0.55,
                               fill_color="#E62117", fill_opacity=1, stroke_width=0)
        btn_t.move_to(btn)
        button = VGroup(btn, btn_t)
        sub2 = T("高評価・コメントもお待ちしています", size=26, color=GREY_B)

        cr_head = T("クレジット", size=24, color=THETA_C, weight=BOLD)
        rows = [
            ("ナレーション", "VOICEVOX:四国めたん"),
            ("アニメーション", "Manim Community"),
            ("数式", "LaTeX（XeLaTeX）"),
            ("フォント", "Noto Sans CJK JP"),
        ]
        cr_rows = VGroup()
        for k, v in rows:
            a = T(k, size=22, color=DIM)
            b = T(v, size=22, color=GREY_A)
            cr_rows.add(VGroup(a, b))
        for r in cr_rows:
            r[1].next_to(r[0], RIGHT, buff=0.3)
        cr_rows.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        # 値の列をそろえる
        xcol = max(r[0].get_right()[0] for r in cr_rows) + 0.35
        for r in cr_rows:
            r[1].move_to(np.array([xcol, r[1].get_y(), 0]), aligned_edge=LEFT)
        credits = VGroup(cr_head, cr_rows).arrange(DOWN, aligned_edge=LEFT, buff=0.22)

        left = VGroup(thanks, button, sub2, credits).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        credits.shift(DOWN * 0.25)
        left.move_to(np.array([0, 0.1, 0])).to_edge(LEFT, buff=0.8)

        self.add(tt)
        self.play(Create(circ), FadeIn(dec), FadeIn(thanks, shift=UP * 0.2), run_time=1.0)
        self.say("thanks", gap=0.5)
        self.play(FadeIn(button, scale=1.1), run_time=0.6)
        self.play(Indicate(button, scale_factor=1.06, color="#FF4D43"), FadeIn(sub2), run_time=1.0)
        self.play(FadeIn(credits), run_time=0.8)
        # 終了画面が END_SCREEN 秒になるまで待つ
        rest = END_SCREEN - (self.now() - t_start) - 1.0
        if rest > 0:
            self.wait(rest)
        self.flush()
        tt.clear_updaters()
        dec.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
