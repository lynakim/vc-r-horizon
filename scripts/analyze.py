#!/usr/bin/env python3
"""Horizon analysis. Writes every number the blog post quotes to
data/analysis_results.json.

  1. suite_trend        published 50% physical task horizons (Physical
                        Intelligence's shared suite) against model date
  2. literature_curve   BEHAVIOR Robot Suite, the better of the two multi-task
                        papers that support a success-vs-duration curve
     second_curve       Implicit BC, the other one (rougher; see its docstring)
  3. reported_frontier  longest task reported at >=50%, operator time only
     frontier_stress    how much of that trend the data can actually support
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
    ('Levine et al. Grasping', 4, 'kept, re-timed for an operator'),
    ('Dex-Net 2.0', 4, 'kept, re-timed for an operator'),
    ('QT-Opt', 4, 'kept, re-timed for an operator'),
    ('OpenAI Dactyl - Block', 10, 'kept, rate corrected, re-timed for an operator'),
    ('Form2Fit', 30, 'kept, rate corrected, re-timed for an operator'),
    ('SayCan', 90, 'removed: 47% execution, below 50%'),
    ('Inner Monologue', 90, 'removed: rate averages mostly single-step tasks'),
    ('Code as Policies', 120, 'removed: simulation only'),
    ('ALOHA Unleashed - Hang Shirt', 120, 'removed: duration is a timeout'),
    ('π0 (laundry folding)', 300, 'removed: duration is an episode cap'),
    ('π0.5 (bedroom cleanup)', 720, 'removed: duration not tied to a scored task'),
]


def suite_trend(suite):
    """Trend over the five released models. Horizons for π0 and π0.6 are read
    from the paper's Figure 7 (scripts/read_pi1_chart.py); the rest are printed.
    Unreleased checkpoints and general-purpose models are left out, as in the
    paper's own trend line."""
    m = suite[(suite['role'] == 'robot_policy') & suite['date'].notna()].sort_values('date')
    h, d = m['horizon_seconds'].to_numpy(float), list(m['date'])
    fit = hc.doubling_fit(d, h)
    reg = stats.linregress(hc.years(d), np.log(h))
    half = stats.t.ppf(0.975, len(h) - 2) * reg.stderr
    months = lambda keep, v=h: hc.doubling_fit([x for x, k in zip(d, keep) if k], v[keep])['doubling_months']
    early = m['model'].isin(['π0', 'π0.5']).to_numpy()   # at or below the shortest task, 8 s
    by = suite.set_index('model')['horizon_seconds']
    at80 = suite.set_index('model')['chart_horizon_80_seconds']   # read off the paper's fitted curves
    return dict(
        models=[dict(model=r.model, date=str(r.date.date()), horizon_seconds=r.horizon_seconds,
                     label=hc.fmt(r.horizon_seconds), value_source=r.value_source,
                     chart_bar=[r.chart_bar_low, r.chart_bar_high]) for r in m.itertuples()],
        fit=fit,
        slope_95ci_per_year=[reg.slope - half, reg.slope + half],
        doubling_95ci_months=[12 * np.log(2) / (reg.slope + half), 12 * np.log(2) / (reg.slope - half)],
        leave_one_out={x: months((m['model'] != x).to_numpy()) for x in m['model']},
        paper_trend_line_refit=hc.doubling_fit(m['chart_date'], m['chart_horizon_seconds'])['doubling_months'],
        printed_values_only=months((m['value_source'] == 'printed').to_numpy()),
        early_points_at_4s=months(np.ones(len(h), bool), np.where(early, 4.0, h)),
        pairwise_doubling_months={
            f'{a.model} -> {b.model}': hc.pair_doubling(a.date, a.horizon_seconds, b.date, b.horizon_seconds)
            for a, b in zip(list(m.itertuples())[:-1], list(m.itertuples())[1:])},
        throughput_doubling_months=hc.doubling_fit(d, m['throughput_per_hour'])['doubling_months'],
        at_80_percent_progress={'π1': at80['π1'], 'π0.7': at80['π0.7'],
                                'pi1_over_pi0.7': at80['π1'] / at80['π0.7']},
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


def estimated(df):
    """Rows whose operator time we estimated. ALOHA 2 has no task, so no range."""
    return (df['duration_clock'] == 'teleop_estimate') & df['time_low'].notna()


def with_estimates(df, values):
    """Doubling time with every estimated operator time replaced by `values`."""
    d = df.copy()
    d.loc[estimated(d), 'human_time_seconds'] = values
    return hc.fit_frontier(hc.frontier(d))['doubling_months']


def random_estimates(df, n=2000, seed=0):
    """Draw every estimate at random from its own low-high range (log-uniform,
    independently) and refit. Returns the middle 95% of doubling times."""
    e = df[estimated(df)]
    lo, hi = np.log(e['time_low'].to_numpy()), np.log(e['time_high'].to_numpy())
    rng = np.random.default_rng(seed)
    x = [with_estimates(df, np.exp(rng.uniform(lo, hi))) for _ in range(n)]
    return [float(q) for q in np.quantile(x, [0.025, 0.5, 0.975])]


def retimed(df, system, seconds):
    d = df.copy()
    assert (d['system_name'] == system).sum() == 1, system
    d.loc[d['system_name'] == system, 'human_time_seconds'] = float(seconds)
    return hc.fit_frontier(hc.frontier(d))


DERIVED_RATES = ['Form2Fit', 'FurnitureBench']   # rates we worked out, not printed
KITCHEN = 'RT-1 (kitchen tasks with SayCan)'


def reported_frontier(df):
    f = hc.frontier(df)
    est = df[estimated(df)]
    loo = {f.iloc[i]['system_name']: hc.fit_frontier(f.drop(f.index[i]))['doubling_months']
           for i in range(len(f))}
    out = describe(f)
    out.update(
        n_estimated=int((f['duration_clock'] == 'teleop_estimate').sum()),
        leave_one_out_range=[min(loo.values()), max(loo.values())], leave_one_out=loo,
        strict=hc.fit_frontier(hc.frontier(df, strict=True)),
        estimates_all_low=with_estimates(df, est['time_low'].to_numpy()),
        estimates_all_high=with_estimates(df, est['time_high'].to_numpy()),
        estimates_random_95=random_estimates(df),
        measured_times_only=describe(hc.frontier(df, clocks=('teleop_measured',))),
        kitchen_at_40s=retimed(df, KITCHEN, 40),     # low end of our range
        kitchen_at_120s=retimed(df, KITCHEN, 120),   # high end
        kitchen_at_139s=retimed(df, KITCHEN, 139),   # all 9.6 steps at RT-1's 14.5 s
        dactyl_at_30s=retimed(df, 'OpenAI Dactyl - Block', 30),
        dactyl_at_60s=retimed(df, 'OpenAI Dactyl - Block', 60),
        without_derived_rates=hc.fit_frontier(hc.frontier(df[~df['system_name'].isin(DERIVED_RATES)])),
        at_70=describe(hc.frontier(df, 70)), at_80=describe(hc.frontier(df, 80)))
    e = hc.eligible(df)
    out['all_eligible_rows'] = hc.fit_frontier(e)
    return out


def frontier_stress(df, n=3000, seed=0):
    """What the one-change-at-a-time checks in reported_frontier() miss.

    shuffled_dates      A running maximum can only rise, so it fits a growth
                        curve well even when there is no trend. This is the R^2
                        to expect from the same results in random date order
                        (orders that give fewer than 4 record points are skipped).
    one_missed_result   The fit if our search missed a single paper.
    success_rate_95     Wilson interval on each record point's success rate.
    """
    rng = np.random.default_rng(seed)
    real, e = hc.frontier(df), hc.eligible(df)
    fitted, r2 = hc.fit_frontier(real), []
    for _ in range(n):
        f = hc.frontier(e.assign(date=rng.permutation(e['date'].to_numpy())))
        if len(f) >= 4:
            r2.append(hc.fit_frontier(f)['r_squared'])
    rho = stats.spearmanr(e['date'].astype('int64'), e['human_time_seconds'])

    def missed(when, seconds):
        d = df.copy()
        d.loc[len(d)] = real.iloc[-1]
        d.loc[len(d) - 1, ['date', 'human_time_seconds', 'paper_url', 'success_rate']] = [
            pd.Timestamp(when), float(seconds), 'hypothetical', 70]
        return hc.fit_frontier(hc.frontier(d))['doubling_months']

    wilson = {}
    for r in real.itertuples():
        ci = stats.binomtest(int(round(r.success_rate / 100 * r.num_trials)),
                             int(r.num_trials)).proportion_ci(method='wilson')
        wilson[r.system_name] = [ci.low, ci.high]
    return dict(
        shuffled_dates=dict(median_r_squared=float(np.median(r2)), share_with_4_points=len(r2) / n,
                            share_fitting_as_well=float(np.mean(np.array(r2) >= fitted['r_squared']))),
        all_eligible_rank_correlation=dict(n=len(e), rho=float(rho[0]), p=float(rho[1])),
        one_missed_result={f'{s} s in {y}': missed(f'{y}-07-01', s)
                           for y, s in [(2016, 30), (2017, 30), (2019, 60), (2019, 120), (2021, 120),
                                        (2023, 120), (2025, 300)]},
        success_rate_95=wilson,
        not_clearly_above_50=[k for k, v in wilson.items() if v[0] < 0.5])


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


def mobile_aloha_curve(pt):
    """What Mobile ALOHA would give if its 5-trial task counted. Not used: that
    task is the only one below 50%, and we require 10 trials (criterion 3)."""
    g = pt[pt['paper_id'] == 'mobile_aloha']
    s, n = g['human_time_seconds'].to_numpy(float), g['num_trials'].to_numpy(float)
    k = (g['success_rate'].to_numpy(float) * n / 100).round()
    h = hc.horizon(*hc.fit_logistic(s, k, n))
    lo, hi, inf = hc.horizon_interval(s, k, n)
    return dict(horizon_50_seconds=h, trial_bootstrap_95=[lo, None if np.isinf(hi) else hi],
                share_without_crossing=inf)


def curve_audit(pt):
    """Can this paper's task table support a success-vs-duration curve? Tasks
    with fewer than 10 trials, or no stated count, are dropped first."""
    out = {}
    for pid, full in pt.groupby('paper_id', sort=False):
        g = full[full['num_trials'] >= 10]
        s, r = g['human_time_seconds'].astype(float), g['success_rate'].astype(float)
        measured = bool((g['duration_clock'] == 'teleop_measured').all())
        out[pid] = dict(
            tasks=len(full), tasks_with_10_trials=len(g), clocks=sorted(g['duration_clock'].unique()),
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
        reported_frontier=reported_frontier(df), frontier_stress=frontier_stress(df), clock_check=clock_check(df),
        yardstick_gap=yardstick_gap(suite), curve_audit=curve_audit(pt),
        mobile_aloha_if_5_trials_counted=mobile_aloha_curve(pt),
        june_2026_frontier=[dict(system=a, seconds=b, outcome=c) for a, b, c in JUNE_2026_FRONTIER])
    path = os.path.join(hc.DATA_DIR, 'analysis_results.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False, default=float)
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))


if __name__ == '__main__':
    main()
