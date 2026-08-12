"""証明を「論理の流れ」として見せるための共通部品。

この教材の方針は、証明の一歩ごとに *その一歩が正しい理由* を必ず画面に出すこと。
そのために ProofBoard の step() は reason を省略できない設計にしてある。
「なんとなく式変形したら答えが出た」という画面を作れないようにするための制約。
"""

from __future__ import annotations

import json
from contextlib import contextmanager

import numpy as np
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

from narration import ROOT, Narration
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


# MathTex と Text の見た目の高さを揃えるための係数。
# LaTeX は同じ font_size でも小さく出るため、数式側をこの倍率で拡大する。
MATH_SCALE = 1.4


def stack(lines: tuple[str, ...], color: str, size: int = FS_NOTE) -> VGroup:
    """枠の中身を組む。

    `$...$` で囲んだ行は LaTeX（MathTex）で描く。数式を日本語フォントで
    描くと桁やアルファベットが等幅になって不格好なので、行単位で描き分ける。
    1行の中で日本語と数式を混ぜることはしない（LaTeX 側に CJK 設定が要るため）。
    MathTex は同じ font_size 指定でも Text より 3〜4 割小さく出るので、
    見た目の高さが揃うように倍率で持ち上げる。
    """
    items = []
    for s in lines:
        if len(s) >= 2 and s.startswith("$") and s.endswith("$"):
            items.append(MathTex(s[1:-1], font_size=int(size * MATH_SCALE), color=color))
        else:
            items.append(jp(s, size=size, color=color))
    return VGroup(*items).arrange(DOWN, buff=0.26, aligned_edge=LEFT)


def given_box(*lines: str) -> Labeled:
    """前提（仮定）。証明が何を出発点にしているかを最初に固定する。"""
    return Labeled("前提", stack(lines, C_GIVEN), color=C_GIVEN)


def claim_box(*lines: str) -> Labeled:
    """主張（これから証明する命題）。証明前に必ず明示する。"""
    return Labeled("主張", stack(lines, C_CLAIM), color=C_CLAIM)


def caution_box(*lines: str) -> Labeled:
    """適用範囲の注意。公式が「いつ使えないか」を言わないのは嘘に近い。"""
    return Labeled("適用範囲", stack(lines, C_CAUTION), color=C_CAUTION)


class ProofBoard(VGroup):
    """証明ステップを上から積み上げる板。

    step() は reason を必須引数にしている。根拠なしの行は作れない。

    根拠は数式と同じ行ではなく、1段下げた次の行に置く。横に並べると
    スマホでは文字を小さくせざるを得ず、長い根拠が数式に食い込む。
    縦に積めば両方とも画面幅をめいっぱい使える。
    """

    def __init__(self, top: float = Y_TOP, gap: float = 0.55, indent: float = 0.95):
        super().__init__()
        self._cursor = top  # 次の行の上端
        self._gap = gap  # ステップ間の余白
        self._indent = indent
        self.rows: list[VGroup] = []

    def _place(self, mob: VGroup, left: float, top: float) -> None:
        """左端と上端を指定して置く。行の高さが可変なのでこの形が扱いやすい。"""
        mob.align_to(np.array([left, 0.0, 0.0]), LEFT)
        mob.align_to(np.array([0.0, top, 0.0]), UP)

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

        if math is not None:
            body = MathTex(math, font_size=size or FS_MATH, color=color)
        else:
            body = jp(text, size=size or FS_NOTE, color=color)
        why = jp(f"∵ {reason}", size=FS_REASON, color=C_REASON)

        col = VGroup(body, why).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        self._place(col, X_LEFT + self._indent, self._cursor)

        num = jp(f"({len(self.rows) + 1})", size=FS_REASON, color=C_MUTED)
        num.align_to(np.array([X_LEFT, 0.0, 0.0]), LEFT)
        num.set_y(body.get_center()[1])

        row = VGroup(num, col)
        row.num, row.body, row.why = num, body, why
        self.rows.append(row)
        self.add(row)

        self._cursor -= col.height + self._gap
        return row

    def qed(self) -> MathTex:
        mark = MathTex(r"\blacksquare", font_size=FS_MATH, color=C_RESULT)
        mark.align_to(np.array([X_RIGHT, 0.0, 0.0]), RIGHT)
        mark.align_to(np.array([0.0, self._cursor, 0.0]), UP)
        self.add(mark)
        self._cursor -= mark.height + self._gap
        return mark


class MathScene(Scene):
    """各回のシーンが継承する土台。演出の型をここに集約する。"""

    # ── 演出のテンポ（短い動画にするため、ここを一括で調整できるようにする）──
    T_STEP = 0.9  # 1ステップの描画時間
    T_HOLD = 0.25  # ステップ直後の最小の間（実際の長さは narrate() が音声に合わせる）

    # ── ナレーション ────────────────────────────────
    def setup_narration(self, name: str) -> None:
        """このシーンに対応する台本を読み込む。construct の先頭で呼ぶ。"""
        self.narration = Narration(name)
        self._narration_name = name
        self._timing: list[dict] = []
        print(self.narration.summary())

    @contextmanager
    def narrate(self, line_id: str):
        """1行のナレーションに対応する場面を囲む。

        中の演出が音声より短ければ、足りない分だけ待って尺を合わせる。
        逆に演出のほうが長い場合は待たない（音声が先に終わって間が空く）。

        同時に「その行が何秒地点から始まるか」を記録する。この記録を使って
        tools/mux_audio.py が wav を正しい位置に貼る。
        """
        start = self.time
        yield
        need = self.narration.duration(line_id)
        visual = self.time - start
        if visual < need:
            self.wait(need - visual)
        self._timing.append(
            {
                "id": line_id,
                "start": round(start, 3),
                "duration": round(need, 3),
                "visual": round(visual, 3),
            }
        )

    def tear_down(self) -> None:
        """各行の開始秒を書き出す。音声を貼る位置はこれが正になる。"""
        super().tear_down()
        if not getattr(self, "_timing", None):
            return
        out = ROOT / "build" / "timing" / f"{self._narration_name}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            json.dumps(
                {"name": self._narration_name, "total": round(self.time, 3), "lines": self._timing},
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"[narration] タイミングを書き出した → {out.relative_to(ROOT)}")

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
