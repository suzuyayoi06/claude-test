#!/usr/bin/env python3
"""VOICEVOX ENGINE に直接繋いで音声を書き出す。**手元の Mac で実行する。**

VOICEVOX アプリを起動していると、裏でエンジンが 127.0.0.1:50021 に HTTP API を
公開している。そこへ繋げば、テキスト読み込みも書き出しも手作業なしで済む。

    tools/voicevox_synth.py ep01_proof --check    読み方だけ確認する（合成しない）
    tools/voicevox_synth.py ep01_proof            audio/ep01_proof/ に wav を書き出す

--check は VOICEVOX が実際にどう読むかをカタカナで表示する。数学の文章は
熟語の読みを外しやすいので（角→かど、値→ね、2組→にくみ）、まず --check で
読みを確認し、おかしい語は台本の yomi を直してから合成する。

クラウド側のセッションからは使えない。VOICEVOX の配布元が遮断されていて
エンジンを置けないため（README 参照）。
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_HOST = "http://127.0.0.1:50021"


def _request(host: str, path: str, params: dict | None = None, body=None, method="GET"):
    url = host.rstrip("/") + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    data = None
    headers = {}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            raw = res.read()
            ctype = res.headers.get("Content-Type", "")
            return json.loads(raw) if "json" in ctype else raw
    except urllib.error.URLError as e:
        sys.exit(
            f"VOICEVOX ENGINE に繋がらない ({url})\n"
            f"  {e}\n"
            "VOICEVOX アプリを起動しているか確認する。\n"
            "別のポートで動かしている場合は --host で指定する。"
        )


def find_speaker(host: str, name: str, style: str) -> int:
    """話者IDは環境やバージョンで変わりうるので、名前で引く。"""
    speakers = _request(host, "/speakers")
    names = []
    for sp in speakers:
        names.append(sp["name"])
        if sp["name"] != name:
            continue
        for st in sp["styles"]:
            if st["name"] == style:
                return st["id"]
        avail = ", ".join(s["name"] for s in sp["styles"])
        sys.exit(f"{name} にスタイル「{style}」が無い。使えるのは: {avail}")
    sys.exit(f"話者「{name}」が見つからない。使えるのは: {', '.join(names)}")


def load_lines(name: str) -> tuple[dict, list[dict]]:
    """台本を読む。

    まず voicevox/<name>.manifest.json を見る。make_voicevox_text.py が
    書き出したもので、必要な項目 (id / text / yomi) が揃っていて、
    標準ライブラリだけで読める。

    このツールは手元の Mac で動かすが、Homebrew の Python は PEP 668 で
    保護されていて pip install が弾かれる。追加インストールなしで動かせる
    ように、YAML ではなくこちらを既定の入力にしている。
    """
    manifest = ROOT / "voicevox" / f"{name}.manifest.json"
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        return data, data.get("lines") or []

    # manifest が無いときだけ台本を直接読む。ここは PyYAML が要る。
    path = ROOT / "scripts" / f"{name}.yaml"
    if not path.exists():
        sys.exit(f"台本も manifest も無い: {manifest} / {path}")
    try:
        import yaml
    except ModuleNotFoundError:
        sys.exit(
            f"{manifest} が無いため台本を直接読もうとしたが、PyYAML が入っていない。\n"
            "クラウド側で make voicevox を実行して manifest を作り直すか、\n"
            "仮想環境を作って PyYAML を入れる:\n"
            "  python3 -m venv .venv && .venv/bin/pip install pyyaml"
        )
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data, data.get("lines") or []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("name", help="エピソード名 (例: ep01_proof)")
    ap.add_argument("--host", default=DEFAULT_HOST, help=f"既定 {DEFAULT_HOST}")
    ap.add_argument("--speaker", default=None, help="話者名 (既定: 台本の speaker)")
    ap.add_argument("--style", default="ノーマル", help="スタイル名 (既定: ノーマル)")
    ap.add_argument("--check", action="store_true", help="読みを表示するだけで合成しない")
    ap.add_argument("--speed", type=float, default=1.0, help="話速 (既定 1.0)")
    ap.add_argument("--intonation", type=float, default=1.0, help="抑揚 (既定 1.0)")
    ap.add_argument("--pitch", type=float, default=0.0, help="音高 (既定 0.0)")
    ap.add_argument("--only", help="この id の行だけ処理する (例: L07,L08)")
    args = ap.parse_args()

    data, lines = load_lines(args.name)
    speaker_name = args.speaker or data.get("speaker", "ずんだもん")
    speaker_id = find_speaker(args.host, speaker_name, args.style)
    print(f"話者: {speaker_name} / {args.style}  (id={speaker_id})")

    only = set(args.only.split(",")) if args.only else None
    out_dir = ROOT / "audio" / args.name
    if not args.check:
        out_dir.mkdir(parents=True, exist_ok=True)

    total = 0.0
    for i, ln in enumerate(lines, start=1):
        if only and ln["id"] not in only:
            continue
        # yomi があればそちらを渡す。無ければ text をそのまま読ませる。
        source = ln.get("yomi") or ln["text"]

        query = _request(
            args.host, "/audio_query", params={"text": source, "speaker": speaker_id}, method="POST"
        )
        query["speedScale"] = args.speed
        query["intonationScale"] = args.intonation
        query["pitchScale"] = args.pitch

        # エンジンが決めた読みをカタカナで受け取れる。ここが読みの確認に効く。
        kana = query.get("kana", "")

        if args.check:
            print(f"\n[{ln['id']}] {ln['text']}")
            if ln.get("yomi"):
                print(f"  渡した文 : {source}")
            print(f"  読み     : {kana}")
            continue

        wav = _request(
            args.host, "/synthesis", params={"speaker": speaker_id}, body=query, method="POST"
        )
        path = out_dir / f"{i:03d}.wav"
        path.write_bytes(wav)

        # wav ヘッダから長さを出す（ffprobe に頼らない）。
        import wave

        with wave.open(str(path)) as w:
            dur = w.getnframes() / w.getframerate()
        total += dur
        print(f"{path.name}  {dur:5.2f}s  {ln['id']}  {ln['text'][:26]}")

    if not args.check:
        print(f"\n合計 {total:.1f} 秒 → {out_dir.relative_to(ROOT)}")
        print("この後、映像を再レンダリングしてから合成する: make voiced-ep01")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
