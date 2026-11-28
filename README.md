# icmdp-arxiv-paper

Paper: "Intent-Constrained MDPs: Compiling User-Specified Intent into
Planning-Aware Action Admissibility" (P. Kulkarni, B. Saini, S. Das).

- Original repository: https://github.com/pkul300381/icmdp-arxiv-paper
- Review branch: https://github.com/pkul300381/icmdp-arxiv-paper/tree/bss-paper-review
- Code and experiments: https://github.com/b630-s/intent-constrained-mdp

## Contents

| Path | What it is |
|---|---|
| `main.tex`, `references.bib` | The paper (IEEEtran journal format) |
| `figures/` | Figures included by `main.tex`, copied from the code repository's `figures/` |
| `updates_bss_v2.md` | Change log of the current revision, with the pending (TBD) list |

## Build the paper

    latexmk -pdf main.tex

TeX Live 2024 or later. If citations show as undefined, delete the stale
`main.aux` and `main.bbl` files first. For Overleaf, upload `main.tex`,
`references.bib`, and `figures/`.

## Reproduce the results

The simulation, parser study, and theory checks live in the code repository:

    git clone https://github.com/b630-s/intent-constrained-mdp
    cd intent-constrained-mdp
    pip install -r requirements.txt
    python run_all.py          # 12 to 20 minutes; rewrites results/ and figures/
    python check_theory.py     # checks the formal statements, about 1 minute

After a rerun, copy `figures/*.pdf` from the code repository into `figures/`
here. The paper cites the code revisions its numbers come from.
