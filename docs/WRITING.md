# Writing Guide

How to write for this project: documentation, issues, PRs, and the paper. Formatting rules are in docs/STYLE.md, preferred terms in docs/TERMINOLOGY.md, language policy in docs/I18N.md, accessibility in docs/ACCESSIBILITY.md.

## Principles

- Write for a reader who knows ROS 2 basics but not this project. State the purpose in the first two sentences.
- One document, one job. Link to other docs instead of repeating them; keep a single source of truth.
- Prefer concrete over abstract: commands, parameter names, file paths, numbers with units.
- Say what is true now. Label plans as plans and placeholders as placeholders; never write results that were not measured.

## Structure

- Start with a # title and a short summary paragraph.
- Use ## sections in a logical order; put the common case first, edge cases later.
- Steps as numbered lists, options as bullets, comparisons as simple tables.
- End with links to related docs where that helps the reader continue.

## Sentences and tone

- Short sentences, active voice, present tense for how things work.
- Define acronyms at first use; use the preferred terms from docs/TERMINOLOGY.md consistently.
- No hype ("revolutionary", "state-of-the-art") without evidence; no idioms that block translation.
- Be direct about limitations. A stated limitation builds more trust than a hidden one.

## Technical accuracy

- Every command should be copy-pasteable and tested, or marked untested.
- State versions and assumptions (ROS 2 distribution, TURTLEBOT3_MODEL, WSL2 vs native) where they matter.
- Numbers need context: tier, variant, run count, and denominator for rates.
- Citations must be verified (venue, year, DOI) before use; placeholders stay labeled (docs/BIBLIOGRAPHY_NOTES.md).

## Issues, PRs, and commits

- Issue titles state the problem or proposal; bodies follow the templates (.github/ISSUE_TEMPLATE/).
- PR descriptions say what changed, why, and how it was checked.
- Commit messages: imperative summary line ("Add docs/WRITING.md"), details in the body if needed.

## Paper writing

- Follow docs/PAPER_OUTLINE.md; method text must match the implementation when it exists (docs/METHOD.md).
- Figures and tables are generated from logged data by scripts, never hand-edited (docs/FIGURES.md).
- Report negative and null results with the same care as positive ones.

## Checklist before publishing

- [ ] Title and first paragraph state the purpose
- [ ] Terms match docs/TERMINOLOGY.md; acronyms defined
- [ ] Commands tested or marked untested; versions stated
- [ ] Numbers have units and context; no invented data or citations
- [ ] Links work; new docs added to docs/INDEX.md, README, and CHANGELOG.md
- [ ] Headings, alt text, and link text pass docs/ACCESSIBILITY.md
