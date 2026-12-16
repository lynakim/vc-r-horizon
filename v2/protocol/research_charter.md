# Research Charter

**Status:** Approved  
**Evidence cutoff:** 2026-09-05  
**Charter version:** 1.0

## Purpose

Determine whether available evidence can support a defensible, reproducible
longitudinal measure of autonomous robotic-manipulation task horizon and, if
so, estimate how it has changed over time.

The work will produce an auditable research package: a map of the benchmark
and evaluation landscape, a systematic evidence corpus, source-level
extractions, human-time evidence, analysis code, uncertainty estimates,
visualizations, and a public-facing report.

The study will not assume that a time horizon is identifiable, that progress
is exponential, or that a meaningful doubling time exists.

## Primary question

How has the duration of tasks that physical robots can autonomously complete
at a fixed level of end-to-end binary reliability changed over time, when task
duration is measured using competent-human completion time under matched task
conditions?

## Preliminary estimand

The intended quantity is the duration, on a competent-human time scale, at
which a specified robotic system has a 50% probability of fully completing a
defined task without within-trial human intervention.

Whether this quantity can be estimated comparably across historical systems is
an empirical question resolved by the landscape sweep and feasibility pilot.

## Analytical lanes

### Lane A — METR-compatible system horizons

Estimate a separate success-versus-human-duration curve for each robotic
system or checkpoint, then derive its 50% and 80% horizons. This lane is viable
only when systems have sufficiently comparable multi-task evaluations,
matched human-duration evidence, exact outcome denominators, and enough
duration and success variation to identify a horizon without material
extrapolation.

Lane A is the preferred lane because its unit and estimator most closely match
the time-horizon concept. It will not proceed merely because a curve can be
fit.

### Lane B — reported-capability frontier

Construct a systematic, explicitly descriptive record of the longest tasks
with credible evidence of autonomous, end-to-end completion at the chosen
reliability threshold. Each observation is an exact
`system/checkpoint × task × evaluation condition`.

Lane B does not convert a single qualifying task into a system's 50% horizon.
It measures the frontier of reported demonstrations under preregistered
evidence rules. Any longitudinal trend is therefore a trend in the published
evidence frontier, not a direct replica of a shared-suite capability trend.

### Relationship between the lanes

The lanes may both proceed. Lane A is not required for Lane B to remain useful,
and Lane B must not borrow the stronger interpretation of Lane A. If Lane A is
not feasible, that negative finding is a substantive result.

## Benchmark and evaluation landscape track

Before the historical feasibility pilot, conduct a comprehensive sweep of
robot-manipulation benchmarks, evaluation suites, leaderboards, shared
hardware protocols, remote evaluation facilities, distributed evaluation
networks, and reporting frameworks available by the evidence cutoff.

This track serves four purposes:

1. Locate common or overlapping task suites that could make Lane A viable.
2. Identify reusable result tables, human baselines, duration variation, and
   historical model coverage.
3. Position this project relative to existing evaluation work and avoid
   duplicating an existing benchmark or synthesis.
4. Identify gaps that may justify a future prospective evaluation pilot.

The landscape is a separate evidence product, not a substitute for either
analytical lane.

### Landscape inclusion boundary

Include a resource when it provides a reusable task set, evaluation protocol,
scoring system, leaderboard, comparison infrastructure, or reporting standard
intended to evaluate more than one policy/system or to support repeated
evaluation over time.

Include simulation, real-hardware, and hybrid resources, but classify them
separately. Include fixed-base, mobile, bimanual, dexterous-hand, humanoid,
industrial, household, surgical, and general-purpose manipulation when a
manipulation outcome is explicitly evaluated.

Training datasets without an evaluation protocol, generic simulators without
a benchmark, polished demonstrations, and one-off method evaluations are not
landscape entries. Relevant one-off evaluations remain candidates for Lane B's
later historical evidence search.

### Landscape questions

- What capability dimensions and task families are measured?
- Are tasks short-horizon, long-horizon, or deliberately varied in duration?
- Are exact per-task outcomes and trial counts available?
- Is scoring binary, partial-credit, stage-wise, reward-based,
  preference-based, automated, or human-judged?
- How are autonomy, intervention, reset, recovery, and termination defined?
- Are matched human success or completion-time baselines available?
- Are policies evaluated on shared hardware, tasks, checkpoints, and starting
  conditions?
- What generalization, robustness, safety, and training-overlap controls exist?
- Are code, tasks, data, videos, result tables, hardware specifications, and
  submission interfaces accessible?
- Does the resource support Lane A, Lane B, both, or neither, and why?
- Is the resource active, versioned, maintained, and populated with historical
  results?

## Primary evidence conventions

These are proposed defaults to be finalized in the preregistered protocol:

- Primary platform evidence is autonomous evaluation on physical hardware.
- Primary success is full-task binary completion, with exact successes and
  trials and a documented start state, success criterion, and termination
  rule.
- No within-trial human intervention, teleoperation fallback, or uncounted
  restart is compatible with primary success.
- Partial-credit rubrics, simulation, assisted execution, and weakly documented
  demonstrations remain separate evidence strata.
- Human duration refers to people performing the same task under matched
  instructions, affordances, start state, and success criterion.
- Human time, robot runtime, episode timeout, and video duration are separate
  variables and are never substituted for one another.
- Sampling uncertainty in robot success and uncertainty in human duration are
  propagated into estimates rather than hidden by point-estimate thresholds.
- Fixed-base/mobile, specialist/generalist, trained/held-out, task domain,
  hardware, and evaluation setting remain explicit covariates and strata.
- Eligibility and derived frontier status are machine-checkable and are not
  manually assigned.

## Secondary questions

- How sensitive are conclusions to 50% versus 80% reliability, evidence-grade
  rules, task-duration uncertainty, and analysis model?
- How do binary completion, partial progress, intervention-free runtime,
  recovery, and sequential-step measures differ?
- Do specialist and generalist systems, or fixed-base and mobile systems, show
  different patterns?
- How much of the apparent trend reflects changes in evaluation practice,
  publication volume, task selection, hardware, or scoring?
- Which current evaluation resources could support a prospective shared-suite
  task-horizon study?
- What important capability dimensions are poorly covered by today's
  benchmark ecosystem?

## Scope

- Historical search window: first public disclosures from 2015-01-01 through
  2026-09-05.
- Current-landscape status is recorded as of 2026-09-05.
- The primary domain is robotic manipulation; navigation may be present in
  mobile-manipulation tasks but is coded separately when evidence permits.
- Training may use simulation, teleoperation, demonstrations, or real-world
  interaction. Primary outcome evidence must come from autonomous physical
  evaluation.
- First public disclosure is the preliminary system-date convention; every
  date retains its source and type.
- Later evidence enters only through an explicitly versioned update.

## Non-claims

The project will not claim that:

- Task duration is equivalent to difficulty, general intelligence, economic
  usefulness, or labor replacement.
- A partial-credit rubric score is a probability of full task completion.
- Robot runtime or a timeout is competent-human completion time.
- Cross-paper results are equivalent to a controlled shared benchmark.
- A reported task at or above 50% is automatically a system's 50% horizon.
- Failure to find a published result proves the capability did not exist.
- An association identifies the technical cause of progress.
- An exponential fit or forecast is warranted because it looks visually
  plausible.
- This study replicates METR unless Lane A's comparability and identifiability
  requirements are actually met.

## Deliverables

1. Versioned research protocol and decision log.
2. Benchmark/evaluation landscape registry, screening ledger, taxonomy, and
   synthesis.
3. Historical candidate registry and exclusion ledger.
4. Claim-level source extractions with verification state.
5. Human-duration evidence and, if needed, a prospective baselining protocol.
6. Frozen analysis datasets for Lane A and/or Lane B.
7. Tested, reproducible analysis and visualization pipeline.
8. Adversarial audit report.
9. Public report and machine-readable release.

## Charter approval gate

Before starting the landscape search, align on:

1. The primary question and preliminary estimand.
2. The distinction between Lane A and Lane B.
3. The landscape inclusion boundary.
4. Binary full-task completion as the primary success outcome.
5. The evidence cutoff and stated non-claims.
