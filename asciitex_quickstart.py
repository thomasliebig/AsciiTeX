from asciitex import TexLikeMonospaceCompiler

source = r"""
\label{sec:quickstart}
\section{Quick start}
\begin{equation}
a^2 + b^2 = c^2
\end{equation}
See section \ref{sec:quickstart}.
""".strip()

rendered = TexLikeMonospaceCompiler().compile(
    source,
    canvas_width=17,
    canvas_height=None,
    margin_left=0,
    margin_top=0,
    margin_right=0,
    margin_bottom=0,
    line_gap=0,
)

print("\n".join(line.rstrip() for line in rendered.splitlines()).rstrip())
