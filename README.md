# 算術的テンソル幾何学（Arithmetic Tensor Geometry）

テンソル積・圏論・可換環の素スペクトル・導来圏から出発し、Balmer のテンソル三角幾何学（TTG）、層化理論、淡中圏、アルティン・モチーフ、さらに漸近スペクトルと数論的積公式の展望までを体系的に学ぶ教科書プロジェクト（全12章＋付録A）の LuaLaTeX ソースリポジトリです。

- **想定読者**: 大学学部 2〜3 年相当（線形代数、群・環・多項式環の基礎、入門的な位相空間論を前提とし、必要に応じて定番書・オンライン無料教材への参照ガイドを提供）
- **最新 PDF**: `main` ブランチへのマージ時に GitHub Actions が自動で `main.pdf` を再ビルドします（PR ごとのプレビュー PDF は Actions の Artifact から確認できます）

---

## ディレクトリ構成

```text
.
├── main.tex                  # マスターファイル（ltjsbook・表紙・目次・全章・付録・参考文献・索引）
├── preamble.tex              # 共通プリアンブル（haranoaji + TeX Live 標準フォント、tcolorbox 等）
├── chapters/                 # 各章本文（ch01.tex〜ch12.tex, appendix_a.tex）
├── references.tex            # 参考文献リスト（学術書スタイル・BibTeX 移行予定）
├── index.ist / latexmkrc     # upmendex 索引スタイル・latexmk ビルド設定
├── scripts/check_tex.py      # LaTeX 整合性・記法チェック用スクリプト
├── docs/
│   ├── STYLE_GUIDE.md        # 数学記法・用語・執筆方針の単一規範
│   └── REVIEW_PROMPTS.md     # Gemini アプリ Task 用の観点別査読プロンプト集
├── AGENTS.md / .agents/      # Antigravity 用の作業ルール・スキル・安全フック
├── .github/                  # Issue Forms・PR テンプレート・CI ワークフロー
├── CONTRIBUTING.md           # 協力者・AI 査読者向け運用ガイド
└── LICENSE                   # 本文: CC BY-SA 4.0 / スクリプト類: MIT
```

---

## ローカル検証・ビルド方法

### 1. 静的整合性チェック（高速・TeX 環境不要）

```bash
python3 scripts/check_tex.py
```

### 2. PDF ビルド（TeX Live 2025/2026・LuaLaTeX）

`preamble.tex` は TeX Live 標準の原ノ味フォント（`haranoaji`）および `texgyrepagella` / `texgyreheros` を使用するため、macOS / Linux / GitHub Actions 共通で追加フォントなしにビルドできます。

```bash
latexmk
```

中間生成物を掃除したい場合：

```bash
latexmk -c
```

---

## 改善への参加方法

誤りの指摘・原論文照合・分かりやすさ改善の提案は [Issues](https://github.com/ruca-maths/arithmetic_tensor_geometry/issues/new/choose) から受け付けています。運用の詳細は [CONTRIBUTING.md](CONTRIBUTING.md) および [docs/STYLE_GUIDE.md](docs/STYLE_GUIDE.md) を参照してください。

## ライセンス

- 教科書本文・図表・ドキュメント（`*.tex`, `*.bib`, `main.pdf`, `docs/` 等）: **CC BY-SA 4.0**
- ビルド設定・検証スクリプト・ワークフロー（`scripts/`, `.github/`, `.agents/` 等）: **MIT License**

詳細は [LICENSE](LICENSE) を参照してください。
