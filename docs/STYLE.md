# Style Guide

Style conventions for documentation and, later, code in this repository. Keep it simple and consistent; when in doubt, match the surrounding file.

## Documentation (Markdown)

- One H1 title per file, sentence-case section headings, short paragraphs, lists for enumerations.
- File names in docs/ are UPPER_SNAKE.md (e.g. EVALUATION_PROTOCOL.md); refer to them by path (docs/METHOD.md) when cross-linking.
- Use SI units with a space: 1.5 m/s, 2 s, 0.22 m/s. Ranges with an en dash or hyphen consistently (1-2s for the prediction horizon is established usage here).
- Terms per docs/GLOSSARY.md: DWB, Nav2, SLAM Toolbox, TurtleBot3, costmap, critic, tier, variant (baseline vs predictive). Define a term once, then use it consistently.
- Numbers from experiments come from logs; placeholders are labeled as placeholders. Never round in a way that changes the conclusion; state sample sizes.
- Commands in fenced code blocks with the exact invocation; note the terminal/environment when it matters (WSL2, TURTLEBOT3_MODEL).
- When adding or renaming a doc, update docs/INDEX.md and the README docs index (docs/MAINTENANCE.md).

## Code (when it lands)

- Follow the conventions of the language and the ROS 2 ecosystem: PEP 8 for Python, ROS 2 C++ style for C++ if used.
- Names say what things are: pedestrian tracks, predicted positions, prediction horizon - not abbreviations invented per file.
- Parameters are named, documented in docs/PARAMETERS.md / docs/METHOD.md, and never hard-coded magic numbers in scoring logic.
- Log enough to reproduce a run (docs/DATA.md) but do not log personal data or credentials.

## Commits and pull requests

- Commit messages: imperative, specific ("Add docs/METHOD.md", "Fix sway metric definition"), not "update" or "misc".
- One logical change per commit/PR where practical; design changes update the design docs in the same change.
- PR description: what changed, why, and how it was checked (docs/TESTING.md layers that apply).

## Figures

Follow docs/FIGURES.md: colorblind-safe palette, consistent baseline/predictive encoding, units on axes, sample sizes in captions.
