# UW NoteStyle

My LaTeX styles for University of Waterloo (3A term, v2). Two different style systems available.

## Usage

**Assignment style (single package):**
```latex
\usepackage{assignmentstyle}    % or [nogeometry] to skip geometry
```

**Note style (modular system):**
```latex
\usepackage{notestyle-all}      % load all modules, or [nolayout] to skip geometry
```

**Pick note style components:**
```latex
\usepackage{notestyle-base}     % shared dependencies; no page styling
\usepackage{notestyle-boxes}    % theorems, proofs, definitions
\usepackage{notestyle-math}     % math shortcuts
% + others: layout, typography, title, toc, header, links,
% sections, code, quotes, tikz, colors, extras
```

Math operators in `notestyle-math` (also loaded by `notestyle-all`):
```latex
\Lev(f, \alpha)   % level set
\Cov(X, Y)        % covariance
\diag(\lambda)    % diagonal matrix, rendered as Diag
```
These commands use upright lettering and mathematical operator spacing.

Use `$\S^n$` for the blackboard-bold symmetric-matrix set. In text mode,
`\S` retains the section symbol; `\textsection` is also available explicitly.

Auction notation in `notestyle-math`:
```latex
$\highestbid = \max_i b_i$  % crossed b: a stroke through the upright stem
```
`\highestbid` takes no argument and works in text and math mode.
It uses the TIPA crossed-b glyph; the module loads `tipa` automatically.

## Install

```sh
bash install.sh                # install to local texmf
bash install.sh --uninstall    # remove
bash install.sh --help         # more options
```

## Layout and compatibility

`notestyle-all` keeps the complete convenience dependency set and chapter-style
headings. Individual modules load their own required dependencies. The base
module no longer changes the title, TOC, headers, spacing, or graphics path;
users previously loading only base should explicitly add those modules.

```latex
\usepackage[compact]{notestyle-all} % continuous sections, tighter spacing
% Options can be combined: [compact,coreonly,nolayout]
```

`nolayout` skips page geometry only. `notestyle-layout` uses geometry to preserve
the previous text block and offsets on the document's chosen paper size.
`notestyle-typography` enables microtype and controls line/paragraph spacing.
Use `\microtypesetup{activate=false}` after loading to disable microtypography.
`notestyle-extras` contains the legacy algorithm, units, diagram and table helpers.
Assignment style and note style are separate systems; choose one per document.

## Boxes and mathematics

```latex
\thm{Optional title}{The theorem statement.} % automatically numbered
\thm{}{A theorem without a title.}
\eg{The example body.}                      % one argument
\pf{Proof text, with the QED on the final line.}
\defn[Optional title]{The definition.}
```

`coreonly` omits examples, proofs, notes, corollaries, recalls, formulas, tips,
and exercises, including their corresponding box environments. Hidden bodies
are not executed. Verbatim material belongs in visible listing environments;
the body-capturing box commands/environments do not support verbatim content.
`\seq{...}`, `\limxa`, `\ninf`, and `\curly{...}` work in text and math mode.

`notestyle-title` preserves included-subfile title suppression using a hook in
the subfiles inclusion handler, without replacing `\subfile` or `\subfileinclude`. New subfiles may
use `\notestylesubtitle` instead of `\maketitle`; this uses the official
`\ifSubfilesClassLoaded` conditional to show a title only in standalone builds.

## Development checks

```sh
python3 tests/check.py
```

Requires `pdflatex`, `pdftotext`, and the package dependencies from TeX Live.
The runner compiles twice in a temporary directory, checks PDF text, references,
page breaks and package isolation, and exercises install/update/uninstall in an
isolated temporary TEXMF tree. It prints the artifact directory for visual review.
Render demo and compact PDFs with `pdftoppm` when changing visual styling.

Installation always copies the checked-out `.sty` files beside `install.sh`, even
when invoked from another directory. Old ZIP archives no longer override source.
`--dry-run` prints commands without changing the target tree.
