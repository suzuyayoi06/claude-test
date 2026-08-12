#!/usr/bin/env python3
"""レンダリング済みの映像に、ずんだもんの音声を貼り付ける。

貼る位置はレンダリング時に書き出した build/timing/<name>.json が持っている。
映像側は narrate() で各場面を台本の行に結びつけてあり、場面の長さは音声の
長さ以上になることが保証されているので、ここでは記録された開始秒に
各 wav を置くだけでよい。

    build/timing/ep01_proof.json   各行の開始秒（レンダリング時に生成）
    audio/ep01_proof/*.wav         VOICEVOX で書き出した音声
        ↓
    build/final/ep01_proof.mp4

注意: 音声を差し替えたら、必ず先に映像を再レンダリングすること。
行の長さが変わると場面の長さも変わるため、古い映像に新しい音声を貼ると
位置がずれる。make voiced-ep01 はこの順番を守る。
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLE_RATE = 48000


def _natural_key(p: pathlib.Path):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


def find_video(name: str, explicit: str | None) -> pathlib.Path:
    if explicit:
        p = pathlib.Path(explicit)
        if not p.exists():
            sys.exit(f"映像が見つからない: {p}")
        return p
    # 画質ごとにディレクトリが分かれるので、一番新しいものを採る。
    cands = sorted(
        (ROOT / "build" / "videos" / name).glob("*/*.mp4"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not cands:
        sys.exit(f"映像が見つからない。先に make ep01 などでレンダリングする。({name})")
    return cands[0]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("name", help="エピソード名 (例: ep01_proof)")
    ap.add_argument("--video", help="映像ファイルを明示指定する")
    ap.add_argument("--out", help="出力先")
    args = ap.parse_args()

    name = args.name
    timing_path = ROOT / "build" / "timing" / f"{name}.json"
    if not timing_path.exists():
        sys.exit(f"タイミング情報が無い: {timing_path}\n先に映像をレンダリングする。")

    timing = json.loads(timing_path.read_text(encoding="utf-8"))
    lines = timing["lines"]

    audio_dir = ROOT / "audio" / name
    wavs = sorted(audio_dir.glob("*.wav"), key=_natural_key) if audio_dir.is_dir() else []
    if not wavs:
        sys.exit(
            f"音声が無い: {audio_dir}/\n"
            "手元の VOICEVOX で voicevox/{name}.txt を読み込み、\n"
            "書き出した wav をこのディレクトリに置く。".format(name=name)
        )
    if len(wavs) != len(lines):
        print(
            f"警告: wav が {len(wavs)} 本、台本が {len(lines)} 行。"
            " 前から順に対応づけ、余った分は無視する。"
        )

    video = find_video(name, args.video)
    out = pathlib.Path(args.out) if args.out else ROOT / "build" / "final" / f"{name}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)

    # 各 wav を開始秒までずらしてから重ねる。
    # 台本の行は基本的に重ならないが、amix は重なっても破綻しない。
    cmd: list[str] = ["ffmpeg", "-v", "error", "-y", "-i", str(video)]
    for w in wavs[: len(lines)]:
        cmd += ["-i", str(w)]

    parts, labels = [], []
    for i, (ln, _w) in enumerate(zip(lines, wavs), start=1):
        delay_ms = int(round(ln["start"] * 1000))
        lab = f"a{i}"
        # all=1 でモノラル・ステレオどちらでも全チャンネルを同じだけ遅らせる。
        parts.append(
            f"[{i}:a]aresample={SAMPLE_RATE},adelay=delays={delay_ms}:all=1[{lab}]"
        )
        labels.append(f"[{lab}]")

    # normalize=0 にしないと入力本数で音量が割られて小さくなる。
    parts.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0[mix]")
    filter_complex = ";".join(parts)

    cmd += [
        "-filter_complex",
        filter_complex,
        "-map",
        "0:v",
        "-map",
        "[mix]",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        str(out),
    ]

    print(f"映像 : {video.relative_to(ROOT)}")
    print(f"音声 : {len(labels)} 本 ({audio_dir.relative_to(ROOT)})")
    res = subprocess.run(cmd)
    if res.returncode != 0:
        return res.returncode

    dur = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(out)],
        capture_output=True, text=True,
    ).stdout.strip()
    print(f"完成 → {out.relative_to(ROOT)}  ({float(dur):.1f} 秒)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
