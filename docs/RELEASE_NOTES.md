# Release Notes

Human-readable release notes. The detailed change log is CHANGELOG.md; this file summarizes what each release means for users and readers. No tagged releases yet: the project is pre-1.0 and documentation-first (docs/STATUS.md).

## Unreleased (in progress)

- Documentation set for the predictive DWB study: architecture, method, experiments, evaluation protocol, ablations, metrics, data format, analysis, figures, reproducibility, risks, ethics/safety, and paper outline under docs/.
- Repository basics: MIT LICENSE, .gitignore, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue/PR templates, CITATION.cff.
- Baseline demo: TurtleBot3 + SLAM Toolbox + Nav2/DWB in Gazebo, 3 goals reached (README).
- Not yet included: ROS implementation of the predictive variant, experiment results, verified references. These land with the experiment batches, not before.

## Planned releases

- v0.1.0 - Reproducible baseline: verified setup on WSL2/Ubuntu/ROS 2 Lyrical, recorded package versions, launch scripts, baseline check passing (docs/ROADMAP.md).
- v0.2.0 - Predictive DWB: detection/tracking, multi-frame velocity, 1-2s prediction scoring, parameters recorded (docs/METHOD.md).
- v0.3.0 - Stratified results: 9 tiers x 2 variants x 10 runs, results and figures filled from logs (docs/RESULTS.md, docs/FIGURES.md).
- v1.0.0 - Paper-ready: verified references, ablations, reproducibility package, tagged release with citation metadata updated.

## Release checklist

1. Update CHANGELOG.md and this file; bump version in CITATION.cff if applicable.
2. Confirm docs/STATUS.md and README match the release state; no placeholder presented as finished.
3. Tag the release on GitHub with notes copied from this file.
4. Record environment/package versions for any release containing results (docs/REPRODUCIBILITY.md).
