# Ethics and Safety

Ethical and safety considerations for this project. The work is currently simulation-only (Gazebo, TurtleBot3, Nav2, SLAM Toolbox); this document sets expectations before any real-robot or human-subject work.

## Scope

- Current stage: simulation with virtual pedestrians. No real people, no personal data, no deployment.
- Future stages (real robot, people nearby) require the safeguards below and, where applicable, institutional approval before starting.

## Human safety (real robot, later)

- Simulation success is not a safety guarantee; treat the predictive controller as unproven until validated under supervision.
- Staged testing: no people first, then controlled trials with informed participants, clear stop procedures, and a human supervisor with an emergency stop at all times.
- Enforce conservative speed limits and minimum distances around people; stop on sensor or localization failure rather than continuing blind.
- Keep the test area clear of bystanders, children, and pets; mark the area and brief everyone present.

## Privacy and data

- Lidar and camera data can capture people and spaces. Collect only what the experiment needs, store it locally, and do not publish identifiable recordings without consent.
- Anonymize or aggregate data before sharing; remove timestamps/locations that could identify participants where they are not needed.
- Do not commit personal data, credentials, or private recordings to this repository.

## Research integrity

- Report results as measured: no invented numbers, no cherry-picked runs. Placeholders (docs/RESULTS.md, docs/REFERENCES.md) stay marked until replaced with real data and verified citations.
- Report negative and null results (e.g. tiers where prediction does not help) alongside positive ones.
- Keep raw logs unedited and the analysis reproducible (docs/DATA.md, docs/ANALYSIS.md, docs/REPRODUCIBILITY.md).
- Credit prior work (DWB, Nav2, SLAM Toolbox) and comply with their licenses; this repository is MIT licensed.

## Dual use and deployment limits

- This is a research prototype for corridor navigation, not a certified safety system. Do not deploy it around people in production settings without proper safety validation and compliance review.
- Consider accessibility: navigation behavior should not block or intimidate people, including wheelchair users and people with limited mobility; minimum-distance and sway metrics partly capture this.

## Community

- Contributions follow CODE_OF_CONDUCT.md; security issues are reported privately per SECURITY.md.
