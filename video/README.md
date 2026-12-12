# sinθ/θ の循環論法と計量 — Manim 動画

引き継ぎメモ「sinθ/θ の循環論法と計量 — 動画化引き継ぎメモ」をもとに作った動画の、ソース一式です。
メモの構成案のシーン 1〜8 と、まとめ・エンディング（チャンネル登録とクレジット）でできています。
メモのシーン 9（予告：曲がった世界）は外し、その要点（曲率があると扇形の面積 = θ/2 が崩れる）だけシーン 8 に 1 行残しました。

- 完成動画：`output/sin_theta_full.mp4`（1920×1080・30fps・ナレーション音声と字幕つき・音量は −14 LUFS にそろえてある）
- 字幕ファイル：`output/sin_theta_full.srt`（YouTube の「字幕」にアップロードできる。画面にも字幕は焼き込み済みなので、自動翻訳・検索用）
- 概要欄：`output/youtube_description.txt`（チャプターの時刻・クレジット入り。そのまま貼れる）
- サムネイル：`output/thumbnail.jpg`（1280×720、YouTube 用）／元画像 `output/thumbnail.png`（`manim -qh -s thumbnail.py Thumbnail`）
- ナレーション音声：VOICEVOX「四国めたん（ノーマル）」。**公開するときは「VOICEVOX:四国めたん」のクレジットが必要**（エンディングと概要欄に記載済み）。
- ナレーション台本：`narration.md`（画面下の字幕をそのまま書き出したもの）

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
| 9 | `s09_ending.py` | まとめ／エンディング（チャンネル登録・クレジット） | |

共通の配色・字幕・ヘルパーは `common.py` にあります。

- 色の約束：θ・弧長＝黄、sin・高さ＝青、cos＝赤、扇形の面積＝緑青、tan＝紫
- ラベル：定義＝緑、認める＝橙、示す＝青
- 字幕は `self.sub("…")` で出します。`voice/index.json` があればその文の音声を同時に流し、音声の長さ＋0.45 秒を次の字幕までの間にします（音声がなければ文字数から読む時間を計算）。その間に流れたアニメーションの時間も含めて、足りない分だけ待ちます。
- 字幕なしで読むナレーション（タイトル、一言メッセージ、エンディングのあいさつ）は `self.say("キー")` で、文は `yomi.py` の `EXTRA` にあります。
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

`render_all.sh` は最後に

1. シーンごとに音声を映像の長さまで無音で延ばしてからつなぐ（音ずれ防止）
2. loudnorm（2 パス）で音量を −14 LUFS・ピーク −1.5 dBTP にそろえる
3. `build_meta.py` で字幕ファイル（SRT）と概要欄（チャプター）を作る

までやります。字幕の時刻は、描画のときに `common.py` が `<media_dir>/<Scene>/subs/<Scene>.json` に書き出したものを使います。

字幕を書き換えたら `python3 extract_narration.py` で `narration.md` を作り直せます。

## YouTube に上げるとき

- **終了画面**：最後の 20 秒（「ご視聴ありがとうございました」から）は、画面の右半分を空けてあります。YouTube Studio の「終了画面」で、右側に「登録」ボタンや「動画」の要素を置いてください（左側には赤い「チャンネル登録」の絵と、クレジットが出ています）。
- **チャプター**：`output/youtube_description.txt` をそのまま概要欄に貼れば、チャプターが付きます（先頭が 0:00）。
- **字幕**：`output/sin_theta_full.srt` を「字幕」→「ファイルをアップロード（タイミングあり）」で。
- **クレジット**：VOICEVOX:四国めたん の表記は動画内と概要欄の両方にあります。四国めたんの規約では、このクレジットを書けば商用・非商用どちらでも使えます（詳細は https://zunko.jp/con_ongen_kiyaku.html ）。
- チャンネル名や制作者名は入れていません。入れる場合は `s09_ending.py` のクレジット欄と `build_meta.py` の `DESCRIPTION` に足してください。

## ナレーション音声

音声は [VOICEVOX ENGINE](https://github.com/VOICEVOX/voicevox_engine) で作り、`voice/*.mp3` としてリポジトリに入れてあります（エンジンがなくても動画は描画できます）。

1. 字幕の数式は、そのままでは正しく読まれないので、`yomi.py` の `YOMI` に「字幕 → 読み上げ文」を書いてあります。誤読しやすい語（導関数・偶関数・割る・2分の など）は `FIXES` で一括して直しています。
2. エンジンを起動して（例：`docker run -p 50021:50021 voicevox/voicevox_engine:cpu-latest`）、音声を作ります。

```bash
python3 make_voice.py --speaker 2 --speed 1.1    # 2 = 四国めたん ノーマル
```

- 変わった文だけ作り直します。`voice/kana.txt` にエンジンが解釈した読み（カタカナ）が出るので、誤読はここで確認できます。
- 声を替えるときは `--speaker` を変えます（ID は `curl localhost:50021/speakers` で一覧）。声ごとに利用規約とクレジット表記が違うので、`s09_ending.py` と `build_meta.py` のクレジットも合わせて直してください。
- 字幕を書き換えたときは `yomi.py` の対応するキーも直してください（未登録だと `make_voice.py` が警告します）。

## 数学的に崩していない点（メモの「崩してはいけない点」への対応）

- 弧長は y（高さ s）でパラメータ付けしている（シーン 5）。
- 弧長公式 ∫√(1+g′²) は「認める」と画面に明示している。
- S = L/2 は「導関数が等しく、y = 0 でどちらも 0」で示している。
- θ := 2S に触れる箇所では「その θ が弧長と一致する義務」を残している（シーン 3）。
- 一定の内積に替えても扇形の面積 = θ/2 は崩れない、崩れるのは曲率があるときだけ（シーン 8）。
- 内積だけで決まるのは長さと cosθ の値まで、ラジアンの θ は弧長から出る（シーン 8）。
- 「sin′ = cos を定義にする」ときは初期条件と c′ = −s を付けた微分方程式の形にしている（シーン 7）。

## 未決事項（メモの「制作者に確認すること」）

- 尺と本編の範囲：いまはシーン 1〜8 とまとめを 1 本につないでいる。シーン 5〜8 は「おまけ」と画面に表示。
- メモのシーン 9（予告・地球の上の円）は作らないことにした。
- アニメ／静止画の配分：おおむねメモの「見せ方の案」どおりにアニメにしている。
- ナレーション：VOICEVOX「四国めたん（ノーマル）」・話速 1.1 で入れている。口調・声の変更は `make_voice.py` の引数で。
- タイトル・サムネイル：サムネイルは案を 1 枚作っただけ。タイトル案は下のとおり。
  - 「sinθ/θ → 1 の証明は循環論法？ ― 何を認めているのかを整理する」
  - 「教科書の sinθ/θ → 1 は循環している？ 扇形の面積と弧の長さの話」
  - 「sinθ/θ → 1 は循環論法か ― 定義・認める・示す、そして内積へ」
