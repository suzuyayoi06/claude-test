#!/usr/bin/env bash
# 新しいセッション（コンテナは毎回作り直される）で環境を復元する。
set -euo pipefail
cd "$(dirname "$0")"

echo "== apt: ffmpeg / LaTeX / 日本語フォント"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq || true
apt-get install -y --no-install-recommends \
  ffmpeg dvisvgm \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-fonts-recommended texlive-science \
  fonts-ipafont-gothic fonts-ipafont-mincho \
  libcairo2-dev libpango1.0-dev pkg-config >/dev/null

echo "== venv: manim"
# Ubuntu の setuptools は install_layout パッチのせいで一部パッケージの
# ビルドに失敗する（srt など）。venv 内の素の setuptools を使って回避する。
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -U pip setuptools wheel
.venv/bin/pip install -q -r requirements.txt

.venv/bin/python -c "import manim; print('manim', manim.__version__)"
echo "== done"
