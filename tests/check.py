#!/usr/bin/env python3
"""Compile regression fixtures twice and assert PDF text and package behavior.
Requires pdflatex, pdftotext; writes only to a temporary directory.
"""
from pathlib import Path
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(tempfile.mkdtemp(prefix="notestyle-tests-"))
ENV = dict(os.environ, TEXINPUTS=str(ROOT) + os.pathsep + os.environ.get("TEXINPUTS", ""))

def compile_doc(name, source):
    (OUT / (name + ".tex")).write_text(source)
    for _ in range(2):
        result = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                                 name + ".tex"], cwd=OUT, env=ENV, capture_output=True, text=True)
        assert result.returncode == 0, name + "\n" + result.stdout[-3500:]
    log = (OUT / (name + ".log")).read_text()
    for bad in ("undefined references", "multiply defined", "destination with the same identifier",
                "Overfull", "Underfull", "Package fancyhdr Warning", "Token not allowed in a PDF string"):
        assert bad not in log, name + ": " + bad
    return subprocess.check_output(["pdftotext", name + ".pdf", "-"], cwd=OUT, text=True)

def doc(body, options="", package="notestyle-all", preamble=""):
    return (r"\documentclass{article}\usepackage[" + options + "]{" + package + "}" +
            preamble + "\n" + r"\begin{document}" + "\n" + body + "\n" + r"\end{document}")

text = compile_doc("math", doc(r"Text: \seq{x_n}, \limxa, \ninf, \curly{A}.\par "
    r"$\seq{x_n},\limxa,\ninf,\curly{A},\norm{x},\Cov(X,Y),\highestbid$", package="notestyle-math"))
text = compile_doc("core", doc(r"\thm{}{KEEP}\pf{HIDDEN}\eg{HIDDEN}"
    + "".join(r"\begin{" + n + "}" + ("{title}" if n == "corbox" else "") +
              r"HIDDEN \begin{equation}x=1\end{equation}\end{" + n + "}"
              for n in ("pfbox", "egbox", "notebox", "corbox", "recbox", "formulabox", "tipbox", "exercisebox")), "coreonly"))
assert "HIDDEN" not in text and "KEEP" in text
text = compile_doc("thanks", doc(r"\maketitle Body", preamble=r"\title{Title}\author{Author\thanks{UNIQUE THANKS}}"))
assert text.count("UNIQUE THANKS") == 1
for opt, name in (("", "demo"), ("compact", "compact"), ("nolayout", "nolayout")):
    source = (ROOT / "demo.tex").read_text().replace(r"\usepackage{notestyle-all}", r"\usepackage[" + opt + "]{notestyle-all}")
    text = compile_doc(name, source.replace(r"\newpage", ""))
    assert "Theorem 1.1 1" not in text and "This is an example box." in text
    if name == "compact":
        assert text.count("\f") < (OUT / "demo.txt").read_text().count("\f")
    (OUT / (name + ".txt")).write_text(text)
compile_doc("assignment", doc(r"$\R\quad \begin{amatrix}1&2&3&4\end{amatrix}$", package="assignmentstyle"))
compile_doc("base", doc("Minimal", package="notestyle-base", preamble=r"\makeatletter\@ifpackageloaded{tikz}{\errmessage{Base loads TikZ}}{}\@ifpackageloaded{hyperref}{\errmessage{Base loads hyperref}}{}\makeatother"))
# Parent and independent children, including subfileinclude.
(OUT / "child.tex").write_text(r"\documentclass[main.tex]{subfiles}\title{CHILD TITLE}\author{Child}\begin{document}\maketitle CHILD BODY\end{document}")
main = doc(r"\maketitle\tableofcontents\section{References}\thm{}{\label{thm:one}One}See \ref{thm:one}.\subfile{child}\subfileinclude{child}", preamble=r"\title{MAIN TITLE}\author{Parent}")
text = compile_doc("main", main)
assert "MAIN TITLE" in text and "CHILD TITLE" not in text and text.count("CHILD BODY") == 2
text = compile_doc("child", (OUT / "child.tex").read_text())
assert "CHILD TITLE" in text and "CHILD BODY" in text
# A long box must split while preserving content and references.
text = compile_doc("breakable", doc(r"\section{Long}\thm{}{\label{long}START " +
    (r"Paragraph with mathematical content $x^2+y^2=z^2$.\par " * 65) + r"END}See \ref{long}."))
assert "START" in text and "END" in text and text.count("\f") > 1
# Install from an unrelated working directory into a path containing shell metacharacters.
prefix = OUT / 'tex mf $literal `literal`'
installer = ["bash", str(ROOT / "install.sh"), "--prefix", str(prefix)]
subprocess.run(installer + ["--dry-run"], cwd=OUT, check=True, capture_output=True)
assert not prefix.exists()
subprocess.run(installer, cwd=OUT, check=True, capture_output=True)
assert len(list((prefix / "tex/latex/notestyle").glob("*.sty"))) == len(list(ROOT.glob("*.sty")))
subprocess.run(installer + ["--update"], cwd=OUT, check=True, capture_output=True)
subprocess.run(installer + ["--uninstall"], cwd=OUT, check=True, capture_output=True)
assert not (prefix / "tex/latex/notestyle").exists()
print("PASS: math, coreonly, thanks, demo/compact/nolayout, assignment, minimal base, subfiles, references, page breaks, installer")
print("Artifacts:", OUT)
