# Inclusion Criteria

How systems get into `data/manipulation_horizons.csv`.

## What this dataset is for

It supports the **reported frontier**: the longest single task any paper reports at ≥50%. It does not support a **physical task horizon**, which needs one system run on many tasks of different length. Published horizons live in `data/physical_task_horizons.csv`, and the two are never fitted together. Definitions are in `scripts/horizon_core.py`.

## The bar — six criteria

A row can be in the dataset without meeting criterion 6. It is frontier-eligible only if all six hold.

1. **Real hardware, autonomously evaluated.** Headline evaluation ran on a real robot under autonomous control. Sim-pretrained policies count as real (the substrate of training doesn't matter — what matters is where the headline number was measured). Teleoperated demos do not count, even if labeled autonomous in marketing.

2. **Systematic evaluation.** Success rate comes from a documented protocol in a paper or technical report — not a video, press release, or blog post.

3. **N ≥ 10 real-world end-to-end trials.** Sim trials don't count toward this threshold. Neither do training attempts, or a paper-wide total that covers several methods. If the paper doesn't state a count for the result, `num_trials` is blank and the row is not eligible.

4. **Same task for rate and duration.** The success rate in a row must come from the same task whose duration we record — never pair an easy subtask's success rate with a different, longer task's duration. *Example: Inner Monologue's 60% averages eight kitchen instructions, most of them single steps such as "pick up a soda". Until December 2026 we paired it with a 90 s multi-step duration, which put an invalid point on the frontier.*

5. **Grounded duration.** The `human_time_source` column takes one of four values:
   - `published_baseline` — the paper reports the duration (not always operator time; see criterion 6)
   - `observed_demo` — timed from a demonstration video, link in `notes`
   - `analogue` — estimated from operator times measured on similar tasks, reasoning in `notes`. Every timed estimate is this kind
   - `defended_estimate` — our estimate with no measured comparison, reasoning in `notes`. Avoid; only the ALOHA 2 reference row, which has no task, uses it

Anything outside these is flagged as TODO until grounded.

6. **Operator time** (added December 2026, tightened the same month). The duration is how long a person takes to do the task by driving the robot, not with their own hands. This is π1's definition. `duration_clock` says what each duration measures:

   | Value | Meaning | Frontier? |
   |---|---|---|
   | `teleop_measured` | operator time, measured | yes |
   | `teleop_estimate` | operator time, our estimate | yes |
   | `deadline` | the evaluation's time limit or success deadline | no |
   | `robot_runtime` | how long the robot took | no |
   | `unstated` | the paper gives a duration without saying what it measures | no |

   Every row with a published duration must be listed in `DURATION_CLOCK` in `rebuild_dataset.py`. The script stops if one is missing. The column is still called `human_time_seconds`, its original name.

   **Estimating operator time.** Never use how long the task would take by hand: on RT-1's short instructions people took 2–4 s and operators averaged 14.5 s. Find operators doing a similar task in `data/operator_times.csv`, and build the estimate from these parts:

   | Part | Estimate | Range | Sources |
   |---|---|---|---|
   | Pick up one object | 7 s | 4–11 | three datasets |
   | Pick up one object and place it | 15 s | 7–21 | four datasets |
   | Turn an object in a robot hand | 45 s | 30–60 | three papers |
   | Drive across a kitchen | 10 s | 5–15 | our guess |

   Record the range in `time_low` and `time_high`, and the reasoning in `notes`. The analysis reruns the trend across those ranges.

## Soft considerations (not gating)

These shape judgment calls but aren't formal criteria.

- **Generic-human-task preference.** All else equal, prefer tasks that a near-100% slice of the adult population could execute with no special training (folding shirts, picking up cups) over tasks dominated by a narrow trained sub-population (solving a Rubik's cube, line-worker assembly). The time axis is cleaner when the baseline isn't a choice of population. Used as the reason for removing Dactyl Rubik's Cube (240s, Oct 2019) — see research log 2026-05-02.

## Multi-row policy

Default: one row per paper at the longest task meeting N≥10.

Multiple rows per paper are allowed when the paper presents a per-task table with task-specific N≥10 and the tasks span genuinely different durations or capabilities. The point is to capture the spread of capability, not clutter the chart with redundant clustered points.

## Reporting conventions

These are how we record numbers, not gating criteria.

- **Success rate** = the number the paper reports for the chosen task. We don't apply binomial corrections. Where the paper doesn't print the whole-task rate but its tables determine one, we derive it and say DERIVED in `notes` (Form2Fit, TossingBot, FurnitureBench). Trust the paper's headline; transparency about N is in the `num_trials` column.
- **Success type** = `binary` (fraction of trials that fully succeeded) or `rubric_progress` (average partial-credit score on a multi-point rubric). Both are allowed on the frontier, but every current frontier row is binary. The `success_type` column tracks which.
- **Sim/real** = two values: `real` (headline eval ran on real hardware) or `sim` (headline eval ran in simulation only). The dataset currently has no sim rows; Code as Policies was removed in December 2026 because its quantitative results are simulation only.
- **`is_frontier`** = TRUE if this row sets or ties the reported frontier: real hardware, rate ≥50%, N ≥ 10, operator time, at most one point per paper (its longest eligible task), non-decreasing over time.
- **`source_check`** = `checked_2026-12` if the paper's text supports the row's rate, or `rate_unconfirmed` if the rate is our reading of a chart or can't be tied to the task. All sources were re-read in December 2026 by Claude. No person has repeated it.

## Excluded systems

A non-exhaustive list of systems the search surfaced that don't qualify under criterion 2 (no documented protocol):

- Tesla Optimus, 1X NEO Gamma, Apptronik Apollo, Sanctuary Phoenix
- Figure AI Helix / Helix Logistics / Helix 02 — blog posts only, no N or per-task rates. Figure 02 at BMW was in the dataset until December 2026. Its page gives >99% as a target and 84 s as a cycle-time requirement, with no measured rate.
- Skild AI

## How we searched the literature

The search was targeted, not exhaustive. It started from known systems and then went looking for specific gaps. These are the passes we have a record of:

1. **Starting list (April 2026).** The first version of the dataset had 35 systems. Many are named in `research_plan.md`. We didn't record how the others were found.
2. **Two rounds of additions (May 2026).** The first added ALOHA Unleashed, Gemini Robotics and UMI. The second checked 12 candidates, nearly all from 2025, and added seven. The log gives reasons for four of the five it left out (Entries 3 and 4).
3. **Long-task check, January 2020 to September 2024 (May 2026).** We checked 25 candidates for a real-robot result of at least 240 s at 70% or better. None qualified (Entry 4).
4. **Gap check, 2019–2021 (May 2026).** It added four shorter-task papers (Entry 7).

A few rows came in outside these passes, during data checks or when π1 was published. The log records most of them.

Entry numbers refer to `research_log.md`. Criterion 6 was applied later, in December 2026.

**What this doesn't cover**

- We kept no search queries, venue lists or counts of papers screened, so nobody can repeat the search or measure what it missed.
- Coverage ends in November 2025. The only later rows are π1 and a 2026 revision of RL-100.
- A longer qualifying result may exist that we haven't seen. The reported frontier is the longest task *in this dataset*.

Until December 2026 this section described a full scrape of CoRL, RSS, ICRA and NeurIPS workshops for 2020–2026 and a citation-graph search through Semantic Scholar. We have no record of either, so we no longer claim them.

## Methodology references

These are cited in the blog post but not added as data rows:

- [Epoch AI: Where Autonomy Works (2026)](https://epoch.ai/blog/where-autonomy-works-evaluating-robot-capabilities-in-2026) — closest published cousin; uses a 5-tier maturity framework rather than doubling-time analysis.
- [METR Task Horizon Analysis](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) — the original horizon method.
- [Physical Intelligence, π1 (2026)](https://www.pi.website/download/pi1.pdf) — the physical version: teleoperation time, share of steps completed, shared suite of unseen tasks. Its fine-tuned laundry result is also a data row.
- [AutoEval](https://arxiv.org/abs/2503.24278), [RoboArena](https://arxiv.org/abs/2506.18123) — relevant to the "no shared benchmark" framing.
