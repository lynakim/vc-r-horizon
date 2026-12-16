#!/usr/bin/env python3
"""Supplementary cuts of the dataset, added after the June 2026 review.

1. Subtask-count frontier — re-run the horizon analysis with number of
   subtasks as the capability axis instead of human-equivalent time.
   Immune to human-time estimation entirely (the main per-row caveat of
   the duration analysis), at the cost of num_subtasks being our own
   segmentation judgment.
2. Reliability at fixed duration — instead of the longest task at fixed
   reliability, track success rate over time within a fixed duration band
   (60–130s). Complementary axis: the frontier extends while the mid-band
   hardens.
3. Robot vs. LLM crossover — locate when METR's measured LLM horizons
   overtook the robot manipulation frontier.
"""

import os
import numpy as np
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'manipulation_horizons.csv')


def load():
    df = pd.read_csv(DATA_PATH)
    df['date'] = pd.to_datetime(df['date'])
    df['t'] = (df['date'] - pd.Timestamp('2015-06-01')).dt.days / 365.25
    return df


def eligible(df, thresh=50):
    return df[(df['success_rate'] >= thresh)
              & (df['sim_or_real'] == 'real')
              & (df['num_trials'] >= 10)].sort_values('date')


def fit_log(t, y):
    ly = np.log(y.astype(float))
    b, a = np.polyfit(t, ly, 1)
    pred = a + b * t
    r2 = 1 - ((ly - pred) ** 2).sum() / ((ly - ly.mean()) ** 2).sum()
    return np.log(2) / b * 12, r2


def subtask_frontier(df):
    print("1. Subtask-count frontier (≥50% real, N≥10)")
    pts, mx = [], 0
    for _, r in eligible(df).iterrows():
        if r['num_subtasks'] >= mx and r['num_subtasks'] > 0:
            mx = r['num_subtasks']
            pts.append(r)
    f = pd.DataFrame(pts)
    dbl, r2 = fit_log(f['t'].values, f['num_subtasks'].values)
    for r in f.itertuples():
        print(f"   {r.date.date()}  {r.system_name:<38s} {r.num_subtasks} steps  ({r.human_time_seconds:.0f}s)")
    print(f"   doubling = {dbl:.1f} mo   R² = {r2:.3f}   N = {len(f)}")
    return f


def fixed_band_reliability(df, lo=60, hi=130):
    print(f"\n2. Reliability at fixed duration ({lo}–{hi}s band, N≥10, real)")
    band = df[(df['human_time_seconds'] >= lo) & (df['human_time_seconds'] <= hi)
              & (df['sim_or_real'] == 'real') & (df['num_trials'] >= 10)].sort_values('date')
    for r in band.itertuples():
        print(f"   {r.date.date()}  {r.system_name:<45s} {r.success_rate:3.0f}%  ({r.human_time_seconds:.0f}s, {r.success_type})")
    slope, _ = np.polyfit(band['t'].values, band['success_rate'].values.astype(float), 1)
    print(f"   OLS slope = {slope:+.1f} pp/year   N = {len(band)}")
    return band


# METR Horizon v1.1 measured per-model points relevant to the crossover era.
METR_EARLY = [
    ('GPT-2',                 pd.Timestamp('2019-02-14'), 0.054 * 60),
    ('davinci-002',           pd.Timestamp('2020-05-28'), 0.144 * 60),
    ('GPT-3.5 Turbo Instruct', pd.Timestamp('2022-03-15'), 0.599 * 60),
    ('GPT-4',                 pd.Timestamp('2023-03-14'), 3.987 * 60),
]


def crossover(df):
    print("\n3. Robot frontier vs. measured LLM horizons (METR v1.1)")
    front, mx = [], 0
    for _, r in eligible(df).iterrows():
        if r['human_time_seconds'] >= mx:
            mx = r['human_time_seconds']
            front.append((r['date'], r['human_time_seconds']))
    for name, d, llm_s in METR_EARLY:
        robot_s = max((s for dd, s in front if dd <= d), default=float('nan'))
        lead = robot_s / llm_s
        side = f"robots ahead {lead:.1f}x" if lead > 1 else f"LLMs ahead {1/lead:.1f}x"
        print(f"   {d.date()}  {name:<22s} LLM {llm_s:6.0f}s vs robot frontier {robot_s:5.0f}s → {side}")


def main():
    df = load()
    subtask_frontier(df)
    fixed_band_reliability(df)
    crossover(df)


if __name__ == '__main__':
    main()
