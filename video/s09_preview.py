from common import *


class S09Preview(Base3D):
    scene_label = "9  予告：曲がった世界"
    badge_text = "予告"
    badge_color = WARN_C

    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=-90 * DEGREES)
        self.show_header()

        R = 2.0
        C3 = np.array([-3.3, 0.0, -0.55])
        alpha = 0.72   # 見やすさのため誇張（地球の 1000 km は 0.157 rad）

        sphere = Sphere(center=C3, radius=R, resolution=(24, 48), u_range=[0.001, PI - 0.001])
        sphere.set_fill("#2B4C7E", opacity=0.95).set_stroke("#3D6AA8", width=0.5, opacity=0.6)

        def sph(u, v):
            return C3 + R * np.array([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u)])

        cap = Surface(lambda u, v: sph(u, v) * 1.0 + (sph(u, v) - C3) * 0.006,
                      u_range=[0.0, alpha], v_range=[0, TAU], resolution=(6, 48))
        cap.set_fill(AREA_C, opacity=0.95).set_stroke(AREA_C, width=0.3)
        rim = ParametricFunction(lambda v: sph(alpha, v) + (sph(alpha, v) - C3) * 0.01,
                                 t_range=[0, TAU], color=THETA_C, stroke_width=4)
        merid = ParametricFunction(lambda u: sph(u, -PI / 2) + (sph(u, -PI / 2) - C3) * 0.012,
                                   t_range=[0, alpha], color=WARN_C, stroke_width=6)
        top = C3 + np.array([0, 0, R])
        rr = R * alpha
        lift = 0.9
        disc = Surface(lambda u, v: top + np.array([u * np.cos(v), u * np.sin(v), lift]),
                       u_range=[0, rr], v_range=[0, TAU], resolution=(4, 48))
        disc.set_fill(TAN_C, opacity=0.35).set_stroke(TAN_C, width=0.3, opacity=0.4)
        drim = ParametricFunction(lambda v: top + np.array([rr * np.cos(v), rr * np.sin(v), lift]),
                                  t_range=[0, TAU], color=TAN_C, stroke_width=3)
        drad = Line(top + np.array([0, 0, lift]), top + np.array([0, -rr, lift]), color=WARN_C, stroke_width=6)

        # 右側の文字（画面に固定）
        def fixed(m):
            self.add_fixed_in_frame_mobjects(m)
            self.remove(m)
            return m

        XL = 0.2

        def place(m, y):
            m.move_to(np.array([0, y, 0])).align_to(np.array([XL, 0, 0]), LEFT)
            return fixed(m)

        l_flat = fixed(J("平面の円", size=26, color=TAN_C))
        l_flat.move_to(np.array([-5.6, 2.6, 0]))
        l_sph = fixed(J("地球の上の円", size=26, color=AREA_C))
        l_sph.move_to(np.array([-5.85, 0.9, 0]))

        self.sub("最後に予告。中の人にも違いがわかるのは、場所ごとに内積が変わるとき。つまり曲がった世界。")
        self.play(FadeIn(sphere), run_time=1.2)

        self.sub("地球（半径 6371 km）の上で、地面に沿って測った半径 1000 km の円を考える。")
        n1 = place(J(r"地球：半径 $R=6{,}371$ km", size=30), 2.55)
        n2 = place(J(r"地面に沿って測った半径 \cl{FF5A5F}{$r$} $=1{,}000$ km の円", size=30), 1.95)
        self.play(FadeIn(cap), Create(rim), run_time=1.2)
        self.play(Create(merid), FadeIn(l_sph), FadeIn(n1), FadeIn(n2), run_time=1.0)

        self.sub("平面なら面積は πr² ≈ 3,141,593 km²。ところが地球の上では約 3,135,148 km²。")
        self.play(FadeIn(disc), Create(drim), Create(drad), FadeIn(l_flat), run_time=1.2)
        n3 = place(J(r"平面なら \quad $\pi r^2=3{,}141{,}593$ km$^2$", size=30, color=TAN_C), 1.2)
        n4 = place(J(r"地球の上 \quad 約 $3{,}135{,}148$ km$^2$", size=30, color=AREA_C), 0.6)
        self.play(FadeIn(n3), run_time=0.6)
        self.play(FadeIn(n4), run_time=0.6)

        self.sub("約 6,400 km²、つまり 0.2% 足りない。")
        n5 = place(J(r"約 $6{,}400$ km$^2$（$0.2\%$）\textbf{足りない}", size=34, color=WARN_C), -0.1)
        self.play(FadeIn(n5, scale=1.1), run_time=0.8)

        self.sub("アルキメデスの「球冠の面積 = 2πRh」を認めれば、高校の範囲で計算できる。")
        f1 = place(M(r"S=2\pi Rh,\qquad h=R\Big(1-\cos\frac{r}{R}\Big)", size=36), -1.0)
        f1l = place(J("（アルキメデスの球冠の面積を認める）", size=24, color=ADMIT_C), -1.65)
        self.play(FadeIn(f1), FadeIn(f1l), run_time=1.0)

        self.sub("このずれの係数がガウス曲率 K。扇形の面積 = θ/2 が崩れるのは、ここで初めて。")
        self.play(FadeOut(f1), FadeOut(f1l), run_time=0.4)
        f2 = place(M(r"S(r)=\pi r^2\Big(1-\frac{K}{12}\,r^2+\cdots\Big)", size=40), -1.15)
        f2l = place(J(r"$K$：ガウス曲率（半径 $R$ の球なら $1/R^2$）", size=26, color=DIM), -1.95)
        self.play(FadeIn(f2), FadeIn(f2l), run_time=1.0)
        self.flush(pad=1.0)
        self.end_sub()

        # エンドカード
        allm = [m for m in self.mobjects]
        self.play(*[FadeOut(m) for m in allm], run_time=0.8)
        e1 = fixed(J(r"つづく", size=60, color=THETA_C))
        e2 = fixed(J(r"曲がった世界では、扇形の面積は $\tht/2$ にならない", size=34))
        VGroup(e1, e2).arrange(DOWN, buff=0.5).move_to(UP * 0.2)
        credit = fixed(T("音声：VOICEVOX:No.7", size=24, color=DIM))
        credit.to_edge(DOWN, buff=0.5)
        self.say("end", gap=2.0)
        self.play(FadeIn(e1, scale=1.1), run_time=0.8)
        self.play(FadeIn(e2), FadeIn(credit), run_time=0.8)
        self.wait(1.0)
        self.flush()
        self.play(FadeOut(e1), FadeOut(e2), FadeOut(credit), run_time=0.8)
        self.wait(0.3)
