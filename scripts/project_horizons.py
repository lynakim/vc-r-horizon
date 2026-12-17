#!/usr/bin/env python3
"""Forward projection of the shared-suite horizon. Writes every number quoted in
"If the trend holds" (draft/blog_post.md) to data/projection_results.json, and Figure 4.

    python3 scripts/project_horizons.py

These are scenarios, not a forecast. Each one starts at pi-1's measured horizon
and assumes one constant doubling time:

  all_models        the fit through the five released models
  without_pi1       the same fit without pi-1, the point it leans on most
  slow_end_of_fit   the slow end of the five-model fit's 95% interval
  literature        the pace of our reported frontier. A different quantity, used
                    only as "what if progress falls back to the decade's pace"

The 80% mark is projected at its own pace. Its values come off the paper's
fitted curves, and for every model but pi-1 they fall below the suite's shortest
task (8 s), so that pace is the weakest input here.

We stop at 24 months because the record is only 25.5 months long.
"""

import json
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import horizon_core as hc

SUITE_SHORTEST, SUITE_LONGEST = 8, 32 * 60     # pi-1 paper, Sec 4: quartiles span 8 s to 32 min
DAYS_PER_MONTH = 365.25 / 12
WINDOW = 24                                    # months

BLUE, PINK = '#257de0', '#d6409f'              # 50% mark, 80% mark
INK, MUTED, GRID = '#191919', '#666666', '#e6e6e6'


def ahead(start, doubling, months):
    return float(start * 2 ** (months / doubling))


def reach(when, start, doubling, target):
    """Date a constant doubling time takes `start` to `target`."""
    return str((when + pd.Timedelta(days=DAYS_PER_MONTH * doubling * np.log2(target / start))).date())


def predict(dates, values, when):
    """Log-linear fit, its central prediction at `when`, and the 95% prediction interval."""
    t, y, x = hc.years(dates), np.log(values), hc.years([when])[0]
    r, n = stats.linregress(t, y), len(t)
    s = np.sqrt(((y - r.intercept - r.slope * t) ** 2).sum() / (n - 2))
    half = stats.t.ppf(0.975, n - 2) * s * np.sqrt(1 + 1 / n + (x - t.mean()) ** 2 / ((t - t.mean()) ** 2).sum())
    c = r.intercept + r.slope * x
    return dict(low=float(np.exp(c - half)), central=float(np.exp(c)), high=float(np.exp(c + half)))


def project():
    s = hc.load_suite()
    m = s[(s['role'] == 'robot_policy') & s['date'].notna()].sort_values('date')
    d, h = list(m['date']), m['horizon_seconds'].to_numpy(float)
    h80 = m['chart_horizon_80_seconds'].to_numpy(float)
    assert m['model'].iloc[-1] == 'π1'
    now, start, start80 = d[-1], h[-1], h80[-1]

    reg = stats.linregress(hc.years(d), np.log(h))
    slow = 12 * np.log(2) / (reg.slope - stats.t.ppf(0.975, len(h) - 2) * reg.stderr)
    paces = dict(all_models=hc.doubling_fit(d, h)['doubling_months'],
                 without_pi1=hc.doubling_fit(d[:-1], h[:-1])['doubling_months'],
                 slow_end_of_fit=float(slow),
                 literature=hc.fit_frontier(hc.frontier(hc.load_rows()))['doubling_months'])
    pace80 = hc.doubling_fit(d, h80)['doubling_months']

    def scenario(v0, p):
        return dict(doubling_months=p, in_12_months=ahead(v0, p, 12), in_24_months=ahead(v0, p, 24),
                    reaches_suite_longest=reach(now, v0, p, SUITE_LONGEST),
                    reaches_1_hour=reach(now, v0, p, 3600))

    # The paper's fitted curves are logistic in log time, so two points fix each one.
    slope = {r.model: -np.log(4) / np.log(r.horizon_seconds / r.chart_horizon_80_seconds) for r in m.itertuples()}
    share = lambda sec: float(1 / (1 + (sec / start) ** -slope['π1']))
    on_trend = predict(d, h, now)['central']
    return m, dict(
        start=dict(model='π1', date=str(now.date()), horizon_50=start, horizon_80=start80),
        record_months=float((d[-1] - d[0]).days / DAYS_PER_MONTH),
        record_doublings=float(np.log2(h[-1] / h[0])),
        at_50=dict({k: scenario(start, p) for k, p in paces.items()}),
        at_80=dict(own_pace=scenario(start80, pace80),
                   own_pace_without_pi1=scenario(start80, hc.doubling_fit(d[:-1], h80[:-1])['doubling_months']),
                   at_the_50_pace=scenario(start80, paces['all_models'])),
        ratio_50_to_80={r.model: r.horizon_seconds / r.chart_horizon_80_seconds for r in m.itertuples()},
        pi1_curve_share_of_steps={f'{x} s': share(x) for x in (SUITE_SHORTEST, 60, 180, 360, SUITE_LONGEST)},
        start_from_trend_line=dict(horizon_50=on_trend,
                                   delay_months=paces['all_models'] * float(np.log2(start / on_trend))),
        statistical_interval_12_months=predict(d, h, now + pd.DateOffset(months=12)),
        backtest={f'fit through {m["model"].iloc[k - 1]}, predicting {m["model"].iloc[k]}':
                  dict(predict(d[:k], h[:k], d[k]), actual=float(h[k]), actual_over_central=
                       float(h[k] / predict(d[:k], h[:k], d[k])['central'])) for k in (3, 4)})


def figure(m, r):
    plt.rcParams.update({
        'font.family': 'sans-serif', 'font.size': 11, 'text.color': INK, 'xtick.color': MUTED,
        'ytick.color': MUTED, 'axes.edgecolor': GRID, 'axes.spines.top': False,
        'axes.spines.right': False, 'axes.spines.left': False, 'figure.facecolor': 'white',
        'lines.solid_capstyle': 'round'})
    now = m['date'].iloc[-1]
    end = now + pd.DateOffset(months=WINDOW)
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.axhline(SUITE_LONGEST, color=MUTED, lw=1)
    ax.text(pd.Timestamp('2024-10-01'), SUITE_LONGEST * 1.1, 'Longest task in the suite, 32 min', fontsize=10.5, color=MUTED)

    ax.plot(m['date'], m['horizon_seconds'], color=BLUE, lw=2, marker='o', ms=8, mec='white', mew=1.5, zorder=3)
    ax.plot(m['date'], m['chart_horizon_80_seconds'], color=PINK, lw=2, marker='o', ms=8, mec='white', mew=1.5, zorder=3)

    def path(v0, sc, color, name):
        ax.plot([now, end], [v0, sc['in_24_months']], color=color, lw=2, ls=(0, (4, 3)), zorder=2)
        ax.annotate(name, (end, sc['in_24_months']), xytext=(8, 0), textcoords='offset points',
                    fontsize=10.5, va='center', annotation_clip=False)

    v50, v80 = r['start']['horizon_50'], r['start']['horizon_80']
    for k in ('all_models', 'without_pi1', 'slow_end_of_fit', 'literature'):
        path(v50, r['at_50'][k], BLUE, f'{r["at_50"][k]["doubling_months"]:.1f} months' if k != 'literature' else '2 years')
    path(v80, r['at_80']['own_pace'], PINK, f'{r["at_80"]["own_pace"]["doubling_months"]:.1f} months')
    ax.text(end, 18000 * 1.75, 'If it doubles every…', fontsize=10.5, color=MUTED, ha='left')

    ax.text(pd.Timestamp('2026-02-20'), 125, 'Halfway through the task', fontsize=11, fontweight='bold', ha='right')
    ax.text(pd.Timestamp('2026-10-15'), 4.0, '80% of the way', fontsize=11, fontweight='bold', ha='left')
    ax.set_yscale('log')
    ticks = [(1, '1 s'), (10, '10 s'), (60, '1 min'), (600, '10 min'), (3600, '1 hour'), (18000, '5 hours')]
    ax.set_yticks([t for t, _ in ticks], [l for _, l in ticks])
    ax.minorticks_off()
    ax.set_ylim(1, 40000)
    ax.set_xlim(pd.Timestamp('2024-09-15'), end)
    ax.set_xticks([pd.Timestamp(f'{y}-01-01') for y in range(2025, 2029)], range(2025, 2029))
    ax.grid(axis='y', color=GRID, lw=0.8)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)
    ax.set_title('On current pace, halfway comes years before most of the way', loc='left',
                 fontsize=14, fontweight='bold', pad=30)
    ax.text(0, 1.035, 'Task duration in operator time (log scale). Solid: from the π1 paper. Dashed: projected two years',
            transform=ax.transAxes, fontsize=10.5, color=MUTED)
    fig.savefig(os.path.join(hc.FIGURES_DIR, 'horizon_projection.png'), dpi=200, bbox_inches='tight')
    plt.close(fig)


if __name__ == '__main__':
    models, res = project()
    with open(os.path.join(hc.DATA_DIR, 'projection_results.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False, default=float)
    print(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    figure(models, res)
