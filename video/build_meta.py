"""レンダリング結果から、アップロード用のファイルを作る。

  output/sin_theta_full.srt       字幕ファイル（YouTube の字幕にアップロードできる）
  output/youtube_description.txt  概要欄（チャプター・クレジット入り）

usage: python3 build_meta.py <media_dir>
render_all.sh が最後に呼ぶ。各シーンの字幕の時刻は、レンダリング時に
common.py が <media_dir>/<Scene>/subs/<Scene>.json に書き出している。
"""

import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
OUT = HERE / "output"

# チャプター名（scene_label より視聴者向けに）
CHAPTERS = {
    "S01Hook": "導入：この証明は循環している？",
    "S02Loop": "循環の正体",
    "S03Gap": "よくある解説の穴",
    "S04Labels": "高校での整理：定義・認める・示す",
    "S05Proof": "【おまけ・数III】認めた部分を証明する",
    "S06Arcsin": "【おまけ・数III】実は arcsin を定義していた",
    "S07Obligations": "【おまけ・大学の入口】定義はどれでもいい、ただし義務がある",
    "S08Metric": "【おまけ・大学の入口】本質は内積（計量）",
    "S09Ending": "まとめ",
}

DESCRIPTION = """\
「sinθ/θ → 1」の教科書の証明は、循環論法なのか？
扇形の面積・弧の長さ・内積（計量）まで、どこで何を「定義」し、何を「認め」、何を「示して」いるのかを整理します。

対象：高校生（数III「三角関数の極限」を習った人・これから習う人）。
「おまけ」と表示した部分は、数IIIの積分（弧長）や大学の入口の内容です。とばしても本編はつながります。

■ チャプター
{chapters}

■ クレジット
ナレーション：VOICEVOX:四国めたん
アニメーション：Manim Community
数式：LaTeX（XeLaTeX）
フォント：Noto Sans CJK JP

#数学 #高校数学 #三角関数 #微分 #循環論法
"""


def scenes():
    """render_all.sh の SCENES の順番どおりに (ファイル, クラス名) を返す。"""
    text = (HERE / "render_all.sh").read_text(encoding="utf-8")
    block = re.search(r"SCENES=\((.*?)\)", text, re.S).group(1)
    return re.findall(r'"(\S+\.py) (\w+)"', block)


def duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chapter_time(t):
    t = int(t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main():
    media = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "media").resolve()
    offset = 0.0
    entries, chapters = [], []
    for file, cls in scenes():
        padded = media / "padded" / f"{cls}.mp4"
        log = media / cls / "subs" / f"{cls}.json"
        if not padded.exists() or not log.exists():
            sys.exit(f"missing: {padded if not padded.exists() else log}")
        chapters.append(f"{chapter_time(offset)} {CHAPTERS.get(cls, cls)}")
        d = duration(padded)
        for text, t0, t1 in json.loads(log.read_text(encoding="utf-8"))["subs"]:
            t1 = d if t1 is None else t1
            entries.append((offset + t0, offset + min(t1, d), text))
        offset += d

    OUT.mkdir(exist_ok=True)
    srt = []
    for i, (t0, t1, text) in enumerate(entries, 1):
        srt.append(f"{i}\n{srt_time(t0)} --> {srt_time(t1)}\n{text}\n")
    (OUT / "sin_theta_full.srt").write_text("\n".join(srt), encoding="utf-8")
    (OUT / "youtube_description.txt").write_text(
        DESCRIPTION.format(chapters="\n".join(chapters)), encoding="utf-8")
    print(f"-> output/sin_theta_full.srt ({len(entries)} 件)")
    print("-> output/youtube_description.txt")
    print("\n".join(chapters))


if __name__ == "__main__":
    main()
