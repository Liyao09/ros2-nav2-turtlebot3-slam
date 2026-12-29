# Analysis

How the experiment data (docs/DATA.md) will be analyzed for the comparison of original DWB vs predictive DWB across the 9 tiers in docs/EXPERIMENTS.md.

## Summary statistics

For each tier and variant (10 runs each), report mean and standard deviation for:

- Collisions per run, and fraction of runs with at least one collision.
- Goal-reached rate.
- Completion time for successful runs; report failed runs separately.
- Minimum distance to pedestrians.
- Sway, using the fixed definition from docs/METRICS.md.

Fill these into the table in docs/RESULTS.md.

## Comparisons

- Per tier: compare original vs predictive DWB on each metric. Report the difference in means and, where the same seeds or initial conditions are paired across variants, use a paired comparison.
- Across tiers: look at how each metric changes with pedestrian density (1/3/5) and speed (0.5/1.0/1.5 m/s), and whether the predictive variant's advantage grows in denser or faster tiers.
- Trade-offs: interpret completion time together with safety (collisions, minimum distance) and smoothness (sway); a faster variant that collides more is not better.

## Statistical tests

- With 10 runs per group, prefer non-parametric tests (for example Mann-Whitney U for independent groups, Wilcoxon signed-rank for paired runs) and report effect sizes, not only p-values.
- For goal-reached rate and collision occurrence, compare proportions (for example Fisher's exact test) and report counts, not only percentages.
- State the test, significance level, and any correction for multiple comparisons before looking at the results.

## Figures

- Grouped bar charts per metric, grouped by tier, with original vs predictive DWB side by side and error bars.
- Heatmaps over the density x speed grid for collisions and goal-reached rate.
- Example trajectories for representative tiers, showing robot path and pedestrian positions over time.

## Threats to validity

- Simulation only (Gazebo); results may not transfer directly to a real robot.
- Pedestrian motion is scripted and constant-speed; real pedestrians react to the robot.
- Small sample size (10 runs per tier per variant) limits statistical power.
- Results depend on the DWB parameters in docs/PARAMETERS.md; record them with every batch.
