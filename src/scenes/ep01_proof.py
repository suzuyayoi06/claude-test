"""#01 証明編 ― 三角比の定義は、なぜ「定義できる」のか。

教科書は sin θ = 対辺/斜辺 をいきなり定義として与えるが、
「θ を決めても直角三角形は無数にある」以上、比が一意に定まることは自明ではない。
その一意性（well-defined 性）を相似から示すのがこの回。
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    DOWN,
    LEFT,
    RIGHT,
    UP,
    FadeIn,
    FadeOut,
    MathTex,
    VGroup,
    Write,
)

import theme  # noqa: E402
from components import (  # noqa: E402
    MathScene,
    ProofBoard,
    caution_box,
    claim_box,
    given_box,
    jp,
)
from figures import RightTriangle  # noqa: E402
from theme import (  # noqa: E402
    C_CLAIM,
    C_MUTED,
    C_RESULT,
    C_TEXT,
    FS_BODY,
    FS_MATH,
    FS_NOTE,
)

theme.apply()


class Ep01Proof(MathScene):
    def construct(self):
        self.title_card("01", "三角比の定義", "なぜ「定義できる」のか")
        self.motivation()
        self.state_problem()
        self.prove()
        self.conclude()

    # ──────────────────────────────────────────────
    def motivation(self):
        """問題提起。定義の一意性が自明でないことに気づかせる。"""
        fact = MathTex(r"\sin 30^\circ = \frac{1}{2}", font_size=52, color=C_TEXT)
        fact.move_to([0, 2.2, 0])
        self.play(Write(fact), run_time=1.0)
        self.wait(0.6)

        line = jp("と教わる。でも 30° の直角三角形は無数にある。", size=FS_NOTE, color=C_MUTED)
        line.move_to([0, 1.35, 0])
        self.play(FadeIn(line, shift=UP * 0.15), run_time=0.7)
        self.wait(0.5)

        small = RightTriangle(30, adj=2.0, names=("A", "B", "C"))
        big = RightTriangle(30, adj=3.4, names=("A'", "B'", "C'"))
        pair = VGroup(small, big).arrange(RIGHT, buff=1.5, aligned_edge=DOWN)
        pair.move_to([0, -1.5, 0])

        self.play(FadeIn(small, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(big, shift=UP * 0.2), run_time=0.8)
        self.wait(0.8)

        q = jp("どちらで測っても同じ値になる ―― 本当に？", size=FS_BODY, color=C_RESULT)
        q.move_to([0, 3.3, 0])
        self.play(FadeOut(fact), FadeOut(line), FadeIn(q, shift=UP * 0.2), run_time=0.8)
        self.wait(1.4)
        self.clear_all()

    # ──────────────────────────────────────────────
    def state_problem(self):
        """証明の前に、前提と主張を言葉で固定する。"""
        given = given_box(
            "△ABC, △A'B'C' は直角三角形",
            "∠C = ∠C' = 90°",
            "∠A = ∠A' = θ  (0° < θ < 90°)",
        )
        claim = claim_box(
            "BC : AB = B'C' : A'B'",
            "すなわち「対辺 / 斜辺」の値は",
            "θ だけで決まり、三角形の大きさによらない",
        )
        row = VGroup(given, claim).arrange(RIGHT, buff=0.8, aligned_edge=UP)
        row.scale_to_fit_width(12.0).move_to([0, 0.3, 0])

        self.show_box(given)
        self.wait(0.5)
        self.show_box(claim)
        self.wait(1.6)

        # 主張だけ画面上部に残して、証明のあいだ参照できるようにする
        self.claim_ref = claim
        self.play(
            FadeOut(given),
            claim.animate.scale(0.62).to_edge(UP, buff=0.3).set_x(0),
            run_time=0.9,
        )
        self.wait(0.3)

    # ──────────────────────────────────────────────
    def prove(self):
        head = jp("証明", size=FS_NOTE, color=C_MUTED)
        head.move_to([theme.X_LEFT, 1.6, 0], aligned_edge=LEFT)
        self.play(FadeIn(head), run_time=0.4)

        board = ProofBoard(top=0.8, gap=0.95)

        s1 = board.step(
            "仮定",
            math=r"\angle A = \angle A' = \theta,\quad \angle C = \angle C' = 90^\circ",
        )
        self.show_step(s1)

        s2 = board.step(
            "2組の角がそれぞれ等しい（AA 相似条件）",
            math=r"\triangle ABC \sim \triangle A'B'C'",
            color=C_CLAIM,
        )
        self.show_step(s2)

        s3 = board.step(
            "相似な図形の対応する辺の比は等しい",
            math=r"\frac{BC}{AB} = \frac{B'C'}{A'B'}",
            color=C_RESULT,
        )
        self.show_step(s3)

        mark = board.qed()
        self.play(FadeIn(mark, scale=0.6), run_time=0.5)
        self.wait(1.0)

        # 論理の締まりについての注意。使わなかった事実は「使わなかった」と言う。
        note = jp(
            "※ ∠B = ∠B' = 90°−θ も成り立つが、相似の判定には2組で足りるので使っていない。",
            size=20,
            color=C_MUTED,
        )
        note.move_to([0, -3.15, 0])
        self.play(FadeIn(note), run_time=0.6)
        self.wait(2.0)
        self.clear_all()

    # ──────────────────────────────────────────────
    def conclude(self):
        lead = jp("比が θ だけで決まると分かった。だから ―― ", size=FS_NOTE, color=C_MUTED)
        lead.move_to([0, 2.6, 0])
        self.play(FadeIn(lead), run_time=0.6)

        defs = VGroup(
            MathTex(r"\sin\theta := \frac{BC}{AB}", font_size=FS_MATH + 4, color=C_CLAIM),
            MathTex(r"\cos\theta := \frac{AC}{AB}", font_size=FS_MATH + 4, color=C_CLAIM),
            MathTex(r"\tan\theta := \frac{BC}{AC}", font_size=FS_MATH + 4, color=C_CLAIM),
        ).arrange(RIGHT, buff=1.0)
        defs.move_to([0, 1.2, 0])

        for d in defs:
            self.play(Write(d), run_time=0.7)
        self.wait(0.6)

        ok = jp("と定義してよい（3つとも同じ相似の議論で正当化される）", size=22, color=C_MUTED)
        ok.move_to([0, 0.25, 0])
        self.play(FadeIn(ok), run_time=0.6)
        self.wait(1.2)

        care = caution_box(
            "この定義が使えるのは 0° < θ < 90° のみ。",
            "θ = 0°, 90° や鈍角では直角三角形が作れない。",
            "→ #05 で単位円を使って定義を拡張する。",
        )
        care.scale(0.85).move_to([0, -2.1, 0])
        self.show_box(care)
        self.wait(2.4)
        self.clear_all()
