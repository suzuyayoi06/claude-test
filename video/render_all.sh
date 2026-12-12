#!/bin/bash
# 全シーンを 1080p30 でレンダリングし、1 本の mp4 にまとめる。
#   usage: ./render_all.sh [manim コマンド] [media_dir]
#   並列数は環境変数 JOBS（既定 4）。シーンごとに別の media_dir を使うので、
#   並列でも LaTeX のキャッシュが衝突しない。
set -u
cd "$(dirname "$0")"
MANIM=${1:-manim}
MEDIA=$(realpath -m "${2:-./media}")
JOBS=${JOBS:-4}
SCENES=(
  "s01_hook.py S01Hook"
  "s02_loop.py S02Loop"
  "s03_gap.py S03Gap"
  "s04_labels.py S04Labels"
  "s05_proof.py S05Proof"
  "s06_arcsin.py S06Arcsin"
  "s07_obligations.py S07Obligations"
  "s08_metric.py S08Metric"
  "s09_ending.py S09Ending"
)
mkdir -p "$MEDIA" output
for sc in "${SCENES[@]}"; do
  set -- $sc
  (
    if $MANIM -qh --fps 30 --media_dir "$MEDIA/$2" "$1" "$2" > "$MEDIA/log_$2.txt" 2>&1; then
      echo "done   $2"
    else
      echo "FAILED $2 (see $MEDIA/log_$2.txt)"
    fi
  ) &
  while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do sleep 2; done
done
wait

LIST=$(mktemp)
ok=1
mkdir -p "$MEDIA/padded"
for sc in "${SCENES[@]}"; do
  set -- $sc
  f="$MEDIA/$2/videos/${1%.py}/1080p30/$2.mp4"
  if [ -f "$f" ]; then
    # 音声を映像の長さまで無音で延ばす（つないだときに音ずれしないように）
    p="$MEDIA/padded/$2.mp4"
    if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$f" | grep -q .; then
      ffmpeg -v error -y -i "$f" -c:v copy -af apad -c:a aac -b:a 160k -ar 48000 -ac 2 -shortest "$p"
    else
      ffmpeg -v error -y -i "$f" -f lavfi -i anullsrc=r=48000:cl=stereo -c:v copy -c:a aac -b:a 160k -shortest "$p"
    fi
    echo "file '$p'" >> "$LIST"
  else
    echo "missing: $f"; ok=0
  fi
done
if [ $ok -eq 1 ]; then
  # 音量をそろえる（loudnorm の 2 パス。YouTube の基準 -14 LUFS に合わせる）
  LN="I=-14:TP=-1.5:LRA=11"
  M=$(ffmpeg -hide_banner -nostats -f concat -safe 0 -i "$LIST" -vn \
        -af loudnorm=$LN:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
  P=$(python3 -c 'import json,sys; d=json.loads(sys.stdin.read()); print(
        "measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s" % (
        d["input_i"], d["input_tp"], d["input_lra"], d["input_thresh"], d["target_offset"]))' <<< "$M")
  ffmpeg -v error -y -f concat -safe 0 -i "$LIST" -c:v copy \
    -af loudnorm=$LN:$P:linear=true -c:a aac -b:a 160k -ar 48000 -ac 2 \
    -movflags +faststart output/sin_theta_full.mp4
  echo "-> output/sin_theta_full.mp4"
  # 字幕ファイル（SRT）と概要欄（チャプター・クレジット）
  python3 build_meta.py "$MEDIA"
else
  echo "一部のシーンが失敗したので結合しませんでした"; rm -f "$LIST"; exit 1
fi
rm -f "$LIST"
