# Sequential Research Execution Plan

**Status:** Gate 3 frozen; ready to align on the Stage 4 protocols  
**Plan version:** 0.5

Work advances through the stages below in order. Internal collection can be
parallelized only after the governing protocol for that stage is approved.
Results from a later stage must not be used to retroactively tune an earlier
stage's inclusion or measurement rules.

## Stage 0 — Preserve the legacy project

**Status:** Complete.

Outputs:

- Verified archive under `legacy_v1/`
- Legacy-use rule: discovery leads only; no trusted extracted values
- Clean `v2/` workspace

## Stage 1 — Align on the research charter

**Status:** Complete.

Outputs:

- `research_charter.md`
- Confirmed analytical lanes and landscape track
- Agreed scope, evidence cutoff, primary outcome, and non-claims

**Gate 1:** User approval or revision of the charter.

## Stage 2 — Preregister the landscape-sweep protocol

**Status:** Complete; version 1.0 is frozen with accepted closure amendment
version 1.1.

Define before searching:

- Operational definition of benchmark/evaluation resource
- Databases, proceedings, benchmark indexes, organizational sites, and grey
  literature sources to search
- Complete search strings, date bounds, language policy, and deduplication
  rules
- Title/abstract and full-resource screening rules
- Taxonomy and extraction schema
- Citation-chaining procedure
- Search-completeness and saturation criteria
- A sentinel set of known benchmark families used to test search recall
- Rules for resource families, versions, renamed benchmarks, and superseded
  releases
- Independent verification and disagreement resolution process

Planned registry levels:

1. **Catalog:** identity, link, date, resource type, scope, and screening state
   for every candidate.
2. **Structured map:** full taxonomy for every included resource.
3. **Deep audit:** task- and result-level inspection for resources most relevant
   to Lane A, Lane B, or a prospective pilot.

**Gate 2:** Approve the search protocol and blank schema before collection.

## Stage 3 — Execute the benchmark/evaluation landscape sweep

**Status:** Complete. Gate 3 frozen on 2026-09-06 as a bounded systematic
high-recall landscape with evidence cutoff 2026-09-05.

Planned coverage:

- Real-hardware, simulation, and hybrid benchmarks
- Fixed-base, mobile, bimanual, dexterous-hand, humanoid, industrial,
  household, and surgical manipulation
- Long-horizon, generalization, robustness, recovery, safety, precision,
  memory, and human-robot-interaction evaluations
- Shared task suites, leaderboards, remote labs, distributed networks,
  challenge competitions, and evaluation/reporting standards

Outputs:

- Candidate and screening ledger with exclusion reasons
- Deduplicated benchmark/evaluation registry
- Task/metric/evidence taxonomy
- Timeline and benchmark-family relationships
- Coverage matrix and gap map
- Lane A/Lane B/pilot relevance assessment
- Narrative landscape synthesis with all claims sourced

The frozen release contains 305 families, 418 version/design records, 56
relationships, 104 decided exclusions, and 3 residual unresolved records. P11
and P12 cover all 48 bounded search cells and 396 exposed results; P12 added no
new family or material version. Every family has one release-history pass, all
13 required exclusions have independent review, all 18 sentinels were
retrieved, and coverage gaps remain explicitly published rather than treated
as zero-yield.

Protocol version 1.0 remains preserved as the original design. Its impossible
literal-exhaustiveness endpoint was replaced prospectively by accepted
amendment v1.1 before the finite closure work was executed. The permitted
claim is bounded systematic high recall, not exhaustive census.

**Gate 3:** Freeze the landscape registry and taxonomy. Review what the
landscape already enables, what remains missing, and the preliminary Lane A
readiness assessment. No historical trend plot may exist at this gate.

## Stage 4 — Freeze three evidence and search protocols

**Status:** Not started; unblocked by Gate 3 and awaiting user alignment.

The landscape shows that Lane A feasibility can be decided with a narrower
resource audit before a full historical result search. Freeze and time-stamp:

### Stage 4A — Retrospective Lane A deep-audit protocol

- Resource-level hard gates and source hierarchy
- Required result tables, raw-trial evidence, and task-version matching
- Competent-human-time, duration-spread, threshold-bracketing, autonomy, and
  historical-continuity tests
- Mechanical activation and negative-feasibility rules

### Stage 4B — Lane B historical-search and extraction protocol

- Exact observation unit: `system/checkpoint × task × evaluation condition`
- Two independent search arms:
  - benchmark-anchored result tables, leaderboards, submissions, challenge
    reports, citations, and version histories;
  - system-anchored papers, supplements, official technical reports, releases,
    and one-off physical evaluations
- Evidence grades, success semantics, finite-trial uncertainty, duplicates,
  search accounting, stopping rules, and frozen-corpus requirements

### Stage 4P — Prospective measurement requirements

- Versioned common tasks, starting conditions, and physical apparatus
- Direct matched competent-human timing protocol
- Deliberately broad duration ladder and reconstructability criteria
- Binary end-to-end outcomes, exact trials, raw artifacts, and fixed autonomy,
  reset, recovery, timeout, and termination rules
- Infrastructure-selection criteria and minimal-retrofit assessment

Track P is a measurement-design track, not a third historical analytical lane.
Prospective system outcomes never enter the retrospective Lane A or Lane B
series as though they were historical observations.

Do not over-specify a final longitudinal model until the audits reveal the
actual data shape. Preserve the existing amendment/deviation rule: evidence
values cannot be used to tune eligibility or search rules.

**Gate 4:** Approve all three frozen protocols before any result-level search
or pilot.

## Stage 5 — Run the bounded retrospective Lane A feasibility census

Audit every `A_ready` and `A_promising_missing_data` landscape family rather
than drawing a convenience sample. In the frozen release this means all 62
promising families.

For each resource, inspect the actual task definitions, result tables, raw
trial access, human-time semantics, common system-by-task matrix, duration
spread, threshold bracketing, autonomy/intervention rules, system dates, and
version continuity. Missing gates cannot be supplied by unrelated resources.

**Gate 5A:** Mechanically either:

- activate retrospective Lane A for the qualifying resource set; or
- close retrospective Lane A as a documented negative-feasibility result.

This decision does not control whether Lane B proceeds.

## Stage 6 — Execute the two-arm Lane B historical search

Run both frozen search arms without inspecting an emerging frontier for gaps.
One-off method evaluations excluded from the landscape remain eligible search
candidates here because the evidence unit has changed from resource family to
exact result.

Outputs:

- Raw search exports and a deduplicated source graph
- Candidate-system and candidate-evaluation registry
- Title/summary and full-source decisions with exclusion reasons
- Links among duplicate disclosures and benchmark submissions
- Search coverage, flow, and stopping-rule report

The search closes according to preregistered completeness rules, not when a
desired number of observations or a visually smooth time series appears.

**Gate 6:** Freeze the complete candidate corpus and search-accounting report.

## Stage 7 — Run feasibility pilots

### Stage 7A — Representative Lane B extraction pilot

Draw a predetermined stratified sample from the frozen corpus across eras,
embodiments, task structures, source types, and scoring practices. Test exact
system/checkpoint identity, task definition, end-to-end outcome, trials,
autonomy, intervention, reset, termination, training overlap, dates, and source
locators. Do not fit or inspect a trend.

### Stage 7B — Human-duration recoverability and baselineability pilot

Before commissioning new human timing, test whether each sampled task can be
reconstructed under matched instructions, affordances, start state, endpoint,
and timing boundaries. Distinguish published direct-human trials from
teleoperation, demonstrations, video timing, robot runtime, and timeouts.

### Stage 7C — Lane A computation pilot, conditional on Gate 5A

Only if Lane A was activated, test whether the qualifying systems have enough
duration spread, exact denominators, and observations on both sides of the
target reliability threshold to estimate system horizons without material
extrapolation.

If a pilot exposes a schema or operational defect, record a protocol amendment,
apply it globally, and repeat affected pilot extractions. Do not change rules
because of date, duration, apparent frontier status, or possible trend effect.

**Gate 7:** Freeze the final extraction and analysis protocol, or narrow the
claim to the evidence the pilots actually support.

## Stage 8 — Extract, verify, and calibrate historical evidence

Use normalized source, system, task, evaluation, success, and duration tables.
Each analytical field must have a page/table/figure/appendix locator or a
documented derivation. Claim-determining rows receive independent
re-extraction.

For tasks that pass the baselineability screen, use human-duration evidence in
this order:

1. Matched published human trials with raw or summary data
2. Newly collected matched human trials under a preregistered protocol
3. Defensible interval-valued evidence or calibrated decomposition

Robot runtime and timeouts are never promoted to human duration. Human raters
are blinded to system date and performance, and timing sample sizes follow a
precision target informed by the pilot. New prospective robot evaluations
remain in Track P and are not backfilled into the historical series.

Rows without adequate human-duration evidence remain in the evidence map but
do not silently enter the primary time analysis.

**Gate 8:** Resolve extraction disagreements and review whether human-time
coverage identifies the supported primary analysis.

## Stage 9 — Freeze and quality-assure the data

Outputs:

- Versioned raw, normalized, and derived datasets
- Machine-readable schema and data dictionary
- Automated eligibility and consistency checks
- Source-locator and link validation report
- Reproducible environment and tests
- Data-freeze manifest and checksum

No narrative result is drafted before this gate.

**Gate 9:** Approve data freeze.

## Stage 10 — Analyze without forcing a trend

Analysis order:

1. Evidence coverage and missingness
2. Raw task-level results and uncertainty
3. Lane A system horizons, if feasible
4. Lane B probabilistic/descriptive reported frontier, if feasible
5. Prespecified strata and sensitivity analyses
6. Competing longitudinal models and predictive diagnostics
7. Publication-volume, task-selection, laboratory, and evaluation-practice
   sensitivity

A doubling time is secondary and conditional on model support. Forecasts are
separate from historical description and require an additional claims gate.

**Gate 10:** Approve the supported claims, including any null or negative
finding.

## Stage 11 — Adversarial audit

- Re-extract all claim-determining evidence
- Challenge exclusions and search completeness
- Reproduce the analysis from a clean environment
- Test alternative defensible decisions
- Reconcile every number across data, text, tables, and figures

**Gate 11:** Resolve all material audit findings.

## Stage 12 — Publish and version

Release together:

- Research report/blog post
- Landscape synthesis and registry
- Search and exclusion ledgers
- Source-level extraction data
- Human-time evidence
- Analysis code, tests, figures, and environment lock
- Protocol deviations, limitations, and update policy

Later evidence is incorporated only through a dated, versioned update.
