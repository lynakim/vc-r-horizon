#!/usr/bin/env python3
"""Rebuild manipulation_horizons.csv from audited data.

Applies the inclusion criteria in inclusion_criteria.md:
  1. Real hardware, autonomously evaluated
  2. Systematic evaluation (documented protocol)
  3. N >= 10 real-world end-to-end trials
  4. Same task for rate and duration
  5. Grounded duration (4-value source)
  6. Operator time: how long a person takes driving the robot

Adds success_type (binary | rubric_progress), duration_clock (what the
duration measures; see horizon_core.py) and source_check (whether the row's rate
was confirmed against the paper's text in the December 2026 checks).

num_trials is None when the paper does not state it. Such rows fail criterion 3
and stay off the frontier.

is_frontier marks the REPORTED FRONTIER: real robot, >=50%, N>=10, duration on
the operator clock, one point per paper, non-decreasing over time. It is the
longest task in the published record, not any system's time horizon.
"""

import csv
import os
from datetime import datetime

OUT = os.path.join(os.path.dirname(__file__), '..', 'data', 'manipulation_horizons.csv')

COLS = [
    'date', 'system_name', 'paper_url', 'task_description',
    'human_time_seconds', 'time_low', 'time_high', 'human_time_source', 'duration_clock', 'confidence',
    'success_rate', 'num_trials', 'num_subtasks',
    'category', 'sim_or_real', 'hardware', 'data_quality',
    'is_frontier', 'success_type', 'source_check', 'notes',
]

# Each row is a dict matching the columns above (minus is_frontier, computed).
#
# Time policy (December 2026): human_time_seconds is OPERATOR time, how long a
# person takes to do the task by driving a robot, not with their own hands.
# Where the authors give no operator time, we estimate it from operator times
# measured on similar tasks (data/operator_times.csv). Building blocks, each the
# mean of the measured sources with their spread as the range:
#   pick up one object        7 s  (4-11)    rt1_pick, bcz_pick, bridge_pick
#   pick one and place it    15 s  (7-21)    rt1_place, bcz_place, bridge_place, ur5_place
#   turn an object in hand   45 s  (30-60)   rotate_holodex, rotate_dime, rotate_dexpilot
#   drive across a kitchen   10 s  (5-15)    our guess; no measured source
# time_low and time_high hold the resulting range, blank when the time is measured.
#
# Date policy: `date` is the day of first public disclosure — arXiv v1, or the
# official announcement where that came first (Dactyl, Gemini Robotics,
# π*0.6). Checked against arXiv's own records in December 2026. Results added
# in a later revision carry that revision's date (RL-100). In June 2026 the UMI row had been dated a
# full year late (2025-02 vs arXiv 2402.10329) and the GR-1 row cited a
# non-robotics paper entirely (replaced by a verified iDP3 row below).
ROWS = [
    # ============================================================
    # 2016 — early grasping era
    # ============================================================
    dict(date='2016-03-07', system_name='Levine et al. Grasping',
         paper_url='https://arxiv.org/abs/1603.02199',
         task_description='Grasp novel objects from a bin',
         human_time_seconds=7, time_low=4, time_high=11, human_time_source='analogue',
         confidence='high', success_rate=80, num_trials=100, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='Custom 7-DoF arms (14 robots)', data_quality='benchmark',
         success_type='binary',
         notes='80% on objects not seen in training, N=100, objects replaced after each grasp (Table 1: 20% failure). Without replacement: 82.5% over the first 30 grasps. num_trials previously held the 800k TRAINING grasps. Operator time is our estimate: picking up one object takes operators 7 s (4-11 s)'),

    # NOTE: All sim-only rows removed in May 2026 audit. The horizon analysis
    # is a real-world capability story; sim results don't anchor the frontier
    # and add visual noise without informing the doubling-time question.
    # Dropped: HER (2017), IKEA Furniture (2019, sim), ACRONYM (2020),
    # TransporterNet (2021), CLIPort (2021), PerAct (2022), RoboCerebra (2025),
    # VLABench (2025). FurnitureBench (real, 2023) and RT-X (real dataset
    # paper, 2023) are kept because their evaluations are real.

    # ============================================================
    # 2018 — grasping scaled, in-hand RL begins
    # ============================================================
    dict(date='2017-03-27', system_name='Dex-Net 2.0',
         paper_url='https://arxiv.org/abs/1703.09312',
         task_description='Grasp singulated known objects with adversarial geometry',
         human_time_seconds=7, time_low=4, time_high=11, human_time_source='analogue',
         confidence='high', success_rate=93, num_trials=80, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='ABB YuMi', data_quality='benchmark',
         success_type='binary',
         notes='93% on eight KNOWN objects with adversarial geometry, N=80 (Table V). Also 80% on ten novel household objects (N=50) and 94% on 40 unseen objects with the CEM planner (N=100). num_trials was 40. Operator time is our estimate: picking up one object takes operators 7 s (4-11 s)'),

    dict(date='2018-06-27', system_name='QT-Opt',
         paper_url='https://arxiv.org/abs/1806.10293',
         task_description='Vision-based closed-loop bin grasping of diverse objects',
         human_time_seconds=7, time_low=4, time_high=11, human_time_source='analogue',
         confidence='high', success_rate=96, num_trials=714, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='7x KUKA LBR IIWA + parallel-jaw gripper', data_quality='benchmark',
         success_type='binary',
         notes='96% on unseen objects: 7 robots x 102 attempts = 714. Bin emptying: 88% / 88% / 76%. num_trials previously held the 580k TRAINING grasps. Operator time is our estimate: picking up one object takes operators 7 s (4-11 s)'),

    dict(date='2018-07-30', system_name='OpenAI Dactyl - Block',
         paper_url='https://arxiv.org/abs/1808.00177',
         task_description='Reorient block to target face using in-hand manipulation',
         human_time_seconds=45, time_low=30, time_high=60, human_time_source='analogue',
         confidence='high', success_rate=100, num_trials=10, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='Shadow Dexterous Hand', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 80%, N=100, which the paper does not state). Table 3, block (state), 10 physical trials: 50, 41, 29, 27, 14, 12, 6, 4, 4, 1 consecutive rotations, so 10/10 trials reach at least one. Mean 18.8, median 13. Operator time is our estimate: turning an object in a robot hand takes expert operators 30-60 s on three later systems; we found no operator data for this hand; trial ends if a goal takes >80 s'),

    # ============================================================
    # 2019 — long-horizon dexterity, grasping novelty
    # ============================================================
    dict(date='2019-03-27', system_name='TossingBot',
         paper_url='https://arxiv.org/abs/1903.11239',
         task_description='Pick object and toss into target box (training objects)',
         human_time_seconds=10, time_low=6, time_high=15, human_time_source='analogue',
         confidence='high', success_rate=74, num_trials=1000, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='UR5 + RG2 parallel-jaw gripper', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 85%, N=10,000). 85% is throw accuracy GIVEN a successful grasp. 74% is DERIVED: 86.9% grasp x 84.7% throw on seen objects; 60% on unseen (73.2% x 82.3%). 1,000 test steps; 10k+ is training. Robot takes 5-6 s per grasp-then-throw. Operator time is our estimate: 7 s to pick plus about 3 s to throw'),

    # ============================================================
    # 2019–2021 — gap-fill rows added 2026-05-05. They
    # document that real-world progress did not stop between Dactyl
    # (Jul 2018) and SayCan (Apr 2022). Implicit BC
    # publishes teleoperation times; the others give no operator time.
    # ============================================================
    dict(date='2019-10-30', system_name='Form2Fit',
         paper_url='https://arxiv.org/abs/1910.13675',
         task_description='Kit assembly: assemble multi-object kit via shape-matching pretext',
         human_time_seconds=60, time_low=26, time_high=83, human_time_source='analogue',
         confidence='medium', success_rate=76, num_trials=20, num_subtasks=4,
         category='tabletop', sim_or_real='real',
         hardware='UR5e + suction gripper', data_quality='paper_demo',
         success_type='binary',
         notes='Dec 2026 correction (was 94%). The paper reports PER-OBJECT placement, not whole-kit completion. 76% is DERIVED: product of the four per-object rates for the 4-object kit (0.80 x 1.00 x 1.00 x 0.95, Table III, N=20), assuming independence. In the initial-conditions test, failed objects were reset by hand so runs could continue. Operator time is our estimate: four objects at 15 s each to pick and place (7-21 s)'),

    dict(date='2021-04-16', system_name='MT-Opt',
         paper_url='https://arxiv.org/abs/2104.08212',
         task_description='Lift any object (best of 12 tasks)',
         human_time_seconds=7, time_low=4, time_high=11, human_time_source='analogue',
         confidence='medium', success_rate=89, num_trials=100, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='7x KUKA LBR IIWA', data_quality='benchmark',
         success_type='binary',
         notes='89% on lift-any, N=100. Mean of the six lowest-data trained tasks is 50%. Novel tasks after fine-tuning: 92%, 79%, 60%. Operator time is our estimate: picking up one object takes operators 7 s (4-11 s)'),

    dict(date='2021-09-01', system_name='Implicit Behavioral Cloning',
         paper_url='https://arxiv.org/abs/2109.00137',
         task_description='Push blue block into a fixture (Insert-Blue)',
         human_time_seconds=22.1, human_time_source='published_baseline',
         confidence='high', success_rate=83, num_trials=60, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='xArm6', data_quality='benchmark',
         success_type='rubric_progress',
         notes='Dec 2026 correction (was 87%, N=50, 15 s, Franka). Real-robot table: Insert-Blue 83.3%, N=60, mean human teleop demo 22.1 s; partial insertion scores 0.5. Push-Red-then-Green 85.0% (19.1 s), Multimodal 88.3% (19.0 s), Sort-Blue-from-Yellow 48.3% (45.2 s). All four are in per_task_evaluations.csv'),

    dict(date='2021-10-12', system_name='RGB-Stacking',
         paper_url='https://arxiv.org/abs/2110.06192',
         task_description='Stack a red object on a blue one, with a green distractor',
         human_time_seconds=15, time_low=7, time_high=21, human_time_source='analogue',
         confidence='medium', success_rate=82, num_trials=1000, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='Rethink Sawyer + parallel-jaw gripper', data_quality='benchmark',
         success_type='binary',
         notes='82% (81.6%) on the five training triplets, 1,000 episodes per policy. Skill Generalisation 55.6%; zero-shot from simulation 67.9%. Trial limit 20 s. Operator time is our estimate: one pick and place'),

    # ============================================================
    # 2022 — VLA precursors and LLM-as-planner
    # ============================================================
    dict(date='2022-02-04', system_name='BC-Z',
         paper_url='https://arxiv.org/abs/2202.02005',
         task_description='Held-out tasks, zero-shot (one distractor)',
         human_time_seconds=11.5, human_time_source='published_baseline',
         confidence='high', success_rate=38, num_trials=None, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='12 robots (maker not named in paper)', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 44%, 8 s). 44% averages only held-out tasks with NON-ZERO success; over all held-out tasks it is 38% with one distractor and 32% with four or five. Trial count not stated. 11.5 s is the mean teleoperated demonstration. Bin-emptying demos take about 43 s'),

    dict(date='2022-04-04', system_name='SayCan',
         paper_url='https://arxiv.org/abs/2204.01691',
         task_description='Multi-step kitchen task: fetch and place (6-step end-to-end)',
         human_time_seconds=85, time_low=40, time_high=120, human_time_source='analogue',
         confidence='medium', success_rate=47, num_trials=15, num_subtasks=6,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Everyday Robots mobile manipulator', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 50%). Table 2, Long-Horizon family: 73% plan, 47% EXECUTE, in both mock and real kitchens, 15 instructions. The 74% earlier versions called "planning" is overall mock-kitchen EXECUTION across all 101 instructions. PaLM results were added in arXiv v2. No task duration in paper. Operator time is our estimate; see the RT-1 kitchen row, which ran the same 15 instructions'),

    dict(date='2022-07-12', system_name='Inner Monologue',
         paper_url='https://arxiv.org/abs/2207.05608',
         task_description='Two multi-step kitchen requests (throw away a soda; fetch something to clean a spill)',
         human_time_seconds=35, time_low=17, time_high=51, human_time_source='analogue',
         confidence='medium', success_rate=75, num_trials=None, num_subtasks=5,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Everyday Robots mobile manipulator', data_quality='benchmark',
         success_type='binary',
         notes='Off the frontier since Dec 2026. We had paired the 60.4% overall rate with a 90 s multi-step duration, but that rate averages eight instructions (Table 6), mostly single steps like "pick up a soda", and the 120 evaluations are shared by three methods. The mobile-manipulation family fits the duration and scores 75% (Table 3), but its trial count is not stated. The method got object recognition from a person. No task duration in paper. Operator time is our estimate: one object, built as in the RT-1 kitchen row'),

    # REMOVED Dec 2026: Code as Policies (arXiv 2209.07753). Its Sec IV limits
    # quantitative evaluation to SIMULATED tasks; the real-robot sections are
    # demonstrations without success rates (fails criterion 1). The 63% we had
    # recorded does not appear in the text we read.

    dict(date='2022-12-13', system_name='RT-1',
         paper_url='https://arxiv.org/abs/2212.06817',
         task_description='Single-step instructions seen in training',
         human_time_seconds=14.5, human_time_source='published_baseline',
         confidence='high', success_rate=97, num_trials=208, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='Everyday Robots', data_quality='benchmark',
         success_type='binary',
         notes='97% on over 200 seen instructions (36+35+35+48+18+36 = 208; trials per instruction not stated; 3,000 is the whole paper including baselines). 76% on unseen. 14.5 s is the mean of the 87,212 operator demonstrations the authors released. The 2-4 s in Sec 5.1 is people doing the task themselves'),

    dict(date='2022-12-13', system_name='RT-1 (kitchen tasks with SayCan)',
         paper_url='https://arxiv.org/abs/2212.06817',
         task_description='Multi-step kitchen requests (e.g. bring two sodas), avg 9.6 steps',
         human_time_seconds=85, time_low=40, time_high=120, human_time_source='analogue',
         confidence='medium', success_rate=67, num_trials=15, num_subtasks=10,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Everyday Robots mobile manipulator', data_quality='benchmark',
         success_type='binary',
         notes='Added Dec 2026. Table 6/11: 67% execution in each of two real kitchens on SayCan long-horizon instructions, 15 per kitchen. Average 9.6 steps, 2.4 of them manipulation (App D.3). No duration in paper. Operator time is OUR estimate: 2.4 objects, each one pick and place (15 s) plus two drives (about 10 s each, a guess)'),

    # ============================================================
    # 2023 — diffusion, ACT, RT-2
    # ============================================================
    dict(date='2023-03-07', system_name='Diffusion Policy',
         paper_url='https://arxiv.org/abs/2303.04137',
         task_description='Push-T: push a T block onto its outline, then clear the arm',
         human_time_seconds=20.3, human_time_source='published_baseline',
         confidence='high', success_rate=95, num_trials=20, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='UR5', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 88%, N=50, 45 s). Real Push-T, Table V: 95% of 20 trials; human demonstrations average 20.3 s, robot 22.9 s. Can and square sorting are simulation only. Mug flipping 90% (N=20), no duration'),

    dict(date='2023-04-23', system_name='ACT / ALOHA',
         paper_url='https://arxiv.org/abs/2304.13705',
         task_description='Slot battery into device (bimanual, ALOHA)',
         human_time_seconds=12, human_time_source='published_baseline',
         confidence='high', success_rate=96, num_trials=25, num_subtasks=3,
         category='tabletop', sim_or_real='real',
         hardware='ALOHA bimanual setup (ViperX 300)', data_quality='benchmark',
         success_type='binary',
         notes='96% on slot battery, N=25 (Table I). 12 s is the length of the authors’ released operator recordings for this task; the paper gives 8-14 s across tasks (Sec V-B). Others: put on shoe 92%, slide ziploc 88%, open cup 84%, prep tape 64%, thread velcro 20%'),

    dict(date='2023-05-09', system_name='TidyBot',
         paper_url='https://arxiv.org/abs/2305.05658',
         task_description='Find, pick and put away one object (per object, not whole room)',
         human_time_seconds=20, time_low=10, time_high=35, human_time_source='analogue',
         confidence='medium', success_rate=85, num_trials=240, num_subtasks=3,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Holonomic base + Kinova Gen3 7-DoF arm', data_quality='paper_demo',
         success_type='binary',
         notes='85.0% of 240 objects (8 scenarios x 3 runs x 10 objects, Sec 4.4). Dec 2026 correction: the link pointed to an unrelated physics paper, and N was 20. Robot takes 15-20 s per object. No whole-room success rate. Operator time is our estimate: one pick and place plus short drives'),

    dict(date='2023-07-28', system_name='RT-2',
         paper_url='https://arxiv.org/abs/2307.15818',
         task_description='Single-step instructions with unseen objects, backgrounds, environments',
         human_time_seconds=14.5, time_low=8, time_high=21, human_time_source='analogue',
         confidence='high', success_rate=62, num_trials=280, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='Everyday Robots', data_quality='benchmark',
         success_type='binary',
         notes='62% averaged over unseen objects, backgrounds and environments (over 280 tasks; trials per task not stated; 6,000 is the whole paper). Emergent tasks 60%. 14.5 s is RT-1’s operator time for the same skills'),

    dict(date='2023-05-22', system_name='FurnitureBench',
         paper_url='https://arxiv.org/abs/2305.12821',
         task_description='Attach one leg to a table top (one_leg, low randomness)',
         human_time_seconds=37, human_time_source='published_baseline',
         confidence='medium', success_rate=60, num_trials=10, num_subtasks=5,
         category='tabletop', sim_or_real='real',
         hardware='One Franka Panda, parallel gripper', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 15%, N=50, 900 s, 8 subtasks). 60% is a DERIVED lower bound: IQL trained on 2,000 mixed demos averages 4.6 of 5 phases over 10 episodes (Table IV), so at least 6 finished. The rate printed in the text, for half the data, is 40%. 37 s is the mean teleop demo, 374 steps at 10 Hz (Table II); the same table’s hours column implies about 75 s, but the 2,500 public recordings of this task average 41 s across all randomness levels, which supports 37. On whole furniture no policy completed even one join'),

    dict(date='2023-10-13', system_name='RT-X / Open X-Embodiment',
         paper_url='https://arxiv.org/abs/2310.08864',
         task_description='Single-step RT-1 skills (RT-1-X)',
         human_time_seconds=14.5, time_low=8, time_high=21, human_time_source='analogue',
         confidence='high', success_rate=73, num_trials=None, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='Everyday Robots (dataset spans 22 robot types)', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 70%, N=1,000, neither found). RT-1-X scores 73% and RT-2-X 91% on RT-1 skills (Table I); RT-2-X 75.8% on emergent skills. Trials per result not stated; 3,600 is the whole paper. 14.5 s is RT-1’s operator time'),

    # ============================================================
    # 2024 — VLA generalists, mobile bimanual, dexterous RL
    # ============================================================
    dict(date='2024-01-04', system_name='Mobile ALOHA',
         paper_url='https://arxiv.org/abs/2401.02117',
         task_description='Mobile bimanual: call elevator (full task, autonomous)',
         human_time_seconds=45, human_time_source='published_baseline',
         confidence='high', success_rate=95, num_trials=20, num_subtasks=4,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Mobile ALOHA (Trossen ViperX on AgileX base)', data_quality='paper_demo',
         success_type='binary',
         notes='Table 1: call elevator 95%, N=20. 45 s is the length of the authors’ released operator recordings (2,250 steps at 50 per second; fixed length). Earlier notes called it our estimate. The authors cut these to the first 45 s of 170 s recordings (truncate_data.py in their act-plus-plus code) and trained on the cut version. The user study (Sec 8) times novice teleoperators after practice at 28 s (wipe wine) and 36 s (use cabinet). Cook shrimp 40% on N=5 (below N=10 bar)'),

    dict(date='2024-01-04', system_name='Mobile ALOHA Cooking (Teleop)',
         paper_url='https://arxiv.org/abs/2401.02117',
         task_description='3-course Cantonese meal via TELEOPERATION (not autonomous)',
         human_time_seconds=3600, human_time_source='observed_demo',
         confidence='low', success_rate=0, num_trials=1, num_subtasks=15,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Mobile ALOHA', data_quality='public_demo',
         success_type='binary',
         notes='Reference only — teleoperated, not autonomous (disqualified by criterion 1). Included to flag the gap between viral demos and autonomous capability'),

    # Replaces the former "GR-1 Humanoid Manipulation" row (June 2026 audit):
    # that row cited arXiv 2312.15496 — a statistics paper, not robotics —
    # and its 70%/60s/3-step numbers could not be traced to any paper. The
    # matching real result is iDP3 (Fourier GR1 humanoid, pick&place / pour /
    # wipe), which evaluates each skill separately at N=10.
    dict(date='2024-10-14', system_name='iDP3 (Fourier GR1 humanoid)',
         paper_url='https://arxiv.org/abs/2410.10803',
         task_description='Pour water (single-skill, humanoid, cart-mounted base)',
         human_time_seconds=15, time_low=10, time_high=35, human_time_source='analogue',
         confidence='medium', success_rate=90, num_trials=10, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='Fourier GR1 humanoid (25-DoF, cart-mounted)', data_quality='benchmark',
         success_type='binary',
         notes='Table III: Pour 9/10 in the training scene. N=10 per task. The main Pick&Place benchmark is 75/139 = 54% per attempt. Operator time is our estimate: BiDex operators pour in 14.9 s. The two-step count is ours'),

    dict(date='2024-05-20', system_name='Octo',
         paper_url='https://arxiv.org/abs/2405.12213',
         task_description='Average over six fine-tuned setups',
         human_time_seconds=15, time_low=7, time_high=21, human_time_source='analogue',
         confidence='high', success_rate=72, num_trials=110, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='Nine setups incl. WidowX, UR5, ViperX, bimanual ALOHA', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026 correction (was 55%, N=100, neither in the paper). Table I average: insertion 70, coffee 75, baking 50, pick-up 60, coke 100, bimanual 80; 20 trials each, 10 for bimanual (App F-C). Project page gives zero-shot 50% WidowX, 70% UR5, 80% RT-1 robot. Operator time is our estimate: one pick and place'),

    dict(date='2024-06-13', system_name='OpenVLA',
         paper_url='https://arxiv.org/abs/2406.09246',
         task_description='WidowX / BridgeData V2 suite (17 tasks)',
         human_time_seconds=7.1, time_low=4, time_high=16, human_time_source='analogue',
         confidence='high', success_rate=71, num_trials=170, num_subtasks=1,
         category='tabletop', sim_or_real='real',
         hardware='WidowX (also Google robot, Franka)', data_quality='benchmark',
         success_type='rubric_progress',
         notes='Dec 2026 correction (was 65%, N=100). Table 4: 70.6%, 17 tasks x 10 trials, half credit on some tasks. Google robot 85.0% (N=60, binary); fine-tuned Franka 67.2% and 58.3%. 7.1 s is the mean BridgeData V2 demonstration, the same robot and task family'),

    # HIL-SERL: handover is the longest of its 100% tasks with a stated time.
    dict(date='2024-10-29', system_name='HIL-SERL',
         paper_url='https://arxiv.org/abs/2410.21845',
         task_description='Object handover (bimanual)',
         human_time_seconds=13.6, human_time_source='published_baseline',
         confidence='high', success_rate=100, num_trials=100, num_subtasks=3,
         category='tabletop', sim_or_real='real',
         hardware='Two robot arms (model not named in text)', data_quality='benchmark',
         success_type='binary',
         notes='Table 1a: 100% of 100 trials. 13.6 s is the trained ROBOT’s cycle time. An earlier note called the 16.1 s imitation baseline human time; it is another robot policy. Whole IKEA assembly 10/10, no duration given'),

    dict(date='2024-10-17', system_name='ALOHA Unleashed - Hang Shirt',
         paper_url='https://arxiv.org/abs/2410.13126',
         task_description='Hang shirt on hanger from messy initial state',
         human_time_seconds=120, human_time_source='published_baseline',
         confidence='high', success_rate=70, num_trials=20, num_subtasks=4,
         category='tabletop', sim_or_real='real',
         hardware='ALOHA 2', data_quality='benchmark',
         success_type='binary',
         notes='ShirtMessy, Table 1, N=20. 120 s is the evaluation TIMEOUT (Sec 4.1), not an operator time. Median teleop demo for the easier ShirtEasy variant is about 29 s (Sec 4.3)'),

    dict(date='2024-10-17', system_name='ALOHA Unleashed - Tie Shoelace',
         paper_url='https://arxiv.org/abs/2410.13126',
         task_description='Tie shoelaces (easy initial state)',
         human_time_seconds=80, human_time_source='published_baseline',
         confidence='high', success_rate=70, num_trials=20, num_subtasks=5,
         category='tabletop', sim_or_real='real',
         hardware='ALOHA 2', data_quality='benchmark',
         success_type='binary',
         notes='LaceEasy, Table 1, N=20. 80 s is the evaluation TIMEOUT'),

    dict(date='2024-10-17', system_name='ALOHA Unleashed - Gear Insert',
         paper_url='https://arxiv.org/abs/2410.13126',
         task_description='Insert at least one of three robot gears',
         human_time_seconds=80, human_time_source='published_baseline',
         confidence='high', success_rate=95, num_trials=20, num_subtasks=3,
         category='tabletop', sim_or_real='real',
         hardware='ALOHA 2', data_quality='benchmark',
         success_type='binary',
         notes='GearInsert-1 (at least one of three gears), Table 1. 80 s is the evaluation TIMEOUT for the full task. All three gears: 40%'),

    dict(date='2024-10-31', system_name='π0 (laundry folding)',
         paper_url='https://arxiv.org/abs/2410.24164',
         task_description='Post-train laundry folding (5-min episode timeout)',
         human_time_seconds=300, human_time_source='published_baseline',
         confidence='medium', success_rate=70, num_trials=10, num_subtasks=4,
         category='tabletop', sim_or_real='real',
         hardware='Franka / ALOHA / UR5 (8 embodiments)', data_quality='paper_demo',
         success_type='rubric_progress',
         notes='Score on a 4-point rubric, N=10. 300 s is the EPISODE CAP (15,000 steps, about 5 min), not an operator time. The per-task score is chart-only; 70% is our reading. Text supports "more than 50% of the maximum score across all of the tasks" (Fig 13 caption)'),

    dict(date='2024-02-07', system_name='ALOHA 2 (hardware platform)',
         paper_url='https://arxiv.org/abs/2405.02292',
         task_description='Hardware platform paper — no quantitative manipulation evaluation',
         human_time_seconds=0, human_time_source='defended_estimate',
         confidence='low', success_rate=0, num_trials=0, num_subtasks=0,
         category='tabletop', sim_or_real='real',
         hardware='ALOHA 2 bimanual platform', data_quality='public_demo',
         success_type='binary',
         notes='REFERENCE ONLY — ALOHA 2 is a hardware paper with no per-task evaluations. Benchmark numbers attributed to ALOHA 2 actually come from ALOHA Unleashed and Gemini Robotics. Excluded from frontier'),

    # ============================================================
    # 2025 — generalist VLAs, π series, humanoid
    # ============================================================
    dict(date='2024-02-15', system_name='UMI - Dish Washing',
         paper_url='https://arxiv.org/abs/2402.10329',
         task_description='Dish washing (7-step long horizon, hand-held gripper data)',
         human_time_seconds=60, time_low=45, time_high=120, human_time_source='analogue',
         confidence='medium', success_rate=70, num_trials=20, num_subtasks=7,
         category='tabletop', sim_or_real='real',
         hardware='Two UR5 arms', data_quality='benchmark',
         success_type='binary',
         notes='14/20 = 70% on seven-step dish washing, judged on the clean plate being racked. Others: cup arrangement 20/20, tossing 105/120 objects, cloth folding 14/20. Operator time is our estimate: rinsing a pan (22 s) and wiping up wine (26 s) on Mobile ALOHA cover most of the steps. UMI demonstrations use a hand-held gripper, which the paper finds over 3x faster than driving a robot'),

    dict(date='2025-03-12', system_name='Gemini Robotics - Lunch Box',
         paper_url='https://arxiv.org/abs/2503.20020',
         task_description='Pack lunch-box (multi-item, multi-step)',
         human_time_seconds=120, human_time_source='published_baseline',
         confidence='high', success_rate=100, num_trials=20, num_subtasks=6,
         category='tabletop', sim_or_real='real',
         hardware='ALOHA 2', data_quality='benchmark',
         success_type='binary',
         notes='100% binary, N=20 (Sec 4.1, App D.1.1). "Over 2 minutes", but the paper does not say whether that is robot or operator time'),

    # REMOVED Dec 2026: Figure 02 at BMW (figure.ai/news/production-at-bmw,
    # 2025-11-19). The page gives >99% as a TARGET and 84 s as a cycle-time
    # REQUIREMENT. It reports no measured success rate (fails criterion 2).

    dict(date='2025-04-22', system_name='π0.5 (in-home cleanup)',
         paper_url='https://arxiv.org/abs/2504.16054',
         task_description='Household cleanup in novel homes (items in drawer, laundry basket, dishes in sink)',
         human_time_seconds=210, human_time_source='published_baseline',
         confidence='medium', success_rate=70, num_trials=30, num_subtasks=8,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Franka + mobile base / ALOHA', data_quality='paper_demo',
         success_type='rubric_progress',
         notes='Dec 2026 correction (was 720 s). The "10 to 15 minutes" in the intro is not tied to any scored task (criterion 4 violation). The evaluated tasks last "about 2 to 5 minutes" (Sec V-A); 210 s is the midpoint, and the paper does not say what it measures. Per-task scores are chart-only; 70% is our reading. Progress rubric, 10 trials per task'),

    # ============================================================
    # Round 2 additions (May 2026)
    # ============================================================

    dict(date='2024-11-20', system_name='BiDex - Stack Cups',
         paper_url='https://arxiv.org/abs/2411.13677',
         task_description='Stack cups (autonomous bimanual dexterous policy)',
         human_time_seconds=15.5, human_time_source='published_baseline',
         confidence='medium', success_rate=70, num_trials=20, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='Two xArm6 + LEAP hands', data_quality='benchmark',
         success_type='binary',
         notes='Dec 2026: switched from Lift Pot (15/20, no duration) to cup stacking, 14/20, because its teleoperation time is published: 15.5 (Tables 1-2, unit not printed; read as seconds). Bottle pouring 16/20, 14.9'),

    dict(date='2025-03-07', system_name='BEHAVIOR Robot Suite - Put Items onto Shelves',
         paper_url='https://arxiv.org/abs/2503.05652',
         task_description='Put items onto shelves (single-stage household)',
         human_time_seconds=60, human_time_source='published_baseline',
         confidence='high', success_rate=93, num_trials=15, num_subtasks=2,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Galaxea R1 (bimanual + mobile + torso)', data_quality='benchmark',
         success_type='binary',
         notes='93% entire-task (14/15), Table A.XII. 60 s is the average human completion time of teleoperated demonstrations (App D.1). Teleoperators themselves: 89% (93/104)'),

    dict(date='2025-03-07', system_name='BEHAVIOR Robot Suite - Take Trash Outside',
         paper_url='https://arxiv.org/abs/2503.05652',
         task_description='Take trash outside (mobile bimanual multi-stage)',
         human_time_seconds=130, human_time_source='published_baseline',
         confidence='high', success_rate=53, num_trials=15, num_subtasks=4,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Galaxea R1', data_quality='benchmark',
         success_type='binary',
         notes='53% entire-task (8/15), Table A.XI. 130 s is the average human completion time of teleoperated demonstrations (App D.1). Teleoperators themselves: 76% (96/127)'),

    dict(date='2025-03-07', system_name='BEHAVIOR Robot Suite - Clean House After a Wild Party',
         paper_url='https://arxiv.org/abs/2503.05652',
         task_description='Clean house after wild party (6-stage household)',
         human_time_seconds=210, human_time_source='published_baseline',
         confidence='high', success_rate=40, num_trials=15, num_subtasks=6,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Galaxea R1', data_quality='benchmark',
         success_type='binary',
         notes='40% entire-task (6/15), Table A.IX. 210 s is the average human completion time of teleoperated demonstrations (App D.1). Teleoperators themselves: 68% (50/73)'),


    dict(date='2025-03-07', system_name='BEHAVIOR Robot Suite - Clean the Toilet',
         paper_url='https://arxiv.org/abs/2503.05652',
         task_description='Clean the toilet (6-stage household)',
         human_time_seconds=120, human_time_source='published_baseline',
         confidence='high', success_rate=53, num_trials=15, num_subtasks=6,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Galaxea R1', data_quality='benchmark',
         success_type='binary',
         notes='Added Dec 2026. 53% entire-task (8/15), Table A.X. 120 s is the average human completion time of teleoperated demonstrations (App D.1). Teleoperators themselves: 61% (100/164)'),

    dict(date='2025-03-07', system_name='BEHAVIOR Robot Suite - Lay Clothes Out',
         paper_url='https://arxiv.org/abs/2503.05652',
         task_description='Lay clothes out (4-stage household)',
         human_time_seconds=120, human_time_source='published_baseline',
         confidence='high', success_rate=53, num_trials=15, num_subtasks=4,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Galaxea R1', data_quality='benchmark',
         success_type='binary',
         notes='Added Dec 2026. 53% entire-task (8/15), Table A.XIII. 120 s is the average human completion time of teleoperated demonstrations (App D.1). Teleoperators themselves: 50% (54/108)'),

    dict(date='2025-03-09', system_name='AgiBot World / GO-1 - Fold Shorts',
         paper_url='https://arxiv.org/abs/2503.06669',
         task_description='Fold shorts (humanoid bimanual)',
         human_time_seconds=45, time_low=30, time_high=60, human_time_source='analogue',
         confidence='low', success_rate=66, num_trials=30, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='G1 humanoid (AgiBot fleet)', data_quality='benchmark',
         success_type='rubric_progress',
         notes='RATE UNCONFIRMED. 66% is one of five GO-1 scores in Fig 5 (60, 66, 67, 98, 100) and the text does not say which is Fold Shorts. Partial credit, N=30 (10 seen setup, 20 varied). The 51% in earlier notes belongs to a different model. Operator time is our estimate: the paper says most of its demonstrations run 30-60 s'),

    dict(date='2025-03-04', system_name='Reactive Diffusion Policy - Bimanual Lifting',
         paper_url='https://arxiv.org/abs/2503.02881',
         task_description='Bimanual lifting (clamp + lift coordinated, soft and hard cups)',
         human_time_seconds=15, time_low=7, time_high=21, human_time_source='analogue',
         confidence='medium', success_rate=70, num_trials=20, num_subtasks=2,
         category='tabletop', sim_or_real='real',
         hardware='Bimanual Flexiv Rizon 4', data_quality='benchmark',
         success_type='rubric_progress',
         notes='Table IV, RDP with force: average score 0.70 (soft cup 0.80, hard 0.60), N=20; half credit if the cup is partly crushed. Lifted at all: 90%. Operator time is our estimate: one pick and place'),

    dict(date='2025-05-28', system_name='DexUMI - Kitchen',
         paper_url='https://arxiv.org/abs/2505.21864',
         task_description='Kitchen 4-stage: turn off knob → pick-place pan → pick salt → sprinkle',
         human_time_seconds=40, time_low=20, time_high=60, human_time_source='analogue',
         confidence='medium', success_rate=75, num_trials=20, num_subtasks=4,
         category='tabletop', sim_or_real='real',
         hardware='UR5 + XHand', data_quality='benchmark',
         success_type='binary',
         notes='75% end to end, 15/20 (Table 1). Accumulated stage rates: knob 95%, pan 95%, salt 75% (earlier notes had another column). Operator time is our estimate: two picks or turns (7 s each), one pick and place (15 s), sprinkling (about 10 s)'),

    dict(date='2025-07-07', system_name='TRI LBM - CutAppleInSlices',
         paper_url='https://arxiv.org/abs/2507.05331',
         task_description='Cut apple into slices (longest LBM task: corer + knife + slice + wipe)',
         human_time_seconds=180, human_time_source='published_baseline',
         confidence='low', success_rate=30, num_trials=50, num_subtasks=7,
         category='tabletop', sim_or_real='real',
         hardware='Bimanual Franka FR3', data_quality='benchmark',
         success_type='rubric_progress',
         notes='RATE UNCONFIRMED. Success and completion for this task appear only in a chart (Fig 4); 30% is our reading. At least one rollout succeeded (Fig S6b), so the earlier note of ~0% was too strong. 180 s is the caption’s "up to 3 minutes", an upper bound on an unstated clock. N=50'),

    dict(date='2026-03-10', system_name='RL-100 - Box Folding',
         paper_url='https://arxiv.org/abs/2510.14830',
         task_description='Box folding (long-horizon contact-rich, RL-100 CM)',
         human_time_seconds=41.4, human_time_source='published_baseline',
         confidence='high', success_rate=100, num_trials=50, num_subtasks=4,
         category='tabletop', sim_or_real='real',
         hardware='Two UR5 arms', data_quality='benchmark',
         success_type='binary',
         notes='Table 1, arXiv v4 (2026-03-10; project page 2026-01-28): 50/50. Not in v1-v3, so the row was misdated to Oct 2025. 41.4 s is ROBOT time (45.6 s for the slower policy). Teleop demos: 200 in 3 h, so at most about 54 s each. The "1000/1000 mall trials" in earlier notes merged two separate facts'),

    dict(date='2025-11-17', system_name='π*0.6 (single-shirt fold)',
         paper_url='https://arxiv.org/abs/2511.14759',
         task_description='Fold single orange t-shirt collar-up (failure-mode-removal ablation)',
         human_time_seconds=200, human_time_source='published_baseline',
         confidence='high', success_rate=97, num_trials=50, num_subtasks=4,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Mobile bimanual robot', data_quality='paper_demo',
         success_type='binary',
         notes='97% binary success (Sec VI-C4) on a single fixed shirt. 200 s is the SUCCESS DEADLINE, not an operator time. Evaluation N not stated in the body text; 50 is unverified'),

    dict(date='2025-11-17', system_name='π*0.6 (espresso)',
         paper_url='https://arxiv.org/abs/2511.14759',
         task_description='Make espresso (grind+tamp+extract+clean), 200s timeout',
         human_time_seconds=200, human_time_source='published_baseline',
         confidence='medium', success_rate=90, num_trials=414, num_subtasks=5,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Mobile bimanual robot', data_quality='paper_demo',
         success_type='binary',
         notes='Dec 2026 correction: BINARY success, not a rubric (Sec VI-C). Text says "90%+ range"; exact rate is chart-only. 200 s is the SUCCESS DEADLINE. N from appendix, unverified'),

    dict(date='2025-11-17', system_name='π*0.6 (diverse laundry)',
         paper_url='https://arxiv.org/abs/2511.14759',
         task_description='Diverse laundry items (11 categories) including button-up shirt',
         human_time_seconds=500, human_time_source='published_baseline',
         confidence='medium', success_rate=75, num_trials=450, num_subtasks=5,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Mobile bimanual robot', data_quality='paper_demo',
         success_type='binary',
         notes='Dec 2026 correction: BINARY success, not a rubric (Sec VI-C). Rate is chart-only (text says only that it is below the 90%+ range); 75% is our reading. 500 s is the SUCCESS DEADLINE. N from appendix, unverified'),


    dict(date='2026-12-16', system_name='π1 (putting away laundry)',
         paper_url='https://www.pi.website/download/pi1.pdf',
         task_description='Fold and put away laundry in an unseen bedroom (fine-tuned)',
         human_time_seconds=1560, human_time_source='published_baseline',
         confidence='high', success_rate=61, num_trials=18, num_subtasks=0,
         category='mobile_manipulation', sim_or_real='real',
         hardware='Mobile bimanual robot', data_quality='benchmark',
         success_type='rubric_progress',
         notes='Fig 11: 61% task progress, n=18, after fine-tuning on the task family. ~26 min is median ROBOT wall-clock time of successful or near-successful trials. Compare the same model on the shared suite: 50% horizon of 6m53s teleop time (data/physical_task_horizons.csv)'),
]


# What each published duration actually measures. Rows whose time is our own
# estimate (human_time_source 'analogue' or 'defended_estimate') must estimate
# OPERATOR time, so they are 'teleop_estimate' and need no entry. Every other row
# must be listed, so a new row cannot enter the dataset without someone deciding
# what its clock is.
DURATION_CLOCK = {
    'RT-1': 'teleop_measured',
    'Mobile ALOHA': 'teleop_measured',
    'BC-Z': 'teleop_measured',
    'Implicit Behavioral Cloning': 'teleop_measured',
    'Diffusion Policy': 'teleop_measured',
    'BiDex - Stack Cups': 'teleop_measured',
    'ACT / ALOHA': 'teleop_measured',
    'BEHAVIOR Robot Suite - Put Items onto Shelves': 'teleop_measured',
    'BEHAVIOR Robot Suite - Take Trash Outside': 'teleop_measured',
    'BEHAVIOR Robot Suite - Clean House After a Wild Party': 'teleop_measured',
    'BEHAVIOR Robot Suite - Clean the Toilet': 'teleop_measured',
    'BEHAVIOR Robot Suite - Lay Clothes Out': 'teleop_measured',
    'ALOHA Unleashed - Hang Shirt': 'deadline',
    'ALOHA Unleashed - Tie Shoelace': 'deadline',
    'ALOHA Unleashed - Gear Insert': 'deadline',
    'π0 (laundry folding)': 'deadline',
    'π*0.6 (single-shirt fold)': 'deadline',
    'π*0.6 (espresso)': 'deadline',
    'π*0.6 (diverse laundry)': 'deadline',
    'HIL-SERL': 'robot_runtime',
    'RL-100 - Box Folding': 'robot_runtime',
    'π1 (putting away laundry)': 'robot_runtime',
    'Mobile ALOHA Cooking (Teleop)': 'unstated',
    'FurnitureBench': 'teleop_measured',
    'Gemini Robotics - Lunch Box': 'unstated',
    'π0.5 (in-home cleanup)': 'unstated',
    'TRI LBM - CutAppleInSlices': 'unstated',
}

# Every source was re-read against its paper in the December 2026 checks (all by
# Claude, none by a person). These rows keep a rate that the text does not
# confirm: it is our reading of a chart, or cannot be tied to the task.
RATE_UNCONFIRMED = {
    'π0 (laundry folding)',
    'π0.5 (in-home cleanup)',
    'π*0.6 (diverse laundry)',
    'AgiBot World / GO-1 - Fold Shorts',
    'TRI LBM - CutAppleInSlices',
}


def assign_clocks(rows):
    for r in rows:
        if r['human_time_source'] in ('analogue', 'defended_estimate'):
            r['duration_clock'] = 'teleop_estimate'
            assert r['human_time_seconds'] == 0 or r['time_low'] <= r['human_time_seconds'] <= r['time_high'], r['system_name']
        else:
            r['duration_clock'] = DURATION_CLOCK[r['system_name']]
        r['source_check'] = ('rate_unconfirmed' if r['system_name'] in RATE_UNCONFIRMED
                             else 'checked_2026-12')


def compute_is_frontier(rows):
    """Flag the reported frontier (operator clock, >=50%) using the shared rule."""
    import pandas as pd
    from horizon_core import frontier

    df = pd.DataFrame(rows)
    df['date'] = pd.to_datetime(df['date'])
    on = set(frontier(df)['system_name'])
    for r in rows:
        r['is_frontier'] = r['system_name'] in on


def main():
    assign_clocks(ROWS)
    compute_is_frontier(ROWS)

    with open(OUT, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=COLS)
        writer.writeheader()
        for r in ROWS:
            r['is_frontier'] = 'TRUE' if r['is_frontier'] else 'FALSE'
            writer.writerow({c: r.get(c, '') for c in COLS})

    n_frontier = sum(1 for r in ROWS if r['is_frontier'] == 'TRUE')
    n_real = sum(1 for r in ROWS if r['sim_or_real'] == 'real')
    n_sim = sum(1 for r in ROWS if r['sim_or_real'] == 'sim')
    n_rubric = sum(1 for r in ROWS if r.get('success_type') == 'rubric_progress')

    print(f'Wrote {len(ROWS)} rows to {OUT}')
    print(f'  real: {n_real}  sim: {n_sim}')
    print(f'  on frontier: {n_frontier}')
    print(f'  rubric_progress: {n_rubric}')
    print()
    print('Frontier (chronological):')
    for r in ROWS:
        if r['is_frontier'] == 'TRUE':
            print(f"  {r['date']}  {r['system_name']:35s}  {r['human_time_seconds']:>5g}s  {r['success_rate']:>3}%  ({r.get('success_type','binary')})")


if __name__ == '__main__':
    main()
