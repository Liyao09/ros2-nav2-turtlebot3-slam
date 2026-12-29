# Project Board

How work is tracked on the board, and a text snapshot of the board columns. Milestones and exit criteria are in docs/MILESTONES.md; immediate tasks in docs/NEXT_STEPS.md; triage in docs/ISSUE_TRIAGE.md.

Last updated: 2026-12-29

## Columns

| Column | Meaning | Entry rule |
| --- | --- | --- |
| Backlog | Known work, not yet scheduled | Issue exists with a clear scope |
| Ready | Scoped and unblocked, can be started | Acceptance criteria stated |
| In progress | Actively being worked on | One owner; keep this column short |
| In review | PR open or self-review under way | docs/REVIEW.md checklist applies |
| Blocked | Waiting on something external | Blocker named in the issue |
| Done | Merged or otherwise completed | Evidence linked (commit, log, doc) |

## Current snapshot

### Done

- M0 baseline simulation: 3 goals reached, demo video, repository and docs set up
- Documentation set: design, experiments, process, and community docs

### In progress

- Documentation-first preparation for M1 (reproducible baseline)

### Ready

- Verify setup end to end on WSL2/Ubuntu/ROS 2 Lyrical (docs/SETUP.md)
- Verify launch commands in scripts/README.md
- Record package versions and TURTLEBOT3_MODEL

### Backlog

- M2 predictive DWB implementation (when ROS code is run)
- M3 stratified experiments: 9 tiers, 180 runs
- M4 paper drafting; verify references (venue, year, DOI)
- Ablations, figures from logged data, results write-up

### Blocked

- Nothing currently blocked; M2 waits on running the ROS code, which is a sequencing choice, not a blocker.

## Rules

- The board mirrors issues; it does not replace them. Every card links an issue or doc.
- Move cards when state changes, not in batches at the end.
- Done means evidence: a commit, a log, a filled results table - not "mostly finished".
- If the GitHub Projects board and this snapshot disagree, issues and docs/STATUS.md win; update this file.
