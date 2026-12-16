# Robot-Manipulation Benchmark and Evaluation Landscape

**Release status:** Gate 3 frozen under protocol amendment v1.1  
**Evidence cutoff:** 2026-09-05  
**Unit:** Reusable benchmark or evaluation-resource family, with material
versions represented separately

## Executive finding

The landscape is rich in task suites, simulation environments, shared-hardware
services, competitions, and measurement components. It does **not** presently
contain a resource that supports the complete Lane A estimand: a stable,
multi-system, physical task matrix with exact end-to-end success trials,
matched competent-human completion times spanning a useful duration range, and
enough within-system success variation to identify 50% or 80% horizons.

That is a structural finding, not merely a shortage of benchmark names. The
frozen registry contains 305 included resource families, 418 version records,
418 structured evaluation-design records, 56 explicit relationships, and 625
field-level evidence facts. None is `A_ready`: 159 are `A_sim_only`, 62 are
`A_promising_missing_data`, 61 are `A_enabler_only`, and 23 are `A_not_fit`.
Every promising candidate lacks all
four of the most decisive gates: eligible human time, meaningful
human-duration spread, performance bracketing around the target threshold,
and stable protocol continuity.

Only three families in the entire registry contain direct matched-human
trials, and none combines those trials with an adequate human-duration ladder
and the other Lane A requirements. The 22 resources coded as having a
`designed_duration_ladder` do not also supply the eligible matched
competent-human timing needed for Lane A; that code must not be read as
evidence of an adequate human-duration ladder.

The sweep therefore changes the research strategy. Retrospective Lane A
remains a bounded feasibility question, not the default analysis. Lane B
should proceed independently as a systematic record of reported physical
capabilities. A separate prospective measurement track should specify how to
collect the evidence the current ecosystem omits; it must not be mixed with
historical evidence or presented as a retrospective trend.

## What the bounded landscape covers

The registry emphasizes reusable resources released from 2015 through the
cutoff and retains structurally important predecessors and versions needed to
interpret benchmark lineages. Counts below are family-level and multi-label
where a resource spans more than one category.

| Dimension | Working-census coverage |
|---|---:|
| Included resource families | 305 |
| Version records | 418 |
| Structured evaluation designs | 418 |
| Explicit family/version relationships | 56 |
| Field-level evidence facts | 625 |
| Included / excluded / residual-unresolved records | 305 / 104 / 3 |
| Additional version records beyond one base record per family | 113 |
| Predeclared sentinels retrieved | 18 / 18 |
| Simulation / hybrid sim-real / controlled-real families | 182 / 81 / 57 |
| Remote-real / distributed-real families | 10 / 10 |
| Benchmark suites / challenges / standards | 253 / 46 / 56 |
| Families with binary end-to-end outcomes | 237 |
| Families with matched direct-human trials of any kind | 3 |

The detailed category counts and examples are in
[`data/coverage_matrix.csv`](data/coverage_matrix.csv). Because settings,
resource types, embodiments, and outcome semantics are multi-label, their
percentages do not sum to 100%.

### Major benchmark clusters

1. **Simulation task universes.** RLBench, Meta-World, ManiSkill, CALVIN,
   LIBERO, VIMA-Bench, BEHAVIOR, Habitat Rearrangement, RoboCasa, and their
   extensions provide large task sets, scripted success conditions, controlled
   variation, and dense policy comparisons. For example, [RLBench](https://arxiv.org/abs/1909.12271)
   introduced 100 vision-guided manipulation tasks; [CALVIN](https://arxiv.org/abs/2112.03227)
   evaluates 1,000 five-instruction chains; [LIBERO](https://arxiv.org/abs/2306.03310)
   targets lifelong learning across 130 tasks; and [BEHAVIOR-1K](https://arxiv.org/abs/2403.09227)
   expands household activities to 1,000. These resources are valuable for task
   design and system stress tests, but simulated success cannot satisfy the
   charter's physical-evidence gate.

2. **Shared and reproducible physical evaluation.** Recent resources make
   substantial progress on common hardware, repeated trials, raw artifacts,
   and external submissions. The strongest examples include
   [RoboDojo/RealEval](https://arxiv.org/abs/2607.04434),
   [UMI-Bench](https://arxiv.org/abs/2606.10382),
   [ArmnetBench](https://arxiv.org/abs/2607.24481),
   [ATOM-Bench](https://arxiv.org/abs/2606.16826), and
   [AutoEval](https://arxiv.org/abs/2503.24278). They are the right place for a
   bounded Lane A audit and for prospective infrastructure selection, but none
   supplies the required matched human-duration ladder or a stable historical
   system series.

3. **Long-horizon and task-hierarchy resources.** FurnitureBench, FMB,
   BEHAVIOR Robot Suite, ManipArena, LabDex, household/mobile suites, and
   professional-domain benchmarks contain natural or designed variation from
   atomic skills to multi-stage workflows. [FurnitureBench](https://roboticsproceedings.org/rss19/p041.pdf)
   reports long assembly episodes; [FMB](https://arxiv.org/abs/2401.08553)
   separates shorter single-object from longer multi-object assembly; and
   [ManipArena](https://arxiv.org/abs/2603.28545) includes execution,
   reasoning, and mobile tasks. Their reported robot runtime, timeouts, or
   demonstration duration are not competent-human completion times.

4. **Competitions, metrology, and standards.** The Real Robot Challenge,
   Amazon Robotics Challenge, World Robot Summit, RoboCup task families, NIST
   task boards, and other test methods demonstrate how to standardize
   apparatus, scoring, or third-party execution. They often use points,
   throughput, pose error, stage credit, or small numbers of attempts rather
   than a dense binary task-by-system matrix. [NIST Assembly Task Boards](https://www.nist.gov/publications/benchmarking-protocols-evaluating-small-parts-robotic-assembly-systems)
   are especially useful for prospective task and timing metrology.

5. **Diagnostics, robustness, and safety.** COLOSSEUM, GemBench, VLA-Arena,
   RoboEval, ResponsibleRobotBench, recovery benchmarks, learned-judge
   platforms, and real-to-sim resources measure perturbations, failure modes,
   stage progress, safety, or sim-real ranking. These illuminate *why* a policy
   fails and can improve a future protocol, but their metrics are not direct
   substitutes for autonomous end-to-end reliability versus human task time.

## Lane A readiness

### Gate results

Among the 62 `A_promising_missing_data` families:

| Missing hard gate | Families missing it |
|---|---:|
| Matched competent-human completion time | 62 |
| Meaningful human-duration spread | 62 |
| Observations bracketing the target success threshold | 62 |
| Stable/versioned protocol continuity | 62 |
| Multiple dated system releases | 60 |
| Sufficient common system-by-task matrix | 47 |
| Adequate exact trial counts | 29 |
| Compatible binary end-to-end outcome | 11 |
| Common task definitions | 10 |
| Consistent autonomy/intervention rules | 7 |

“Duration spread” here means spread in eligible competent-human completion
time, not nominal control steps, episode caps, robot runtime, or training-demo
length. Similarly, an aggregate success rate near 50% is not task-level
threshold bracketing for a within-system success-versus-duration curve.

Only three families in the entire registry contain direct matched-human trials
of any kind:

- NIST Assembly Task Boards define a human-comparison method but do not expose
  a populated, longitudinal autonomous-system matrix.
- [POMDAR](https://arxiv.org/abs/2604.09294) times six participants on matched
  apparatus, but its evaluated robot-hand configurations are teleoperated and
  scored for correctness and speed rather than autonomous binary success.
- The Robothon/euROBIN Manipulation Skill Versatility Challenge reports a
  16.3-second physical human reference for one fixed sequence, but the single
  duration and low repetition count cannot identify a horizon curve.

These components cannot be combined across unrelated resources to manufacture
a pseudo-common Lane A dataset. The task distribution, hardware, success rule,
human procedure, system matrix, and protocol version must coexist within each
eligible resource.

### Closest current resources

| Resource | What it contributes | Decisive limitation for Lane A |
|---|---|---|
| RoboDojo / RealEval | 18 real tasks, 10 policies, 10 trials per task-policy cell, shared hardware, raw episode records | No eligible human task times, calibrated duration ladder, threshold bracket, or historical continuity |
| Physical AI Leaderboard | Raw time-to-success distributions, censoring-aware statistics, confidence intervals, 396 same-fixture human-teleoperation episodes | One short primitive; teleoperation is not direct competent-human task performance |
| UMI-Bench | 10 real tasks, 3 policies, exactly 50 episodes per cell | No time-to-completion or human baseline; no history |
| ArmnetBench | 12 tasks, 7 policies, 2,518 retained rollouts, videos/actions/labels | Demonstrations rather than human trials; task-level bracketing and intervention handling need audit |
| ATOM-Bench | 30 atomic and 24 compositional tasks, 5 policies, fixed seeds, 2,700 rollouts | No human time or duration calibration; no stable dated series |
| AutoEval | Automated scoring/reset, 6 policies, 50 valid rollouts per cell | No matched human duration ladder or historical series |
| RoboChallenge / Table30 | 30-task remote physical suite, multiple systems, 10 trials per task in v1 | Human time absent; model identity, autonomy, and cross-version comparability need audit |
| FMB / FurnitureBench / LabDex | Strong task-length and atomic-to-composite design | Durations are robot/demo measures or absent; matrices and history are incomplete |
| POMDAR / MSVC | Direct-human timing precedents | Robot-side teleoperation or a single low-N sequence |

The structured 23-resource comparison is in
[`data/deep_audit_shortlist.csv`](data/deep_audit_shortlist.csv).

## Lane B implications

The registry marks 49 families as direct Lane B sources, 179 as candidate
generators, 64 as calibration enablers, and 13 as context-only. These classes
are routing labels, not evidence grades, and the landscape registry is **not**
the Lane B evidence corpus. Its unit is a reusable family. Lane B's unit is an
exact `system/checkpoint × task × evaluation condition`, so its later
historical search must have two independent arms:

- benchmark-anchored evidence: result tables, leaderboards, challenge reports,
  submissions, benchmark citations, and version histories;
- system-anchored evidence: model papers, supplements, official technical
  reports, releases, and credible one-off physical evaluations.

The 49 direct sources provide benchmark-anchored starting points, while the
179 candidate generators expand the search through papers, citations,
versions, and associated system results. The 64 calibration enablers inform
task definitions, apparatus, scoring, and human comparison without becoming
capability observations themselves. The system-anchored arm remains essential
because the landscape correctly excludes private one-off method evaluations
even when they may contain important historical capability observations.
Lane B must freeze its complete candidate corpus before inspecting an emerging
frontier, and it must retain task, hardware, autonomy, intervention,
denominator, and evidence-grade differences rather than treating all reported
successes as equivalent.

The two-lane strategy therefore remains asymmetric. Lane A is a bounded
resource-feasibility audit of all 62 promising families and may terminate in a
documented negative result. Lane B is an independent historical evidence
search that should not wait for a positive Lane A finding. Track P remains a
separate prospective measurement-design effort and must not be used to repair
the retrospective record after results are seen.

## Prospective measurement implications

The closest resources are complementary, not interchangeable. A prospective
task-horizon evaluation should combine design principles—without combining
their retrospective data:

- a RoboDojo-, AutoEval-, or Table30-like shared execution and submission
  layer;
- a Physical AI Leaderboard-like event log, time-to-success distribution,
  censoring policy, and uncertainty analysis;
- FMB-, FurnitureBench-, LabDex-, or ManipArena-like task-length and
  composition diversity;
- NIST- or POMDAR-like apparatus and direct-human timing discipline;
- versioned tasks and starting conditions, binary end-to-end outcomes, exact
  trials, raw artifacts, fixed autonomy/reset/recovery rules, and enough
  systems and task durations to bracket both 50% and 80% success.

This is labeled **Track P**, a prospective measurement track, rather than a
third analytical lane. A contemporary pilot can validate the construct and
protocol but cannot by itself estimate a historical trend.

## Search status and limitations

Gate 3 closed under the prospectively accepted bounded v1.1 amendment. P11 and
P12 executed all 48 frozen block-by-lane cells and screened 396 exposed
results. P11 added eight families and one material version; after candidate
triage and version reconciliation, P12 added no family or material version.
The registry also completed 13 of 13 required independent exclusion reviews,
one documented release-history pass for every one of the 305 families, and
retrieval of all 18 predeclared sentinels.

The bounded process retains three residual unresolved records: a long-horizon
mobile-manipulation paper whose decisive protocol was not publicly
inspectable, the unavailable ARC Action-Reasoning Corpus site, and an anonymous
OpenReview record whose title and artifact metadata could not be established.
Each has exact missing evidence and a recheck trigger in
[`unresolved_resolution_log.csv`](data/unresolved_resolution_log.csv).

This is still not an exhaustive census. Complete historical official indexes
were unavailable or unpublished for several ICRA, IROS, NeurIPS, CVPR, ICCV,
ECCV, AAAI, and IJCAI interfaces; early search interfaces did not preserve all
exposed-result denominators; and 157 owner-controlled pages did not expose a
usable version history. These limitations are published in
[`coverage_gaps.csv`](data/coverage_gaps.csv) and are never interpreted as
zero-yield observations.

The registry is intentionally broad, and some recent preprints, services, and
competition resources may change after the cutoff. Family-level inclusion
does not validate every published result or make it eligible for either
analytical lane. Exact Lane B eligibility and the final Lane A decision require
the separately frozen result-level protocols.

## Gate 3 interpretation and stop point

The family registry and taxonomy are now frozen for Gate 3. The benchmark
sweep changes the next-stage plan in three specific ways:

1. Lane A becomes a bounded feasibility census of all 62 promising families,
   with a mechanical negative decision if none passes every hard gate.
2. Lane B retains two independent discovery arms. Benchmark-anchored evidence
   starts from the 49 direct-source families; system-anchored evidence searches
   company and laboratory releases—including one-off evaluations that were
   correctly excluded from this reusable-resource registry.
3. Track P remains a prospective measurement-design stream built from the
   complementary infrastructure, timing, task-ladder, and metrology components
   located in the sweep.

This synthesis intentionally stops before Stage 4. No result-level historical
search, eligibility tuning, or trend construction has begun. The next decision
is to align on and prospectively freeze the Lane A, Lane B, and Track P
protocols. Full closure accounting is in
[`closure_report_v1.1_2026-09-06.md`](closure_report_v1.1_2026-09-06.md).
