## 関連 Issue
<!-- 該当する Issue 番号を記載してください（マージ時に自動クローズされます） -->
Closes #

## 変更種別
- [ ] 数学的誤り・証明ギャップの修正（`type:math`）
- [ ] 原論文照合・参考文献の整備（`type:reference`）
- [ ] 教育的配慮・外部教材案内の改善（`type:pedagogy`）
- [ ] 記法統一・誤植・LaTeX/TikZ 組版修正（`type:latex-style`）
- [ ] ビルド・CI・運用基盤の整備（`chore`）

## 変更概要と影響範囲
- **変更ファイル**:
- **変更内容の要約**:
- **他章の相互参照・前後整合への影響**:（例：ラベル名の変更なし／第X章の参照を確認済み）

## チェックリスト
- [ ] 承認済み Issue（`status:approved`）の範囲に限定した**最小差分（Minimal Diff）**になっている
- [ ] `docs/STYLE_GUIDE.md` の用語・記法・環境規約に準拠している
- [ ] `python3 scripts/check_tex.py` がエラー 0 で通過した
- [ ] GitHub Actions（`Static Check & LuaLaTeX Build`）が成功し、未定義参照・未定義引用が 0 件である
- [ ] （TikZ 図・複雑な数式・表を変更した場合）生成 PDF の該当ページを目視確認した
