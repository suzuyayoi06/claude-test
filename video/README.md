# sinθ/θ の循環論法と計量 — Manim 動画

引き継ぎメモ「sinθ/θ の循環論法と計量 — 動画化引き継ぎメモ」をもとに作った動画の、ソース一式です。
メモの構成案（全 9 シーン）をすべて作ってあります。

- 完成動画：`output/sin_theta_full.mp4`（1920×1080・30fps・ナレーション音声と字幕つき）
- ナレーション音声：VOICEVOX「No.7（アナウンス）」。**公開するときは「VOICEVOX:No.7」のクレジットが必要**（動画の最後にも表示済み）。
- サムネイル案：`output/thumbnail.png`（`manim -qh -s thumbnail.py Thumbnail`）
- ナレーション台本のたたき台：`narration.md`（画面下の字幕をそのまま書き出したもの）

## シーン構成

| # | ファイル | シーン | 画面上の表示 |
| --- | --- | --- | --- |
| 1 | `s01_hook.py` | フック（タイトル、教科書の図） | |
| 2 | `s02_loop.py` | 循環の正体（5 ステップのループ図） | |
| 3 | `s03_gap.py` | よくある解説の穴（比例・アルキメデス） | |
| 4 | `s04_labels.py` | 高校での整理：定義・認める・示す | |
| 5 | `s05_proof.py` | 認めた部分を証明（弧長 L と扇形 S） | おまけ（数III） |
| 6 | `s06_arcsin.py` | 実は arcsin を定義していた | おまけ（数III） |
| 7 | `s07_obligations.py` | 定義はどれでもいい、ただし義務がある | おまけ（大学の入口） |
| 8 | `s08_metric.py` | 本質は内積（計量） | おまけ（大学の入口） |
| 9 | `s09_preview.py` | 予告：曲がった世界（地球の上の円） | 予告 |

共通の配色・字幕・ヘルパーは `common.py` にあります。

- 色の約束：θ・弧長＝黄、sin・高さ＝青、cos＝赤、扇形の面積＝緑青、tan＝紫
- ラベル：定義＝緑、認める＝橙、示す＝青
- 字幕は `self.sub("…")` で出します。`voice/index.json` があればその文の音声を同時に流し、音声の長さ＋0.45 秒を次の字幕までの間にします（音声がなければ文字数から読む時間を計算）。その間に流れたアニメーションの時間も含めて、足りない分だけ待ちます。
- 字幕なしで読むナレーション（タイトル、一言メッセージ、エンドカード）は `self.say("キー")` で、文は `yomi.py` の `EXTRA` にあります。
- 音声なしの版を作るときは `NO_VOICE=1 ./render_all.sh …`。

## 必要なもの

- Python 3.10 以上、[Manim Community](https://www.manim.community/) v0.18 以上（v0.22.1 で確認）
- ffmpeg
- LaTeX：`xelatex`、`dvisvgm`、`xeCJK`（日本語と数式を同じ行に組むため）
- フォント：Noto Sans CJK JP

Ubuntu 24.04 での入れ方の例：

```bash
sudo apt-get install -y ffmpeg texlive-latex-extra texlive-fonts-recommended texlive-science \
  texlive-xetex texlive-lang-cjk texlive-lang-japanese dvisvgm fonts-noto-cjk \
  libpango1.0-dev libcairo2-dev pkg-config
python3 -m venv venv && ./venv/bin/pip install manim
```

## レンダリング

```bash
# 全シーンを 1080p30 で並列に描画して、output/sin_theta_full.mp4 にまとめる
./render_all.sh ./venv/bin/manim

# 1 シーンだけ低画質で確認する
./venv/bin/manim -ql s05_proof.py S05Proof
```

字幕を書き換えたら `python3 extract_narration.py` で `narration.md` を作り直せます。

## ナレーション音声

音声は [VOICEVOX ENGINE](https://github.com/VOICEVOX/voicevox_engine) で作り、`voice/*.mp3` としてリポジトリに入れてあります（エンジンがなくても動画は描画できます）。

1. 字幕の数式は、そのままでは正しく読まれないので、`yomi.py` の `YOMI` に「字幕 → 読み上げ文」を書いてあります。誤読しやすい語（導関数・偶関数・割る・2分の など）は `FIXES` で一括して直しています。
2. エンジンを起動して（例：`docker run -p 50021:50021 voicevox/voicevox_engine:cpu-latest`）、音声を作ります。

```bash
python3 make_voice.py --speaker 30 --speed 1.1   # 30 = No.7 アナウンス
```

- 変わった文だけ作り直します。`voice/kana.txt` にエンジンが解釈した読み（カタカナ）が出るので、誤読はここで確認できます。
- 声を替えるときは `--speaker` を変えます（ID は `curl localhost:50021/speakers` で一覧）。声ごとに利用規約とクレジット表記が違うので、`s09_preview.py` のクレジットも合わせて直してください。
- 字幕を書き換えたときは `yomi.py` の対応するキーも直してください（未登録だと `make_voice.py` が警告します）。

## 数学的に崩していない点（メモの「崩してはいけない点」への対応）

- 弧長は y（高さ s）でパラメータ付けしている（シーン 5）。
- 弧長公式 ∫√(1+g′²) は「認める」と画面に明示している。
- S = L/2 は「導関数が等しく、y = 0 でどちらも 0」で示している。
- θ := 2S に触れる箇所では「その θ が弧長と一致する義務」を残している（シーン 3）。
- 一定の内積に替えても扇形の面積 = θ/2 は崩れない、崩れるのは曲率があるときだけ（シーン 8・9）。
- 内積だけで決まるのは長さと cosθ の値まで、ラジアンの θ は弧長から出る（シーン 8）。
- 「sin′ = cos を定義にする」ときは初期条件と c′ = −s を付けた微分方程式の形にしている（シーン 7）。

## 未決事項（メモの「制作者に確認すること」）

- 尺と本編の範囲：いまは全 9 シーンを 1 本につないでいる。シーン 5〜8 は「おまけ」、シーン 9 は「予告」と画面に表示。
- シーン 9 をショートにするか：単独の mp4 も出力されるので、そのまま切り出せる（縦型にはしていない）。
- アニメ／静止画の配分：おおむねメモの「見せ方の案」どおりにアニメにしている。
- ナレーション：仮に VOICEVOX「No.7（アナウンス）」・話速 1.1 で入れている。口調・声の変更は `make_voice.py` の引数で。
- タイトル・サムネイル：サムネイルは案を 1 枚作っただけ。
