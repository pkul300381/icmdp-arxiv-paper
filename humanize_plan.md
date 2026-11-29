# Humanizing pass

Baseline: `main.tex` at tag `backup-2026-11-29` (commit 4ea909e).

The paper is split into three continuous blocks, one per author. Each block is
rewritten separately by two models. A model works on exactly one of
Sections 1-3 and also follows Section 4.

Output file: copy `main.tex` to `main_<author>_<model>.tex`, where `<author>` is
the name in your section heading in lower case and `<model>` is a short name of
the model doing the work (for example `main_parag_modelname.tex`). Edit only
that copy. Do not edit `main.tex`.

---

## Section 1 - Parag (Codex: 6.2 sol M)

Block: from `\begin{abstract}` up to, not including,
`\section{Intent-Constrained Markov Decision Processes}`. This covers the
abstract, the keywords, I Introduction, and II Background and Related Work
(Related Work, the two positioning tables, Preliminaries). About 2400 words.

How to rewrite this block:
- The introduction should read as the authors' own motivation: a concrete
  operational problem first, then what is missing in current practice, then
  what the paper does. Keep the list of contributions, their order, and what
  each one claims.
- The abstract must stay at or under 200 words and keep every result it
  states, with the same numbers.
- In related work, each paragraph should make one point about how the cited
  work relates to this paper. Keep every citation and what is said about it;
  do not strengthen or weaken a comparison.
- Table cells may be tightened in wording but must keep their meaning.

Do not change in this block: the keywords, the Preliminaries notation, any
`\cite`, and the claims of novelty (do not make them stronger or weaker).

---

## Section 2 - Baljeet ( Claude Sonnet 5.5 M)

Block: from `\section{Intent-Constrained Markov Decision Processes}` up to, not
including, `\section{Evaluation}`. This covers III ICMDP (model, feasibility,
optimality, solution methods), IV Language-to-Admissibility Compilation and
Enforcement (lifecycle with Fig. 1 and Algorithms 1-2, structured intent,
static analysis, validation, state uncertainty), V Why Compile Intent into the
Planner (penalties, zero-budget CMDP, runtime-only enforcement), and VI
Versioned Intent Updates. About 8100 words.

How to rewrite this block:
- This is the technical core. The text around each formal statement should
  say, in plain words, what the result means and why it matters, without
  restating the statement itself.
- Introduce each definition with one sentence on why it is needed before
  giving it, where that sentence is missing.
- Where a passage is dense, a short concrete example from the warehouse
  setting already used in the paper may replace abstract wording; do not
  introduce a new example scenario.
- Keep the forward references between sections (to theorems, algorithms, and
  experiments) and their meaning.
- Figure and algorithm captions may be reworded; algorithm bodies may not.

Do not change in this block: definitions, assumptions (A1-A5), theorem,
proposition, and remark statements, proofs, display equations, algorithm
bodies, the grammar and semantics of the rule language, and table contents.

---

## Section 3 - Subhabrata (Codex: Astra 6.2 M)

Block: from `\section{Evaluation}` up to, not including, `\end{document}`.
This covers VII Evaluation (simulated warehouse, methods and metrics, all
results, the parser study), VIII Discussion (what the results show, threats to
validity, limitations), and IX Conclusion. About 4100 words.

How to rewrite this block:
- Each result paragraph should say what was measured, what was found, and what
  it shows, in that order, and point to the same table or figure as now.
- Report every number exactly as it is now, with the same units and precision.
- The discussion should read as the authors' own assessment. Threats and
  limitations must stay as candid as they are; do not soften them.
- The conclusion should restate the contributions and results without adding
  new claims.
- Figure and table captions may be reworded; table contents may not.

Do not change in this block: any number, table contents, the experiment
settings, the names of experiments and scenarios, and the bibliography
commands at the end.

---

## Section 4 - Rules for every model

What humanizing means here: the text should read as if the three authors wrote
it themselves, carefully and plainly. It does not mean making it casual,
adding personality, or changing what it says.

How:
1. Use plain, direct sentences. State what something is or does.
2. Vary sentence length; a short sentence after a long one helps.
3. Split long chains of clauses joined by semicolons into separate sentences
   or a list.
4. Use "not X but Y" or "rather than" contrasts only where the reader would
   otherwise likely misread; otherwise just state Y.
5. Prefer active voice and "we" where the authors did something.
6. Cut words that carry no meaning; keep words that carry precision.
7. Read each paragraph as a whole; it should have one point, stated early.

Do not:
1. Edit anything outside your block. Everything outside it must stay
   byte-identical to `main.tex`.
2. Change math (inline or display), numbers, `\label`, `\ref`, `\eqref`,
   `\cite`, macros, or environment structure.
3. Add or remove figures, tables, citations, results, claims, or hedges.
4. Replace these terms with synonyms: ICMDP, availability set, compiled rule,
   rule version, admissible set, forward-feasible, runtime gate, hold,
   activation, critical penalty, greedy runtime repair, static checks.
5. Use filler or promotional words: "moreover", "furthermore", "notably",
   "crucially", "importantly", "seamless", "leverage", "novel", "delve",
   "robust" outside its technical meaning.
6. Use em dashes as a sentence connector; use a full stop or a comma.
7. Change the length of the block by more than about 5%.

Finish:
1. The file must still compile with `latexmk -pdf`.
2. Report a short list of the paragraphs you changed and anything you were
   unsure about.
3. Do not commit.

---

## After the models finish

Bring the output files back for the merge review: choice or merge between the
two models for each block, comparison with the baseline (math, numbers,
labels, references, citations, terms, text outside the block), build, page
count, then one full read for consistent voice across the two seams.
