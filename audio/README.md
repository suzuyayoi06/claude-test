# audio/

手元の Mac の VOICEVOX で書き出した wav をエピソードごとに置く。

```
audio/ep01_proof/001.wav
audio/ep01_proof/002.wav
...
```

並び順が台本の行順に対応する（`voicevox/<episode>.manifest.json` の `order`）。
VOICEVOX の一括書き出しはファイル名に連番と話者名が入るが、
名前ではなく **並び順** で対応づけるので、リネームしてもしなくてもよい。
