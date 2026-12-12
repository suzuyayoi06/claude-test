"""共通の見た目・字幕・ヘルパー。

字幕（画面下）はナレーション原稿の代わり。後で音声を付けるときは
narration.md を台本として使い、字幕を消すか残すかを選べる。
"""

from manim import *
import json
import os
import pathlib
import numpy as np

# ---------------------------------------------------------------- ナレーション音声
# make_voice.py が作る voice/index.json があれば、字幕と同時に音声を流す。
# 環境変数 NO_VOICE=1 で無効（字幕だけの版）。
_VDIR = pathlib.Path(__file__).parent / "voice"
VOICE = {}
if os.environ.get("NO_VOICE") != "1" and (_VDIR / "index.json").exists():
    VOICE = json.loads((_VDIR / "index.json").read_text(encoding="utf-8"))["items"]
VOICE_GAP = 0.45   # 音声のあとの間（秒）

# ---------------------------------------------------------------- 配色
FONT = "Noto Sans CJK JP"
BG = "#12141c"
THETA_C = "#FFD166"   # θ・弧長
SIN_C = "#4EA8DE"     # sin・高さ y
COS_C = "#EF6F6C"     # cos・横 c
AREA_C = "#2EC4B6"    # 扇形の面積
TAN_C = "#B392F0"     # tan・大きい三角形
DEF_C = "#7BD389"     # 定義
ADMIT_C = "#F4A261"   # 認める
SHOW_C = "#4EA8DE"    # 示す
WARN_C = "#FF5A5F"    # 循環・注意
DIM = "#8A8FA3"
PANEL = "#1D2030"

config.background_color = BG

# xelatex + xeCJK：日本語と数式を同じ行に組む
JT = TexTemplate(
    tex_compiler="xelatex",
    output_format=".xdv",
    preamble=r"""
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\usepackage{xeCJK}
\setCJKmainfont[BoldFont={Noto Sans CJK JP Bold}]{Noto Sans CJK JP}
\newcommand{\tht}{{\color[HTML]{FFD166}\theta}}
\newcommand{\cl}[2]{{\color[HTML]{#1}#2}}
""",
)


def J(s, size=34, color=WHITE, **kw):
    """日本語＋インライン数式（LaTeX）。"""
    return Tex(s, tex_template=JT, font_size=size, color=color, **kw)


def M(*s, size=40, color=WHITE, **kw):
    """数式（日本語は \\text{} で入れられる）。複数渡すと部品に分かれる。"""
    return MathTex(*s, tex_template=JT, font_size=size, color=color, **kw)


def T(s, size=30, color=WHITE, weight=NORMAL, **kw):
    """Pango で描く日本語テキスト（字幕・ラベル用）。"""
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def label_box(text, color, size=26, width=None):
    """「定義」「認める」「示す」のような色付きラベル。"""
    t = T(text, size=size, color=BG, weight=BOLD)
    w = width if width is not None else t.width + 0.4
    box = RoundedRectangle(
        corner_radius=0.12, width=w, height=t.height + 0.3,
        fill_color=color, fill_opacity=1, stroke_width=0,
    )
    t.move_to(box)
    return VGroup(box, t)


def panel(mob, color=DIM, buff=0.3, fill=PANEL, opacity=0.9, stroke=2):
    r = SurroundingRectangle(
        mob, buff=buff, corner_radius=0.15, color=color,
        stroke_width=stroke, fill_color=fill, fill_opacity=opacity,
    )
    return r


def reading_time(text):
    n = len(text.replace(" ", "").replace("\n", ""))
    return 1.4 + n / 7.5


SUB_Y = -3.42


def wrap_sub(text, maxw=12.8, size=27):
    """1 行に収まらない字幕を、真ん中に近い句読点で 2 行に分ける。"""
    if "\n" in text or T(text, size=size).width <= maxw:
        return text.split("\n")
    n = len(text)
    cands = [i + 1 for i, ch in enumerate(text) if ch in "、。，」）" and 0.25 * n < i + 1 < 0.8 * n]
    if not cands:
        cands = [i for i, ch in enumerate(text) if ch == " " and 0.25 * n < i < 0.8 * n]
    if not cands:
        cands = [n // 2]
    k = min(cands, key=lambda i: abs(i - n / 2))
    return [text[:k].strip(), text[k:].strip()]


def make_sub(text):
    lines = wrap_sub(text)
    t = VGroup(*[T(l, size=27, color=WHITE) for l in lines]).arrange(DOWN, buff=0.14)
    if t.width > 13.4:
        t.scale_to_fit_width(13.4)
    t.move_to(np.array([0, SUB_Y, 0]))
    if len(lines) > 1:
        t.move_to(np.array([0, SUB_Y + 0.1, 0]))
    bg = BackgroundRectangle(t, color=BLACK, fill_opacity=0.6, buff=0.16, corner_radius=0.08)
    return VGroup(bg, t)


class SubMixin:
    """字幕を出し、読み終わるまでの時間を確保する仕組み。

    sub() で字幕を出すと「読み終わる時刻」を記録する。その後のアニメーションは
    その時間に含まれ、次の sub() の前に足りない分だけ待つ。
    """

    scene_label = ""
    badge_text = None
    badge_color = ADMIT_C

    def setup(self):
        super().setup()
        self.cur_sub = None
        self.deadline = 0.0
        self.header_group = VGroup()
        self.sub_log = []   # 字幕ファイル（SRT）用：[文, 出た時刻, 消えた時刻]

    # -- 時刻
    def now(self):
        return self.renderer.time

    def _fix(self, *mobs):
        if isinstance(self, ThreeDScene):
            self.add_fixed_in_frame_mobjects(*mobs)

    # -- ヘッダー（左上のシーン名・右上のバッジ）
    def show_header(self, animate=True):
        items = []
        if self.scene_label:
            lab = T(self.scene_label, size=22, color=DIM)
            lab.to_corner(UL, buff=0.3)
            items.append(lab)
        if self.badge_text:
            b = label_box(self.badge_text, self.badge_color, size=22)
            b.to_corner(UR, buff=0.3)
            items.append(b)
        self.header_group = VGroup(*items)
        if items:
            self._fix(self.header_group)
            if animate:
                self.play(FadeIn(self.header_group), run_time=0.5)
            else:
                self.add(self.header_group)

    # -- 字幕
    def sub(self, text, extra=0.0):
        self.flush()
        if text in VOICE:
            self._sound(VOICE[text]["file"])
        new = make_sub(text)
        self._fix(new)
        self._close_log()
        self.sub_log.append([text, self.now(), None])
        if self.cur_sub is None:
            self.play(FadeIn(new, shift=0.1 * UP), run_time=0.4)
        else:
            old = self.cur_sub
            self.play(FadeOut(old), FadeIn(new, shift=0.1 * UP), run_time=0.4)
            self.remove(old)
        self.cur_sub = new
        self.deadline = self.now() + reading_time(text) + extra
        if text in VOICE:
            v = VOICE[text]
            self.deadline = self.now() - 0.4 + max(v["duration"] + VOICE_GAP, 1.2) + extra

    def say(self, key, gap=0.3):
        """字幕なしでナレーションだけ流す（yomi.EXTRA のキー）。"""
        self.flush()
        v = VOICE.get("@" + key)
        if v is None:
            return
        self._sound(v["file"])
        self.deadline = self.now() + v["duration"] + gap

    def _sound(self, name):
        # Scene.add_sound は、直前のアニメーションがキャッシュから再利用されると
        # 音を捨ててしまう（skip_animations が立ったままになる）。直接書き込む。
        self.renderer.file_writer.add_sound(str(_VDIR / name), self.renderer.time)

    def flush(self, pad=0.0):
        r = self.deadline - self.now() + pad
        if r > 0.05:
            self.wait(r)

    def _close_log(self):
        if self.sub_log and self.sub_log[-1][2] is None:
            self.sub_log[-1][2] = self.now()

    def tear_down(self):
        super().tear_down()
        self._close_log()
        d = pathlib.Path(config.media_dir) / "subs"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{type(self).__name__}.json").write_text(
            json.dumps({"subs": self.sub_log, "duration": self.now()}, ensure_ascii=False),
            encoding="utf-8")

    def end_sub(self):
        self.flush()
        self._close_log()
        if self.cur_sub is not None:
            self.play(FadeOut(self.cur_sub), run_time=0.3)
            self.remove(self.cur_sub)
            self.cur_sub = None

    def body(self):
        """ヘッダーと字幕以外の表示物。"""
        keep = set([self.cur_sub, self.header_group])
        return [m for m in self.mobjects if m not in keep]

    def clear_body(self, run_time=0.6):
        mobs = self.body()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)
            self.remove(*mobs)

    def finish(self):
        """シーンの終わり：字幕を読み切ってから全部消す。"""
        self.flush(pad=0.5)
        self._close_log()
        mobs = list(self.mobjects)
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.8)
        self.wait(0.3)


class Base(SubMixin, Scene):
    pass


class Base3D(SubMixin, ThreeDScene):
    pass


# ---------------------------------------------------------------- 図形ヘルパー
def to_pt(origin, r):
    o = np.array(list(origin) + [0.0] * (3 - len(origin)), dtype=float)

    def P(x, y):
        return o + r * np.array([x, y, 0.0])

    return P


def sector(P, r, a0, a1, color=AREA_C, opacity=0.45, n=48):
    pts = [P(0, 0)] + [P(np.cos(a), np.sin(a)) for a in np.linspace(a0, a1, n)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)


def arc_pts(P, a0, a1, n=64):
    return [P(np.cos(a), np.sin(a)) for a in np.linspace(a0, a1, n)]


def dot_label(pt, text, direction, color=WHITE, size=30):
    d = Dot(pt, radius=0.05, color=color)
    lab = M(text, size=size, color=color).next_to(d, direction, buff=0.12)
    return VGroup(d, lab)
