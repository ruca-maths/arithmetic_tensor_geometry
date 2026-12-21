# コントリビューションガイド（CONTRIBUTING）

『算術的テンソル幾何学（Arithmetic Tensor Geometry）』の改善にご協力いただきありがとうございます。本プロジェクトは、数学的厳密さと読みやすさを両立するため、**Issue での検証・合意を起点とした Pull Request 運用**を採用しています。

---

## 1. 全体ワークフロー（役割分離・ゲート管理型）

本リポジトリでは「問題の発見・査読（Read-only）」と「本文の編集・統合（Write）」を明確に分離しています。

1. **問題の発見・報告（Issue 起票）**
   - 読者・専門家・AI 査読ツール（Gemini アプリの Task 等）が、所定の Issue Form（4種）から問題を起票します。
   - 起票直後の Issue には自動で `status:triage` ラベルが付与されます。
2. **トリアージ・承認ゲート（プロジェクトオーナー）**
   - オーナーが内容・方針を確認し、本文へ反映すべきものに **`status:approved`** ラベルを付与します。
   - 重複・方針外・根拠不足のものは `status:wontfix` / `status:needs-info` / `duplicate` で整理します。
3. **最小差分での編集・PR 作成**
   - `status:approved` が付いた Issue を対象に、専用ブランチ（例：`fix/issue-12-ch08-fig`）上で最小差分の修正を行い、Pull Request を作成します。
   - Pull Request 作成時に GitHub Actions（`Static Check & LuaLaTeX Build`）が自動で静的検査・LuaLaTeX ビルド・プレビュー PDF（Artifact）生成を実行します。
4. **確認・マージ**
   - CI がすべて成功（緑）し、オーナーが差分およびプレビュー PDF を確認したうえで `main` へマージします。
   - `main` へのマージ後、CI が自動的に最新の `main.pdf` を再ビルド・更新します。

---

## 2. Issue の種類とラベル体系

Issue は必ず [Issue Forms](https://github.com/ruca-maths/arithmetic_tensor_geometry/issues/new/choose) から起票してください。

### 種別ラベル（`type:*`）
- `type:math`: 数学的誤り、仮定の抜け、証明の論理ギャップ、演習解答のミス
- `type:reference`: 原論文の定理番号照合、書誌情報の不足、未査読プレプリントの表記
- `type:pedagogy`: 前提知識ギャップ、外部教材案内、抽象度ジャンプの緩和、章間接続
- `type:latex-style`: 用語・訳語の統一、記号衝突、誤植、LaTeX/TikZ 組版崩れ

### ステータスラベル（`status:*`）
- `status:triage`: 起票直後・オーナー確認待ち
- `status:approved`: オーナー承認済み（編集・PR 作成の対象）
- `status:in-progress`: PR 作業中
- `status:needs-info`: 追加根拠・検証待ち
- `status:wontfix`: 方針外・対応見送り

### 優先度・対象章ラベル
- `priority:p0`（明確な誤り・最優先）、`priority:p1`（重要ギャップ・用語誤用）、`priority:p2`（改善・洗練）
- `chapter:ch01` 〜 `chapter:ch12`, `chapter:appendix-a`, `chapter:global`

---

## 3. 外部協力者の方へ（PR を出したい場合）

- **Issue での指摘・議論はいつでも大歓迎です。**
- **直接の Pull Request** も受け入れますが、以下を守ってください：
  - 誤植や明白な LaTeX 構文ミス以外の変更（数学的内容・構成変更）は、**先に Issue を立てて方針を合意**してから PR を作成してください。
  - 1 PR ＝ 1 Issue を原則とし、関係のない箇所の文体変更や全面リライトは避けてください（最小差分原則）。
  - 記法・用語は [docs/STYLE_GUIDE.md](docs/STYLE_GUIDE.md) に従ってください。
  - 提出前に `python3 scripts/check_tex.py` を実行してエラーが出ないことを確認してください。

---

## 4. AI による査読・調査結果を投稿する際のルール

Gemini アプリの Task や外部 AI を使って調査した結果を Issue 化する際は、ハルシネーションやノイズを防ぐため以下を厳守してください。

1. **AI 査読であることを明記する**: フォームの「報告者種別」で AI 査読を選択してください。
2. **最新ソースでの裏取り必須**: 指摘対象の原文を最新の `chapters/chXX.tex` と照合し、存在しない記述や修正済み事項を投稿しないでください。
3. **既存 Issue との重複確認必須**: Open / Closed を含め既存 Issue を確認し、同一論点は新規起票せずコメントに統合してください。
4. **文献の実在確認必須**: 引用する論文・専門書・URL は実在と定理番号を確認し、査読前プレプリントの場合はその旨を明記してください。
5. **標準プロンプトの活用**: Gemini アプリの Task で監査を行う場合は [docs/REVIEW_PROMPTS.md](docs/REVIEW_PROMPTS.md) のテンプレートを使用してください。
