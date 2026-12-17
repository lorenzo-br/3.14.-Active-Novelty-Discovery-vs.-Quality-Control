# Pitch rehearsal script

**Microscopy Hackathon 3 · Challenge 3.14**

This seven-slide rehearsal runs for about **2 min 55 s**. The version for submission is **1 min 58 s**. Read the narration aloud and use the slide notes to rehearse the transitions. [Final submission video](../presentation.mp4)

## Framing

- Use 16:9 slides and place the camera in the bottom right, taking up about one-fifth of the frame width.
- Position the figures across the left three-quarters and place the title above them. On the results slide, keep the bars, units, and all four values visible.
- Advance at the end of each narration block. On slide 5, keep the left chart in view until you say “With the same two hundred measurements.” Keep the last slide on screen until the narration ends.

## Slide 1 · When is an unusual curve worth investigating? · 0:00–0:21

[Two curves from the same episode](figures/01_two_curves.png)

Start with the figure and place the challenge title above it in smaller text. The green curve on the left is a novelty candidate. The orange curve on the right shows simulated clipping. The dashed line is the signal recorded at that pixel. Keep both panel labels visible.

> An autonomous microscope has just measured an unusual curve. On the left is a candidate for novelty. On the right is a simulated clipping fault. Both stand out. We need to decide where to measure next.

## Slide 2 · Each call measures one position · 0:21–0:44

[Topography and positions through calls 12 and 50](figures/02_sampled_positions.png)

Display the maps side by side. Point to the yellow rings at the 12 initial positions, then to the green points added through call 50. Show the budget of **200 calls per episode**. The second map illustrates how acquisition progresses. The final result appears on slide 5.

> We start with a surface map. The tip measures the voltage response at twelve points spread across the field. From there, each curve helps guide the next measurement. We compare policies using the same experimental budget of two hundred measurements per episode.

## Slide 3 · From a reading to the next point · 0:44–1:18

[Decision diagram for the selected policy](figures/03_decision_flow.png)

Follow the diagram from left to right. Point to the lower branch when discussing artifacts and inconclusive readings. Then show how curves that pass QC are scored for rarity and update the GP. Emphasize the **Next point** box when discussing predicted rarity and uncertainty. The caption names the Matérn 5/2 kernel.

> First we look for signs of failure, such as spikes and clipping. Artifacts and inconclusive readings stay out of the model. When a curve passes, its hysteresis opening helps identify novelty candidates. Accepted curves update a Gaussian process, which uses topography, predicted rarity, and uncertainty to choose where to measure. Some calls are reserved for less explored areas.

## Slide 4 · How we assess discovery · 1:18–1:40

[One train–test fold of the PTO maps](figures/04_validation_fold.png)

Show the two training maps on the left and the held-out map on the right. Point to the green border when saying “the third.” The example shows one fold. The maps rotate roles in the remaining folds. The evaluator uses the reference regions after the agent has made its decisions.

> We use three lead titanate maps from the simulator. We train on two and test on the third, rotating the held-out map. We inject known faults to measure how many pass the filter. The evaluator counts each reference region on its first correct nomination.

## Slide 5 · About 96% fewer accepted artifacts · 1:40–2:13

[Comparison after 200 calls](figures/05_results.png)

Start with the left chart. **17.10** and **0.73** are the mean numbers of accepted injected artifacts **per episode**. At “With the same two hundred measurements,” move to the right chart. **41.2%** and **39.3%** are the fractions of reference regions found. Gray represents the GP without QC. Green represents the selected policy.

> Under mixed faults, the mean number of accepted artifacts fell from seventeen point one to zero point seven three per episode, a reduction of about ninety-six percent. With the same two hundred measurements, the agent found thirty-nine point three percent of the reference regions, compared with forty-one point two percent without the filter.

## Slide 6 · What does near-complete discovery cost? · 2:13–2:40

[Discovery at 50, 100, and 200 calls and in extended replay](figures/06_coverage_tradeoff.png)

Show the left panel first. The means at **50**, **100**, and **200** calls were **17.7%**, **27.2%**, and **39.3%**. Then point to the final step on the right. It reached **99.48% at call 6,139**, or **30.7 times** the 200-call budget. This replay uses the same 60 mixed-fault episodes and GP + QC policy as the previous slide.

> At fifty calls we found about eighteen percent of regions on average. At a hundred we found twenty-seven percent. The final mean reached ninety-nine point four eight percent. The last gain came after more than six thousand calls, over thirty times the two-hundred-call budget.

## Slide 7 · A reproducible policy · 2:40–2:55

[One 200-call simulator trajectory](figures/07_replay_trajectory.png)

Show the measured points and the rings marking the first correct nomination of each region. This is one trajectory. The preceding slide shows means across the benchmark episodes. Put the code link in the video description or in a readable part of the slide. [Project repository](https://github.com/lorenzo-br/3.14.-Active-Novelty-Discovery-vs.-Quality-Control)

> The notebook reproduces the agent’s simulator decisions. The code and the call logs are available in the project. The next step is to investigate the candidates on new specimens.

## Before recording

- Rehearse the transitions and time the narration from the first word to the last. Allow for the opening and the pause between the two results charts.
- Describe 200 calls per episode as the benchmark measurement budget. [Benchmark configuration](../../micnovelty/benchmark.py)
- Under mixed faults, the mean number of accepted artifacts fell by **95.7%** over 60 episodes per policy. Final discovery fell by **1.9 percentage points**, from 41.2% to 39.3%. [Benchmark table](../../results/full-revision/results.md) · [Per-episode results](../../results/full-revision/episodes.csv)
- In the extended replay, **58 of 60 episodes reached 100%**. The other two had a region without an eligible reading under the one-reading-per-pixel rule. The last increase in the average was at call 6,139. Each run stops at complete discovery or its maximum demonstrable coverage, evaluated retrospectively using the reference regions. [Coverage report](../../results/coverage-cost/results.md) · [Per-episode coverage cost](../../results/coverage-cost/episodes.csv)
- The reported discoveries refer to simulator reference regions. Physical confirmation requires independent measurements. The opening slide shows calls 81 and 68 in one audited episode. [Example calls](../../results/full-revision/demo_cases.csv) · [Executed notebook](../../novelty_vs_quality_control.ipynb)

## Regenerate the coverage figure

The [coverage plot code](../../micnovelty/coverage_cost_report.py) reads the [mean curve](../../results/coverage-cost/mean_curve.csv) and [manifest](../../results/coverage-cost/manifest.json). From the project root, activate the pinned environment and render the picture from the archived replay.

```text
python -m micnovelty coverage-cost --report-only
```

Copy [the regenerated figure](../../results/coverage-cost/coverage_tradeoff.png) to [the figure used on slide 6](figures/06_coverage_tradeoff.png). The standalone rehearsal archive is `rehearsal_kit.zip`.
