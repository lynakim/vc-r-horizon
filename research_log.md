# Research Log: Robot Manipulation Task Horizon

*Running record of key findings, data decisions, and notable results. Add entries when results are blog-post-worthy or when a decision has meaningful downstream consequences.*

---

## Entry — Two-year projection added to the post; reverses "we aren't going to extrapolate" (2026-12-16)

**Decision (Lyna):** the post should say what the findings imply if they are projected forward. The section "If the trend holds" replaces the line that said we wouldn't extrapolate.

**Method** (`scripts/project_horizons.py`, output in `data/projection_results.json`): start at π1's 413 s and hold one doubling time constant for 24 months. The record is 25.5 months long, so the figure and the table's two date columns stop there. Later crossing dates only show how far off a mark is.

| Scenario | Doubling | Dec 2027 | Dec 2028 | Passes 32 min |
|---|---|---|---|---|
| Five-model fit | 4.4 mo | 45 min | 5.0 h | Oct 2027 |
| Without π1 | 6.6 mo | 24 min | 1.4 h | Mar 2028 |
| Slow end of the fit's 95% interval | 10.7 mo | 15 min | 33 min | Dec 2028 |
| Reported frontier's pace | 23.8 mo | 10 min | 14 min | May 2031 |
| 80% mark at its own pace, from 23.5 s | 6.7 mo | 81 s | 4.6 min | Jul 2030 |

**How weak this is**
- The 95% prediction interval for December 2027 is 72 s to 9.4 h.
- Back-test: the fit through π0.7 predicts 87 s for π1's date, against 413 s measured (4.7x). The fit through π0.6 predicted 35 s for π0.7, against 39 s.
- π1 sits above the trend line (237 s). Starting from the line delays the five-model dates by 3.5 months.
- Before π1, every 80% value is below the suite's shortest task (8 s), so the 80% pace is the weakest input.

**Judgment calls to revisit**
- The "planning number" for the end of 2027 (25–45 min at 50%, a minute or two at 80%) is a judgment, not an output of the fit. The post says so.
- The slowest row uses the reported frontier's pace, which the entry below calls weak evidence. The post labels it a slow case, not an estimate. If the frontier's rate is ever dropped, this row goes too.

---

## Entry — Limits re-ranked; the record's growth rate is weak evidence (2026-12-16)

**Trigger:** Lyna asked for a sober account of the limits, worked into the next steps.

**New checks** (`frontier_stress()` in `scripts/analyze.py`, on operator times)

| Check | Result |
|---|---|
| Shuffle the dates of the 29 eligible rows, 3,000 times | median R² 0.82, against 0.74 in the real order. 70% of shuffles with at least four record points (61% of all shuffles) fit as well or better |
| Rank correlation of date and duration, all 29 eligible rows | 0.54 |
| One missed paper: 30 s in 2016 / 30 s in 2017 / 120 s in 2021 / 300 s in 2025 | 33.8 / 27.4 / 22.0 / 22.3 mo, against 23.8 |
| 95% (Wilson) range on each record point's success rate | falls below 50% for RT-1 kitchen (10/15: 42–85%) and BEHAVIOR trash (8/15: 30–75%) |

**Reading:** later papers do report longer tasks, but R² can't support a growth rate, because a running maximum only rises. An early missed result moves the rate more than a late one.

**Changes to the post:** limits are now ordered by which claims they threaten, starting with the absence of any finished-task horizon across robot models. A new "Next steps" section ties each step to a limit. The short version now says π1's suite is scored on steps completed.

**Decision (Lyna, 2026-12-17):** the short version keeps the record's doubling time, with its caveats in the same bullet: the 17–36 month range, six of seven times estimated, and a record can only rise.

---

## Entry — All durations now mean operator time; reported frontier 23.0 → 23.8 mo, N=10 → 7 (2026-12-16)

**Decision (Lyna):** every duration, including our own estimates, should be how long an operator takes to do the task by driving the robot, not how long a person takes by hand.

**Why it matters:** the frontier mixed the two. Our 23 estimates were by-hand guesses, while BEHAVIOR and FurnitureBench were operator times. The gap is large. RT-1's authors timed people at 2–4 s on its single-step instructions, and the 87,212 operator demonstrations they released average 14.5 s.

**Evidence:** `scripts/read_operator_times.py` works out demonstration lengths from public robot datasets and adds five times printed in papers or code. The output is `data/operator_times.csv`. Estimates are built from these parts:

| Part | Estimate | Measured values |
|---|---|---|
| Pick up one object | 7 s (4–11) | 3.7, 7.7, 10.8 |
| Pick up and place one object | 15 s (7–21) | 6.6, 14.2, 17.1, 20.8 |
| Turn an object in a robot hand | 45 s (30–60) | 30, 47, 60 |
| Drive across a kitchen | 10 s (5–15) | none; our guess |

**Frontier rows, before and after**

| Row | By hand | Operator | Still on the frontier? |
|---|---|---|---|
| Levine, Dex-Net 2.0, QT-Opt | 4 s | 7 s | yes |
| Dactyl block | 10 s | 45 s | yes |
| Form2Fit | 30 s | 60 s | yes |
| RT-1 kitchen | 30 s | 85 s (40–120) | yes |
| FurnitureBench | 37 s (already operator) | 37 s | no, below 85 s |
| Mobile ALOHA elevator | 45 s | 45 s, now measured | no |
| UMI dish washing | 60 s | 60 s | no |
| BEHAVIOR trash | 130 s (already operator) | 130 s | yes |

**Results**

| Quantity | Before | After |
|---|---|---|
| Reported frontier | 23.0 mo, R² 0.89, N=10 | 23.8 mo, R² 0.74, N=7 |
| Leave-one-out | 22.2–24.6 | 19.8–25.6 |
| Strict (no ties) | 25.7 | 29.4 |
| All estimates low / high | n/a | 24.0 / 27.8 |
| Each estimate random in its range, 95% | n/a | 21.6–36.3, median 27.0 |
| Measured operator times only | 16.4 (N=3) | 17.3 (N=4) |
| ≥70% / ≥80% | 24.9 / 25.7 | 33.6 / 35.5 |
| RT-1 kitchen at 40 / 120 / 139 s | n/a | 27.3 / 22.7 / 16.9 |
| All clocks mixed | 16.8 | 18.5 |

The central figure barely moved because short and long estimates rose together. The uncertainty is wider than the old 17–26 range suggested.

**The choice that matters most:** RT-1's kitchen requests. 85 s is 2.4 objects × (one 15 s pick and place + two 10 s drives). If all 9.6 steps took 14.5 s, the total would be 139 s, above BEHAVIOR's 130 s, and BEHAVIOR would drop off the frontier.

**Corrections found on the way**
- Mobile ALOHA's 45 s was called our estimate. It is exactly the length of the authors' operator recordings: the first 45 s of 170 s recordings, which is what they trained on. The other six task times in `per_task_evaluations.csv` match their recording lengths too. These are fixed-length recordings, so they are at or above the true task time.
- FurnitureBench's 37 s was in doubt because another column implies 75 s. The 2,500 public recordings of that task average 41 s across all randomness levels, which supports 37. The 75 s check is gone.
- ACT slot-battery goes from 11 s to 12 s, the released recordings' length.
- Mobile ALOHA now has operator times for all seven tasks but still can't support a success curve. Only Cook Shrimp is below 50%, with five trials. `curve_audit` now drops tasks with fewer than 10 trials. Counting it anyway puts the crossing at 196 s, far beyond the longest task (75 s).

**Weak spots**
- Nobody drove Dactyl's hand, so 45 s is borrowed from other hands and slightly different rotations.
- The same kind of task varies about threefold between datasets, mostly by robot and control method.
- About 16% of BridgeData V2 is scripted rather than teleoperated, which may pull its averages down.
- UMI's demonstrations used a hand-held gripper, which the paper finds over 3x faster than driving a robot. Our 60 s is for driving one.

---

## Entry — π0 and π0.6 read from the π1 paper's chart; suite trend 3.6 → 4.4 mo (2026-12-16)

**Trigger:** Comparing our method with the π1 release showed that its Figure 7 plots five released models. We had fitted only the three whose horizons are printed (π0.5, π0.7, π1).

**Method:** The figure is vector art, so `scripts/read_pi1_chart.py` takes marker positions straight from the PDF and calibrates them on the printed ticks. It returns all seven printed horizons to within 2% and all five printed throughputs to the printed decimal. The PDF isn't stored in the repo.

| | Horizon | Error bar on chart | Successes per hour |
|---|---|---|---|
| π0 (Oct 2024) | 7.2 s | 3–10 s | 2.1 |
| π0.6 (Nov 2025) | 24.5 s | 20–33 s | 5.5 |

**Result**

| Suite trend | Doubling |
|---|---|
| Five released models (used) | **4.4 mo**, R² 0.91, 95% interval 2.8–10.7 |
| Three printed models (before) | 3.6 mo |
| Without π1 | 6.6 mo |
| Leaving out any one model | 3.6–6.6 mo |
| π0 and π0.5 both at 4 s | 3.7 mo |
| The paper's own dashed line, as drawn | 4.39 mo |

The paper's line is an ordinary log-linear fit to the same five models: refitting with its plotted dates and values gives 4.39. It never prints a doubling time.

**At 80% of steps instead of 50%:** read off the same fitted curves, π1's horizon is 23.5 s and π0.7's is 7.0 s, so the lead is 3.4× instead of 10.6×. π1's plotted averages agree: 85% on tasks of about 16 s, 70% at about 39 s. Only π1 and π1-dev1 reach 80% on tasks as long as the suite's shortest (8 s). The rest, π0.7 included, are extrapolations.

**Corrections to the two entries below:** the growth interval no longer includes zero. The paper does show error bars, though it doesn't say what they are. Its curve is identifiable too: every plotted line matches a logistic in log time, the form we use for BEHAVIOR.

**Choices and loose ends**
- The paper's two horizon panels disagree slightly. π0.6 is 24.5 s on the left and 26.0 s on the right; Fable 5.2 is 19.9 s and 18.3 s, printed as 20. We use the left panel because it matches every printed value. The right panel's values give the same 4.4 months.
- The chart plots π0.6 at mid-October 2025. Its model card is dated 17 November 2025, which we use. This doesn't change the result either.
- π0's 7.2 s is below the suite's shortest task (8 s), so it is an extrapolation.

---

## Entry — Remaining 25 rows re-checked; Inner Monologue point invalid; reported frontier 18.3 → 23.0 mo (2026-12-16)

**Trigger:** The entry below left 25 rows unchecked, and only abstracts read for three more. All were read against the papers' text. Dates and titles of every arXiv source were also compared with arXiv's own records.

**Who checked:** Claude, with five subagents reading the papers. Claude re-read the passages that change a frontier point (RT-1, Inner Monologue, FurnitureBench) and several others (the three grasping papers, Implicit BC, Diffusion Policy, Figure 02, RL-100's dates). No person has repeated any of it.

**Correction to the entry below.** It kept Inner Monologue on the frontier at 90 s, 60%, and marked it fully checked. That was wrong. The 60.4% averages eight instructions, mostly single steps ("pick up a soda"), and the 120 evaluations are shared by three methods. Pairing it with 90 s breaks criterion 4. The multi-step family scores 75% with no stated trial count, so the row is now ineligible.

**What replaced it.** RT-1 ran SayCan's 15 long-horizon kitchen instructions at 67% execution in each of two real kitchens. The paper gives no duration.

**Judgment call: 30 s, not 90 s, for those kitchen tasks.** Ninety seconds was our guess from May. RT-1 says people did its single-step instructions in 2–4 s (Sec 5.1), that kitchen steps are of comparable scope (Sec 6.1), and that requests average 9.6 steps (App D.3), so 19–38 s. Walking between counters could push it higher. This choice moves the headline more than any other:

| Kitchen tasks at | Frontier doubling | N |
|---|---|---|
| 30 s (used) | 23.0 mo | 10 |
| 60 s | 20.5 mo | 8 |
| 90 s (old guess) | 18.5 mo | 7 |

Lowering it also lets FurnitureBench (37 s), Mobile ALOHA (45 s) and UMI (60 s) onto the frontier. A timed run of the 15 instructions would settle it.

**Results**

| Quantity | Before | After |
|---|---|---|
| Reported frontier, human clocks | 18.3 mo, R² 0.89, N=7 | 23.0 mo, R² 0.89, N=10 |
| Leave-one-out | 15.1–19.6 | 22.2–24.6 |
| Strict (no ties) | 20.5 | 25.7 |
| Estimates ×2 / ÷2 | 15.1 / 16.0 | 24.9 / 17.0 |
| ≥70% / ≥80% | 24.6 / 25.4 | 24.9 / 25.7 |
| Without the two derived rates | n/a | 22.2 |
| FurnitureBench at 75 s | n/a | 20.5 |
| All clocks mixed | 15.3 mo | 16.8 mo |
| BEHAVIOR horizon; π suite | 145 s; 3.6 mo | unchanged |

**Rates, trial counts and durations corrected**

| Row | Was | Now |
|---|---|---|
| Levine, QT-Opt | N = training grasps | 80%, N=100; 96%, N=714 |
| Dex-Net 2.0 | N=40 | N=80 |
| TossingBot | 85%, N=10,000 | 74% derived, N=1,000. 85% was throws given a grasp |
| Implicit BC | 87%, N=50, 15 s, Franka | 83%, N=60, 22.1 s teleop, xArm6 |
| RGB-Stacking | N=200 | N=1,000; two objects stacked, not three |
| BC-Z | 44%, 8 s | 38%, 11.5 s teleop. 44% dropped the tasks that scored zero |
| RT-1 single-step | 8 s, N=3,000 | 3 s measured, N=208 |
| RT-2 | 8 s, N=6,000 | 3 s, N=280 |
| RT-X | 70%, N=1,000 | 73%, N not stated |
| Diffusion Policy | 88%, N=50, 45 s | 95%, N=20, 20.3 s teleop |
| ACT | 14 s | 11 s, midpoint of 8–14 s |
| TidyBot | N=20, wrong paper linked | N=240, arXiv 2305.05658 |
| FurnitureBench | 15%, N=50, 900 s | ≥60% derived, N=10, 37 s teleop |
| Octo | 55%, N=100 | 72%, N=110 |
| OpenVLA | 65%, N=100, binary | 71%, N=170, partial credit |
| HIL-SERL | 14 s | 13.6 s. This and the 16.1 s baseline are robot times, so the earlier note calling the row "genuinely measured" human time was wrong |
| BiDex | Lift Pot 75%, 12 s | Stack Cups 70%, 15.5 s teleop |
| RL-100 | Oct 2025 | Mar 2026. Box folding first appears in arXiv v4 |

**Removed:** Figure 02 at BMW. Its >99% is a target and its 84 s a requirement; the page has no measured rate.

**Rates still unconfirmed (5, flagged `rate_unconfirmed`):** π0, π0.5, π\*0.6 diverse laundry and TRI LBM are our readings of charts. GO-1's 66% is one of five scores the text doesn't label. None is on the human-time frontier.

**Schema:** `num_trials` is blank when not stated. `duration_clock` gains `person_measured`. `source_check` is now `checked_2026-12` or `rate_unconfirmed`. Dates follow arXiv v1 to the day, unless an announcement came first.

**A second curve.** Implicit BC publishes teleoperation times for four real tasks. Its horizon is about 44 s (37–60 s, trial noise only), but three tasks take 19–22 s and two scores give partial credit, so it rests on one task. The claim below that BEHAVIOR is the only usable paper is superseded.

**Scale of the problem:** across both December checks, 24 of June's 47 rows had a rate, trial count or duration changed and 2 were removed.

---

## Entry — Rebuilt around the physical task horizon; five of eleven frontier points removed (2026-12-16)

**Trigger:** Physical Intelligence published π1 ([post](https://www.pi.website/blog/pi1), [paper](https://www.pi.website/download/pi1.pdf)), which measures a task horizon for robots: every model on the same 300+ unseen prompts, score plotted against human teleoperation time, horizon read off at 50%. That is a different quantity from the one this project had been calling a "horizon", which was the longest task any paper reported.

**What changed in the approach**

- The project now separates the **physical task horizon** (one system, many tasks, fitted curve) from the **reported frontier** (longest single published task). They are never fitted together.
- Every duration now carries a `duration_clock`. Only human clocks (`person_estimate`, `teleop_measured`) can be on the frontier.
- At most one frontier point per paper.

**What happened to the June 2026 frontier**

| Point | Was | Outcome |
|---|---|---|
| Levine, QT-Opt | 4 s | Kept. Levine's 80% is not in the abstract, so it is unconfirmed |
| Dex-Net 2.0 | 4 s | Kept. The 93% is on eight *known* adversarial objects, not novel ones |
| Dactyl block | 10 s, 80%, N=100 | Kept at 100%, N=10. All ten physical trials reached at least one rotation |
| Form2Fit | 30 s, 94% | Kept at 76%. 94% was per-object placement; 76% is our product of the four per-object rates |
| SayCan | 90 s, 50% | **Removed.** Long-horizon execution is 47% |
| Inner Monologue | 90 s, 69% | Kept at 60% (60.4% over 120 real-kitchen evaluations). 69% not found |
| Code as Policies | 120 s, 63% | **Removed from the dataset.** Quantitative results are simulation only; 63% not found |
| ALOHA Unleashed | 120 s | **Removed.** 120 s is the evaluation timeout |
| π0 laundry | 300 s | **Removed.** 300 s is the episode cap |
| π0.5 | 720 s | **Removed, and duration changed to 210 s.** "10 to 15 minutes" is in the introduction and not tied to a scored task. Evaluated tasks last "about 2 to 5 minutes" |

BEHAVIOR's take-trash-outside (130 s, 53%) joins the frontier.

**Other corrections:** π0.6 renamed π\*0.6 and marked binary (it was tagged as rubric-scored). Its 200/500/600 s are success deadlines. Mobile ALOHA's 45 s elevator and 26 s wine-wiping times were labelled as published and are our estimates. Two BEHAVIOR tasks and π1's fine-tuned laundry result were added. Dataset: 47 → 49 rows, 40 sources.

**Results** (`data/analysis_results.json`)

| Quantity | Value |
|---|---|
| π0.5 → π0.7 → π1 horizon | 8 s → 39 s → 413 s; 3.6 mo doubling, N=3, 95% CI on growth includes zero |
| BEHAVIOR Robot Suite, whole-task | 50% at 145 s (115–220 s, trial noise only); 80% at 75 s |
| Reported frontier, human clocks | 18.3 mo, R² 0.89, N=7; leave-one-out 15.1–19.6; strict 20.5 |
| Same, our estimates ×2 / ÷2 | 15.1 / 16.0 mo (at ×2, BEHAVIOR falls off the frontier) |
| Same, ≥70% / ≥80% | 24.6 / 25.4 mo |
| All clocks mixed | 15.3 mo, R² 0.95, N=10, ending at 1,560 s |

**Claims retired from the blog**

- "Doubling every 15.2 months" and "12-minute tasks".
- "By binary completion the field is at ~3 minutes; the extension is carried by rubrics." π\*0.6 is binary at a 500 s deadline. The real problem was clocks.
- "ALOHA Unleashed is the one paper that gives a clean per-paper fit." Its durations are timeouts with two distinct values. BEHAVIOR is the usable one.
- The "two stalls" story, which leaned on SayCan and Code as Policies.
- "Robots used to be ahead of LLMs", "2.5x slower than LLMs", and the METR overlay figure. They compared a frontier with a fitted horizon.
- The subtask-count frontier and the fixed-band reliability trend. Both used the rows above.

**Not re-checked:** 25 rows, marked `not_rechecked`. The December pass was done by Claude reading arXiv and Physical Intelligence text, with chart-only values left as earlier readings. No one has checked it by hand.

**Definition note:** the π1 paper gives its horizon two ways. Section 4 says the duration at which there is a 50% chance of completing more than half the steps. Section 5.1 and the post say the duration at which fitted average progress is 50%. These need not be equal. We quote its numbers as published.

**Superseded files:** `figures/archive/pre_pi1_2026-06/` and `archive/scripts/pre_pi1_2026-06/`.

**v2 not touched.** Its protocol forbids drafting a narrative before Gate 9 and treats these numbers only as leads. π1 postdates its 2026-09-05 cutoff.

---

## Entry — Full pre-publication review: data bugs fixed, headline 14.9 → 15.2 mo, METR v1.1 adopted, robustness suite added (2026-06-10)

**Trigger:** Paper-submission-style review of the whole project before publishing.

**Data bugs found and fixed (all in `rebuild_dataset.py`):**

1. **GR-1 row removed — bogus citation.** The row cited arXiv 2312.15496, which is a *statistics paper* (Chatterjee's correlation), and its 70%/60s/3-step numbers traced to no findable paper. Replaced with a verified iDP3 row (arXiv 2410.10803, Fourier GR1 humanoid; Tab. III: Pour 9/10, Pick&Place 9/10, Wipe 10/10, N=10/task; categorized fixed-base since the cart is pushed manually).
2. **UMI dated a year late** (2025-02 → 2024-02-15; arXiv 2402.10329). UMI is now on the ≥70% frontier.
3. **Dex-Net row renamed and re-dated** ("Dex-Net 2.0/4.0", 2018-01 → "Dex-Net 2.0", 2017-03-27): the cited result (93%, arXiv 1703.09312) is Dex-Net 2.0.
4. Month-level date corrections vs arXiv v1: TossingBot, Inner Monologue, Diffusion Policy, ACT/ALOHA, FurnitureBench. Date policy (arXiv v1 / first announcement) now documented at the top of ROWS.
5. **Latent frontier-filter bug:** `compute_frontier` in analyze.py / plot_horizons.py / analyze_doubling_time.py didn't enforce criterion 3 (N≥10) while rebuild_dataset.compute_is_frontier did. No row was affected today; filters now aligned.

**Headline impact:** ≥50% real-world doubling 14.9 → **15.2 months** (R² 0.93, N=11, bootstrap CI 12.6–18.8). Frontier composition unchanged. Threshold scan on corrected data: ≥70% 17.6 (R² 0.85), ≥80% 21.2 (R² 0.93), ≥90% 19.9, ≥95% 15.4. Binary-only ≥50%: 18.5 (R² 0.90). The old "≥80–95% is the cleanest fit (R²≈0.95)" claim is retired — post gap-fill, ≥50% and ≥80% fit equally well (≈0.93).

**METR comparison moved to Horizon v1.1.** The blog/figure now use METR's published per-model 50% horizons (`benchmark_results_1_1.yaml`, verified against source 2026-06-10, incl. Claude Mythos preview at ~17.4 hr) with their all-time doubling of 187.8 days ≈ 6.2 mo for the overlay line slope (intercept least-squares through the 26 points; line-only display per review decision). Ratio: 15.2/6.2 ≈ **2.5x slower** (was "2.1x vs ~7 mo").

**New: `scripts/robustness_checks.py`** (results in blog "Robustness checks"):
- **Timeout inflation** (the review's most important methodological finding): recent rows' human-equivalent times are mostly robot episode timeouts/runtimes, early rows are true human estimates; robots run 3–10x slower than humans, so the recent end is inflated. Dividing the nine timeout-derived rows by k gives 15.1 mo (k=1.5), 15.9 (k=2), 17.1 (k=3). Rate robust; current *level* is ~4–12 min depending on correction. Reported in blog Limitations + Robustness.
- Strict no-ties frontier: 15.2 mo, R² 0.99, N=7. Leave-one-out: 14.2–16.1. defended_estimate ×2 / ÷2: 15.9 / 13.3. All-points (non-envelope) fit: 24.4 mo, R² 0.38 — envelope-selection caveat now stated explicitly.

**Figures:** sensitivity plot rewritten (5 thresholds 50/70/80/90/95 + overlay; dead code that overwrote the overlay panel title removed; a 3-threshold minimal variant is generated alongside, final choice pending). Dead sim-plotting branches removed (no sim rows since May 2026). binary_vs_mixed title now computed from the data instead of hardcoded. Figure 5 (binary vs mixed) now embedded in the blog.

**Blog consistency fixes:** row counts (43 → 47 rows / 40 sources), inclusion bar (three → five criteria), Limitations/Conclusion CI and N, ≥70% frontier description (also loses Inner Monologue; gains Diffusion Policy / Mobile ALOHA / UMI), ≥80% frontier path (stale pre-audit ACT/ALOHA 85%/120s point removed), Mobile ALOHA aside (longest ≥50% task is call-elevator 95%/45s, not cabinet ~90s), sim-row references rewritten as dataset-level exclusion.

**New supplementary cuts (review session, `scripts/supplementary_cuts.py`), all added to the blog:**

1. **Subtask-count frontier** — horizon measured in sequential steps instead of seconds, immune to human-time estimation: doubling ~30.3 mo (R² 0.86, N=9). Half the speed of the duration story; seconds-per-step grew ~4 → ~90 over the decade, which accounts for the difference.
2. **Fixed-band reliability** — 60–130s band (11 rows, all binary): ~+9.2 pp/year, 50–69% (2022) → 93–100% (2025).
3. **Robot→LLM crossover** — robots led METR's measured LLM horizons ~3x through 2020 (Dactyl 10s vs GPT-2 3s), parity at GPT-3.5-Instruct (Mar 2022, 36s vs Form2Fit 30s), GPT-4 decisively ahead (Mar 2023). Crossover marker added to Figure 2.

Considered and not adopted: lab-concentration paragraph (8/11 frontier points Google-affiliated, 2 Physical Intelligence) — user declined.

**Sensitivity figure decision:** ships with 50/70/80 panels + overlay (minimal version); ≥90/95 fits quoted in text. The 5-threshold variant is one parameter away (`plot_sensitivity(df, thresholds=(50,70,80,90,95))`).

---

## Entry — Post-π0 doubling time slice (2026-05-08)

**Question asked:** What does the doubling time look like if we restrict to results after the π0 release (2024-10-31)?

**Findings (real-world, ≥50%):**

| Slice | Doubling | R² | N | Notes |
|---|---|---|---|---|
| Strict frontier post-π0 (π0 → π0.5) | ~4.5 mo | — | 2 | Two-point implied rate, 300s → 720s in 5.7 mo |
| Frontier from ALOHA Unleashed (Oct 13, 2024) → π0.5 | ~3.0 mo | 0.81 | 3 | Adds last pre-π0 frontier point |
| Binary-only frontier from ALOHA Unleashed → π0.6 | ~17.2 mo | 0.96 | 3 | ALOHA Unleashed Hang Shirt 120s → BEHAVIOR Trash 130s → π0.6 single-shirt fold 200s |
| All real-world ≥50% post-π0 points (log-linear) | ~6.5 mo | 0.15 | 15 | Scattered tasks, not frontier — too noisy to read |

**Takeaway:** No new framing here — the post-π0 "acceleration" is exactly the rubric-vs-binary story already in the blog post. The 3–4.5 mo number is two rubric-scored generalist papers from the same lab (π0 → π0.5). Restrict to binary completion and the post-π0 frontier doubles *slower* than the full-history 14.9 mo, not faster. With N=2–3 over a 12-month window, none of these are statistically meaningful.

**Did not modify the dataset or blog.** Logged here so the question doesn't have to be re-derived.

---

## Entry — Dactyl Rubik's Cube row removed (2026-05-02)

**Decision:** Dropped the `OpenAI Dactyl - Rubik's Cube` row from `manipulation_horizons.csv`.

**Why — the principle (matters for future inclusion calls):** The "human-equivalent time" axis is only meaningful if a near-100% slice of the adult population could execute the task with no special training. A Rubik's cube fails that bar — most adults cannot solve one at all, casual cubers take 1–4 min, speedcubers take seconds. Whatever number we pick is really an arbitrary choice of population, not a property of the task. The horizon should measure how long a robot takes to do things humans just *do*, not things humans need to learn.

**Why — the local issues with this row:** The 240s figure was a `defended_estimate` whose notes never actually defended it; the task description ("apply a 43-move scramble") didn't match the 240s figure (closer to a casual *solve* time, not a scramble); the result is a single-task RL achievement (Shadow Hand + massive sim-to-real compute) that was already a known outlier in our analysis.

**Downstream changes:**
- `≥50% real-world` doubling time: 15.2 mo (R² 0.83, N=9) → **14.7 mo (R² 0.93, N=10)**, 95% CI 11.9–18.0 mo. Removing the outlier sharpens fit quality, in line with what we previously saw when *excluding* it as a sensitivity.
- The post-2019 frontier no longer has a five-year flat stretch anchored on Dactyl. New ≥50% real frontier: Dactyl Block (10s, 2018) → SayCan (90s, 2022) → Code as Policies / ALOHA Unleashed (120s, 2022/2024) → π0 (300s, 2024) → π0.5 (720s, 2025).
- The "Dactyl as ahead-of-its-time outlier" framing in Entry 1 below and in the blog draft's plateau verification (Entry 4) is now moot for the headline curve. Earlier entries kept verbatim as historical record; do not cite the plateau framing forward.
- README headline updated; `scripts/analyze_doubling_time.py` no longer runs the "without Dactyl" sensitivity (redundant once the row is gone). `plot_plateau_scatter` and the 240s anchor line in `plot_scatter.py` removed for the same reason.

**On the principle's status (revisited 2026-05-02):** First impulse was to promote "generic human task" to a formal inclusion criterion. Walked that back — Figure 02 at BMW (84s industrial sheet-metal cycle, trained-line-worker task) also bends the principle, and we kept it for its value as the dataset's only real autonomous deployment point. Applying the principle as a hard gate would force us to drop Figure 02 too, which we don't want. So it lives in `inclusion_criteria.md` as a **soft consideration** rather than a formal criterion, and the blog post should not lean on it as a methodology pillar (current text mentions it in the inclusion-bar paragraph and Limitations §5; revisit if doing a future pass).

---

## Entry 1 — Doubling Time & Outlier Analysis (2026-04-28)

**Finding:** The frontier doubling time is robust at ~15 months across every reasonable framing of the data, but fit quality varies sharply depending on how you handle the Dactyl Rubik's Cube result.

**Frontier definition.** Canonical frontier = real-world systems at ≥50% success. Sim-only results are tracked but don't anchor the envelope (sim/real gap is a known confound, and the project's own methodology calls for sim sensitivity rather than mixing). All scenarios below use real-world systems unless noted.

**Full results (log(duration) ~ date, OLS on frontier points):**

| Scenario | Doubling Time | R² | N |
|---|---|---|---|
| ≥50% success (canonical, real-world) | 15.2 months | 0.83 | 9 |
| ≥80% success (high-reliability, real) | 15.5 months | 0.93 | 7 |
| ≥50% real, Dactyl Rubik's Cube excluded | 14.3 months | 0.97 | 12 |
| Sensitivity: ≥50% incl. sim systems | 16.4 months | 0.84 | 8 |

**Why it matters:**

- Dactyl Rubik's Cube (240s, **60% success**, Oct 2019) holds the ≥50% real-world frontier for 5 years — nothing at ≥50% real-world reliability exceeds 240s until Pi0 (300s) in Oct 2024.
- This creates an artificial 5-year "plateau" that deflates R² to 0.83.
- When raised to ≥80%, Dactyl (60%) drops off and the 2019–2024 gap fills in with steady intermediate progress: Diffusion Policy (88%, 45s, Feb 2023) → ACT/ALOHA (85%, 120s, Mar 2023) → Pi0.6 (97%, 600s, Nov 2025). R² → 0.93.
- Removing Dactyl directly at ≥50% has the same effect: R² → 0.97, 12 frontier points, with intermediate systems (SayCan, Inner Monologue, ACT/ALOHA, Code as Policies) filling the gap.

**Key narrative:** Dactyl was **ahead of its time** — a task-specific RL achievement (Shadow Hand + massive sim-to-real compute) that didn't represent the general field's trajectory. The field was advancing steadily at ≥80% reliability throughout 2019–2024; Dactyl's shadow just masked that progress in the ≥50% view.

**Counterpoint to note:** The doubling time barely changes across scenarios (14–16 months). The outlier affects *fit quality*, not the *rate estimate*. Both interpretations (steady progress vs. plateau-then-jump) are consistent with roughly the same underlying growth rate.

**Notes on data quality (added 2026-04-28 audit):**

- TidyBot date corrected from 2022-03-01 → 2023-05-01 to match arXiv submission (2305.09560). With the corrected date TidyBot is dominated by ACT/ALOHA on the ≥80% frontier, and Diffusion Policy (88%, 45s, Feb 2023) takes its place as a frontier point.
- `is_frontier` CSV column rebuilt to match the canonical envelope (real-world, ≥50%, monotonic non-decreasing including ties): 9 systems.
- Sim-only systems (HER, TransporterNet, CLIPort, IKEA Furniture, ACRONYM, PerAct, RoboCerebra, VLABench) are excluded from the frontier. They appear as gray triangles on plots so the sim/real distinction is visible.

**Scripts:** `scripts/analyze_doubling_time.py`, `scripts/analyze.py`

---

## Entry 2 — Per-system success curves: why the exponential model isn't supported by this data (2026-04-28)

**Context:** We explored a "success rate vs. task duration" visualization — one curve per system showing how reliability falls off as tasks get longer, fitted via `success(t) = exp(-t/τ)` with τ inferred from each system's single observed `(duration, success_rate)` point.

**Finding:** The approach is not supported by our data for three reasons.

**1. A single data point cannot determine a curve.**
Nearly every system gives us one `(t₀, s₀)` observation. The exponential model has one free parameter (τ), so the fit is exact by construction — not evidence of a real decay shape. The resulting curve is 100% model and 0% data. We learn nothing about how this particular system's reliability degrades across task lengths; we just re-express the 50% horizon in curve form.

**2. High-success-rate systems extrapolate to nonsense.**
π0.6 achieves 97% success at 600 seconds. The fitted τ ≈ 19,000s implies a 50% horizon of ~3.8 hours. This extrapolation is almost certainly wrong — but would appear on the figure with the same visual weight as observed data, giving a false impression of empirical grounding.

**3. The model's independence assumption is violated.**
Exponential decay requires independent, constant-rate failures at every step. Real robot failures cascade (a misgrasp early in the task contaminates all downstream steps), are step-specific (grasping difficulty ≠ navigation difficulty), and modern systems can partially recover from errors. The true success-vs-duration relationship is unknown and likely different for every system architecture.

**Implication:** The scatter of raw `(duration, success_rate)` points is more honest than any curve overlay. The story of progress is visible in where the cloud of points sits and how it moves over time — no model required.

**See also:** research_ideas.md item 5 for approaches to fix this if we want curves in the future.

---

## Entry 3 — Major methodology cleanup: written inclusion criteria, success_type, dataset rebuild (2026-05-02)

**What changed:** The dataset was rebuilt from scratch against a written 5-criterion inclusion bar (real hardware autonomously evaluated, systematic eval with documented protocol, N≥10 real-world end-to-end trials, same task for rate and duration, grounded human time). A `success_type` column was added to flag binary task completion vs. rubric/partial-credit progress scores. Several existing rows were corrected for duration errors, aggregate-rate inflation, and one (ALOHA 2) was demoted to reference-only because it's a hardware paper with no quantitative evaluation.

**Why it matters:**

- **Headline doubling time barely moved** (15.2 → 14.1 months at ≥50% real-world). The methodology cleanup is reassuringly robust — the rate finding doesn't depend on the specific row corrections.
- **Frontier composition changed substantially.** 9 → 7 frontier points. The earlier curve had Pi0 / Pi0.5 / Pi0.6 with binary-looking success rates (75% / 70% / 97%) that were actually rubric scores or paper-wide aggregates. Now they're correctly flagged.
- **A surprising finding fell out of the cleanup:** the post-2019 ≥50% real-world frontier extension is carried *entirely* by rubric scores. If we restricted the curve to binary success only, the frontier would *cap at 240s through all of 2025* — the highest-confidence binary result post-2019 is π0.6's single-shirt fold at 200s / 97%, which sits *below* Dactyl Rubik's 240s anchor. The "10-minute household task" narrative the field tells about itself in 2024–2025 rests on partial-credit rubrics, not full task completion.
- **The ≥80% (binary) frontier is much smoother** (R² = 0.95, doubling 20.0 mo, N=11) than the ≥50% frontier (R² = 0.78, doubling 14.1 mo, N=7). This sharpens Entry 1's "Dactyl was ahead of its time" finding: at ≥80%, the field shows steady progress through ALOHA Unleashed (Oct 2024), Gemini Robotics (Mar 2025), and π0.6 single-shirt (Nov 2025). Slower headline rate, much cleaner story.

**Aggregate-rate fixes applied (criterion #4 violations from the previous CSV):**

- **SayCan** 74% → 50%. The 74% was *planning* success, not end-to-end. Per paper, end-to-end at 6 steps is ~50%.
- **TidyBot** moved from 60s/85% (full sort task) to 10s/85% (per-pick subtask). The 85% was per-pick and didn't match the full-task duration.
- **TransporterNet** 90% → 66%. The 90% was per-step rate; end-to-end at 4 steps is ~66% compounded.
- **ACT/ALOHA** 120s → 14s. The previous "85% at 120s" combined slot-battery rate (96% at ~14s) with zip-tie-threading duration (~120s) — a flagrant criterion #4 violation. Now uses slot battery 96% / 14s consistently.
- **Mobile ALOHA** 90s/85% → 45s/95%. The 90s was the cabinet teleop time, but the 85% rate was for cabinet at 30s. Now uses call elevator 95% / 45s — longest task at ≥50%.

**New rows added (round 1, with extracted per-task numbers):**

- ALOHA Unleashed (3 rows: hang shirt 70%/120s, tie shoelace 70%/80s, gear insert 95%/80s — all binary, N=20)
- Gemini Robotics (lunch-box pack 100% / N=20 / 120s, binary)
- UMI (dish washing 70% / N=20 / 60s, binary)
- π0.6 split: single-shirt fold (binary 97%, 200s) + espresso (rubric ~90%, 200s) + diverse laundry (rubric ~75%, 500s)
- π0 / π0.5 reset to rubric_progress with corrected durations and N

**Round 2 deferred:** BEHAVIOR Robot Suite, RL-100, TRI LBM, GR-3, AgiBot/GO-1, BiDex, Manual2Skill, FEAST, Reactive Diffusion Policy, DexUMI, DexWild, Gemini Robotics 1.5 — all flagged as candidates by the systematic search but need a paper-reading pass before adding. Not expected to move the headline; mainly fills in the recent (2024–2026) cluster.

**Sensitivity plot updated.** Switched from {30, 50, 80} thresholds to {50, 70, 80, 90, 95}. The 30% threshold yields the same frontier as 50% in our data (BC-Z at 44%/8s sits below the Dactyl plateau and doesn't extend the curve), so it was visually invisible behind the 50% line. The new five-threshold view reveals the divergence: at ≥70% Dactyl drops out and the curve smooths; at ≥80% the fit is the cleanest (R² = 0.95).

**Files changed in this pass:** `data/manipulation_horizons.csv`, `data/analysis_results.json`, all four figures, `inclusion_criteria.md` (new), `scripts/rebuild_dataset.py` (new — authoritative source of dataset), `scripts/plot_horizons.py` (sensitivity threshold update), `draft/blog_post.md` (numbers + methodology + binary/rubric section).

---

## Entry 4 — Verifying the 2019–2024 gap (2026-05-02)

**What:** A focused search to verify that no real-world manipulation paper between Jan 2020 and Sep 2024 combines (≥240s task) × (≥70% success) × (N≥10 trials) × (full autonomy) × (documented protocol). The Dactyl Rubik's Cube result (Oct 2019, 240s @ 60%) holds the ≥50% real-world frontier for five years before π0 in October 2024, and we wanted to rule out the possibility that we'd missed something during that window.

**Result: gap is real.** Twenty-five candidate systems checked individually. None pass all five criteria.

Closest contenders, with the criterion they fail:

- **SpeedFolding** (Avigal/Goldberg, IROS 2022): 93% but ~120s/garment — fails duration by 2×.
- **Mobile ALOHA** (Jan 2024): 95%+ on best tasks, but those tasks are 22–60s; the longest task (Cook Shrimp at 75s) sits at 40%.
- **HumanPlus** (Stanford, June 2024): 60–100% on tasks 20–50s — duration ~5× under bar.
- **SayCan / Inner Monologue / Code as Policies** (Google 2022): multi-step but the longest evaluated tasks are 90–120s, and the published per-task evaluations don't cross 240s at ≥70%.
- **FurnitureBench** (RSS 2023): real, ≥900s, but best baseline is 15% on the easiest task — fails success rate.
- **STAR autonomous laparoscopic anastomosis** (Krieger et al., Science Robotics Jan 2022): definitely multi-minute, but N=4 pigs in vivo + 5 phantom = 9 total trials, and reports per-stitch accuracy (83%) rather than end-to-end procedure completion. Fails both N and the end-to-end success criterion.
- **dVRK autonomous suturing** literature: no end-to-end full-procedure ≥240s + ≥70% + N≥10 before SutureBot (Oct 2025).
- **YAY Robot, OK-Robot, RoboCat, MimicPlay, AutoRT, BUMBLE, RT-1/2, Diffusion Policy, ACT, VoxPoser, Q-Transformer, BC-Z, PerAct, BAKU, OPTIMUS, RoboCook, HITL-TAMP** — all fail on duration, success rate, or both.
- **Industrial deployments** (Pickle, Symbotic, Berkshire Grey, Sanctuary AI Phoenix) — fail criterion 2 (no published protocol with success-rate tables).

**Two pieces of independent confirmation that the gap is real, not a search artifact:**

1. The **π0 paper** (Black et al., Oct 2024) opens by claiming *"To our knowledge, our work demonstrates the longest dexterous tasks in the end-to-end robot learning literature"* — i.e., the authors of the paper that ends the plateau themselves believe nothing in the literature came close.
2. The **SutureBot paper** (arXiv:2510.20965, Oct 2025) opens by saying *"a fully autonomous suturing pipeline had not yet been demonstrated on physical hardware"* before their work. Surgical robotics is the area most likely to have hidden multi-minute autonomous results, and the field's own authors confirm none existed.

**Implication for the analysis:** The Dactyl Rubik's Cube point is a genuine outlier. Its 240s @ 60% sat alone above every other 2020–2024 real-world result for the entire window. The "ahead of its time" framing in the blog post is correct — the rest of the field was advancing breadth and short-task reliability through 2020–2023, and it took the foundation-model era (π0 onward, late 2024) to actually push duration past 240s. We added a verification paragraph to the blog post citing the π0 and SutureBot self-quotes.

**Round 2 paper additions, also May 2 audit:** Twelve candidates from the systematic search (BEHAVIOR Robot Suite, RL-100, TRI LBM, GR-3, AgiBot/GO-1, BiDex, Manual2Skill, FEAST, Reactive Diffusion Policy, DexUMI, DexWild, Gemini Robotics 1.5) checked against the 3-criterion bar. Seven pass — added to CSV. **None push the ≥50% frontier past π0.5's 720s cap; all fill in below it.** The strongest 2025 binary point at long horizon is BRS Take Trash Outside (130s @ 53%); the strongest short-horizon high-reliability point is RL-100 box folding (42s @ 100%, N=50).

Failed in Round 2: GR-3 (N<10 long-horizon), Manual2Skill (humans do insertion step), FEAST (full-meal N=6), Gemini Robotics 1.5 (N=3–5 real, 90%+ of evals were sim).

CSV is now 52 rows (44 real + 8 sim). Frontier composition and 14.1-month doubling time unchanged.

---

## Entry 5 — Explored METR-style per-paper logistic fits, decided not to adopt (2026-05-04)

**Context:** METR's main figure puts each *model* at one (date, horizon) point, where the horizon is read off a logistic regression of `success ~ log(human_time)` fit across all the tasks that model was evaluated on. We considered doing the same per *paper* in our dataset — the natural analog given that "model" maps loosely to "paper" in robot learning. Five papers had multi-task tables that looked plausibly fit-able: ALOHA Unleashed, Mobile ALOHA, Gemini Robotics (specialist), π0.6, and FurnitureBench.

**What we built:** `data/per_task_evaluations.csv` (29 rows across 4 of the 5 candidates — FurnitureBench dropped because its multi-task structure is at the per-skill level with no duration spread) and `scripts/plot_logistic_horizons.py` (per-paper MLE logistic fit with binomial likelihood, continuous-scoring approximation for rubric rows à la METR Appendix H, within-paper bootstrap CI on the horizon, and a side-by-side comparison plot vs. the existing CSV points).

**Result:** Only one of four fits is usable.

| Paper | N tasks | β | 70% horizon | 95% CI |
|---|---|---|---|---|
| ALOHA Unleashed | 11 | −0.90 | 46s | 7.6–86s |
| Mobile ALOHA | 7 | −1.00 | 84s | 45–4,883s |
| π0.6 | 5 | −0.89 | 991s | 559–228,000s |
| Gemini Robotics specialist | 6 | ≈0 | non-monotonic | — |

ALOHA Unleashed is clean. The other three either have a single noisy row dragging the CI by orders of magnitude (Mobile ALOHA's Cook Shrimp at N=5; π0.6's diverse laundry sitting right at threshold) or violate the model's monotonicity assumption outright (Gemini Robotics — lunch-box at 120s scores 100%, origami at 60s scores 45%; longer ≠ harder when the lab curates a dataset per task).

**Why this method doesn't pay off in our domain:** METR's logistic fit works because HCAST tasks are explicitly drawn from a continuum of human-baseline times — varying duration *is* the experimental design. Robot manipulation papers don't work that way. They evaluate at one or two task durations and vary difficulty along non-duration axes: state randomness (FurnitureBench), language complexity (Gemini Robotics), object diversity (π0.6). The structural assumption "rate falls monotonically with task length within a paper" is not what most of these papers are testing. Forcing a logistic on top of that structure injects more noise than it removes.

**Decision:** Not adopting. Keep the per-system scatter + step-function frontier + exponential fit as the primary plot.

**Artifacts moved to archive (2026-05-04):**
- `archive/scripts/plot_logistic_horizons.py`
- `archive/figures/logistic_horizon_test.png`, `archive/figures/logistic_per_paper_curves.png`

`data/per_task_evaluations.csv` is kept in `data/` — it's a clean per-task evaluation table that may be useful for analyses other than logistic fitting.

If we ever want to revisit this, the place to start is dropping non-monotonic papers from the fit and adding per-task human-time baselines (rather than `defended_estimate`) for the 4–5 papers that do have genuine duration variance.

---

## Entry 6 — Binary vs. mixed frontier diverges only in the foundation-model era (2026-05-04)

The two frontiers are identical from 2016 through Oct 2024. They split only at the last two points: π0 laundry (300s, 70% rubric, Oct 2024) and π0.5 bedroom (720s, 70% rubric, Apr 2025). Binary-only continues through ALOHA Unleashed Hang Shirt (120s, Oct 2024), BRS Take Trash Outside (130s, Mar 2025), and π0.6 single-shirt (200s, Nov 2025). Mixed: 14.7 mo doubling, R²=0.93, N=10. Binary-only: 17.8 mo doubling, R²=0.91, N=10. The gap between the curves is real but recent and narrow — it's a 2024–2025 generalist-VLA phenomenon. Plot: `figures/binary_vs_mixed_frontier.png`.

The forward-looking implications — that the recent rubric run is real but ambiguous progress, that the field needs a consistent scoring convention, that task length is one capability axis among many — were folded into the blog post (binary-vs-rubric section + Limitation #6) rather than tracked here.

---

## Entry 7 — Dactyl→SayCan gap audit: filled with four 2019–2021 rows (2026-05-05)

**Trigger:** The chart showed essentially zero real-world progress between Dactyl Block (Jul 2018) and SayCan (Apr 2022) — only TossingBot (Apr 2019) sat in that window. That's not what actually happened in the field; the prior Entry 4 audit was scoped to *240s+ frontier* candidates and never looked at shorter-horizon real-world results from the period.

**Verification of the gap (the original framing):** Still true at the 240s+ tier. Nothing in 2019–2021 combines (≥240s task) × (≥70% success) × (N≥10) × (autonomous) × (documented protocol). The π0 / SutureBot self-quotes from Entry 4 still hold at that bar.

**But:** there's plenty of *shorter-horizon* real-world progress that should be visible on the chart. Four rows added (all real, autonomous, N≥10, documented protocol):

- **Form2Fit** (2019-10-31, arxiv 1910.13675) — UR5e + suction kit assembly, 94% on novel kits, N=20/condition. ICRA 2020.
- **MT-Opt** (2021-04-16, arxiv 2104.08212) — multi-task QT-Opt successor, 89% on common-task lifting (multi-task transfer to rare tasks ~50%). 800k+ shared real-robot episodes; direct precursor to the RT-1 dataset pipeline.
- **Implicit Behavioral Cloning** (2021-09-01, arxiv 2109.00137) — Franka, ~87% on push-block precise insertion (1mm tolerance) vs ~55% explicit BC. 7 real-robot tasks at N≈50 each. CoRL 2021.
- **RGB-Stacking** (2021-10-12, arxiv 2110.06192) — DeepMind, Sawyer arm, sim-to-real 3-block stacking. 82% Skill Mastery / 54% Skill Generalisation. CoRL 2021.

**Frontier impact:** Form2Fit (30s @ 94%, Oct 2019) becomes a new frontier point — slots between Dactyl Block (10s, Jul 2018) and SayCan (90s, Apr 2022) at ≥50% reliability. The other three are below the envelope. New ≥50% real-world frontier: Levine → Dex-Net → QT-Opt → Dactyl Block → **Form2Fit** → SayCan → Inner Monologue → Code as Policies → ALOHA Unleashed Hang Shirt → π0 → π0.5.

**Doubling-time numbers (≥50% real, OLS on log-duration ~ date):**

- Before: 14.7 mo, R² 0.93, N=10
- After: 14.9 mo, R² 0.92, N=11

Headline barely moved. The ≥80% scenario is unaffected (Form2Fit at 94% sits naturally in the existing ≥80% sequence; doubling stays at ~20 mo, R² ≈ 0.92).

**Reframe of earlier entries:** Entry 1's "Dactyl as ahead-of-its-time outlier with a 5-year flat stretch" framing was already softened in the 2026-05-02 entry after the Rubik's Cube row was dropped. With Form2Fit now on the frontier, the post-2018 ≥50% trajectory has a real Oct-2019 anchor and the "flat stretch" framing is fully retired. Mention of it remains in earlier entries as historical record only.

**Files changed:** `scripts/rebuild_dataset.py` (4 new rows), `data/manipulation_horizons.csv` (47 rows now), `data/analysis_results.json`, all regenerated figures.

---

## Entry 8 — Considered (and deferred) collecting our own human-time baselines (2026-05-08)

**Context:** 23 of 47 main-CSV rows (49%) carry `human_time_source = defended_estimate`, including all four lower-frontier anchor points (Levine, Dex-Net, QT-Opt, Dactyl Block at 4–10s). The two genuinely measured rows in the dataset are HIL-SERL (BC baseline at 16.1s, N=100) and ACT/ALOHA slot-battery (paper-reported direct human time); the rest of the `published_baseline` column is mostly episode timeouts repurposed as task length, which is a loose upper bound rather than a measurement.

**What we considered:** A short baselining session — a single "single-object bin pick" trial (covers ~10 frontier and near-frontier rows in the 4–8s cluster), an in-hand block reorient (Dactyl Block, frontier), and the multi-step kitchen tasks (SayCan, Inner Monologue, Code as Policies, UMI, GR-1). Estimated ~2–3 hours of stopwatch work. Highest leverage: the four lower-frontier rows that anchor the bottom of the exponential fit, plus the 90–200s multi-step rows that carry weight near the upper end.

**Decision: not doing it now.** Optimising for time-to-publish on the blog post. The doubling time finding is robust across reasonable perturbations to these short-end estimates (we've already checked sensitivity in Entries 1 and 3 — rate barely moves), and the methodology section is honest about the `defended_estimate` provenance. Spending another half-day on stopwatch work would tighten the lower-left of the curve a bit but wouldn't change the headline.

**What it would gain if we revisit:** A new `human_time_source = direct_baseline` value, tighter CI on the early-frontier intercept, and a better answer to "how do you know it's 4 seconds and not 7" if a reviewer pushes on Levine / Dex-Net / QT-Opt. Filed as research-ideas item #6 with the protocol notes (start state, success criterion, median-of-N) that came out of the Entry 8 discussion. The published-baseline reference cluster (HIL-SERL, ACT/ALOHA) sets the protocol bar.

**Status:** filed, not scheduled.

---
