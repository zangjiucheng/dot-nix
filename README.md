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
\usepackage{notestyle-base}     % required first
\usepackage{notestyle-boxes}    % theorems, proofs, definitions
\usepackage{notestyle-math}     % math shortcuts
% + others: layout, sections, code, quotes, tikz, colors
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
