# Onboarding

Welcome! This guide gets a new contributor from zero to a running baseline and a first contribution. Maintainer: @Liyao09. Current stage: baseline simulation complete, predictive variant designed, experiments planned (docs/STATUS.md).

## 1. Understand the project (30 minutes)

- README: what it is, demo, stack, results so far.
- docs/STATUS.md and docs/NEXT_STEPS.md: current state and immediate checklist.
- docs/ARCHITECTURE_DIAGRAM.md: system, method, and experiment-loop diagrams.
- docs/GLOSSARY.md for terms (DWB, costmap, critic, tier, variant); docs/FAQ.md for common questions.
- Full map of the docs: docs/INDEX.md. Reviewers: docs/REVIEWER_GUIDE.md.

## 2. Set up your environment

- Follow docs/SETUP.md: WSL2, Ubuntu, ROS 2 Lyrical, Nav2, SLAM Toolbox, TurtleBot3, Gazebo, RViz.
- Set TURTLEBOT3_MODEL in every terminal; note the rendering mode (software rendering fallback in docs/TROUBLESHOOTING.md).
- Record your package versions; they matter for reproducibility (docs/REPRODUCIBILITY.md, docs/DEPENDENCIES.md).

## 3. Run the baseline

- Launch commands: scripts/README.md. Per-run checklist: docs/CHECKLIST.md.
- Confirm simulation time advances (Gazebo can start paused), the SLAM map builds, and goals are reached in RViz - the baseline check is 3 goals reached.
- Stuck? docs/TROUBLESHOOTING.md first, then open an issue with commands, versions, model, and logs (docs/SUPPORT.md).

## 4. Learn the research design

- docs/METHOD.md: predictive DWB (tracking, multi-frame velocity, 1-2s prediction, scoring).
- docs/EXPERIMENTS.md, docs/SCENARIOS.md, docs/METRICS.md, docs/EVALUATION_PROTOCOL.md: tiers, scenarios, metrics, fairness rules.
- docs/DESIGN_DECISIONS.md and docs/RISKS.md: why choices were made and what could go wrong.

## 5. Make your first contribution

- Read CONTRIBUTING.md, CODE_OF_CONDUCT.md, and docs/STYLE.md.
- Good first contributions: doc clarifications, broken-link fixes, setup notes from your machine, tests for pure logic (docs/TESTING.md).
- Design changes (method, tiers, metrics): open an issue first (docs/GOVERNANCE.md).
- Keep INDEX, README index, and CHANGELOG in sync when documents change (docs/MAINTENANCE.md).
- Never invent data or citations; placeholders stay labeled (docs/ETHICS_SAFETY.md).
