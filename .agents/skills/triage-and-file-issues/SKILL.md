---
name: triage-and-file-issues
description: >-
  Use this skill when the user provides review findings from Gemini App Tasks or external reviewers
  and asks to verify them against the latest LaTeX sources, deduplicate against existing GitHub issues,
  and file valid items as structured GitHub issues.
---

# 査読結果の裏取り・重複チェック・Issue 登録手順

Gemini アプリの Task 等から渡された調査結果をそのまま登録せず、**3段フィルタ（裏取り → 重複判定 → 構造化登録）**を通して高品質な GitHub Issue のみを起票する。

## 手順

### 1. 最新のローカル状態を同期（読み取り専用）
- `git fetch origin main` を実行し、最新の `origin/main` とローカル作業コピーに差分がないか確認する（必要なら `main` を最新化）。
- 既存 Issue を Open / Closed すべて取得して把握する：
  ```bash
  gh issue list --state all --limit 200 --json number,state,title,labels,body
  ```

### 2. フィルタ①：最新ソースとの裏取り（誤検知の除外）
渡された各指摘について、該当ファイル（例：`chapters/ch08.tex`）を直接読み、以下を検証する：
1. **原文一致**: `quote` に書かれた記述が最新ソースに実在するか（すでに修正済みでないか）。
2. **数学的・技術的妥当性**: 反例・論理ギャップ・用語誤用・TikZ 座標の問題が本当に成立しているか（AI の誤読やハルシネーションでないか）。
3. **方針整合性**: `docs/STYLE_GUIDE.md` に照らして妥当か（例：第7〜12章のコンパクト維持方針に反する過剰な増量提案でないか）。
4. **文献実在性**（`type:reference` の場合）: 論文題名・著者・年・定理番号に疑義がないか。未確認のものは「要確認」と明記する。

### 3. フィルタ②：既存 Issue との重複判定
- 同一ファイル・同一箇所・同一論点の既存 Issue があるか照合する：
  - **完全に重複（Open または解決済み Closed）**: 新規登録せずスキップ（報告サマリーに理由を記載）。
  - **関連する Open Issue があり、新しい根拠・補足になる**: 新規起票せず `gh issue comment <番号>` で補足コメントを追記。
  - **独立した新規課題**: 次のステップで新規登録。

### 4. フィルタ③：構造化 Issue 登録
通過した各指摘について、`.github/ISSUE_TEMPLATE/` の対応するフォーム構成（見出し構造）に沿った本文を作成し、`gh issue create` で登録する。

付与すべきラベル（必ず複数組み合わせる）：
- ステータス（必須）: `status:triage`（**決して自分で `status:approved` を付けないこと**）
- 種別（必須）: `type:math` / `type:reference` / `type:pedagogy` / `type:latex-style`
- 優先度（必須）: `priority:p0` / `priority:p1` / `priority:p2`
- 対象章（必須）: `chapter:ch01` 〜 `chapter:ch12` / `chapter:appendix-a` / `chapter:global`

コマンド例：
```bash
gh issue create \
  --title "[Math] ch08 図8.2 の Spec 矢印方向と Z_(p)/Z_p の混同を修正" \
  --label "status:triage,type:math,priority:p0,chapter:ch08" \
  --body-file /tmp/issue_body.md
```
※ 一時ファイル `/tmp/issue_body.md` を作った場合は登録完了後に必ず削除する。

### 5. オーナーへのサマリー報告
最後に以下の表形式で結果を報告する：
- **新規登録**（Issue 番号・タイトル・優先度・対象箇所）
- **既存 Issue へ追記**（Issue 番号・追記内容）
- **重複スキップ**（該当する既存 Issue 番号）
- **裏取りで除外（誤検知・修正済み等）**（除外理由を1行で明記）
