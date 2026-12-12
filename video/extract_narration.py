"""各シーンの字幕（self.sub）を抜き出して narration.md を作る。

字幕＝ナレーション原稿のたたき台。音声を付けるときの台本に使う。
"""
import re
import pathlib

here = pathlib.Path(__file__).parent
files = sorted(here.glob("s0*.py"))
out = ["# ナレーション台本（字幕のたたき台）", "",
       "動画の字幕をそのまま書き出したもの。`python extract_narration.py` で再生成できる。", ""]
for f in files:
    src = f.read_text(encoding="utf-8")
    label = re.search(r'scene_label = "(.*?)"', src)
    badge = re.search(r'badge_text = "(.*?)"', src)
    title = label.group(1) if label else f.stem
    out.append(f"## {title}" + (f"（{badge.group(1)}）" if badge else ""))
    out.append("")
    for m in re.finditer(r'self\.sub\("(.*?)"', src):
        out.append(f"- {m.group(1)}")
    out.append("")
(here / "narration.md").write_text("\n".join(out), encoding="utf-8")
print("wrote narration.md")
