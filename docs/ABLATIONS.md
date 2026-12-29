# Ablations

Planned ablation studies to isolate what makes the predictive DWB variant work (or not). Run after the main stratified evaluation (docs/EXPERIMENTS.md, docs/EVALUATION_PROTOCOL.md), on a reduced tier set if time is limited. Same metrics throughout: collisions, success rate, completion time, minimum distance, sway (docs/METRICS.md).

## Principles

- Change one factor at a time from the full predictive variant; keep seeds and initial conditions paired.
- Prefer the hardest informative tiers for ablations (e.g. 3 and 5 pedestrians at 1.0 and 1.5 m/s), where prediction should matter most, plus one easy tier (1 pedestrian, 0.5 m/s) to check for harm.
- Report ablations that hurt or do nothing, not only those that help.

## Planned ablations

1. Prediction horizon: 0s (baseline-equivalent), 1s, 1.5s, 2s. Question: where does longer prediction stop helping and start causing over-avoidance or freezing?
2. Velocity source: lidar multi-frame estimate vs oracle (simulator ground-truth) velocity. Question: how much of the gap is estimation error vs scoring design?
3. Velocity smoothing: raw finite differences vs smoothed/filtered estimate. Question: does filtering matter at 1.5 m/s and 5 pedestrians?
4. Uncertainty growth: fixed safety margin vs margin growing with prediction time. Question: does softening distant predictions help completion time without hurting safety?
5. Prediction critic weight: low / default / high. Question: sensitivity of the safety-time trade-off to the new weight.
6. Density gating: prediction always on vs only when tracked pedestrians or closing speed exceed a threshold. Question: can gating keep high-density gains without low-density costs? (See docs/DESIGN_DECISIONS.md, Revisit if.)
7. Stock critic interaction: prediction term alone vs prediction plus retuned obstacle critic. Question: are gains from prediction or from generic extra caution? Keep the main comparison free of retuning; this ablation is diagnostic only.

## Reporting

- One table per ablation: tiers x settings, all five metrics, paired differences vs the full variant.
- State run counts; ablations with fewer runs get wider uncertainty and weaker claims (docs/ANALYSIS.md).
- Feed conclusions back into docs/METHOD.md parameters and docs/LESSONS.md.
