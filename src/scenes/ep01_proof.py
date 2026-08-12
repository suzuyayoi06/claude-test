"""#01 証明編 ― 三角比の定義は、なぜ「定義できる」のか。

教科書は sin θ = 対辺/斜辺 をいきなり定義として与えるが、
「θ を決めても直角三角形は無数にある」以上、比が一意に定まることは自明ではない。
その一意性（well-defined 性）を相似から示すのがこの回。

画面設計はスマホ視聴を基準にしている。一度に出す情報を減らし、
前提・主張・補足はそれぞれ独立した場面として全画面で見せる。

各場面は `self.narrate("Lxx")` で台本の行に結びつけてある。
場面の長さは台本側の音声の長さが決める（scripts/ep01_proof.yaml）。
待ち時間をここに直接書かないこと。書くと音声とずれる。
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from manim import (  # noqa: E402
    DOWN,
    LEFT,
    ORIGIN,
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
    Labeled,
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

MAX_W = 12.6  # 枠がこれより広くなったら縮める（画面外にはみ出させない）


class Ep01Proof(MathScene):
    def construct(self):
        self.setup_narration("ep01_proof")
        self.opening()
        self.motivation()
        self.state_problem()
        self.prove()
        self.remark()
        self.conclude()
        self.outro()

    def _center_box(self, box: Labeled) -> Labeled:
        if box.width > MAX_W:
            box.scale_to_fit_width(MAX_W)
        box.move_to(ORIGIN)
        return box

    # ──────────────────────────────────────────────
    def opening(self):
        with self.narrate("L01"):
            self.title_card("01", "三角比の定義", "なぜ「定義できる」のか")

    # ──────────────────────────────────────────────
    def motivation(self):
        """問題提起。定義の一意性が自明でないことに気づかせる。"""
        fact = MathTex(r"\sin 30^\circ = \frac{1}{2}", font_size=72, color=C_TEXT)
        fact.move_to([0, 2.3, 0])
        with self.narrate("L02"):
            self.play(Write(fact), run_time=1.0)

        line = jp("と教わる。でも 30° の直角三角形は無数にある。", size=FS_NOTE, color=C_MUTED)
        line.move_to([0, 0.9, 0])

        small = RightTriangle(30, adj=2.4, names=("A", "B", "C"))
        big = RightTriangle(30, adj=4.0, names=("A'", "B'", "C'"))
        pair = VGroup(small, big).arrange(RIGHT, buff=1.6, aligned_edge=DOWN)
        pair.move_to([0, -1.9, 0])

        with self.narrate("L03"):
            self.play(FadeIn(line, shift=UP * 0.15), run_time=0.7)
            self.play(FadeIn(small, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(big, shift=UP * 0.2), run_time=0.8)

        q = jp("どちらで測っても同じ値になる ―― 本当に？", size=FS_BODY, color=C_RESULT)
        q.move_to([0, 2.9, 0])
        with self.narrate("L04"):
            self.play(FadeOut(fact), FadeOut(line), FadeIn(q, shift=UP * 0.2), run_time=0.8)
        self.clear_all()

    # ──────────────────────────────────────────────
    def state_problem(self):
        """証明の前に、前提と主張を言葉で固定する。

        2つを並べると1つあたりの文字が小さくなるので、順番に全画面で見せる。
        """
        given = self._center_box(
            given_box(
                "直角三角形が2つ",
                r"$\triangle ABC, \quad \triangle A'B'C'$",
                r"$\angle C = \angle C' = 90^\circ$",
                r"$\angle A = \angle A' = \theta \qquad (0^\circ < \theta < 90^\circ)$",
            )
        )
        with self.narrate("L05"):
            self.show_box(given)
        self.play(FadeOut(given), run_time=0.5)

        claim = self._center_box(
            claim_box(
                r"$BC : AB \;=\; B'C' : A'B'$",
                "すなわち「対辺 ÷ 斜辺」の値は",
                "θ だけで決まり、三角形の大きさによらない",
            )
        )
        with self.narrate("L06"):
            self.show_box(claim)
        self.play(FadeOut(claim), run_time=0.5)

    # ──────────────────────────────────────────────
    def prove(self):
        head = jp("証明", size=FS_NOTE, color=C_MUTED)
        head.move_to([theme.X_LEFT, 3.5, 0], aligned_edge=LEFT)
        self.play(FadeIn(head), run_time=0.4)

        board = ProofBoard(top=2.85, gap=0.5)

        with self.narrate("L07"):
            self.show_step(
                board.step(
                    "仮定",
                    math=r"\angle A = \angle A' = \theta,\quad \angle C = \angle C' = 90^\circ",
                )
            )

        with self.narrate("L08"):
            self.show_step(
                board.step(
                    "2組の角がそれぞれ等しい（AA 相似条件）",
                    math=r"\triangle ABC \sim \triangle A'B'C'",
                    color=C_CLAIM,
                )
            )

        with self.narrate("L09"):
            self.show_step(
                board.step(
                    "相似な図形の対応する辺の比は等しい",
                    math=r"\frac{BC}{AB} = \frac{B'C'}{A'B'}",
                    color=C_RESULT,
                )
            )
            self.play(FadeIn(board.qed(), scale=0.6), run_time=0.5)
        self.clear_all()

    # ──────────────────────────────────────────────
    def remark(self):
        """使わなかった事実は「使わなかった」と言う。論理の締まりの話。"""
        head = jp("補足", size=FS_NOTE, color=C_MUTED)
        head.move_to([0, 2.6, 0])

        body = VGroup(
            jp("∠B = ∠B' = 90°− θ も成り立つ。", size=FS_BODY, color=C_TEXT),
            jp("でも相似の判定には2組で足りるので、", size=FS_BODY, color=C_MUTED),
            jp("この証明では使っていない。", size=FS_BODY, color=C_MUTED),
        ).arrange(DOWN, buff=0.38)
        body.move_to([0, 0.2, 0])

        with self.narrate("L10"):
            self.play(FadeIn(head), run_time=0.4)
            for ln in body:
                self.play(FadeIn(ln, shift=UP * 0.12), run_time=0.6)
        self.clear_all()

    # ──────────────────────────────────────────────
    def conclude(self):
        lead = jp("比が θ だけで決まると分かった。だから ―― ", size=FS_NOTE, color=C_MUTED)
        lead.move_to([0, 3.3, 0])

        defs = VGroup(
            MathTex(r"\sin\theta := \frac{BC}{AB}", font_size=FS_MATH + 8, color=C_CLAIM),
            MathTex(r"\cos\theta := \frac{AC}{AB}", font_size=FS_MATH + 8, color=C_CLAIM),
            MathTex(r"\tan\theta := \frac{BC}{AC}", font_size=FS_MATH + 8, color=C_CLAIM),
        ).arrange(DOWN, buff=0.5)
        defs.move_to([0, 0.3, 0])

        with self.narrate("L11"):
            self.play(FadeIn(lead), run_time=0.6)
            for d in defs:
                self.play(Write(d), run_time=0.8)

        ok = jp("3つとも同じ相似の議論で正当化される", size=FS_NOTE, color=C_MUTED)
        ok.move_to([0, -3.1, 0])
        with self.narrate("L12"):
            self.play(FadeIn(ok), run_time=0.6)
        self.clear_all()

        care = self._center_box(
            caution_box(
                "この定義が使えるのは次の範囲だけ",
                r"$0^\circ < \theta < 90^\circ$",
                "それ以外では直角三角形が作れない",
                "→ #05 で単位円を使って定義を拡張する",
            )
        )
        with self.narrate("L13"):
            self.show_box(care)
        self.clear_all()

    # ──────────────────────────────────────────────
    def outro(self):
        nxt = VGroup(
            jp("つづく", size=FS_NOTE, color=C_MUTED),
            jp("#05   鈍角への拡張", size=FS_BODY, color=C_CLAIM),
        ).arrange(DOWN, buff=0.45)
        nxt.move_to(ORIGIN)
        with self.narrate("L14"):
            self.play(FadeIn(nxt, shift=UP * 0.2), run_time=0.8)
        self.clear_all()
