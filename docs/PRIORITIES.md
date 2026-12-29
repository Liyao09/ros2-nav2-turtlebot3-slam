# Priorities

How work is prioritized when choices compete. Focus: docs/FOCUS.md. Planning: docs/PLANNING.md. Issue triage: docs/ISSUE_TRIAGE.md.

Last updated: 2026-12-30

## Priority order

1. Correctness and safety: fix anything that makes results wrong, unsafe, or misleading (including mislabeled demos or placeholders presented as results).
2. Current milestone exit criteria (docs/MILESTONES.md): work that unblocks or completes M1 comes before later milestones.
3. Reproducibility: verified commands, recorded versions, and logs others can rerun.
4. Protocol integrity: keeping the experiment design fixed and documented before results exist.
5. Documentation clarity: keeping INDEX, README, and CHANGELOG in sync with the docs.
6. Nice-to-have: polish, extra docs, and future ideas - backlog until the above are clear.

## Tie-breakers

- Prefer the smaller, verifiable step over the larger speculative one.
- Prefer unblocking over starting something new.
- Prefer evidence over opinion: a logged run beats a recollection.
- When two tasks both serve the milestone, do the one others depend on first.

## Changing priorities

Reordering within the milestone is routine (update docs/NEXT_STEPS.md and the board). Changing the milestone order or scope is a decision: record it in docs/DECISION_LOG.md and update docs/FOCUS.md.
