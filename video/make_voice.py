"""ナレーション音声を VOICEVOX ENGINE で作る。

    python3 make_voice.py [--speaker ID] [--speed 1.1] [--host http://127.0.0.1:50021]

各シーンの字幕（self.sub）と yomi.EXTRA を集め、yomi.YOMI の読みで合成して
voice/<hash>.mp3 に保存する。voice/index.json に「字幕 → ファイル・長さ」を書く。
common.py はこの index.json があれば、字幕と同時に音声を流し、その長さで間をとる。
読みの確認用に voice/kana.txt（エンジンが解釈した読み）も書き出す。
"""
import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import urllib.parse
import urllib.request

from yomi import EXTRA, YOMI, FIXES, reading

here = pathlib.Path(__file__).parent
vdir = here / "voice"


def collect():
    items = []
    for f in sorted(here.glob("s0*.py")):
        for m in re.finditer(r'self\.sub\("(.*?)"', f.read_text(encoding="utf-8")):
            items.append(m.group(1))
    return items


def needs_yomi(text):
    return re.search(r"[A-Za-z0-9θπ∫√=<>≤≥→′″²½⟨⟩|±∞≡·/()^ⁿ₀¹₁₂]", text) is not None


def post(url, data=None, ctype="application/json"):
    req = urllib.request.Request(url, data=data, method="POST", headers={"Content-Type": ctype})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--speaker", type=int, default=29)
    ap.add_argument("--speed", type=float, default=1.1)
    ap.add_argument("--host", default="http://127.0.0.1:50021")
    a = ap.parse_args()

    vdir.mkdir(exist_ok=True)
    subs = collect()
    missing = [s for s in subs if s not in YOMI and needs_yomi(s)]
    for s in missing:
        print("読み未登録（記号を含む）:", s, file=sys.stderr)

    def fix(t):
        for x, y in FIXES:
            t = t.replace(x, y)
        return t

    jobs = [(s, reading(s)) for s in subs] + [("@" + k, fix(v)) for k, v in EXTRA.items()]
    index, kana_lines = {}, []
    for key, text in jobs:
        h = hashlib.sha1(f"{a.speaker}|{a.speed}|{text}".encode()).hexdigest()[:12]
        mp3 = vdir / f"{h}.mp3"
        if not mp3.exists():
            q = json.loads(post(f"{a.host}/audio_query?" + urllib.parse.urlencode(
                {"text": text, "speaker": a.speaker})))
            q["speedScale"] = a.speed
            q["prePhonemeLength"] = 0.05
            q["postPhonemeLength"] = 0.15
            wav = post(f"{a.host}/synthesis?speaker={a.speaker}", json.dumps(q).encode())
            tmp = vdir / f"{h}.wav"
            tmp.write_bytes(wav)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-ac", "1", "-b:a", "96k",
                            str(mp3)], check=True)
            tmp.unlink()
            kana_lines.append(f"{text}\n  -> {q.get('kana', '')}\n")
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                    "-of", "csv=p=0", str(mp3)], capture_output=True, text=True).stdout)
        index[key] = {"file": mp3.name, "duration": round(dur, 3)}
        print(f"{dur:5.1f}s  {text[:40]}")

    used = {v["file"] for v in index.values()}
    for f in vdir.glob("*.mp3"):
        if f.name not in used:
            f.unlink()
    (vdir / "index.json").write_text(json.dumps(
        {"speaker": a.speaker, "speed": a.speed, "items": index}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    if kana_lines:
        (vdir / "kana.txt").write_text("\n".join(kana_lines), encoding="utf-8")
    total = sum(v["duration"] for v in index.values())
    print(f"{len(index)} 本、合計 {total / 60:.1f} 分")


if __name__ == "__main__":
    main()
