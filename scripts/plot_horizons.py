#!/usr/bin/env python3
"""Figures for the blog post. Line-only by design: values are in the tables and
captions, provenance is in data/. Run scripts/analyze.py for the numbers.

  horizon_curve.png        success vs task duration for one method (BRS)
  main_horizon_plot.*      suite-measured horizon vs reported frontier
  frontier_by_clock.png    reported frontier, operator time vs all clocks mixed
"""

import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import horizon_core as hc

BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'  # suite, operator time, mixed
INK, MUTED, GRID = '#191919', '#666666', '#e6e6e6'
# Last date our literature search covers. Later rows are pi-1 and a 2026
# revision of RL-100, neither of which is on the operator-time frontier.
COVERAGE_END = pd.Timestamp('2025-11-17')

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.size': 11, 'text.color': INK,
    'axes.labelcolor': MUTED, 'xtick.color': MUTED, 'ytick.color': MUTED,
    'axes.edgecolor': GRID, 'axes.spines.top': False, 'axes.spines.right': False,
    'axes.spines.left': False, 'figure.facecolor': 'white', 'svg.fonttype': 'none',
    'lines.solid_capstyle': 'round'})

TICKS = [(4, '4 s'), (15, '15 s'), (60, '1 min'), (240, '4 min'), (900, '15 min'), (1800, '30 min')]


def finish(ax, title, subtitle):
    ax.set_title(title, loc='left', fontsize=14, fontweight='bold', pad=30)
    ax.text(0, 1.035, subtitle, transform=ax.transAxes, fontsize=10.5, color=MUTED)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)


def time_axis(ax, lo, hi):
    ax.set_yscale('log')
    ax.set_yticks([t for t, _ in TICKS], [l for _, l in TICKS])
    ax.minorticks_off()
    ax.set_ylim(lo, hi)
    ax.grid(axis='y', color=GRID, lw=0.8)


def save(fig, *names):
    for n in names:
        fig.savefig(os.path.join(hc.FIGURES_DIR, n), dpi=200, bbox_inches='tight')
    plt.close(fig)


def curve(pt):
    g = pt[pt['paper_id'] == 'behavior_robot_suite']
    s = g['human_time_seconds'].to_numpy(float)
    a, b = hc.fit_logistic(s, g['successes'], g['num_trials'])
    h = hc.horizon(a, b)
    x = np.geomspace(s.min(), s.max(), 200)   # observed range only
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(x, 100 / (1 + np.exp(-(a + b * np.log(x)))), color=ORANGE, lw=2)
    ax.plot([55, h], [50, 50], color=MUTED, lw=1)
    ax.plot([h, h], [0, 50], color=MUTED, lw=1)
    ax.text(h * 1.02, 6, f'50% horizon\n{hc.fmt(h)}', fontsize=11, va='bottom')
    ax.set_xscale('log')
    ax.set_xticks([60, 90, 120, 180, 240], ['1 min', '1.5 min', '2 min', '3 min', '4 min'])
    ax.minorticks_off()
    ax.set_xlim(55, 250)
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100], ['0%', '25%', '50%', '75%', '100%'])
    ax.grid(axis='y', color=GRID, lw=0.8)
    ax.set_xlabel('Task duration (measured operator time, log scale)')
    finish(ax, 'One method, five tasks: success falls as tasks get longer',
           'Whole-task success, BEHAVIOR Robot Suite, fitted over the range it was tested on')
    save(fig, 'horizon_curve.png')


def step(ax, f, color, end):
    d = [*f['date'], end]
    v = [*f['human_time_seconds'], f['human_time_seconds'].iloc[-1]]
    ax.step(d, v, where='post', color=color, lw=2)


def main_plot(df, suite):
    f = hc.frontier(df)
    m = suite[(suite['role'] == 'robot_policy') & suite['date'].notna()].sort_values('date')
    fig, ax = plt.subplots(figsize=(9, 5.4))
    step(ax, f, ORANGE, COVERAGE_END)
    ax.plot(m['date'], m['horizon_seconds'], color=BLUE, lw=2, marker='o', ms=8, mec='white', mew=1.5)
    for r in m.itertuples():
        left = r.model == 'π0'          # sits just before π0.5, so label it on the other side
        ax.annotate(f'{r.model}  {hc.fmt(r.horizon_seconds)}', (r.date, r.horizon_seconds),
                    xytext=(-10 if left else 10, -4), textcoords='offset points', fontsize=10.5,
                    ha='right' if left else 'left')
    ax.text(pd.Timestamp('2019-12-15'), 165, 'Longest single task any paper reports',
            fontsize=11, fontweight='bold')
    ax.text(pd.Timestamp('2025-05-15'), 4.9, 'Horizon of one model\non a shared task suite',
            fontsize=11, fontweight='bold', va='center', ha='right')
    time_axis(ax, 3, 1100)
    ax.set_yticks([t for t, _ in TICKS[:5]], [l for _, l in TICKS[:5]])
    ax.set_xlim(pd.Timestamp('2016-01-01'), pd.Timestamp('2027-09-30'))
    finish(ax, 'Longest reported task and measured horizon are different things',
           'Task duration at the 50% mark, in operator time (log scale)')
    save(fig, 'main_horizon_plot.png', 'main_horizon_plot.svg')


def by_clock(df):
    operator, mixed = hc.frontier(df), hc.frontier(df, clocks=None)
    fig, ax = plt.subplots(figsize=(9, 5.2))
    step(ax, mixed, AQUA, pd.Timestamp('2027-01-15'))
    step(ax, operator, ORANGE, COVERAGE_END)
    ax.text(pd.Timestamp('2024-09-01'), 560, 'Timeouts and robot\nrun times counted too',
            fontsize=11, fontweight='bold', ha='right', va='center')
    ax.text(pd.Timestamp('2025-12-20'), 130, 'Operator time only', fontsize=11,
            fontweight='bold', va='center')
    time_axis(ax, 3, 2600)
    ax.set_xlim(pd.Timestamp('2016-01-01'), pd.Timestamp('2027-09-30'))
    finish(ax, 'Past 130 seconds, no passing result is in operator time',
           'Longest single task reported at 50% or better, in our dataset (log scale)')
    save(fig, 'frontier_by_clock.png')


if __name__ == '__main__':
    curve(hc.load_per_task())
    main_plot(hc.load_rows(), hc.load_suite())
    by_clock(hc.load_rows())
