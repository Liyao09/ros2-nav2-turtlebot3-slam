# Execution

How planned work gets done day to day. Planning: docs/PLANNING.md. Board: docs/PROJECT_BOARD.md. Review: docs/REVIEW.md.

Last updated: 2026-12-29

## Work loop

1. Pick the next Ready item from docs/NEXT_STEPS.md or the board; move it to In progress.
2. Work in small, verifiable steps; commit often with clear messages.
3. Verify before claiming done: run the command, check the output, link the evidence.
4. Update the docs the change touches (INDEX, README, CHANGELOG when a doc is added or renamed).
5. Move the card to Done only with evidence; note blockers as soon as they appear.

## Session checklist

- [ ] Start from a clean checkout on main; pull first.
- [ ] State the session goal in one line (issue or weekly log).
- [ ] For simulation work, follow docs/CHECKLIST.md and record versions.
- [ ] For experiment runs, follow docs/EVALUATION_PROTOCOL.md exactly; log every run.
- [ ] End by updating docs/WEEKLY_LOG.md or the issue with what changed.

## Definition of done

- The change is committed and visible in the repository.
- Evidence is linked: commit, log, screenshot, or filled table - not "mostly finished".
- Related docs are in sync; placeholders remain labeled as placeholders.
- No personal data, credentials, or hand-edited raw logs were committed (docs/PRIVACY.md, docs/DATA.md).

## When stuck

- Check docs/TROUBLESHOOTING.md and docs/FAQ.md first.
- Time-box debugging; write down what was tried before asking for help (docs/SUPPORT.md).
- If the plan itself is wrong, record the decision in docs/DECISION_LOG.md instead of silently drifting.
