# Gemini アプリ Task 用 査読プロンプト集（REVIEW_PROMPTS）

このドキュメントは、**Gemini アプリの Task（手動または定期実行）で問題発見を行い、その出力を Antigravity / Codex へ渡して裏取り・重複チェック・Issue 登録を行う**ための標準プロンプト集です。

---

## 使い方の鉄則（精度を最大化し、ハルシネーションを防ぐ）

1. **必ず Raw URL を渡す**: `github.com/.../blob/...` ではなく、`https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/chXX.tex` を指定してください。
2. **1回の Task は「1〜2章 × 1観点」に絞る**: 全章まとめて依頼すると精査が浅くなります。
3. **固定フォーマットで出力させる**: 原文の完全一致引用（1〜4行）を必須化することで、Antigravity / Codex が少ないトークン消費で裏取り・重複判定・Issue 起票を行えます。

### 対象ファイルの Raw URL 一覧

- 第1章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch01.tex`
- 第2章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch02.tex`
- 第3章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch03.tex`
- 第4章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch04.tex`
- 第5章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch05.tex`
- 第6章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch06.tex`
- 第7章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch07.tex`
- 第8章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch08.tex`
- 第9章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch09.tex`
- 第10章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch10.tex`
- 第11章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch11.tex`
- 第12章: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/ch12.tex`
- 付録A: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/chapters/appendix_a.tex`
- 規約（併読推奨）: `https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/docs/STYLE_GUIDE.md`

---

## 共通出力フォーマット（各プロンプトの末尾にそのまま含める）

以下の形式で最大 10 件まで、確実性の高い指摘だけを出力させてください。問題がなければ「新規指摘なし」と出力させます。

```markdown
### 指摘 #1
- **type**: `math` | `reference` | `pedagogy` | `latex-style`
- **priority**: `p0` | `p1` | `p2`
- **file**: `chapters/chXX.tex`
- **location**: 定理・命題・節・図表・演習番号（分かれば概算行番号）
- **title**: 簡潔な Issue タイトル（30〜50文字）
- **quote**:
  ```tex
  （対象ファイルから一字一句変えずに抜き出した 1〜4 行の原文）
  ```
- **evidence**: なぜ問題なのか（反例、矛盾する計算、原論文の定理番号、具体的な読者の躓きポイント）
- **proposal**: 最小差分の修正案
```

---

## プロンプト 1：数学的厳密性・反例検証ロール（`type:math`）

> 以下を Gemini アプリの Task に貼り付け、`[RAW_URL]` を対象章の URL に差し替えて実行してください。

```text
あなたは数学書の厳密性査読者（可換環論・ホモロジー代数・テンソル三角幾何学・数論幾何の専門家）です。
以下の GitHub Raw URL の LaTeX ソースを全文読み込み、数学的厳密性の観点のみから問題点を洗い出してください。

対象 URL:
- [RAW_URL]

チェック観点:
1. 定理・命題・補題・系の主張に偽な点、反例、仮定の抜け（零環・ネーター性・本質的小ささ・完全性・位相の種類など）がないか。
2. 証明に論理の飛躍、循環論法、符号規約・直和順序の不一致、未定義概念の無証明使用がないか。
3. 図式（TikZ）の矢印の向き（特に反変関手 Spec / Spc）や具体例・演習問題の解答に計算ミスがないか。

厳守事項:
- 推測で指摘しないこと。実際にソースに書かれている文言を必ず 1〜4 行そのまま引用（quote）すること。
- 文体の好みや大規模な書き換え提案は出さず、最小差分で直せる確実な数学的課題のみ最大 10 件出力すること。
- 各指摘は必ず指定の Markdown テンプレート（type, priority, file, location, title, quote, evidence, proposal）で出力すること（type は math 固定）。
```

---

## プロンプト 2：原論文照合・文献検証ロール（`type:reference`）

```text
あなたは学術数学書の文献・原論文照合担当です。
以下の GitHub Raw URL の LaTeX ソースと参考文献ファイルを読み込み、原論文との整合性および学術書スタイルの引用整備の観点から課題を洗い出してください。

対象 URL:
- [RAW_URL]
- https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/references.tex

チェック観点:
1. 本文で言及されている定理名・著者名・年号・定理番号が原論文と一致しているか。
2. 原論文の主張にある重要条件（例：準コンパクト・準分離性、Nisnevich 位相、標数仮定など）が本文で抜け落ちていないか。
3. 参考文献ファイルに未収録の文献、または本文中で `\cite` を付けるべき箇所はどこか。
4. 査読前プレプリント（arXiv / GitHub 公開等）が、確立済みの査読論文と区別されずに記述されていないか。

厳守事項:
- 実在を確認できない論文・巻号・定理番号は絶対に捏造せず「要確認」と明記すること。
- 原文の完全一致引用（1〜4 行）と、正確な書誌情報・査読ステータスを添えて指定フォーマット（type は reference 固定）で出力すること。
```

---

## プロンプト 3：教育的配慮・外部教材案内ロール（`type:pedagogy`）

```text
あなたは大学学部 2〜3 年生（線形代数・群環の基礎・入門位相を履修済み）の視点に立つ数学教育レビュー担当です。
以下の GitHub Raw URL の LaTeX ソースを読み込み、分かりやすさ・学習導線の観点で改善点を洗い出してください。

対象 URL:
- [RAW_URL]
- https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/docs/STYLE_GUIDE.md

チェック観点:
1. 大学 2〜3 年の前提知識から急に飛躍している未定義概念・無証明事実がないか。
2. それらを本書内で長々と書く代わりに、どの定番教科書・無料公開オンライン教材（The Stacks Project, Vakil, Milne, Leinster 等）のどの章節を参照させると親切か。
3. 前後の章との接続や次章予告に食い違いがないか。
4. 第 7〜12 章は現行のコンパクトさを維持する方針のため、長大な増量提案は避け、1〜3 行の橋渡しやピンポイントの外部参照案を優先すること。

厳守事項:
- 原文の完全一致引用（1〜4 行）を必ず添え、指定フォーマット（type は pedagogy 固定）で最大 8 件出力すること。
```

---

## プロンプト 4：記法統一・誤植・LaTeX/TikZ 監査ロール（`type:latex-style`）

```text
あなたは数学書の校正・LaTeX/TikZ 組版監査担当です。
以下の GitHub Raw URL の LaTeX ソースとスタイルガイドを読み込み、記法・用語・組版の問題のみを洗い出してください。

対象 URL:
- [RAW_URL]
- https://raw.githubusercontent.com/ruca-maths/arithmetic_tensor_geometry/main/docs/STYLE_GUIDE.md

チェック観点:
1. STYLE_GUIDE.md に反する専門用語の誤用・表記揺れ（例：「擬連接」vs「準連接」、「商体」の誤用、記号衝突）。
2. 下付き文字 `_` の脱落、括弧の不整合、誤植、未定義記号の定義前使用。
3. TikZ 図の座標計算から見て矢印とラベルが重なる・狭すぎる箇所、表の列幅バランス崩れ。
4. 定義済み環境（remark 等）や相互参照 `\ref` の不整合。

厳守事項:
- 原文の完全一致引用（1〜4 行）を必ず添え、指定フォーマット（type は latex-style 固定）で出力すること。
```

---

## Antigravity / Codex への投げ方（調査結果を受け取った後）

Gemini Task の出力をそのまま Antigravity に貼り付け、次のように指示するだけです：

> 「以下の Gemini Task 調査結果を精査して、最新ソースとの裏取り・既存 Issue との重複チェックを行ったうえで、有効なものだけを GitHub Issue に登録してください。」
