#!/usr/bin/env python3
"""Robustness checks on the frontier doubling-time estimate.

Each check perturbs one methodological choice and refits the canonical
log-linear model (log duration ~ date) on the resulting ≥50% real-world
frontier:

  1. Timeout inflation — recent rows' "human-equivalent time" is mostly a
     robot episode timeout or robot runtime, while early rows use genuine
     human estimates. Robots run slower than humans (Epoch: 3–10x), so the
     recent end of the curve may be inflated in human-equivalent terms.
     We divide the timeout-derived durations by a slowdown factor k and refit.
  2. Strict record-breaking frontier — the canonical envelope admits ties
     (>= running max); a stricter frontier requires strictly longer tasks.
  3. All-points fit — regress on ALL eligible rows, not the envelope, since
     envelope fitting selects on extremes and can bias the slope.
  4. defended_estimate perturbation — multiply/divide every estimated human
     time by 2 and refit (published baselines untouched).
  5. Leave-one-out — drop each frontier point in turn, report the doubling
     time range.
  6. ≥80% binary-only — the high-reliability frontier restricted to binary
     task completion (no rubric rows).
"""

import os
import numpy as np
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'manipulation_horizons.csv')

# Rows whose human_time_seconds is a robot episode timeout or robot runtime
# rather than a measured/estimated human time. Kept explicit so the list is
# auditable. (π0.5 has no timeout in notes but its 720s is the paper's robot
# task runtime, Fig 1.)
TIMEOUT_DERIVED = [
    'ALOHA Unleashed - Hang Shirt',
    'ALOHA Unleashed - Tie Shoelace',
    'ALOHA Unleashed - Gear Insert',
    'π0 (laundry folding)',
    'π0.5 (bedroom cleanup)',
    'π0.6 (single-shirt fold)',
    'π0.6 (espresso)',
    'π0.6 (diverse laundry)',
    'TRI LBM - CutAppleInSlices',
]


def load():
    df = pd.read_csv(DATA_PATH)
    df['date'] = pd.to_datetime(df['date'])
    df['human_time_seconds'] = df['human_time_seconds'].astype(float)
    df['t'] = (df['date'] - pd.Timestamp('2015-06-01')).dt.days / 365.25
    return df


def eligible(df, thresh=50):
    out = df[(df['success_rate'] >= thresh)
             & (df['sim_or_real'] == 'real')
             & (df['num_trials'] >= 10)].copy()
    return out.sort_values('date')


def frontier(df, thresh=50, strict=False):
    pts, mx = [], 0
    for _, r in eligible(df, thresh).iterrows():
        ok = r['human_time_seconds'] > mx if strict else r['human_time_seconds'] >= mx
        if ok:
            mx = r['human_time_seconds']
            pts.append(r)
    return pd.DataFrame(pts)


def fit(points, label):
    if len(points) < 3:
        print(f"  {label}: N={len(points)} — too few to fit")
        return None
    t = points['t'].values
    ly = np.log(points['human_time_seconds'].values.astype(float))
    b, a = np.polyfit(t, ly, 1)
    pred = a + b * t
    r2 = 1 - ((ly - pred) ** 2).sum() / ((ly - ly.mean()) ** 2).sum()
    dbl = np.log(2) / b * 12
    print(f"  {label:<58s} doubling={dbl:5.1f}mo  R²={r2:.3f}  N={len(points)}")
    return dbl, r2, len(points)


def main():
    df = load()

    print("Baseline")
    fit(frontier(df), "canonical ≥50% real frontier (ties allowed)")

    print("\n1. Timeout-inflation sensitivity (divide timeout-derived rows by k)")
    for k in (1.5, 2.0, 3.0):
        d = df.copy()
        mask = d['system_name'].isin(TIMEOUT_DERIVED)
        d.loc[mask, 'human_time_seconds'] = d.loc[mask, 'human_time_seconds'] / k
        f = frontier(d)
        fit(f, f"k={k}: timeout rows scaled to human-equivalent")
        tail = f.tail(3)[['system_name', 'human_time_seconds']]
        print(f"      frontier tail: " + ", ".join(
            f"{r.system_name} ({r.human_time_seconds:.0f}s)" for r in tail.itertuples()))

    print("\n2. Strict record-breaking frontier (no ties)")
    fit(frontier(df, strict=True), "strictly increasing envelope")

    print("\n3. All eligible points (no envelope selection)")
    fit(eligible(df), "all ≥50% real N≥10 rows")

    print("\n4. defended_estimate perturbation")
    for mult, lbl in ((2.0, 'x2'), (0.5, '/2')):
        d = df.copy()
        mask = d['human_time_source'] == 'defended_estimate'
        d.loc[mask, 'human_time_seconds'] = d.loc[mask, 'human_time_seconds'] * mult
        fit(frontier(d), f"all defended_estimate times {lbl}")

    print("\n5. Leave-one-out on frontier points")
    f = frontier(df)
    dbls = []
    for i in range(len(f)):
        sub = f.drop(f.index[i])
        t = sub['t'].values
        ly = np.log(sub['human_time_seconds'].values.astype(float))
        b, _ = np.polyfit(t, ly, 1)
        dbls.append(np.log(2) / b * 12)
    names = f['system_name'].tolist()
    imax, imin = int(np.argmax(dbls)), int(np.argmin(dbls))
    print(f"  doubling range {min(dbls):.1f}–{max(dbls):.1f} mo "
          f"(slowest w/o {names[imax]}, fastest w/o {names[imin]})")

    print("\n6. ≥80% binary-only frontier")
    fit(frontier(df[df['success_type'] == 'binary'], thresh=80),
        "≥80% real, binary success only")
    print("\n   ≥50% binary-only frontier (for the binary-vs-rubric section)")
    fit(frontier(df[df['success_type'] == 'binary'], thresh=50),
        "≥50% real, binary success only")


if __name__ == '__main__':
    main()
