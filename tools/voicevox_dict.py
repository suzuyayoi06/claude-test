#!/usr/bin/env python3
"""数学用語を VOICEVOX のユーザー辞書に登録する。**手元の Mac で実行する。**

    tools/voicevox_dict.py            voicevox/dict.json の語を登録する
    tools/voicevox_dict.py --list     いま登録されている語を表示する
    tools/voicevox_dict.py --remove   このリポジトリが登録した語を削除する

綴りの工夫で読みを直そうとすると、トークナイザが語を分割した時点で効かなくなる。
実際「斜辺」はかなでもカタカナでも シャ / ヘン に割れた。辞書に登録すれば
一語として扱われるので、台本には漢字のまま書ける。

登録先は VOICEVOX アプリが持つユーザー辞書なので、この作業は端末ごとに一度だけ。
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
DICT_PATH = ROOT / "voicevox" / "dict.json"
DEFAULT_HOST = "http://127.0.0.1:50021"


def _request(host: str, path: str, params: dict | None = None, method: str = "GET"):
    url = host.rstrip("/") + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            raw = res.read()
            if not raw:
                return None
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return raw.decode("utf-8").strip('"')
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"HTTP {e.code}: {detail}") from None
    except urllib.error.URLError as e:
        sys.exit(
            f"VOICEVOX ENGINE に繋がらない ({url})\n  {e}\n"
            "VOICEVOX アプリを起動しているか確認する。"
        )


def load_words() -> list[dict]:
    if not DICT_PATH.exists():
        sys.exit(f"辞書ファイルが無い: {DICT_PATH}")
    data = json.loads(DICT_PATH.read_text(encoding="utf-8"))
    return data.get("words") or []


def show_list(host: str) -> None:
    current = _request(host, "/user_dict") or {}
    if not current:
        print("ユーザー辞書は空。")
        return
    print(f"{len(current)} 語が登録されている:")
    for uuid, w in sorted(current.items(), key=lambda kv: kv[1].get("surface", "")):
        print(f"  {w.get('surface'):<10} {w.get('pronunciation'):<16} "
              f"accent={w.get('accent_type')}  {uuid[:8]}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--host", default=DEFAULT_HOST, help=f"既定 {DEFAULT_HOST}")
    ap.add_argument("--list", action="store_true", help="登録済みの語を表示する")
    ap.add_argument("--remove", action="store_true", help="dict.json の語を辞書から削除する")
    args = ap.parse_args()

    if args.list:
        show_list(args.host)
        return 0

    words = load_words()
    # 既に同じ表記が登録されていれば作り直さず更新する。二重登録を避けるため。
    current = _request(args.host, "/user_dict") or {}
    by_surface = {w.get("surface"): uuid for uuid, w in current.items()}

    if args.remove:
        removed = 0
        for w in words:
            uuid = by_surface.get(w["surface"])
            if uuid:
                _request(args.host, f"/user_dict_word/{uuid}", method="DELETE")
                print(f"削除 {w['surface']}")
                removed += 1
        print(f"\n{removed} 語を削除した。")
        return 0

    added = updated = failed = 0
    for w in words:
        params = {
            "surface": w["surface"],
            "pronunciation": w["pronunciation"],
            "accent_type": w.get("accent_type", 0),
        }
        uuid = by_surface.get(w["surface"])
        try:
            if uuid:
                _request(args.host, f"/user_dict_word/{uuid}", params=params, method="PUT")
                print(f"更新 {w['surface']:<10} → {w['pronunciation']}")
                updated += 1
            else:
                _request(args.host, "/user_dict_word", params=params, method="POST")
                print(f"登録 {w['surface']:<10} → {w['pronunciation']}")
                added += 1
        except RuntimeError as e:
            print(f"失敗 {w['surface']:<10} {e}")
            failed += 1

    print(f"\n登録 {added} / 更新 {updated} / 失敗 {failed}")
    if failed:
        print("失敗した語は accent_type が範囲外か、読みがカタカナでない可能性がある。")
    else:
        print("次: tools/voicevox_synth.py ep01_proof --check で読みを確認する。")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
