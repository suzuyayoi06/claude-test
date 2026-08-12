"""証明を「論理の流れ」として見せるための共通部品。

この教材の方針は、証明の一歩ごとに *その一歩が正しい理由* を必ず画面に出すこと。
そのために ProofBoard の step() は reason を省略できない設計にしてある。
「なんとなく式変形したら答えが出た」という画面を作れないようにするための制約。
"""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    FadeIn,
    FadeOut,
    MathTex,
    Rectangle,
    Scene,
    Text,
    VGroup,
    Write,
)

from theme import (
    C_CAUTION,
    C_CLAIM,
    C_GIVEN,
    C_MUTED,
    C_REASON,
    C_RESULT,
    C_TEXT,
    FS_BODY,
    FS_MATH,
    FS_NOTE,
    FS_REASON,
    FS_SUB,
    FS_TITLE,
    JP_FONT,
    X_LEFT,
    X_RIGHT,
    Y_TOP,
)


def jp(text: str, size: int = FS_BODY, color: str = C_TEXT, **kw) -> Text:
    """日本語テキスト。数式は MathTex、日本語は Text と役割を分ける。

    日本語を MathTex に混ぜると LaTeX 側で CJK の設定が要るので、
    この教材では一切混ぜない。
    """
    return Text(text, font=JP_FONT, font_size=size, color=color, **kw)


class Labeled(VGroup):
    """見出し付きの枠。前提・主張・注意など「囲って示すもの」の共通形。"""

    def __init__(
        self,
        heading: str,
        body: VGroup | Text | MathTex,
        color: str = C_TEXT,
        pad: float = 0.34,
    ):
        super().__init__()
        head = jp(heading, size=FS_REASON, color=color)
        body.next_to(head, DOWN, buff=0.26, aligned_edge=LEFT)
        inner = VGroup(head, body)
        frame = Rectangle(
            width=inner.width + pad * 2,
            height=inner.height + pad * 2,
            stroke_color=color,
            stroke_width=2.0,
            stroke_opacity=0.55,
        ).move_to(inner.get_center())
        self.add(frame, inner)
        self.frame, self.head, self.body = frame, head, body


def given_box(*lines: str) -> Labeled:
    """前提（仮定）。証明が何を出発点にしているかを最初に固定する。"""
    body = VGroup(*[jp(s, size=FS_NOTE, color=C_GIVEN) for s in lines]).arrange(
        DOWN, buff=0.18, aligned_edge=LEFT
    )
    return Labeled("前提", body, color=C_GIVEN)


def claim_box(*lines: str) -> Labeled:
    """主張（これから証明する命題）。証明前に必ず明示する。"""
    body = VGroup(*[jp(s, size=FS_NOTE, color=C_CLAIM) for s in lines]).arrange(
        DOWN, buff=0.18, aligned_edge=LEFT
    )
    return Labeled("主張", body, color=C_CLAIM)


def caution_box(*lines: str) -> Labeled:
    """適用範囲の注意。公式が「いつ使えないか」を言わないのは嘘に近い。"""
    body = VGroup(*[jp(s, size=FS_NOTE, color=C_CAUTION) for s in lines]).arrange(
        DOWN, buff=0.18, aligned_edge=LEFT
    )
    return Labeled("適用範囲", body, color=C_CAUTION)


class ProofBoard(VGroup):
    """証明ステップを上から積み上げる板。

    step() は reason を必須引数にしている。根拠なしの行は作れない。
    """

    def __init__(self, top: float = Y_TOP, gap: float = 0.92, indent: float = 0.85):
        super().__init__()
        self._top = top
        self._gap = gap
        self._indent = indent
        self.rows: list[VGroup] = []

    def _y(self) -> float:
        return self._top - self._gap * len(self.rows)

    def step(
        self,
        reason: str,
        *,
        math: str | None = None,
        text: str | None = None,
        color: str = C_TEXT,
        size: int | None = None,
    ) -> VGroup:
        """1ステップ追加する。

        reason: この一歩を正当化する定理・定義（省略不可）
        math:   LaTeX の数式（text とどちらか一方）
        text:   日本語の主張（math とどちらか一方）
        """
        if (math is None) == (text is None):
            raise ValueError("math と text はどちらか一方だけを指定する")

        y = self._y()
        num = jp(f"({len(self.rows) + 1})", size=FS_REASON, color=C_MUTED)
        num.move_to([X_LEFT, y, 0], aligned_edge=LEFT)

        if math is not None:
            body = MathTex(math, font_size=size or FS_MATH, color=color)
        else:
            body = jp(text, size=size or FS_NOTE, color=color)
        body.move_to([X_LEFT + self._indent, y, 0], aligned_edge=LEFT)

        why = jp(f"∵ {reason}", size=FS_REASON, color=C_REASON)
        why.move_to([X_RIGHT, y, 0], aligned_edge=RIGHT)

        row = VGroup(num, body, why)
        row.num, row.body, row.why = num, body, why
        self.rows.append(row)
        self.add(row)
        return row

    def qed(self) -> MathTex:
        mark = MathTex(r"\blacksquare", font_size=FS_MATH, color=C_RESULT)
        mark.move_to([X_RIGHT, self._y(), 0], aligned_edge=RIGHT)
        self.add(mark)
        return mark


class MathScene(Scene):
    """各回のシーンが継承する土台。演出の型をここに集約する。"""

    # ── 演出のテンポ（短い動画にするため、ここを一括で調整できるようにする）──
    T_STEP = 0.9  # 1ステップの描画時間
    T_HOLD = 0.7  # ステップ間の間

    def title_card(self, number: str, title: str, subtitle: str = "") -> None:
        no = jp(f"#{number}", size=FS_SUB, color=C_MUTED)
        ttl = jp(title, size=FS_TITLE, color=C_TEXT)
        group = VGroup(no, ttl).arrange(DOWN, buff=0.28)
        if subtitle:
            sub = jp(subtitle, size=FS_SUB, color=C_CLAIM)
            group.add(sub)
            group.arrange(DOWN, buff=0.28)
        group.move_to([0, 0, 0])

        self.play(FadeIn(no, shift=UP * 0.2), run_time=0.5)
        self.play(Write(ttl), run_time=1.0)
        if subtitle:
            self.play(FadeIn(group[-1], shift=UP * 0.2), run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(group), run_time=0.6)

    def show_step(self, row: VGroup, reason_delay: float = 0.35) -> None:
        """式を先に出し、少し遅らせて根拠を出す。

        「この変形は何で正しいんだ？」と視聴者が思う一瞬を作ってから
        根拠を見せたいので、わざと同時に出さない。
        """
        self.play(FadeIn(row.num, run_time=0.25), Write(row.body, run_time=self.T_STEP))
        self.wait(reason_delay)
        self.play(FadeIn(row.why, shift=LEFT * 0.2), run_time=0.5)
        self.wait(self.T_HOLD)

    def show_box(self, box: Labeled, run_time: float = 0.9) -> None:
        self.play(Create(box.frame), FadeIn(box.head), run_time=run_time * 0.6)
        self.play(FadeIn(box.body, shift=UP * 0.15), run_time=run_time * 0.6)

    def clear_all(self, run_time: float = 0.6) -> None:
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)
