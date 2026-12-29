# Release Process

Step-by-step process for cutting a release. Planned versions and the release checklist summary are in docs/RELEASE_NOTES.md; versioning rules are in docs/VERSIONING.md. No tagged release exists yet - the first will be v0.1.0 (reproducible baseline).

## When to release

Release at a roadmap milestone (docs/ROADMAP.md), not on a fixed calendar:

- v0.1.0 - reproducible baseline simulation
- v0.2.0 - predictive DWB implemented
- v0.3.0 - stratified experiment results
- v1.0.0 - paper-ready

Patch releases (v0.1.1) fix documentation or code defects without changing results or the protocol.

## Before tagging

1. Confirm the milestone criteria are actually met; update docs/STATUS.md and docs/NEXT_STEPS.md.
2. Run the checks that exist at that stage: tests (docs/TESTING.md), baseline smoke run, link check over docs.
3. Record the environment: ROS 2 distribution and package versions, TURTLEBOT3_MODEL, OS/WSL2 details (docs/REPRODUCIBILITY.md, docs/DEPENDENCIES.md).
4. Make sure placeholders are still labeled and no unmeasured claim slipped into README or docs.
5. Update CITATION.cff (version, date-released) if the release should be citable as that version.

## Changelog and notes

1. In CHANGELOG.md, move Unreleased entries under a new heading: ## vX.Y.Z - YYYY-MM-DD, keeping Added / Changed / Fixed groupings.
2. Write release notes from the changelog: highlights, environment, known limitations, and how to reproduce.
3. Results releases state tier coverage, run counts, and where the raw logs live; negative results are included.

## Tagging and publishing

1. Commit the changelog/CITATION.cff updates to main.
2. Create an annotated tag vX.Y.Z on that commit and push it.
3. Create the GitHub Release from the tag with the release notes; attach artifacts only if they are small and license-clean (docs/LICENSE_NOTES.md).
4. Verify the release page renders correctly and links work.

## After release

- Open a fresh Unreleased section in CHANGELOG.md.
- Update docs/STATUS.md, docs/TIMELINE.md, and README if the headline result changed.
- Announce only what the release actually contains (docs/OUTREACH.md); do not announce planned features as shipped.

## If something is wrong

- A bad tag or note is fixed with a new patch release, not by moving a published tag.
- If a release contains wrong results or personal data, say so plainly in a follow-up release and in the changelog; follow docs/PRIVACY.md for data removal.
