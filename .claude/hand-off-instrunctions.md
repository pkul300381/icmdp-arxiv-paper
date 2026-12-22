# ICMDP paper: hand-off note (2026-12-22)

Read this first in a new session. It covers the paper repo only. The code repo is never touched in the same session.

## State of the paper repo

Branch `review-2026-12-21-step1`, created from `three-way-collab-dec-2026` (cac633f). Local commits, each authored as Parag with the Co-Authored-By and Claude-Session trailers:

| Step | Commit | What changed |
|---|---|---|
| 1 | e80495f | Tie-breaking rule of the runtime gate stated (Sec V-C and the Sec VII baselines) |
| 2a | 7b5dc1d | 15 verified entries added to `references.bib` (47 to 62) |
| 2b | 991e3d3 | Claim about the compared systems bounded in the Introduction and Conclusion |
| 3 | 529708b | Positioning paragraph reworded: preemptive and post-posed shielding, zero-budget CMDP, probability-one, $\gamma=0$ sleeping-bandit remark |
| 4 | ae9414c | Table I rows for Corsi, AgentSpec, ShieldAgent; two related-work sentences; "nine" became "twelve" |

Change-log items 64 to 69 record these. Parag pushes himself; as of the last check only ae9414c was unpushed.


## Open items

1. **Page budget (next).** Parag wants the paper under 20 pages eventually. My scratch build (TeX Live 2023) went from 20 to 21 pages over Steps 3 and 4; his own build showed 19 earlier. No cuts chosen yet; show each as a diff.
2. **Cite-only additions from the Figures 2 to 5 comparison:** `zhang2022p3o` (Fig. 2), `alshiekh2018shielding` and `brorholt2023hybrid` (Fig. 3), Corsi (Fig. 4), and a new Scarbro et al. entry, arXiv:2506.17275, RV 2025, proceedings details unverified (Fig. 5). Also uncited existing entries: `garcia2015`, `stooke2020pid`; `ramadge1989control` could go with the runtime-assurance sentence.
3. Abstract wording "We formulate" and a narrow definition of "intent"; the contribution list.
4. `corsi2025dynamicshield` stays arXiv-only until the ATVA 2025 volume, pages and DOI are known.
5. Check: the ShieldAgent Table I cell "No (runtime verification)" is my reading, not confirmed in the paper. "Twelve" counts table rows; one row covers two works.
6. Figure 6 (learning curves) was not compared with the literature.
7. Code repo work, only if Parag asks, in a separate session: the tie-break range, a learned-gate and shield-in-the-loop experiment, the E12 cross-check (pymdptoolbox gave 5.100 against 5.261, not the 5e-12 agreement claimed), the Lagrangian baseline, static-check scaling, and a release tag. After that, the numbers at the abstract, Table `tab:domains`, Fig. 3 and the `icmdp2026code` note ("Revision a46ac86") need updating. My scratch experiments are in neither repo, so the paper cannot cite them yet.

Line numbers in the change log refer to the file at the time of each step and have since shifted.

## Where things are

- Three-angle review (living doc): https://claude.ai/artifact/GmBeuMaJWpG3a8XgJKskdu, also saved as `critical-review-findings-claude.md` in the workspace root.
- Figures 2 to 5 against the literature: https://claude.ai/artifact/YWZDqgXomNVGyA8px7sR5i
- `.gitignore` ignores `*.pdf` and `*.log`, so `figures/` is not tracked and a fresh clone cannot build the paper. Not changed.


## State of the paper repo (2026-12-22)

Branch `review-2026-12-21-step1`, created from `three-way-collab-dec-2026` (cac633f). Local commits, each authored as Parag with the Co-Authored-By and Claude-Session trailers:

| Step | Commit | What changed |
|---|---|---|
| 1 | e80495f | Tie-breaking rule of the runtime gate stated (Sec V-C and the Sec VII baselines) |
| 2a | 7b5dc1d | 15 verified entries added to `references.bib` (47 to 62) |
| 2b | 991e3d3 | Claim about the compared systems bounded in the Introduction and Conclusion |
| 3 | 529708b | Positioning paragraph reworded: preemptive and post-posed shielding, zero-budget CMDP, probability-one, $\gamma=0$ sleeping-bandit remark |
| 4 | ae9414c | Table I rows for Corsi, AgentSpec, ShieldAgent; two related-work sentences; "nine" became "twelve" |
| 5 | ccd9fd3 | `.claude/CLAUDE.md` added (working instructions; no paper change) |
| 6 | 6813f80 | One comparison sentence or two for each of Figs. 2 to 5 and the baselines paragraph; Scarbro et al. added and Corsi et al. updated in `references.bib`; reference list set at the IEEEtran size |

Change-log items 64 to 72 record these. Parag pushes himself; as of the last check ae9414c, ccd9fd3 and 6813f80 were unpushed.

Left uncommitted in the working tree, not to be touched without asking: Parag's own edit to `.claude/CLAUDE.md`, his `.claude/hand-off-instrunctions.md` (a copy of an earlier version of this note), and `Claude outputs/`.

## Open items

1. **Page budget: closed in Step 6.** On 2026-12-22 Parag set the limit at under 21 pages. The paper went from 21 to 20 pages with no text cut: natbib had been printing the references at text size, and `\renewcommand{\bibfont}{\footnotesize}` restores the IEEEtran size. Only about seven lines are free on page 20, so new text will need cuts. The 20 pages are from the scratch build (TeX Live 2023); that build had the same page breaks as his own TeX Live 2026 PDF at Step 3, but he has not yet confirmed the count for Step 6. `CLAUDE.md` still says "under 20 pages".
2. **Figures 2 to 5 comparison: closed in Step 6.** Now cited: `zhang2022p3o` (Fig. 2), `brorholt2023hybrid` (Fig. 3), `corsi2025dynamicshield` (Fig. 4) and the new `scarbro2025conformal`, RV 2025, LNCS 16087, pp. 213-232 (Fig. 5). The claims were checked against extracts of the papers, not full readings. Zhang et al. include equality with their threshold, while Theorem V.1(a) has a tie there, so the text does not equate the two thresholds. Still open: uncited existing entries `garcia2015` and `stooke2020pid`; `ramadge1989control` could go with the runtime-assurance sentence.
3. Abstract wording "We formulate" and a narrow definition of "intent"; the contribution list.
4. **Corsi reference: closed in Step 6.** `corsi2025dynamicshield` is now ATVA 2025, LNCS 16145, pp. 157-179, DOI 10.1007/978-3-032-08707-2_8. Springer's citation line says 2026; the entry uses 2025, as dblp and the authors do.
5. Check: the ShieldAgent Table I cell "No (runtime verification)" is my reading, not confirmed in the paper. "Twelve" counts table rows; one row covers two works.
6. Figure 6 (learning curves) was not compared with the literature.
7. Code repo work, only if Parag asks, in a separate session: the tie-break range, a learned-gate and shield-in-the-loop experiment, the E12 cross-check (pymdptoolbox gave 5.100 against 5.261, not the 5e-12 agreement claimed), the Lagrangian baseline, static-check scaling, and a release tag. After that, the numbers at the abstract, Table `tab:domains`, Fig. 3 and the `icmdp2026code` note ("Revision a46ac86") need updating. My scratch experiments are in neither repo, so the paper cannot cite them yet.

Line numbers in the change log refer to the file at the time of each step and have since shifted.

## Where things are

- Three-angle review (living doc): https://claude.ai/artifact/GmBeuMaJWpG3a8XgJKskdu, also saved as `critical-review-findings-claude.md` in the workspace root.
- Figures 2 to 5 against the literature: https://claude.ai/artifact/YWZDqgXomNVGyA8px7sR5i
- Highlighted review copy for the co-authors, `icmdp-section-L-highlighted.pdf`: sent to Parag in chat on 2026-12-22, not stored in the repo or this project. It marks items 64 to 72 in yellow against cac633f.
- `.gitignore` ignores `*.pdf` and `*.log`, so `figures/` is not tracked and a fresh clone cannot build the paper. Not changed.