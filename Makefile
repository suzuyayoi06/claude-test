PY      := .venv/bin/python
MANIM   := .venv/bin/manim
QUALITY ?= m          # l=480p15 / m=720p30 / h=1080p60
MEDIA   := build

.PHONY: help setup ep01 voiced-ep01 all voicevox clean

help:
	@echo "make setup            # 依存をインストール（初回・新しいセッションごと）"
	@echo "make voicevox         # 台本を VOICEVOX 用テキストに変換（Mac へ渡す)"
	@echo "make ep01             # #01 をレンダリング（音声なし）"
	@echo "make voiced-ep01      # #01 をレンダリングして音声を貼る（完成版）"
	@echo "make all              # 全エピソードをレンダリング"
	@echo "make clean            # build/ を消す"
	@echo ""
	@echo "画質を変える:  make ep01 QUALITY=h"

setup:
	./setup.sh

ep01:
	cd src && ../$(MANIM) -q$(QUALITY) --media_dir ../$(MEDIA) scenes/ep01_proof.py Ep01Proof

# 必ずレンダリングしてから貼る。音声の長さが変わると場面の長さも変わるので、
# 古い映像に新しい音声を貼ると位置がずれる。この順番を崩さないこと。
voiced-ep01: ep01
	$(PY) tools/mux_audio.py ep01_proof

all:
	@for f in src/scenes/ep*.py; do \
		name=$$(basename $$f .py); \
		echo "== $$name"; \
		(cd src && ../$(MANIM) -q$(QUALITY) --media_dir ../$(MEDIA) scenes/$$name.py) || exit 1; \
	done

voicevox:
	$(PY) tools/make_voicevox_text.py

clean:
	rm -rf $(MEDIA)
