# Robot Manipulation Task Horizon

**How long a task can a robot do, and how fast is that changing?**

![Reported frontier and measured horizon over time](figures/main_horizon_plot.png)

## Overview

This project tracks two different quantities and keeps them apart:

- **Physical task horizon.** Run one system on many tasks of different length, plot how well it does against how long a person takes to do the task by operating the robot, and find where the curve crosses 50%. This is [METR's method](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) for language-model agents, applied to robots by [Physical Intelligence](https://www.pi.website/blog/pi1) with π1.
- **Reported frontier.** The longest single task any paper in our dataset reports at 50% or better. It describes the published record. It is not any robot's horizon.

Findings (December 2026):

- On Physical Intelligence's shared suite, the horizon went from about 7 s (π0) to 6m53s (π1), doubling every **4.4 months**. That is five models from one lab on its own suite, and 6.6 months without π1. The π0 and π0.6 values are measured from the paper's chart.
- The reported frontier, in operator time, doubled about every **24 months** (7 points; 17–36 across our checks) and reached 130 s in 2025. Six of the seven durations are our estimates, built from measured operator times on similar tasks. One of them, RT-1's kitchen tasks, matters most: we use 85 s, and above 130 s the figure would fall to about 17 months.
- Every passing result in our data longer than 130 s is a time limit, a robot run time, or an undefined duration. Mixing those in makes the record look 12 times longer.
- Two of the six multi-task papers we transcribed support a success-vs-duration curve. BEHAVIOR Robot Suite gives a 50% horizon of 2m25s on tasks it was trained for. Implicit Behavioral Cloning gives about 44 s, resting mostly on one task.
- If each mark kept its current pace on the suite, the 50% mark (doubling every 4.4 months) would pass half an hour in late 2027, and the 80% mark (every 6.7 months) not until about 2030. This is a scenario, not a forecast: the 95% prediction interval for December 2027 runs from about 1 minute to 9 hours.

An earlier version reported a 15.2-month doubling time and a 12-minute frontier. See the December 2026 entries of `research_log.md` for what was wrong.

## Structure

```
data/
  manipulation_horizons.csv    # 49 results from 39 sources (generated; edit rebuild_dataset.py)
  operator_times.csv           # measured operator times behind our estimates (generated)
  per_task_evaluations.csv     # task-by-task results for six multi-task papers
  physical_task_horizons.csv   # horizons published with π1 (two read from its chart)
  analysis_results.json        # calculated numbers quoted in the blog post (generated)
  projection_results.json      # numbers behind "If the trend holds" (generated)
scripts/
  horizon_core.py              # shared definitions: clocks, frontier rule, fits
  rebuild_dataset.py           # authoritative dataset source with per-row provenance
  analyze.py                   # all statistics and robustness checks
  plot_horizons.py             # figures 1 to 3
  project_horizons.py          # two-year scenarios and figure 4
  read_operator_times.py       # builds operator_times.csv from public robot datasets
  read_pi1_chart.py            # measures π0 and π0.6 from the π1 paper's Figure 7
figures/
  horizon_curve.png            # success vs duration for BEHAVIOR Robot Suite
  main_horizon_plot.png/.svg   # measured horizon and reported frontier over time
  frontier_by_clock.png        # what mixing clocks does to the frontier
  horizon_projection.png       # the 50% and 80% marks projected two years
  archive/                     # superseded figures
draft/blog_post.md             # the blog post
inclusion_criteria.md          # what gets into the dataset and onto the frontier
research_log.md                # decisions and corrections, newest first
research_plan.md               # the original plan, kept for history
archive/                       # superseded scripts and analyses
v2/                            # separate pre-registered restart; does not use these numbers
```

Two columns matter most when reading the dataset. `duration_clock` says what a duration measures. Only operator time (`teleop_measured` or `teleop_estimate`) counts towards the frontier. `source_check` says whether the paper's text confirms the row's success rate. Every source was re-read in December 2026, by Claude and not yet by a person: 44 rows are `checked_2026-12` and 5 are `rate_unconfirmed`.

## Usage

```bash
pip install matplotlib numpy pandas scipy
python scripts/rebuild_dataset.py   # write the dataset
python scripts/analyze.py           # write analysis_results.json
python scripts/plot_horizons.py     # write figures 1 to 3
python scripts/project_horizons.py  # write projection_results.json and figure 4
```

## Contributing

If you know of a result we missed, or have better data for an existing entry, please open an issue or PR. Most useful:

- Measured operator times (teleoperation, not by hand) for tasks we estimated
- Papers that report many tasks of different length under one system
- Results from 2026, which we have not searched beyond π1
