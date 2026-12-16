#!/usr/bin/env python3
"""Horizon analysis. Writes every number the blog post quotes to
data/analysis_results.json.

  1. suite_trend        published 50% physical task horizons (Physical
                        Intelligence's shared suite) against model date
  2. literature_curve   BEHAVIOR Robot Suite, the better of the two multi-task
                        papers that support a success-vs-duration curve
     second_curve       Implicit BC, the other one (rougher; see its docstring)
  3. reported_frontier  longest task reported at >=50%, person clocks only
  4. clock_check        the same frontier when clocks are mixed
  5. yardstick_gap      same model, trained-task result vs suite horizon
  6. curve_audit        which multi-task papers can support a curve, and why not

Definitions are in horizon_core.py.
"""

import json
import os
from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

import horizon_core as hc

# The 11 rows the June 2026 version plotted as "the frontier", with what the
# December 2026 source checks found. Kept here so the correction is auditable.
JUNE_2026_FRONTIER = [
    ('Levine et al. Grasping', 4, 'kept'),
    ('Dex-Net 2.0', 4, 'kept'),
    ('QT-Opt', 4, 'kept'),
    ('OpenAI Dactyl - Block', 10, 'kept, rate corrected'),
    ('Form2Fit', 30, 'kept, rate corrected'),
    ('SayCan', 90, 'removed: 47% execution, below 50%'),
    ('Inner Monologue', 90, 'removed: rate averages mostly single-step tasks'),
    ('Code as Policies', 120, 'removed: simulation only'),
    ('ALOHA Unleashed - Hang Shirt', 120, 'removed: duration is a timeout'),
    ('π0 (laundry folding)', 300, 'removed: duration is an episode cap'),
    ('π0.5 (bedroom cleanup)', 720, 'removed: duration not tied to a scored task'),
]


def suite_trend(suite):
    m = suite[(suite['role'] == 'robot_policy') & suite['date'].notna()].sort_values('date')
    h, d = m['horizon_seconds'].to_numpy(float), list(m['date'])
    fit = hc.doubling_fit(d, h)
    reg = stats.linregress(hc.years(d), np.log(h))
    half = stats.t.ppf(0.975, len(h) - 2) * reg.stderr
    lo = [7.5, *h[1:]]
    floor = [4.0, *h[1:]]
    by = suite.set_index('model')['horizon_seconds']
    return dict(
        models=[dict(model=r.model, date=str(r.date.date()), horizon_seconds=r.horizon_seconds,
                     label=hc.fmt(r.horizon_seconds)) for r in m.itertuples()],
        fit=fit,
        slope_95ci_per_year=[reg.slope - half, reg.slope + half],
        endpoints_doubling_months=hc.pair_doubling(d[0], h[0], d[-1], h[-1]),
        pairwise_doubling_months={
            f'{a.model} -> {b.model}': hc.pair_doubling(a.date, a.horizon_seconds, b.date, b.horizon_seconds)
            for a, b in zip(list(m.itertuples())[:-1], list(m.itertuples())[1:])},
        if_first_point_7_5s=hc.doubling_fit(d, lo)['doubling_months'],
        if_first_point_4s=hc.doubling_fit(d, floor)['doubling_months'],
        throughput_doubling_months=hc.doubling_fit(d, m['throughput_per_hour'])['doubling_months'],
        ratios={'pi1_over_pi0.7': by['π1'] / by['π0.7'],
                'pi1_over_astra': by['π1'] / by['GPT-6.2 Astra'],
                'pi1_over_fable': by['π1'] / by['Fable 5.2']},
    )


def literature_curve(pt):
    """BRS trained on 98-138 demonstrations of each task and evaluated on those
    same tasks, so this is a specialist's horizon. Stage rates were measured
    with a reset to the next stage after a failure (Sec 4), which is why
    progress under an uninterrupted run can only be bounded."""
    g = pt[pt['paper_id'] == 'behavior_robot_suite'].sort_values('human_time_seconds')
    s, k, n = (g[c].to_numpy(float) for c in ('human_time_seconds', 'successes', 'num_trials'))
    a, b = hc.fit_logistic(s, k, n)
    lo, hi, inf = hc.horizon_interval(s, k, n)
    stages = [[int(x) / 15 for x in v.split('|')] for v in g['stage_successes']]
    bounds = [hc.progress_bounds(x) for x in stages]
    h = hc.horizon(a, b)
    return dict(
        paper='BEHAVIOR Robot Suite (WB-VIMA)', intercept=a, slope=b,
        horizon_50_seconds=h, horizon_50_label=hc.fmt(h),
        trial_bootstrap_95=[lo, None if np.isinf(hi) else hi], share_without_crossing=inf,
        horizon_80_seconds=hc.horizon(a, b, 0.8),
        shortest_task_seconds=s.min(), longest_task_seconds=s.max(),
        tasks=[dict(task=t, seconds=x, successes=int(kk), trials=int(nn),
                    progress_low=p[0], progress_high=p[1], human_teleop_success_pct=int(u))
               for t, x, kk, nn, p, u in zip(g['task_name'], s, k, n, bounds,
                                             g['human_teleop_success_pct'])],
        lowest_possible_progress=min(p[0] for p in bounds),
    )


def second_curve(pt):
    """Implicit BC's four real-robot tasks. Three of them take 19-22 s, so the
    crossing rests on one longer task, and two of the scores give partial
    credit. Scores are treated as fractions of 60 trials."""
    g = pt[pt['paper_id'] == 'implicit_bc'].sort_values('human_time_seconds')
    s, k, n = (g[c].to_numpy(float) for c in ('human_time_seconds', 'successes', 'num_trials'))
    a, b = hc.fit_logistic(s, k, n)
    lo, hi, inf = hc.horizon_interval(s, k, n)
    h = hc.horizon(a, b)
    return dict(paper='Implicit BC', horizon_50_seconds=h, horizon_50_label=hc.fmt(h),
                trial_bootstrap_95=[lo, None if np.isinf(hi) else hi], share_without_crossing=inf,
                tasks=[dict(task=t, seconds=x, score_pct=100 * kk / nn)
                       for t, x, kk, nn in zip(g['task_name'], s, k, n)])


def describe(f):
    out = hc.fit_frontier(f)
    out['systems'] = [dict(system=r.system_name, date=str(r.date.date()),
                           seconds=r.human_time_seconds, success=r.success_rate,
                           clock=r.duration_clock) for r in f.itertuples()]
    return out


def scaled(df, clock, k):
    d = df.copy()
    d.loc[d['duration_clock'] == clock, 'human_time_seconds'] *= k
    return hc.fit_frontier(hc.frontier(d))['doubling_months']


def retimed(df, system, seconds):
    d = df.copy()
    assert (d['system_name'] == system).sum() == 1, system
    d.loc[d['system_name'] == system, 'human_time_seconds'] = float(seconds)
    return hc.fit_frontier(hc.frontier(d))


DERIVED_RATES = ['Form2Fit', 'FurnitureBench']   # rates we worked out, not printed
KITCHEN = 'RT-1 (kitchen tasks with SayCan)'


def reported_frontier(df):
    f = hc.frontier(df)
    loo = {f.iloc[i]['system_name']: hc.fit_frontier(f.drop(f.index[i]))['doubling_months']
           for i in range(len(f))}
    out = describe(f)
    out.update(
        n_estimated=int((f['duration_clock'] == 'person_estimate').sum()),
        leave_one_out_range=[min(loo.values()), max(loo.values())], leave_one_out=loo,
        strict=hc.fit_frontier(hc.frontier(df, strict=True)),
        hand_estimates_x2=scaled(df, 'person_estimate', 2),
        hand_estimates_x3=scaled(df, 'person_estimate', 3),
        hand_estimates_half=scaled(df, 'person_estimate', 0.5),
        kitchen_at_90s=retimed(df, KITCHEN, 90),   # our estimate before Dec 2026
        kitchen_at_60s=retimed(df, KITCHEN, 60),
        furniturebench_at_75s=retimed(df, 'FurnitureBench', 75),   # its hours column
        without_derived_rates=hc.fit_frontier(hc.frontier(df[~df['system_name'].isin(DERIVED_RATES)])),
        at_70=describe(hc.frontier(df, 70)), at_80=describe(hc.frontier(df, 80)))
    e = hc.eligible(df)
    out['all_eligible_rows'] = hc.fit_frontier(e)
    return out


def clock_check(df):
    out = describe(hc.frontier(df, clocks=None))
    out['through_2025'] = describe(hc.frontier(df[df['date'] < '2026-01-01'], clocks=None))
    out['rows_by_clock'] = df['duration_clock'].value_counts().to_dict()
    e = hc.eligible(df, clocks=None)
    long = e[e['human_time_seconds'] > 130]
    out['rows_over_130s'] = [dict(system=r.system_name, seconds=r.human_time_seconds,
                                 clock=r.duration_clock) for r in long.itertuples()]
    return out


def yardstick_gap(suite):
    h = suite.set_index('model')['horizon_seconds']
    return {
        'π0.5': dict(reported_seconds=[120, 300], reported_clock='unstated',
                     horizon_seconds=h['π0.5'], ratio=[120 / h['π0.5'], 300 / h['π0.5']]),
        'π1': dict(reported_seconds=[1560], reported_clock='robot_runtime',
                   horizon_seconds=h['π1'], ratio=[1560 / h['π1']]),
    }


def curve_audit(pt):
    """Can this paper's task table support a success-vs-duration curve?"""
    out = {}
    for pid, g in pt.groupby('paper_id', sort=False):
        s, r = g['human_time_seconds'].astype(float), g['success_rate'].astype(float)
        measured = bool((g['duration_clock'] == 'teleop_measured').all())
        out[pid] = dict(
            tasks=len(g), clocks=sorted(g['duration_clock'].unique()),
            distinct_durations=int(s.nunique()), span=float(s.max() / s.min()),
            crosses_50=bool((r < 50).any() and (r > 50).any()),
            spearman=float(stats.spearmanr(s, r)[0]) if s.nunique() > 1 else None,
            usable=measured and bool((r < 50).any() and (r > 50).any()) and s.nunique() >= 4)
    return out


def main():
    df, pt, suite = hc.load_rows(), hc.load_per_task(), hc.load_suite()
    res = dict(
        generated_on=str(date.today()),
        dataset=dict(rows=len(df), sources=int(df['paper_url'].nunique()),
                     first=str(df['date'].min().date()), last=str(df['date'].max().date()),
                     source_check=df['source_check'].value_counts().to_dict(),
                     trials_not_stated=int(df['num_trials'].isna().sum()),
                     success_type=df['success_type'].value_counts().to_dict()),
        suite_trend=suite_trend(suite), literature_curve=literature_curve(pt),
        second_curve=second_curve(pt),
        reported_frontier=reported_frontier(df), clock_check=clock_check(df),
        yardstick_gap=yardstick_gap(suite), curve_audit=curve_audit(pt),
        june_2026_frontier=[dict(system=a, seconds=b, outcome=c) for a, b, c in JUNE_2026_FRONTIER])
    path = os.path.join(hc.DATA_DIR, 'analysis_results.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False, default=float)
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == '__main__':
    main()
