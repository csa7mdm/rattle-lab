[English](ARTICLE.en.md) | [العربية](ARTICLE.ar.md) | [Español](SUMMARY.es.md) | **日本語** | [简体中文](SUMMARY.zh-CN.md)

# Anthropic の検証済み zlib：公式 CPU では 1.5 倍、手元の CPU では 1.24 倍

> 非公式の独立プロジェクトであり、Anthropic とは関係ありません。この翻訳は AI によるもので、ネイティブの確認を受けていません。内容が異なる場合は[英語版](ARTICLE.en.md)が正となります。修正は [Issue](https://github.com/csa7mdm/rattle-lab/issues) で歓迎します。

![zlib の展開速度：Rattle と libdeflate の比較](../assets/card-2-en.png)

Rattle は Anthropic の新しい Rust 風の言語で、コードが契約どおりに動くことの証明を一緒に提供します。README によると、付属の zlib はファイル全体の展開が libdeflate の約 1.5 倍の速さです。同じベンチマークを別のマシンで実行したところ、1.24 倍でした。どちらの数字も正しい可能性があります。

`rattle-faster` の展開速度（libdeflate を 1 とした倍率。1 より大きいほど速い）：

| 入力 | AMD Zen 5（Anthropic） | Intel Xeon 6975P-C（Anthropic） | Intel Cascade Lake（本検証） |
|---|---|---|---|
| ファイル全体 42 件、起動済みプロセス | 1.51 倍 | 1.41 倍 | **1.24 倍** |
| 4 KiB 単位、起動済みプロセス | 1.01 倍 | 0.92 倍 | **0.88 倍** |
| 4 KiB 単位、毎回新しいプロセス | 0.35 倍 | 未公開 | **0.36 倍** |

- **2 種類の CPU で同じバイナリ。** コンパイラを Intel（3 時間 12 分）と AMD（3 時間 29 分）でソースからビルドし、SHA-256 が一致しました：`f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`（コミット `3237c14`）。
- **ハッシュの意味。** 同じバイト列であることを示すだけで、コンパイラの正しさを証明するものではありません。
- **制約。** 仮想マシン 1 種類、繰り返しは既定の 5 回ではなく 3 回です。証明の監査はしていません。CPU の影響と仮想マシンの影響は切り分けられません。
- **現状。** Rattle は研究プレビューで、セキュリティ監査を受けていません。実験向けであり、本番環境向けではありません。

別のハードウェアでビルドした方は、CPU とハッシュを [Issue](https://github.com/csa7mdm/rattle-lab/issues) で教えてください。
