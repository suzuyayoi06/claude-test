"""ナレーション音声の長さを、映像のタイミングの正にするための仕組み。

映像側で `wait()` の秒数を手で決めると、必ず音声とずれる。
そこで向きを逆にして、**各行の音声の実測秒数を先に読み、映像がそれに合わせる**。

音声がまだ無い段階でも動画は作れる必要があるので、wav が見つからない行は
文字数から秒数を見積もる。あとで wav を置いて再レンダリングすれば、
見積もりが実測に置き換わって尺が合う。
"""

from __future__ import annotations

import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ずんだもんの標準速度のおおよその値。wav が無い行の見積もりに使う。
CHARS_PER_SEC = 7.5

# 行と行のあいだに最低限入れる無音。詰まって聞こえるのを防ぐ。
TAIL_PAD = 0.35


def _natural_key(p: pathlib.Path):
    """VOICEVOX の書き出し名は連番付きなので、数字を数として並べる。

    001_... と 010_... を文字列比較すると狂う場面があるため。
    """
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def _wav_duration(path: pathlib.Path) -> float | None:
    try:
        out = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=nw=1:nk=1",
                str(path),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        return float(out.stdout.strip())
    except (subprocess.CalledProcessError, ValueError, FileNotFoundError):
        return None


class Narration:
    """1エピソード分の台本と、対応する音声の長さを持つ。"""

    def __init__(self, name: str):
        self.name = name
        self.manifest_path = ROOT / "voicevox" / f"{name}.manifest.json"
        self.audio_dir = ROOT / "audio" / name

        self.lines: dict[str, dict] = {}
        self.order: list[str] = []
        self.have_audio = False

        if not self.manifest_path.exists():
            # 台本がまだ無いエピソードでもレンダリングは通す。
            return

        data = json.loads(self.manifest_path.read_text(encoding="utf-8"))
        entries = data.get("lines", [])

        wavs = sorted(self.audio_dir.glob("*.wav"), key=_natural_key) if self.audio_dir.is_dir() else []
        if wavs and len(wavs) != len(entries):
            print(
                f"[narration] 警告: {name} の wav が {len(wavs)} 本、台本が {len(entries)} 行。"
                " 数が合わないので、対応が取れない行は見積もりを使う。"
            )

        for i, e in enumerate(entries):
            lid = e["id"]
            dur = None
            src = "estimate"
            if i < len(wavs):
                dur = _wav_duration(wavs[i])
                if dur is not None:
                    src = wavs[i].name
                    self.have_audio = True
            if dur is None:
                # 発話の長さはかなの字数に効くので、あれば yomi のほうで数える。
                dur = max(1.2, len(e.get("yomi") or e["text"]) / CHARS_PER_SEC)
            self.lines[lid] = {
                "id": lid,
                "cue": e.get("cue", ""),
                "text": e["text"],
                "duration": dur + TAIL_PAD,
                "source": src,
                "wav": str(wavs[i]) if i < len(wavs) else None,
            }
            self.order.append(lid)

    def duration(self, line_id: str) -> float:
        ln = self.lines.get(line_id)
        if ln is None:
            # 台本に無い id を映像側が指していたら、黙って進めず気づけるようにする。
            print(f"[narration] 警告: {self.name} に行 {line_id} が無い。1.5 秒で代用する。")
            return 1.5
        return ln["duration"]

    def total(self) -> float:
        return sum(v["duration"] for v in self.lines.values())

    def summary(self) -> str:
        kind = "実測" if self.have_audio else "見積もり"
        return f"[narration] {self.name}: {len(self.lines)} 行 / 合計 {self.total():.1f} 秒 ({kind})"
