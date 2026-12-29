# Issue Triage

How incoming issues are sorted, labeled, and followed up. Templates live in .github/ISSUE_TEMPLATE/ (bug, feature, config); support expectations are in docs/SUPPORT.md and docs/COMMUNITY.md. Support is best-effort - triage keeps things findable, it does not promise response times.

## Triage steps

1. Read and classify: bug, feature request, question, documentation, or out of scope.
2. Check for duplicates and link related issues; close duplicates with a pointer to the original.
3. Verify the report has what is needed (below); ask for missing details instead of guessing.
4. Label it (below) and, if it is actionable now, note the next step in a comment.
5. Close with a clear reason when done, invalid, duplicate, or out of scope - and say what would reopen it.

## Labels

Use a small, consistent set:

- bug - something does not work as documented
- enhancement - feature request (set by the feature template)
- documentation - docs are wrong, missing, or unclear
- question - usage or design question
- good first issue - small, well-scoped, suitable for a first contribution
- help wanted - maintainer welcomes outside help
- duplicate / invalid / wontfix - closing reasons, always with an explanatory comment

Add area context in the title or body (setup, DWB, experiments, paper) rather than inventing many labels.

## What a good report contains

Bugs: steps to reproduce, expected vs actual, commands, ROS 2 distribution and package versions, TURTLEBOT3_MODEL, OS/WSL2 details, relevant logs (scrubbed of personal data, docs/PRIVACY.md).

Features: problem first, then the proposal, alternatives, fit with the roadmap, and how it would be validated (feature template).

Questions about upstream ROS 2/Nav2/SLAM Toolbox/TurtleBot3 belong in their communities; link the answer back if it affects this project.

## Priority

Rough order, adjusted by maintainer judgment:

1. Safety, security (handled privately per SECURITY.md), and data-integrity problems
2. Bugs blocking the baseline or the experiment protocol
3. Documentation errors that mislead setup or results
4. Roadmap-aligned enhancements
5. Nice-to-have improvements

## Stale issues

Issues waiting on information get a reminder comment; if there is still no reply after a reasonable time, close as incomplete with an invitation to reopen with details. Planned work stays open and linked from docs/NEXT_STEPS.md or docs/ROADMAP.md instead of going stale silently.
