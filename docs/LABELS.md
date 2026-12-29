# Labels

The label set for issues and pull requests, and when each label is used. Triage workflow is in docs/ISSUE_TRIAGE.md. Keep the set small: a label nobody filters by is noise.

## Type labels

| Label | Use for | Applied by |
| --- | --- | --- |
| bug | Something does not work as documented | Triage (bug template) |
| enhancement | Feature request or improvement | Feature template |
| documentation | Docs wrong, missing, or unclear | Triage |
| question | Usage or design question | Triage |

## Contribution labels

| Label | Use for |
| --- | --- |
| good first issue | Small, well-scoped, with enough context for a first contribution |
| help wanted | Maintainer welcomes outside help; scope is stated in the issue |

Only add good first issue when the task is genuinely self-contained (docs/ONBOARDING.md). Remove help wanted when someone starts work or the scope changes.

## Closing labels

| Label | Meaning |
| --- | --- |
| duplicate | Same as an existing issue; link the original |
| invalid | Not a problem in this project, or not reproducible as reported |
| wontfix | Understood, but intentionally not doing it; explain why |

Closing labels always come with an explanatory comment and, where relevant, what would reopen the issue.

## Rules

- One type label per issue is enough; add contribution labels on top when they apply.
- Area context (setup, DWB, experiments, paper) goes in the title or body, not in new labels, unless filtering by it becomes a real need.
- Priority is expressed in triage comments and docs/NEXT_STEPS.md, not priority labels.
- Renaming or deleting a label is a maintainer decision; update this page and docs/ISSUE_TRIAGE.md in the same change.
- Label colors should stay distinguishable and not rely on color alone to convey meaning (docs/ACCESSIBILITY.md).
