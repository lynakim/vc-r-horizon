# Robot Manipulation Task Horizon

**How long a task can a robot do, and how fast is that changing?**

![Reported frontier and measured horizon over time](figures/main_horizon_plot.png)

## Overview

This project tracks two different quantities and keeps them apart:

- **Physical task horizon.** Run one system on many tasks of different length, plot how well it does against how long a person takes, and find where the curve crosses 50%. This is [METR's method](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) for language-model agents, applied to robots by [Physical Intelligence](https://www.pi.website/blog/pi1) with π1.
- **Reported frontier.** The longest single task any paper in our dataset reports at 50% or better. It describes the published record. It is not any robot's horizon.

Findings (December 2026):

- On Physical Intelligence's shared suite, the horizon went from 8 s (π0.5) to 39 s (π0.7) to 6m53s (π1), doubling every **3.6 months**. That is three models from one lab on its own suite, with no published intervals.
- The reported frontier, in human time, doubled about every **23 months** (R² 0.89, N=10; 17–26 across our checks) and reached 130 s in 2025. Eight of the ten durations are our estimates. One of them, RT-1's kitchen tasks, matters most: at our earlier guess of 90 s instead of 30 s the figure is 18.5 months.
- Every passing result in our data longer than 130 s is a time limit, a robot run time, or an undefined duration. Mixing those in makes the record look 12 times longer.
- Two of the six multi-task papers we transcribed support a success-vs-duration curve. BEHAVIOR Robot Suite gives a 50% horizon of 2m25s on tasks it was trained for. Implicit Behavioral Cloning gives about 44 s, resting mostly on one task.

An earlier version reported a 15.2-month doubling time and a 12-minute frontier. See the top two entries of `research_log.md` for what was wrong.

## Structure

```
data/
  manipulation_horizons.csv    # 49 results from 39 sources (generated; edit rebuild_dataset.py)
  per_task_evaluations.csv     # task-by-task results for six multi-task papers
  physical_task_horizons.csv   # horizons published with π1
  analysis_results.json        # calculated numbers quoted in the blog post (generated)
scripts/
  horizon_core.py              # shared definitions: clocks, frontier rule, fits
  rebuild_dataset.py           # authoritative dataset source with per-row provenance
  analyze.py                   # all statistics and robustness checks
  plot_horizons.py             # the three figures
figures/
  horizon_curve.png            # success vs duration for BEHAVIOR Robot Suite
  main_horizon_plot.png/.svg   # measured horizon and reported frontier over time
  frontier_by_clock.png        # what mixing clocks does to the frontier
  archive/                     # superseded figures
draft/blog_post.md             # the blog post
inclusion_criteria.md          # what gets into the dataset and onto the frontier
research_log.md                # decisions and corrections, newest first
research_plan.md               # the original plan, kept for history
archive/                       # superseded scripts and analyses
v2/                            # separate pre-registered restart; does not use these numbers
```

Two columns matter most when reading the dataset. `duration_clock` says what a duration measures. `source_check` says whether the paper's text confirms the row's success rate. Every source was re-read in December 2026, by Claude and not yet by a person: 44 rows are `checked_2026-12` and 5 are `rate_unconfirmed`.

## Usage

```bash
pip install matplotlib numpy pandas scipy
python scripts/rebuild_dataset.py   # write the dataset
python scripts/analyze.py           # write analysis_results.json
python scripts/plot_horizons.py     # write the figures
```

## Contributing

If you know of a result we missed, or have better data for an existing entry, please open an issue or PR. Most useful:

- Measured human times, by hand or by teleoperation, for tasks we estimated
- Papers that report many tasks of different length under one system
- Results from 2026, which we have not searched beyond π1
