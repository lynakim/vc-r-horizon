#!/usr/bin/env python3
"""Shared definitions for the robot-manipulation horizon analysis.

Two different quantities live in this project and must not be mixed:

  Physical task horizon  (primary; the METR / Physical Intelligence pi-1 quantity)
      Evaluate ONE system on MANY tasks of different length, fit success (or
      task progress) against log task duration, and read off the duration at
      which the fit crosses 50%. A property of a system on a task distribution.

  Reported frontier      (secondary; what our literature dataset supports)
      The longest single task any paper reports at >=50%. A property of the
      published record. It is a maximum over tasks authors chose to train on
      and report, so it is NOT an estimate of any system's horizon.

Durations are only comparable on a shared clock. Ours is OPERATOR TIME: how long
a person takes to do the task by driving a robot (pi-1's definition), not with
their own hands. `duration_clock` says what each number measures:

  teleop_measured   operator time, measured
  teleop_estimate   operator time, our estimate from measured operator times on
                    similar tasks (data/operator_times.csv)
  deadline          the evaluation's timeout / success deadline
  robot_runtime     how long the robot took
  unstated          the paper gives a duration without saying what it measures

Only the first two are operator time. They are the OPERATOR_CLOCKS.
`human_time_seconds` is the column's original name; it holds operator time on
those rows and whatever `duration_clock` says on the rest.
"""

import os

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DATA_DIR = os.path.join(ROOT, 'data')
FIGURES_DIR = os.path.join(ROOT, 'figures')

OPERATOR_CLOCKS = ('teleop_measured', 'teleop_estimate')
EPOCH = pd.Timestamp('2015-01-01')


# ---------------------------------------------------------------- loading

def load_rows():
    df = pd.read_csv(os.path.join(DATA_DIR, 'manipulation_horizons.csv'))
    df['date'] = pd.to_datetime(df['date'])
    df['human_time_seconds'] = df['human_time_seconds'].astype(float)
    return df


def load_per_task():
    return pd.read_csv(os.path.join(DATA_DIR, 'per_task_evaluations.csv'))


def load_suite():
    df = pd.read_csv(os.path.join(DATA_DIR, 'physical_task_horizons.csv'))
    df['date'] = pd.to_datetime(df['date'])
    return df


# ------------------------------------------------------- reported frontier

def eligible(df, threshold=50, clocks=OPERATOR_CLOCKS):
    out = df[(df['success_rate'] >= threshold)
             & (df['sim_or_real'] == 'real')
             & (df['num_trials'] >= 10)        # blank = not stated = not eligible
             & (df['human_time_seconds'] > 0)]
    if clocks is not None:
        out = out[out['duration_clock'].isin(clocks)]
    return out


def frontier(df, threshold=50, clocks=OPERATOR_CLOCKS, strict=False):
    """Running-max envelope, at most one point per paper (its longest task).

    clocks=None admits every clock (the pre-December-2026 behaviour).
    """
    e = eligible(df, threshold, clocks)
    e = (e.sort_values('human_time_seconds', kind='stable')
          .groupby('paper_url', as_index=False).tail(1)
          .sort_values(['date', 'human_time_seconds'], kind='stable'))
    pts, best = [], 0.0
    for _, r in e.iterrows():
        v = r['human_time_seconds']
        if v > best or (v == best and not strict):
            best = v
            pts.append(r)
    return pd.DataFrame(pts)


# ------------------------------------------------------------ growth fits

def years(dates):
    return (pd.to_datetime(pd.Series(list(dates))) - EPOCH).dt.days.values / 365.25


def doubling_fit(dates, seconds):
    """OLS of log(seconds) on date -> dict(doubling_months, r_squared, n)."""
    t, y = years(dates), np.log(np.asarray(seconds, dtype=float))
    b, a = np.polyfit(t, y, 1)
    resid = y - (a + b * t)
    r2 = 1 - (resid ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return dict(doubling_months=float(np.log(2) / b * 12), r_squared=float(r2),
                n=int(len(y)), slope_per_year=float(b), intercept=float(a))


def fit_frontier(f):
    return doubling_fit(f['date'], f['human_time_seconds'])


def pair_doubling(d0, v0, d1, v1):
    """Doubling time implied by two points, in months."""
    dt = (pd.Timestamp(d1) - pd.Timestamp(d0)).days / 365.25 * 12
    return float(dt / np.log2(v1 / v0))


# -------------------------------------------------------- per-system horizon

def fit_logistic(seconds, successes, trials):
    """Binomial ML fit of P(success) = sigmoid(a + b*log(seconds))."""
    x = np.log(np.asarray(seconds, dtype=float))
    k = np.asarray(successes, dtype=float)
    n = np.asarray(trials, dtype=float)
    xm = x.mean()

    def nll(q):
        z = q[0] + q[1] * (x - xm)
        return -(k * -np.logaddexp(0, -z) + (n - k) * -np.logaddexp(0, z)).sum()

    r = minimize(nll, [0.0, -1.0], method='BFGS')
    return float(r.x[0] - r.x[1] * xm), float(r.x[1])


def horizon(a, b, p=0.5):
    """Duration where the fitted curve crosses p, or None if it never falls."""
    if b >= -1e-6:
        return None
    with np.errstate(over='ignore'):      # a nearly flat curve crosses at infinity
        return float(np.exp((np.log(p / (1 - p)) - a) / b))


def horizon_interval(seconds, successes, trials, p=0.5, n_boot=2000, seed=0):
    """Parametric bootstrap over trials, tasks held fixed.

    Captures trial noise only. It says nothing about how the answer would move
    with a different set of tasks, which is the larger uncertainty.
    """
    rng = np.random.default_rng(seed)
    rates = np.asarray(successes, float) / np.asarray(trials, float)
    out = []
    for _ in range(n_boot):
        k = rng.binomial(np.asarray(trials, int), rates)
        h = horizon(*fit_logistic(seconds, k, trials), p)
        out.append(np.inf if h is None else h)
    lo, hi = np.quantile(out, [0.025, 0.975], method='nearest')
    return float(lo), float(hi), float(np.mean(np.isinf(out)))


def progress_bounds(stage_rates):
    """Expected fraction of steps completed, from per-stage success rates.

    low  : the run ends at the first failed step (chain of products)
    high : every step is attempted regardless (plain mean)
    """
    s = np.asarray(stage_rates, float)
    return float(np.cumprod(s).mean()), float(s.mean())


# ------------------------------------------------------------- formatting

def fmt(seconds):
    s = int(round(seconds))
    if s < 60:
        return f'{s}s'
    return f'{s // 60}m{s % 60:02d}s' if s % 60 else f'{s // 60}m'
