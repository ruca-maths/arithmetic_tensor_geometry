---
name: latex-build-check
description: >-
  Use this skill to verify LaTeX compilation, check build logs for undefined references or Overfull hbox warnings,
  visually inspect changed TikZ/math pages when needed, and clean up temporary files to preserve Mac storage.
---

# ストレージ節約型 LaTeX ビルド＆目視検証手順

ローカル Mac のストレージを圧迫せず、確実に LaTeX ビルドと組版品質を検証する手順。

## 手順

### 1. 静的チェック（常に最初に実行）
```bash
python3 scripts/check_tex.py
```
エラーがあれば修正してから次へ進む。

### 2. ローカル LuaLaTeX ビルド（必要な場合のみ）
通常のテキスト修正は GitHub Actions（`Static Check & LuaLaTeX Build`）のビルド＋プレビュー PDF Artifact に委ねてよい。TikZ 図や複雑な数式・表レイアウトを変更し、PR 前に手元で即確認したい場合のみローカルビルドを行う：

```bash
latexmk -lualatex -r latexmkrc -interaction=nonstopmode -file-line-error main.tex
```

### 3. ログ検査（未定義参照・未定義引用・Overfull 確認）
```bash
python3 - << 'EOF'
import re
log = open("main.log", encoding="utf-8", errors="replace").read()
undef_refs = re.findall(r"LaTeX Warning: Reference `[^']+' on page \d+ undefined", log)
undef_cites = re.findall(r"LaTeX Warning: Citation `[^']+' on page \d+ undefined", log)
overfull = re.findall(r"Overfull \\hbox.*", log)
print(f"Undefined refs: {len(undef_refs)}, Undefined cites: {len(undef_cites)}, Overfull hbox: {len(overfull)}")
for x in undef_refs[:10] + undef_cites[:10]:
    print(" ", x)
EOF
```

### 4. 変更ページの画像化目視確認（TikZ・表を変更した場合）
Ghostscript（`gs`）で変更があったページ番号のみ `/tmp` に PNG 出力して `read_file` で目視確認し、確認後すぐ削除する：
```bash
gs -q -dBATCH -dNOPAUSE -sDEVICE=png16m -r150 -dFirstPage=<P> -dLastPage=<P> -sOutputFile=/tmp/page_<P>.png main.pdf
```
確認完了後：
```bash
rm -f /tmp/page_<P>.png
```

### 5. 必須クリーンアップ（ストレージ節約・差分汚染防止）
ローカルビルドを行った場合は、作業完了前に必ず中間ファイルを全削除し、`main.pdf` のローカル変更を元に戻す（`main.pdf` は `main` マージ後に CI が自動生成するため PR に含めない）：
```bash
latexmk -c
rm -f main.idx main.ind main.ilg main.bbl main.blg main.synctex.gz "main.synctex(busy)"
git checkout -- main.pdf
```
