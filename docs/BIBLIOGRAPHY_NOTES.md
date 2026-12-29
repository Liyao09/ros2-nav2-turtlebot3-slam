# Bibliography Notes

Reading notes and citation hygiene for this project. docs/REFERENCES.md holds the reference list (currently placeholders); this file records what to read, what each source is for, and what must be verified before citing.

## Rules

- Never invent citations: authors, title, venue, year, and DOI must be checked against the publisher or index page before a reference leaves placeholder status.
- Prefer the version of record (journal/conference) over preprints when both exist; note arXiv versions explicitly when used.
- Record the access date for web documentation (Nav2, SLAM Toolbox, TurtleBot3, ROS 2) since it changes between releases.
- Keep BibTeX keys stable once the paper draft starts; rename keys only with a find-and-replace across the draft.

## Topics to cover

- Dynamic Window Approach and DWB: the local-planner foundation and the baseline controller; needed for the method section and parameter choices.
- Nav2 architecture: planner/controller servers, costmaps, behavior trees; cite the system paper and the documentation version used.
- SLAM Toolbox: mapping/localization approach and its assumptions.
- Dynamic obstacle prediction and pedestrian trajectory prediction: constant-velocity models, lidar-based tracking, and learned predictors; justify the 1-2s horizon and multi-frame velocity estimation.
- Socially aware navigation: proxemics, passing conventions, and metrics such as minimum distance and sway; supports the metric choices in docs/METRICS.md.
- TurtleBot3 platform: hardware/simulation specs for the experimental setup.

## Note template

For each paper read, record:

- Citation (verified): authors, title, venue, year, DOI/link.
- Question and method in 2-3 sentences.
- Setup: robot, scenario, pedestrian model, metrics.
- Key results with numbers, and their conditions.
- Limitations and differences from this project (corridor, oncoming pedestrians, DWB).
- How we will use it: background, baseline, metric, or design justification; section of docs/PAPER_OUTLINE.md where it belongs.

## To verify before submission

- Every REFERENCES.md placeholder replaced with a verified citation or removed.
- Software citations match the versions actually run (docs/REPRODUCIBILITY.md).
- No citation is used to support a claim the source does not make; check numbers quoted from other papers against the original tables.
