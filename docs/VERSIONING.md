# Versioning

Versioning policy for this repository. It follows Semantic Versioning (semver) adapted to a research project: versions mark research milestones, not just API changes.

## Scheme

Versions are vMAJOR.MINOR.PATCH (e.g. v0.1.0), tagged on GitHub at release. Pre-1.0, anything may change; the milestones below give the numbers meaning.

- v0.1.0 - Reproducible baseline: verified WSL2/Ubuntu/ROS 2 Lyrical setup, recorded package versions, launch scripts, baseline check passing.
- v0.2.0 - Predictive DWB implemented: detection/tracking, multi-frame velocity, 1-2s prediction scoring, parameters recorded.
- v0.3.0 - Stratified results: 9 tiers x 2 variants x 10 runs, results and figures from logs.
- v1.0.0 - Paper-ready: verified references, ablations, reproducibility package, citation metadata complete.

After v1.0.0, standard semver applies to the code and interfaces: MAJOR for breaking changes (parameter/interface incompatibilities), MINOR for backward-compatible features, PATCH for fixes and documentation corrections.

## What counts as breaking

- Renaming/removing parameters, topics, or launch arguments users rely on.
- Changing metric definitions or log formats (docs/METRICS.md, docs/DATA.md) so old results are not comparable.
- Changing experiment tiers or protocol in a way that invalidates previous batches - record the change and treat results as a new series.

## Process

1. Decide the version from the change type; update CHANGELOG.md and docs/RELEASE_NOTES.md.
2. Update version and date-released in CITATION.cff to match the tag.
3. Confirm docs/STATUS.md and README match the release state; placeholders are not presented as finished.
4. Tag vX.Y.Z on GitHub with release notes; record environment/package versions for releases containing results (docs/REPRODUCIBILITY.md).

## Dependencies

ROS 2 distribution and package versions are part of the effective version: a release states the ROS 2 distribution (currently Lyrical target) and verified package versions. Moving to a new ROS 2 distribution is at least a MINOR bump, MAJOR if behavior or parameters change incompatibly.
