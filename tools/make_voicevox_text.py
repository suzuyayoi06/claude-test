#!/usr/bin/env python3
"""ナレーション台本 (scripts/*.yaml) を VOICEVOX に読ませる形へ変換する。

このコンテナからは VOICEVOX ENGINE を取得できない（配布元の github.com が
セッションの外向き通信ポリシーで遮断されている）。そのため音声合成だけは
手元の VOICEVOX アプリに任せ、その前後をこのリポジトリ側で自動化する。

    scripts/ep01_proof.yaml
        ↓  このスクリプト
    build/voicevox/ep01_proof.txt          ← VOICEVOX の「テキスト読み込み」に渡す
    build/voicevox/ep01_proof.manifest.json ← 書き出した wav を台本行に対応づける台帳

VOICEVOX 側の手順:
    1. ずんだもんを選択
    2. ファイル → テキスト読み込み → 上記 .txt を選ぶ（1行が1音声になる）
    3. ファイル → 音声書き出し（全部） → audio/<episode>/ に保存
    4. リポジトリに wav を置いて push すれば、あとは合成まで自動
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"

# build/ ではなく追跡対象のディレクトリに出す。
# ここに出したものは手元の Mac へ git 経由で渡るのが前提なので、
# レンダリング成果物と一緒に gitignore してしまうと受け渡しができない。
OUT = ROOT / "voicevox"


def convert(path: pathlib.Path, with_speaker: bool) -> pathlib.Path:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    speaker = data.get("speaker", "ずんだもん")
    lines = data.get("lines") or []
    if not lines:
        raise SystemExit(f"{path.name}: lines が空")

    # yomi の空白は VOICEVOX にアクセント句の区切りとして解釈され、
    # そこに読点相当の間が入ってぶつ切りになる。読みを揃えるつもりで
    # 空白を挟むと逆にリズムを壊すので、書けないようにしておく。
    # 間を置きたいところには読点を書く。
    spaced = [ln["id"] for ln in lines if ln.get("yomi") and (" " in ln["yomi"] or "　" in ln["yomi"])]
    if spaced:
        raise SystemExit(
            f"{path.name}: yomi に空白が入っている → {', '.join(spaced)}\n"
            "空白はアクセント句の区切りとして解釈され、そこに間が入って読みがぶつ切りになる。\n"
            "空白を詰め、間を置きたいところにだけ読点を書くこと。"
        )

    OUT.mkdir(parents=True, exist_ok=True)
    stem = path.stem

    # VOICEVOX のテキスト読み込みは 1 行 = 1 音声。改行を含めてはいけない。
    txt_lines = []
    manifest = []
    for i, ln in enumerate(lines, start=1):
        text = " ".join(str(ln["text"]).split())
        # VOICEVOX へ渡すのは yomi のほう。熟語の読みを外させないため。
        yomi = " ".join(str(ln["yomi"]).split()) if ln.get("yomi") else text
        txt_lines.append(f"{speaker},{yomi}" if with_speaker else yomi)
        manifest.append(
            {
                "order": i,
                "id": ln.get("id", f"L{i:02d}"),
                "cue": ln.get("cue", ""),
                "text": text,
                "yomi": yomi,
                # VOICEVOX の一括書き出しは連番付きのファイル名になるので、
                # 並び順で突き合わせる。order が正、ファイル名は当てにしない。
                "wav": f"{i:03d}.wav",
            }
        )

    txt_path = OUT / f"{stem}.txt"
    txt_path.write_text("\n".join(txt_lines) + "\n", encoding="utf-8")

    man_path = OUT / f"{stem}.manifest.json"
    man_path.write_text(
        json.dumps(
            {
                "episode": data.get("episode"),
                "kind": data.get("kind"),
                "title": data.get("title"),
                "speaker": speaker,
                "lines": manifest,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    # 発話の長さはかなの字数に効くので、yomi のほうで数える。
    chars = sum(len(m["yomi"]) for m in manifest)
    # ずんだもんの標準速度はおおよそ 7〜8 文字/秒。動画尺の当たりをつけるのに使う。
    print(f"{stem}: {len(manifest)} 行 / {chars} 文字 / 推定 {chars / 7.5:.0f} 秒")
    print(f"  → {txt_path.relative_to(ROOT)}")
    print(f"  → {man_path.relative_to(ROOT)}")
    return txt_path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("scripts", nargs="*", help="変換する台本 (既定: scripts/*.yaml 全部)")
    ap.add_argument(
        "--with-speaker",
        action="store_true",
        help="各行に「話者名,」を付ける（VOICEVOX で話者を行ごとに指定したい場合）",
    )
    args = ap.parse_args()

    targets = (
        [pathlib.Path(s) for s in args.scripts] if args.scripts else sorted(SCRIPTS.glob("*.yaml"))
    )
    if not targets:
        print("台本が見つからない", file=sys.stderr)
        return 1
    for t in targets:
        convert(t, args.with_speaker)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
