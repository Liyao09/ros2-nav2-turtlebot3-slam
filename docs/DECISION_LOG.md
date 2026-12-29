# Decision Log

Chronological record of notable decisions, with rationale. Standing choices and their alternatives are in docs/DESIGN_DECISIONS.md; this log records when each decision was taken and what would reopen it.

Last updated: 2026-12-29

## Format

Each entry: date, decision, rationale, consequences, revisit if. New decisions are appended at the end; superseded entries are marked, not deleted.

## Entries

### 2026-12-28 - Baseline stack and repository

- Decision: ROS 2, Nav2 (DWB local controller), SLAM Toolbox, TurtleBot3 in Gazebo; public repository with demo video.
- Rationale: Standard, well-documented stack; simulation first for safety and repeatability.
- Consequences: Baseline result is 3 goals reached in simulation; no real-robot claims.
- Revisit if: The research question needs hardware or a different local planner.

### 2026-12-29 - Research direction: predictive DWB

- Decision: Extend DWB with dynamic obstacle prediction (1-2s horizon) using lidar multi-frame velocity estimation.
- Rationale: Stock DWB reacts to current obstacle positions; oncoming pedestrians call for anticipating where they will be.
- Consequences: Method documented in docs/METHOD.md before implementation; fallback must match stock DWB when no valid trajectory exists.
- Revisit if: Velocity estimates prove too noisy in practice.

### 2026-12-29 - Stratified corridor experiments

- Decision: Corridor with oncoming pedestrians; densities 1/3/5, speeds 0.5/1.0/1.5 m/s, 10 runs per tier per variant (9 tiers, 180 runs); metrics: collision, goal reached, time, closest distance, oscillation.
- Rationale: A fixed grid makes stock vs predictive DWB comparable and exposes density/speed effects.
- Consequences: Protocol and validity rules fixed in docs/EVALUATION_PROTOCOL.md before running; negative results will be reported.
- Revisit if: Runs prove infeasible in the available time; any reduction is recorded here with reasons.

### 2026-12-29 - Documentation first, code when run

- Decision: Write the documentation set before adding ROS implementation code; code is added when the user runs it.
- Rationale: Fixes the design and protocol before results exist, and avoids untested code in the repository.
- Consequences: Placeholders (results, references) are labeled as such; parameter values must be checked against the installed version.
- Revisit if: Implementation starts; docs/METHOD.md must then be aligned with the code.

### 2026-12-29 - Language policy

- Decision: English is the working and authoritative language; SCI实验分档表.md is the single Chinese exception, mirroring docs/EXPERIMENTS.md.
- Rationale: Keeps the repository accessible while preserving the original stratification table.
- Consequences: Changes to tiers, speeds, or metrics must be mirrored in both files (docs/I18N.md).
- Revisit if: A maintained translation is added.

### 2026-12-29 - Licensing and citation

- Decision: MIT license; CITATION.cff without invented DOI or version; funding file is a commented placeholder.
- Rationale: Permissive reuse; no fabricated identifiers or accounts.
- Consequences: Author is listed by GitHub username until a real name/ORCID is provided.
- Revisit if: The maintainer supplies citation details or funding channels.
