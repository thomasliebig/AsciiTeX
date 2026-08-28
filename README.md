# AsciiTeX — TeX-like typesetting for terminal and plain-text documents

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)

AsciiTeX is a small Python compiler that turns TeX-like source into polished, fixed-width Unicode documents. It is designed for technical notes, CLI output, README examples, test fixtures, teaching material, and any document that must remain readable without HTML, PDF, or a GUI.

Unlike an ASCII-art generator, AsciiTeX provides document structure: sections, equations, figures, diagrams, tables, bibliography entries, automatic numbering, labels, and cross-references.

## Why AsciiTeX?

- **Text-first:** source and output are easy to inspect, search, version, and diff.
- **Technical-document features:** equations, references, figures, diagrams, tables, and bibliographies.
- **Unicode output:** expressive monospaced layouts without a browser or document viewer.
- **Extensible Python design:** register only the features you need.
- **Useful in automation:** generate deterministic documentation for terminals, logs, snapshots, and CI artifacts.

## Quick start

Clone the repository and run the standalone Python example:

```bash
git clone https://github.com/thomasliebig/AsciiTeX.git
cd AsciiTeX
python asciitex_quickstart.py
```

Expected output:

```text
1 QUICK START
─────────────
┌───────────────┐
│a^2 + b^2 = c^2│
└───────────────┘
See section 1.
```

The example uses a fixed 17-column canvas and trims only trailing whitespace from rendered lines, making the displayed output deterministic.

For the full notebook demo, run:

```bash
jupyter notebook asciitex_readme_demo.ipynb
```

The compiler and extensions are plain Python modules, so they can also be imported directly into another Python project.

## When to use AsciiTeX

| Need | Best fit |
| --- | --- |
| Searchable, diff-friendly technical documents for terminals or repositories | **AsciiTeX** |
| Browser-based live editing and preview | [AsciiTeX Studio](https://github.com/thomasliebig/asciitexstudio) |
| Print-quality PDF publishing | LaTeX |
| Lightweight prose with simple formatting | Markdown |
| Decorative banners or logos only | An ASCII-art generator |

AsciiTeX is deliberately optimized for structured monospaced output. It is not a LaTeX-to-PDF replacement and it is more than a text-art generator.

## Example output

<details>
<summary>Open the complete AsciiTeX-generated document</summary>

```text
                        AsciiTeX — TeX-like documents for monospaced output                         
                                                                                                    
                                                                                                    
                                                                                                    
                     Typesetting monospaced documents in python using AsciiTeX                      
                     ═════════════════════════════════════════════════════════                      
                                                                                                    
  ╭──────────────────────────────────────────────────────────────────────────────────────────────╮  
  │ AsciiTeX  is  a small TeX-like compiler for plain-text layouts. It is useful when a document │  
  │ should  stay  readable as source, render cleanly in a terminal, and still support structure, │  
  │ references, equations, diagrams, and bibliography entries.                                   │  
  ╰──────────────────────────────────────────────────────────────────────────────────────────────╯  
                                                                                                    
  ────────────────────────────────────────────────────────────────────────────────────────────────  
                                                                                                    
  1 WHAT ASCIITEX IS                                                                                
  ──────────────────                                                                                
  AsciiTeX  turns structured source into a monospaced document. The syntax is intentionally famil-  
  iar to anyone who has seen TeX-like markup.                                                       
                                                                                                    
  A typical workflow is simple.                                                                     
                                                                                                    
  1. Write a source string or text file.                                                            
                                                                                                    
  2. Register the extensions you need.                                                              
                                                                                                    
  3. Compile the document to fixed-width output.                                                    
                                                                                                    
  This  document itself demonstrates sections, references, display equations, a generated diagram,  
  an included image, a two-column block, and a bibliography. See Section 2, Equation 1, Diagram 1,  
  and Figure 1.                                                                                     
                                                                                                    
  2 CORE IDEAS                                                                                      
  ────────────                                                                                      
  AsciiTeX focuses on text-first technical documents.                                               
                                                                                                    
  • readable source                                                                                 
                                                                                                    
  • monospaced rendering                                                                            
                                                                                                    
  • automatic numbering for sections, figures, diagrams, and equations                              
                                                                                                    
  • labels and cross references                                                                     
                                                                                                    
  • layout helpers for quotes, lists, rules, headers, and footers                                   
                                                                                                    
  • optional extensions for math, diagrams, and richer layout blocks                                
                                                                                                    
  A  simple paragraph scoring function can be used to explain why line breaking is a natural exam-  
  ple for AsciiTeX.                                                                                 
                                                                                                    
                                                                                                    
         m                                                                                          
   C =   ∑   pᵢ                                                                                     
       i = 1                                                                                  (1)   
                                                                                                    
                                                                                                    
  Equation  1  is intentionally simple. The point here is not a full typesetting theory but a com-  
  pact demonstration of numbered display equations.                                                 
                                                                                                    
  ┌────────────────────────────────────────────────────────────────────────────────────────────────┐
  │                                      Compilation pipeline                                      │
  │         • pipeline                                                                             │
  │                                                                                                │
  │     4.5 ┼───────────────────────────────────────────────────────────────────••••••••••••••───┐ │
  │     3.5 ┼┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄•••••••••••••••••••┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄│ │
  │progress ├┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄••••••••••••┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄│ │
  │     1.2 ┼┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄••••••••••••••••••••┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄┄┄┄┄┄┄┄┄┄┆┄┄┄│ │
  │     0.1 ┼───•••••••••••••┴────────────┴───────────┴────────────┴────────────┴────────────┴───┼ │
  │         -0.50           0.5           1          1.5           2           2.5           33.5  │
  │                                                 stage                                          │
  │                                                                                                │
  │                                                                                                │
  │Compilation pipeline                                                                            │
  └────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                                                                    
  Diagram 1 summarizes the high-level idea: structured source goes through parsing, numbering, and  
  layout before plain-text output is produced.                                                      
                                                                                                    
  3 INCLUDED ASSET                                                                                  
  ────────────────                                                                                  
  AsciiTeX also supports an image inclusion command.                                                
                                                                                                    
  ┌────────────────────────────────────────────────────────────────────────────────────────────────┐
  │                                                                                                │
  │                   -.                                                                           │
  │      :+=.      -=+@*=.    .=++++-    .-==.      .-==.    .----------.  -+=++++-  :+:    :+:    │
  │     .%#@#    :%*-*@--.   +%+-::-=  .**=%@:    .**=%@.    .----%%----.  ::::::::  .*@+  =@*.    │
  │     #% -@=   -@#-##     +@-         .  *@.     .  *@.         ##        ......     -%**%-      │
  │    +@:  *@:   .-*@##+.  #@             #@:        #@.         ##       .++++++.     =@@=       │
  │   -@=    %%.    :@..%@. +@=            *@.        *@.         ##                  .*@--@*.     │
  │  .@#     :@# -+=#@=+#=   =%*+===+   =++%@*++   =++%@++=       %#       -======-  -%#.  :#%-    │
  │  .:.      :- .:-@*-:       :----:   ----:---   ----:---       ::       :------:  -:      :-    │
  │                 -.                                                                             │
  │                                                                                                │
  │Figure 1: image.png                                                                             │
  └────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                                                                    
  4 TWO-COLUMN BLOCK                                                                                
  ──────────────────                                                                                
  4.1 Why it is useful                              4.4 Related work                                
  AsciiTeX  is  a good fit for repositories that    Classic references for line breaking and docu-  
  want examples which are: easy to diff, easy to    ment preparation include [1], [2], and [3].     
  inspect  in  raw form, and easy to render in a                                                    
  terminal.                                         5 BIBLIOGRAPHY                                  
                                                    ──────────────                                  
  • no binary document format                       The  bibliography  below is loaded from an ex-  
                                                    ternal file.                                    
  • source stays compact                                                                            
                                                    REFERENCES                                      
  • generated output stays text-based               ──────────                                      
                                                    [1]  Knuth,  D.  E. and Plass, M. F.. Breaking  
  4.2 Typical use cases                             Paragraphs  into Lines. Software: Practice and  
  Typical use cases include tutorials, technical    Experience. 11. pp. 1119--1184. 1981.           
  notes, CLI demos, test fixtures, and reference                                                    
  documents  that should remain readable without    [2] Lamport, L.. LaTeX: A Document Preparation  
  a GUI.                                            System. Addison-Wesley. 1994.                   
                                                                                                    
  4.3 A tiny source fragment                        [3] Bringhurst, R.. The Elements of Typograph-  
                                                    ic Style. Hartley and Marks. 2004.              
    \section{Example}                                                                               
    A small paragraph.                              6 LICENSE                                       
                                                    ─────────                                       
    \begin{equation}                                Asciitex is released under the MIT License.     
      a^2 + b^2 = c^2                                                                               
    \end{equation}                                                                                  
                                                                                                    
                                        README-style demo
```

</details>

## Related project

Prefer an editor with live preview? [AsciiTeX Studio](https://github.com/thomasliebig/asciitexstudio) runs the compiler locally in the browser with Monaco, Vue, Pyodide, project files, and an installable PWA.

## License

AsciiTeX is available under the [MIT License](LICENSE).

## Contributing

Questions, bug reports, examples, and focused pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for useful contribution ideas and a lightweight development workflow.

