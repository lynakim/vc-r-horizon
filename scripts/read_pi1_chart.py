#!/usr/bin/env python3
"""Read model horizons off Figure 7 of the pi-1 paper (page 9).

The paper prints horizons for seven of the nine models it plots. pi-0 and
pi-0.6 appear only in the chart. The figure is vector art, so marker positions
are exact and only the axis calibration is ours; it uses the printed ticks.

    python3 scripts/read_pi1_chart.py path/to/pi1.pdf      (needs pypdf)

The PDF is at https://www.pi.website/download/pi1.pdf and is not kept here.
Output is copied by hand into data/physical_task_horizons.csv.
"""

import math
import re
import sys
from datetime import date, timedelta

import numpy as np
from pypdf import PdfReader

PRINTED = {'π0.5': 8, 'π0.7': 39, 'π1-dev1': 71, 'π1-dev2': 130, 'π1': 413,
           'GPT-6.2 Astra': 32, 'Fable 5.2': 20}
PRINTED_RATE = {'π0.5': 3.3, 'π0.7': 9.9, 'π1': 30.6, 'GPT-6.2 Astra': 4.6, 'Fable 5.2': 2.3}
# Order in which each panel draws its markers, checked against the labels.
LEFT = ['Fable 5.2', 'GPT-6.2 Astra', 'π0', 'π0.5', 'π0.6', 'π0.7', 'π1-dev1', 'π1-dev2', 'π1']
RIGHT = ['π1', 'π1-dev2', 'π1-dev1', 'π0.7', 'GPT-6.2 Astra', 'π0.6', 'Fable 5.2', 'π0.5', 'π0']
RATE = ['π1-dev2', 'π1-dev1', 'π0.7', 'π0.6', 'GPT-6.2 Astra', 'π0.5', 'Fable 5.2', 'π0', 'π1']
ANCHORS = {'π0.5': date(2025, 4, 22), 'π0.7': date(2026, 4, 16), 'π1': date(2026, 12, 16)}


def shapes(form):
    """(operator, line width, dashed, points) for each painted path."""
    out, pts, stack, w, dash = [], [], [], None, False
    for line in form.get_data().decode('latin1').split('\n'):
        t = line.split()
        if not t:
            continue
        op = t[-1]
        if op == 'q':
            stack.append((w, dash))
        elif op == 'Q' and stack:
            w, dash = stack.pop()
        elif op == 'w':
            w = float(t[0])
        elif op == 'd':
            dash = bool(re.search(r'\[\s*\d', line))
        elif op in ('m', 'l') and len(t) == 3:
            pts.append((float(t[0]), float(t[1])))
        elif op == 'c' and len(t) == 7:
            pts.append((float(t[4]), float(t[5])))
        elif op in ('S', 'B', 'f', 'n'):
            if pts:
                out.append((op, w, dash, pts))
            pts = []
    return out


def centre(pts):
    x, y = zip(*pts)
    return (min(x) + max(x)) / 2, (min(y) + max(y)) / 2


def main(path):
    forms = PdfReader(path).pages[8]['/Resources']['/XObject']
    left, right, rate = (shapes(forms[k].get_object()) for k in ('/Im7', '/Im8', '/Im10'))

    # Left panel: log time on x, ticks at 10 s and 10 min. Large markers sit on 50%.
    k = (282.0 - 102.23) / math.log(60)
    marks = [centre(p) for op, w, _, p in left if op == 'B' and w == 0.6]
    horizon = {n: 10 * math.exp((x - 102.23) / k) for n, (x, _) in zip(LEFT, marks)}

    # The fitted curves in that panel (121 points each, drawn in the same order)
    # are exact logistics in log time, so any other bar can be read off them.
    at_80 = {}
    for n, (_, _, _, p) in zip(LEFT, [s for s in left if s[0] == 'S' and len(s[3]) == 121]):
        x, y = np.array(p).T
        t, q = math.log(10) + (x - 102.23) / k, (221 - y) / 211
        b1, b0 = np.polyfit(t, np.log(q / (1 - q)), 1)
        assert np.abs(1 / (1 + np.exp(-(b0 + b1 * t))) - q).max() < 0.001, n
        assert abs(math.exp(-b0 / b1) / horizon[n] - 1) < 0.005, n
        at_80[n] = math.exp((math.log(4) - b0) / b1)

    # Right panel: log time on y (eight gridlines), date on x.
    ticks = {1: 190.5, 3: 163.68, 10: 134.28, 30: 107.46, 60: 90.54, 180: 63.72, 600: 34.32, 1800: 7.5}
    b, a = np.polyfit(list(ticks.values()), np.log(list(ticks)), 1)
    sec = lambda y: math.exp(a + b * y)
    marks = dict(zip(RIGHT, [centre(p) for op, _, _, p in right if op == 'B']))
    bars = dict(zip(RIGHT, [[sec(y) for _, y in p] for op, w, _, p in right if op == 'S' and w == 0.7]))
    start = ANCHORS['π0.5']
    m, c = np.polyfit([marks[n][0] for n in ANCHORS], [(d - start).days for d in ANCHORS.values()], 1)
    day = lambda x: start + timedelta(days=round(m * x + c))

    # Throughput panel: linear, 0 to 40 successes per hour.
    per_hour = {n: (190.5 - centre(p)[1]) / 4.575
                for n, (_, _, _, p) in zip(RATE, [s for s in rate if s[0] == 'B'])}

    print(f'{"model":14s} {"horizon":>8s} {"printed":>8s} {"at 80%":>7s} {"right panel":>12s} {"error bar":>15s} '
          f'{"plotted at":>11s} {"per hour":>9s} {"printed":>8s}')
    for n in reversed(RIGHT):
        x, y = marks[n]
        print(f'{n:14s} {horizon[n]:7.1f}s {PRINTED.get(n, "-"):>8} {at_80[n]:6.1f}s {sec(y):11.1f}s '
              f'{min(bars[n]):7.1f}-{max(bars[n]):6.1f}s {day(x)!s:>11s} {per_hour[n]:9.1f} {PRINTED_RATE.get(n, "-"):>8}')
        assert n not in PRINTED or abs(horizon[n] / PRINTED[n] - 1) < 0.02, n
        assert n not in PRINTED_RATE or abs(per_hour[n] - PRINTED_RATE[n]) < 0.06, n

    line = next(p for op, _, dash, p in right if op == 'S' and dash)
    months = (line[-1][0] - line[0][0]) * m / 30.4375
    print(f'\nPaper\'s dashed trend line: doubling every '
          f'{months / math.log2(sec(line[-1][1]) / sec(line[0][1])):.2f} months')


if __name__ == '__main__':
    main(sys.argv[1])
