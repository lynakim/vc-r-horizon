#!/usr/bin/env python3
"""Build data/operator_times.csv: how long operators take to do common tasks by
driving a robot. The estimates in rebuild_dataset.py are built from these.

    python3 scripts/read_operator_times.py        (needs a network connection)

Two kinds of row:
  dataset  mean length of teleoperated demonstrations, computed here from the
           public episode lists (frames / recording rate)
  paper    an operator time printed in a paper, typed in below

Only datasets whose recording rate is confirmed by their paper are used. UMI's
cup dataset is left out for that reason: its metadata says 10 frames/s, which
would make each demonstration 48 s, but the paper collected 1,400 in 12
person-hours, at most 31 s each including resets.
"""

import csv
import json
import os
import re
import urllib.request

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'operator_times.csv')
COLS = ['ref', 'task', 'seconds', 'p10', 'p90', 'demonstrations', 'kind', 'source', 'url', 'notes']
HF = 'https://huggingface.co/datasets/'
RT1, BRIDGE = 'IPEC-COMMUNITY/fractal20220817_data_lerobot', 'IPEC-COMMUNITY/bridge_orig_lerobot'
BCZ, UR5 = 'IPEC-COMMUNITY/bc_z_lerobot', 'IPEC-COMMUNITY/berkeley_autolab_ur5_lerobot'

# ref, task, repo, frames per second, instruction pattern, source, notes
DATASETS = [
    ('rt1_all', 'One short instruction, all types', RT1, 3, '', 'RT-1 (2212.06817)', 'Public part of the RT-1 data'),
    ('rt1_pick', 'Pick up one object', RT1, 3, r'^pick (?!.*(place|from))', 'RT-1 (2212.06817)', ''),
    ('rt1_place', 'Pick one object and place it', RT1, 3, r'^pick .*(place|from)', 'RT-1 (2212.06817)', 'Many start inside a drawer or bowl'),
    ('bcz_pick', 'Pick up one object', BCZ, 10, '^pick', 'BC-Z (2202.02005)', ''),
    ('bcz_place', 'Pick one object and place it', BCZ, 10, '^(place|put)', 'BC-Z (2202.02005)', ''),
    ('bridge_all', 'One short instruction, all types', BRIDGE, 5, '', 'BridgeData V2 (2308.12952)', 'About 16% of the dataset is scripted, not teleoperated'),
    ('bridge_pick', 'Pick up one object', BRIDGE, 5,
     r'^(pick up|pick|grab|lift)\b(?!.*\b(put|place|and|to|on|in|into|move)\b)', 'BridgeData V2 (2308.12952)', ''),
    ('bridge_place', 'Pick one object and place it', BRIDGE, 5, '^(put|place|move)', 'BridgeData V2 (2308.12952)', ''),
    ('ur5_place', 'Pick one object and place it', UR5, 5, '^(put|take|pick)', 'Berkeley UR5 dataset', 'Same arm family as Form2Fit'),
    ('wipe_wine', 'Wipe up spilled wine', 'lerobot/aloha_mobile_wipe_wine', 50, '', 'Mobile ALOHA (2401.02117)', 'Fixed-length recordings'),
    ('rinse_pan', 'Rinse a pan and rack it', 'lerobot/aloha_mobile_wash_pan', 50, '', 'Mobile ALOHA (2401.02117)', 'Fixed-length recordings'),
    ('cabinet', 'Put a pot in a cabinet', 'lerobot/aloha_mobile_cabinet', 50, '', 'Mobile ALOHA (2401.02117)', 'Fixed-length recordings'),
    ('push_chairs', 'Push in chairs', 'lerobot/aloha_mobile_chair', 50, '', 'Mobile ALOHA (2401.02117)', 'Fixed-length recordings'),
    ('elevator', 'Call and enter an elevator', 'lerobot/aloha_mobile_elevator', 50, '', 'Mobile ALOHA (2401.02117)',
     'Fixed-length recordings. The first 45 s of 170 s recordings, which is what the policy was trained on'),
    ('cook_shrimp', 'Cook a shrimp', 'lerobot/aloha_mobile_shrimp', 50, '', 'Mobile ALOHA (2401.02117)', 'Fixed-length recordings'),
    ('one_leg', 'Attach one leg to a table top', 'IPEC-COMMUNITY/furniture_bench_dataset_lerobot', 10, 'one_leg',
     'FurnitureBench (2305.12821)', 'All randomness levels; the paper gives 37 s for low randomness'),
    ('battery', 'Slot a battery', 'lerobot/aloha_static_battery', 50, '', 'ACT / ALOHA (2304.13705)', 'Fixed-length recordings'),
]

PAPERS = [
    ('rotate_holodex', 'Rotate an object 90 degrees in a robot hand', 30, '', 'Holo-Dex (2210.06463), Table I', 'https://arxiv.org/abs/2210.06463', 'Expert operator; new users 125 s'),
    ('rotate_dime', 'Rotate an object 90 degrees in a robot hand', 60, '', 'DIME, as timed in Holo-Dex Table I', 'https://arxiv.org/abs/2210.06463', 'Expert operator. The DIME paper itself says 150 s'),
    ('rotate_dexpilot', 'Pick up a brick, rotate it 180 degrees in hand, put it down', 47, 6, 'DexPilot (1910.03135), completion-time table', 'https://arxiv.org/abs/1910.03135', 'Mean of two pilots (58 s and 36 s), successful trials only'),
    ('pour', 'Pour from a bottle into a cup', 14.9, '', 'BiDex (2411.13677), Table 1', 'https://arxiv.org/abs/2411.13677', 'Unit not printed; read as seconds'),
    ('high_five', 'Drive to a person and high-five', 40, '', 'Mobile ALOHA code, constants.py', 'https://github.com/MarkFzp/mobile-aloha', 'Recording length: 2,000 steps at 50 per second'),
]


def fetch(repo, name):
    req = urllib.request.Request(f'{HF}{repo}/resolve/main/meta/{name}', headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read().decode()


def episodes(repo, fps):
    """(instruction, seconds) for each demonstration."""
    info = json.loads(fetch(repo, 'info.json'))
    assert info['fps'] == fps, (repo, info['fps'])
    if repo.startswith('lerobot/'):      # only totals are listed; these recordings have a fixed length
        n = info['total_episodes']
        return [('', info['total_frames'] / n / fps)] * n
    rows = [json.loads(x) for x in fetch(repo, 'episodes.jsonl').splitlines() if x.strip()]
    return [(str(e['tasks'][0]).lower(), e['length'] / fps) for e in rows]


def main():
    cache, out = {}, []
    for ref, task, repo, fps, pattern, source, notes in DATASETS:
        if repo not in cache:
            cache[repo] = episodes(repo, fps)
        v = np.array([s for t, s in cache[repo] if re.search(pattern, t)])
        out.append([ref, task, round(v.mean(), 1), round(np.quantile(v, .1), 1), round(np.quantile(v, .9), 1),
                    len(v), 'dataset', source, HF + repo, notes])
    for ref, task, sec, n, source, url, notes in PAPERS:
        out.append([ref, task, sec, '', '', n, 'paper', source, url, notes])
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([COLS, *out])
    for r in out:
        print(f'{r[2]:6.1f} s  {r[0]:16s} {r[1]}  (n={r[5]})')


if __name__ == '__main__':
    main()
