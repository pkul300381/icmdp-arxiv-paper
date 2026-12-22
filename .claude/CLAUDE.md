# ICMDP paper repo: working instructions for Claude

Paper: "Intent-Constrained MDPs" (Kulkarni, Saini, Das), IEEEtran class,
`main.tex` and `references.bib`. Owner: Parag Kulkarni. This repo is shared
with co-authors, so keep private details out of this file.

## Standing rules (the owner's project instructions)

1. Changes to this project use extreme caution and are checked with the
   owner before anything is changed.
2. All changes use LaTeX notation, and every change gets an item in
   `change-log.md`. (The project instructions still call the file
   `change.log`.)
3. Two git repositories are linked to the project: this one
   (`icmdp-arxiv-paper`) and the code repo (`intent-constrained-mdp`). Use
   only the one the owner names, one at a time, never together. This file
   applies to the paper repo only.

## How to make a change

1. Draft the edit as an exact before/after diff or `.patch`. Test it on a
   scratch copy, never in this repo: build with latexmk and check undefined
   references, BibTeX warnings and the page count.
2. Show the diff and wait for approval. End the approval request with the
   question in its own paragraph, naming the action and target in plain
   words.
3. Apply it, check the md5 against the tested copy, add the next
   `change-log.md` item, and commit locally on the working branch. Do not
   push; the owner pushes.
4. Commit messages end with the attribution lines the session provides.

## Repo facts

- `.gitignore` ignores `*.pdf` and `*.log`, so `figures/` is untracked and a
  fresh clone cannot build the paper. Do not change `.gitignore` without
  asking.
- Page budget: the owner wants the compiled paper under 20 pages. Report the
  page count with every edit.
- `references.bib`: add only entries whose fields were checked against the
  publisher, proceedings or arXiv record.
- Reported numbers come from the code repo's experiments. Do not change a
  number here without the matching run, and do not cite scratch experiments
  that the code repo does not reproduce.

## Working style

- Run commands in the foreground. Stop only processes you started.
- Do not fetch web content with curl, wget or scripts; use the search and
  fetch tools.
- If git reports "File exists" for a `.lock` file under `.git`, move it
  aside with `mv` to a new name directly under `.git`. Do not delete a lock
  that a running git may hold.
- Send short progress messages during long tasks.
- Keep private contact details out of commits, files and external requests.

## Where to pick up

- The last items of `change-log.md` show what was done and what is open.
- The latest hand-off note in the ICMDP claude.ai Project (`claude/` folder)
  lists the open items.
- The review is in `critical-review-findings-claude.md` in the workspace
  root, outside this repo.
