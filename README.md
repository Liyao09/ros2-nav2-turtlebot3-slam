# ROS 2 Autonomous Navigation with TurtleBot3

Autonomous navigation and mapping with TurtleBot3 in Gazebo simulation using ROS 2, Nav2, and SLAM Toolbox.

## Demo

- `demo-nav2-avoid-pedestrian.mp4` - original DWB dynamic pedestrian baseline: stock DWB avoiding a moving pedestrian in simulation. This is the baseline, not the predictive DWB variant (planned, see Roadmap).
- `8edfde8a49f4a94b596f63dd92bd6bbb.mp4` - earlier baseline demo video.

## Stack

- ROS 2
- Nav2 (DWB local controller)
- SLAM Toolbox
- TurtleBot3
- Gazebo simulation

## Results

Baseline simulation: 3 goals reached.

## Roadmap

- Dynamic obstacle prediction for DWB (1-2s horizon, lidar multi-frame velocity estimation)
- Stratified corridor experiments with oncoming pedestrians

## Documentation

Start with the [documentation index](docs/INDEX.md).

### Getting started

- [Onboarding](docs/ONBOARDING.md) - new contributor guide
- [Setup](docs/SETUP.md) - WSL2, Ubuntu, ROS 2 Lyrical
- [Launch commands](scripts/README.md)
- [Demo recording guide](docs/DEMO.md)
- [Demo script](docs/DEMO_SCRIPT.md) - narration and shot list
- [Run checklist](docs/CHECKLIST.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [FAQ](docs/FAQ.md)
- [Glossary](docs/GLOSSARY.md)
- [Terminology](docs/TERMINOLOGY.md) - preferred terms
- [Writing guide](docs/WRITING.md) - how to write for this project
- [Support](docs/SUPPORT.md)

### Design and method

- [Architecture](docs/ARCHITECTURE.md) - SLAM, Nav2, DWB pipeline
- [Architecture diagrams](docs/ARCHITECTURE_DIAGRAM.md)
- [Method](docs/METHOD.md) - predictive DWB design
- [Design decisions](docs/DESIGN_DECISIONS.md)
- [Decision log](docs/DECISION_LOG.md) - chronological decisions
- [Tradeoffs](docs/TRADEOFFS.md) - main tradeoffs
- [Assumptions](docs/ASSUMPTIONS.md) - explicit assumptions
- [Constraints](docs/CONSTRAINTS.md) - hard constraints
- [Parameters](docs/PARAMETERS.md) - DWB parameters
- [Dependencies](docs/DEPENDENCIES.md)

### Experiments and evaluation

- [Experiments](docs/EXPERIMENTS.md) - stratification table
- [Evaluation protocol](docs/EVALUATION_PROTOCOL.md)
- [Scenarios](docs/SCENARIOS.md) - pedestrian scenarios
- [Metrics](docs/METRICS.md)
- [Performance](docs/PERFORMANCE.md) - performance measurement
- [Data logging](docs/DATA.md)
- [Analysis plan](docs/ANALYSIS.md)
- [Ablations](docs/ABLATIONS.md)
- [Figures](docs/FIGURES.md)
- [Results](docs/RESULTS.md) - placeholder
- [SCI实验分档表](SCI实验分档表.md)
- [Proposal summary](proposal-summary.md)

### Project and paper

- [Status](docs/STATUS.md) - current state
- [Focus](docs/FOCUS.md) - current focus
- [Priorities](docs/PRIORITIES.md) - how work is prioritized
- [Planning](docs/PLANNING.md) - how planning works
- [Execution](docs/EXECUTION.md) - day-to-day execution
- [Next steps](docs/NEXT_STEPS.md) - immediate checklist
- [Milestones](docs/MILESTONES.md) - milestone exit criteria
- [Project board](docs/PROJECT_BOARD.md) - board columns and snapshot
- [Meeting notes](docs/MEETING_NOTES.md) - meeting notes template
- [Weekly log](docs/WEEKLY_LOG.md) - weekly log template
- [Retrospective](docs/RETROSPECTIVE.md) - retrospective template
- [Timeline](docs/TIMELINE.md)
- [Roadmap](docs/ROADMAP.md) - milestones
- [Lessons learned](docs/LESSONS.md)
- [Risks](docs/RISKS.md)
- [Reproducibility](docs/REPRODUCIBILITY.md)
- [Related work](docs/RELATED_WORK.md)
- [Bibliography notes](docs/BIBLIOGRAPHY_NOTES.md)
- [References](docs/REFERENCES.md) - placeholders to verify
- [Paper outline](docs/PAPER_OUTLINE.md)
- [Outreach](docs/OUTREACH.md) - plain-language summary
- [Portfolio](docs/PORTFOLIO.md) - portfolio-ready summary
- [Interview notes](docs/INTERVIEW_NOTES.md) - talking points and Q&A
- [Reviewer guide](docs/REVIEWER_GUIDE.md) - reading order and review checks
- [Acknowledgments](docs/ACKNOWLEDGMENTS.md)
- [Ethics and safety](docs/ETHICS_SAFETY.md)

### Repository and process

- [Contributing](CONTRIBUTING.md)
- [Review process](docs/REVIEW.md) - how changes are reviewed
- [Quality](docs/QUALITY.md) - quality standards
- [Reliability](docs/RELIABILITY.md) - reliability practices
- [Issue triage](docs/ISSUE_TRIAGE.md) - sorting and labeling issues
- [Labels](docs/LABELS.md) - issue and PR labels
- [Community](docs/COMMUNITY.md) - where to talk and how to get involved
- [Code of conduct](CODE_OF_CONDUCT.md)
- [Accessibility](docs/ACCESSIBILITY.md) - accessible docs and media
- [Internationalization](docs/I18N.md) - language policy
- [Security](SECURITY.md)
- [Privacy](docs/PRIVACY.md) - data and privacy notes
- [Governance](docs/GOVERNANCE.md)
- [Maintenance](docs/MAINTENANCE.md)
- [Release notes](docs/RELEASE_NOTES.md)
- [Release process](docs/RELEASE_PROCESS.md) - step-by-step releases
- [Versioning](docs/VERSIONING.md)
- [Testing](docs/TESTING.md)
- [Continuous integration](docs/CI.md)
- [Style guide](docs/STYLE.md)
- [Changelog](CHANGELOG.md)
- [Citation](CITATION.cff)
- [License](LICENSE)
- [License notes](docs/LICENSE_NOTES.md) - licensing in plain language

## Contact

GitHub: @Liyao09
