# 算術的テンソル幾何学（Arithmetic Tensor Geometry）

初学者のための体系的入門書（全12章＋付録A）の LuaLaTeX ソースリポジトリです。

https://ruca-maths.github.io/arithmetic_tensor_geometry/main.pdf

## ディレクトリ構成

- `main.tex` — マスターファイル（`ltjsbook`・表紙・目次・全章・付録・参考文献・索引）
- `preamble.tex` — 商業数学書スタイル共通プリアンブル（`tcolorbox` / `titlesec` / `fancyhdr` / `imakeidx`）
- `chapters/ch01.tex` 〜 `chapters/ch12.tex`, `chapters/appendix_a.tex` — 各章本文（索引 `\index` 付与済み）
- `references.tex` — 参考文献リスト
- `index.ist` — `upmendex` 用索引スタイル（五十音順・アルファベット順見出し）
- `latexmkrc` — `latexmk` 自動ビルド設定

## ビルド方法（TeX Live 2025/2026）

```bash
latexmk
```

または手動で実行する場合：

```bash
lualatex main.tex
upmendex -s index.ist main.idx
lualatex main.tex
lualatex main.tex
```
