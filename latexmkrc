# TeX Live 2025/2026 (LuaLaTeX + upmendex) 用設定
$lualatex = 'lualatex %O -synctex=1 -interaction=nonstopmode %S';
$pdf_mode = 4;
$makeindex = 'upmendex %O -s index.ist -o %D %S';
$max_repeat = 5;
