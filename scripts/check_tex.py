#!/usr/bin/env python3
"""Static integrity and style linter for the Arithmetic Tensor Geometry textbook."""

from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def strip_comments(text: str) -> list[tuple[int, str]]:
    """Return (line_no, uncommented_line) pairs."""
    result: list[tuple[int, str]] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        # Remove unescaped % comments
        cleaned = re.sub(r"(?<!\\)%.*$", "", raw)
        result.append((lineno, cleaned))
    return result


def collect_tex_files() -> list[Path]:
    files: list[Path] = []
    for name in ("main.tex", "preamble.tex", "references.tex"):
        p = ROOT / name
        if p.exists():
            files.append(p)
    chapters = sorted((ROOT / "chapters").glob("*.tex"))
    files.extend(chapters)
    return files


def check_bib_keys() -> set[str]:
    keys: set[str] = set()
    ref_tex = ROOT / "references.tex"
    if ref_tex.exists():
        txt = ref_tex.read_text(encoding="utf-8")
        keys.update(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", txt))
    for bib in ROOT.glob("*.bib"):
        txt = bib.read_text(encoding="utf-8")
        keys.update(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", txt))
    return keys


def main() -> int:
    parser = argparse.ArgumentParser(description="Check LaTeX sources for structural and style issues.")
    parser.add_argument("--strict", action="store_true", help="Treat style warnings as errors.")
    parser.add_argument("--quiet-warnings", action="store_true", help="Suppress style warnings.")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    # 1. Check forbidden temporary / duplicate files
    for forbidden in ("main.synctex(busy)", "arithmetic_tensor_geometry_all.pdf", "arithmetic_tensor_geometry_all.tex"):
        if (ROOT / forbidden).exists():
            errors.append(f"[REPO] Forbidden legacy/temporary file exists: {forbidden}")

    tex_files = collect_tex_files()
    if not tex_files:
        errors.append("[REPO] No .tex files found.")
        return 1

    all_labels: list[tuple[str, str, int]] = []
    all_refs: list[tuple[str, str, int]] = []
    all_cites: list[tuple[str, str, int]] = []

    # Regexes for common LaTeX typos (missing subscript underscore etc.)
    typo_patterns = [
        (re.compile(r"\bZ\{n-1\}"), "Missing underscore in Z_{n-1}"),
        (re.compile(r"\bX\\bullet\b"), "Missing underscore in X_\\bullet"),
        (re.compile(r"-u\{n-1\}"), "Missing underscore in -u_{n-1}"),
    ]

    # Style / terminology warning patterns (from docs/STYLE_GUIDE.md)
    style_patterns = [
        (re.compile(r"擬連接"), "Terminology: use '準連接' (quasi-coherent) instead of '擬連接' (pseudo-coherent)"),
        (re.compile(r"商体\s*\$R/\\mathfrak"), "Terminology: avoid '商体' for residue field R/m; use '商環（体）' or '剰余体'"),
        (re.compile(r"アルティンモチーフ"), "Notation: unify to 'アルティン・モチーフ'"),
    ]

    for path in tex_files:
        rel = path.relative_to(ROOT).as_posix()
        raw_text = path.read_text(encoding="utf-8")

        # Merge conflict markers
        for lineno, raw_line in enumerate(raw_text.splitlines(), 1):
            if raw_line.startswith(("<<<<<<<", "=======", ">>>>>>>")):
                errors.append(f"[CONFLICT] {rel}:{lineno}: Git conflict marker found")

        lines = strip_comments(raw_text)

        # Environment balance check (skip preamble.tex where environments may be wrapped)
        if path.name != "preamble.tex":
            stack: list[tuple[str, int]] = []
            for lineno, line in lines:
                for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", line):
                    kind, env = m.group(1), m.group(2)
                    if kind == "begin":
                        stack.append((env, lineno))
                    else:
                        if not stack or stack[-1][0] != env:
                            expected = stack[-1][0] if stack else "<none>"
                            errors.append(f"[ENV] {rel}:{lineno}: \\end{{{env}}} does not match open \\begin{{{expected}}}")
                        else:
                            stack.pop()
            for env, lineno in stack:
                errors.append(f"[ENV] {rel}:{lineno}: Unclosed \\begin{{{env}}}")

        for lineno, line in lines:
            for m in re.finditer(r"\\label\{([^}]+)\}", line):
                all_labels.append((m.group(1), rel, lineno))
            for m in re.finditer(r"\\(?:ref|eqref|pageref|autoref|cref)\{([^}]+)\}", line):
                all_refs.append((m.group(1), rel, lineno))
            for m in re.finditer(r"\\cite(?:\[[^\]]*\])*\{([^}]+)\}", line):
                for key in m.group(1).split(","):
                    k = key.strip()
                    if k:
                        all_cites.append((k, rel, lineno))

            if path.parent.name == "chapters":
                for pat, msg in typo_patterns:
                    if pat.search(line):
                        warnings.append(f"[TYPO] {rel}:{lineno}: {msg}")
                for pat, msg in style_patterns:
                    # ch08 の発展コラムは擬連接複体（pseudo-coherent complex）そのものを扱う
                    if rel == "chapters/ch08.tex" and pat.pattern == "擬連接":
                        continue
                    if pat.search(line):
                        warnings.append(f"[STYLE] {rel}:{lineno}: {msg}")

    # 2. Duplicate labels
    label_counts = Counter(lab for lab, _, _ in all_labels)
    for lab, cnt in sorted(label_counts.items()):
        if cnt > 1:
            locs = [f"{r}:{l}" for x, r, l in all_labels if x == lab]
            errors.append(f"[LABEL] Duplicate label '{lab}' at {', '.join(locs)}")

    # 3. Undefined references
    label_set = set(label_counts.keys())
    for ref, rel, lineno in all_refs:
        if ref not in label_set:
            errors.append(f"[REF] {rel}:{lineno}: Undefined reference '{ref}'")

    # 4. Undefined citations
    bib_keys = check_bib_keys()
    for key, rel, lineno in all_cites:
        if key not in bib_keys:
            errors.append(f"[CITE] {rel}:{lineno}: Undefined citation key '{key}'")

    # Summary output
    print(f"Checked {len(tex_files)} .tex files | labels={len(label_set)}, refs={len(all_refs)}, cites={len(all_cites)}")
    if errors:
        print(f"\nERRORS ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
    if warnings and not args.quiet_warnings:
        print(f"\nWARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  - {w}")

    if errors or (args.strict and warnings):
        return 1
    print("\nOK: No blocking errors detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
