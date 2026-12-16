# Benchmark and Evaluation Landscape Sweep Protocol

**Status:** Frozen before collection  
**Protocol version:** 1.0  
**Freeze date:** 2026-09-05  
**Evidence cutoff:** 2026-09-05

## Objective

Produce a bounded systematic census of reusable benchmarks and evaluation
infrastructure relevant to robotic manipulation. The census will describe what
is measured, how it is measured, what evidence is accessible, and whether each
resource can support:

- **Lane A:** comparable system-level success-versus-human-duration horizons;
- **Lane B:** a descriptive reported-capability frontier;
- a future prospective task-horizon evaluation; or
- contextual understanding only.

The sweep maps measurement infrastructure. It does not collect a historical
frontier, fit capability trends, or select benchmark results based on their
effect on a narrative.

## Unit and resource-family policy

The primary unit is a **resource family**: a reusable task suite, benchmark,
challenge, leaderboard, shared/remote evaluation facility, distributed
evaluation network, or evaluation/reporting standard intended to compare at
least two systems or support repeated evaluation over time.

Named releases with materially changed tasks, hardware, scoring, or protocols
are recorded in the `versions` table and linked to a stable family record.
Renames and direct successors are not silently collapsed; their relationship
is recorded explicitly.

## Inclusion criteria

A candidate is included when all applicable conditions hold:

1. It evaluates embodied robotic manipulation or an embodied task with an
   explicit manipulation component.
2. It specifies a reusable task set, evaluation protocol, scoring procedure,
   shared comparison infrastructure, or reporting standard.
3. It is designed for multiple systems, repeated submissions, a leaderboard,
   a challenge, or reproducible reuse by independent groups.
4. A primary source is publicly discoverable by the cutoff: paper, official
   documentation, maintained repository, benchmark site, competition rules, or
   standards-body publication.
5. Its identity and scope can be distinguished from a training-only dataset,
   generic simulator, or one-off bespoke evaluation.

Simulation, real-hardware, and hybrid resources are all eligible but are never
collapsed into one evidence setting.

## Exclusion criteria

Exclude from the landscape registry:

- training or demonstration datasets with no reusable evaluation protocol;
- generic simulation engines or robot-learning libraries with no benchmark
  task suite or scoring protocol;
- perception-only, locomotion-only, or navigation-only benchmarks with no
  manipulation outcome;
- a single paper's private task evaluation that is not reusable beyond the
  reported method;
- marketing videos, press claims, or product demonstrations without a reusable
  protocol;
- commentary or surveys that only summarize other benchmarks.

Excluded one-off method evaluations may still enter the later historical
Lane B search. Secondary sources may be retained as discovery records but do
not support final resource attributes.

## Scope

- First-release window: 2015-01-01 through 2026-09-05.
- Earlier resources may enter only through the frozen backward-citation rule
  when they remain structurally important to an included family.
- Status and availability are assessed as of 2026-09-05.
- Language: English-language primary documentation, or an accessible English
  translation provided by the resource owner.
- Settings: real, simulation, hybrid/digital-twin, remote real-robot, and
  distributed multi-site evaluation.
- Embodiments: fixed-base arms, mobile manipulators, bimanual systems,
  dexterous hands, humanoids, surgical robots, and industrial manipulation.
- Capability coverage includes task horizon, sequential composition,
  dexterity, deformables, assembly, tool use, generalization, memory,
  robustness, recovery, safety, precision, throughput, and human interaction.

## Search channels

### Scholarly indexes and proceedings

- arXiv
- OpenReview
- PMLR / CoRL proceedings
- Robotics: Science and Systems proceedings
- IEEE Xplore
- ACM Digital Library
- SpringerLink
- CVF Open Access
- DBLP as a bibliographic cross-check

### Venue hand search

Search titles, abstracts, accepted-paper lists, workshop/challenge pages, and
competition pages for 2015–2026 where available:

- CoRL
- RSS
- ICRA
- IROS
- NeurIPS, including embodied-AI and robot-learning workshops/challenges
- CVPR, ICCV, and ECCV embodied-AI workshops/challenges
- AAAI and IJCAI embodied-agent tracks where manipulation is evaluated
- RoboCup@Home and World Robot Summit manipulation-related competitions
- Amazon Picking/Robotics Challenge and real-robot manipulation challenges

### Official resource channels

- Benchmark and project websites
- Official leaderboards and evaluation documentation
- Maintainer repositories and release histories
- Standards-body and metrology-lab pages, including NIST where relevant
- Remote/shared-hardware evaluation providers and competition rulebooks

### Discovery-only sources

- Recent benchmark comparison tables and survey papers
- Citation graphs and related-work sections
- Curated benchmark indexes

Every included attribute must ultimately resolve to a primary source.

## Frozen query blocks

Queries are adapted only for source syntax; conceptual blocks remain fixed.
Plural, hyphenation, and quoted/unquoted variants are logged.

1. `(robot OR robotic OR embodied) AND manipulation AND (benchmark OR
   evaluation OR leaderboard OR challenge OR "task suite")`
2. `("long horizon" OR long-horizon OR multistep OR "multi-step") AND
   (robot OR robotic) AND manipulation AND (benchmark OR evaluation)`
3. `("real robot" OR real-world OR physical) AND manipulation AND
   (benchmark OR evaluation OR challenge OR leaderboard)`
4. `(generalist OR foundation OR VLA OR "vision language action") AND robot
   manipulation AND (benchmark OR evaluation)`
5. `(mobile OR bimanual OR dexterous OR humanoid OR surgical OR industrial)
   AND manipulation AND (benchmark OR evaluation OR challenge)`
6. `(remote OR distributed OR standardized OR shared-hardware OR third-party)
   AND robot manipulation AND evaluation`
7. `robot manipulation AND (human baseline OR human time OR task duration OR
   reliability curve OR success curve)`
8. `(robustness OR recovery OR safety OR intervention OR generalization OR
   memory) AND robot manipulation AND benchmark`

Targeted follow-up queries may combine an included resource's exact name with
`paper`, `documentation`, `leaderboard`, `repository`, `version`, `success
rate`, `human baseline`, or `task duration`. They verify a known candidate and
do not expand the conceptual search boundary.

## Citation and family chaining

For each included family:

1. Inspect the primary paper's benchmark comparison/related-work table.
2. Perform one backward pass over benchmark/evaluation citations.
3. Perform one forward pass for direct successors, extensions, and external
   evaluation use.
4. Conduct a second pass only when the first pass discovers a new eligible
   family; stop after a complete pass yields none.

## Screening process

1. Record every candidate before deciding eligibility.
2. Deduplicate by normalized name, DOI/arXiv identifier, project URL, and
   explicit family/version relationships.
3. Screen title/summary against domain and resource-type criteria.
4. Screen the primary source against all inclusion/exclusion criteria.
5. Assign a standardized exclusion code.
6. Independently review all borderline decisions and at least a deterministic
   20% sample of other exclusions.
7. Adjudicate conflicts with a written rationale; unresolved candidates remain
   `awaiting_information` and prevent sweep closure.

## Extraction levels

### Level 1 — Catalog

Capture identity, family/version, dates, type, domain, setting, primary links,
maintainers, and screening status for every candidate.

### Level 2 — Structured map

For every included resource, capture task/embodiment coverage, evaluation
setting, autonomy, scoring, horizon structure, result granularity, trial
practice, human-baseline availability, reproducibility/access, model and lab
coverage, version stability, and lane fit.

### Level 3 — Deep audit

For resources plausibly relevant to Lane A or a prospective shared-suite
evaluation, inspect task definitions, per-task result availability, common
system/task matrix, duration spread, threshold bracketing, human-time evidence,
raw-trial access, and historical version continuity.

Level 3 does not extract a cross-resource historical frontier.

## Lane-fit gates

Lane A uses hard gates, not an averaged score:

- common task versions across multiple systems;
- compatible end-to-end binary outcome semantics;
- per-task numerator/denominator or raw trials;
- task-matched competent-human baselines;
- meaningful human-duration spread;
- observed performance near or bracketing 50%;
- sufficient system-by-task matrix completeness;
- consistent autonomy/intervention rules;
- multiple dated system releases and independent organizations;
- stable/versioned protocol.

Classify each resource as `A_ready`, `A_promising_missing_data`,
`A_enabler_only`, `A_sim_only`, or `A_not_fit`.

Lane B landscape relevance is classified as `B_direct_source`,
`B_candidate_generator`, `B_calibration_enabler`, or `B_context_only`.
Final Lane B eligibility is decided later per exact evaluation result.

## Predeclared sentinel families

The searches must retrieve or explicitly explain all sentinels recorded in
`landscape/data/sentinels.csv`. The sentinel set spans established simulation
suites, household/mobile benchmarks, real-hardware challenges, sim-to-real
evaluation, and recent shared real-robot infrastructure. Sentinels test search
recall; they are not automatically included.

## Completeness and stopping rules

The census closes only when all conditions hold:

1. Every frozen query block has been executed in every applicable named source
   and all results exposed by that interface have been screened.
2. Every named venue-year or available proceedings index has been hand-searched.
3. Resource families and versions have been reconciled.
4. The citation-chaining rule has reached saturation.
5. The unresolved queue is zero.
6. Every exclusion has a code and all required second reviews are complete.
7. Every sentinel is retrieved or has a documented search-coverage explanation.
8. Two consecutive complete discovery passes produce no new included family.
9. A final update search is run immediately before registry freeze.

Search does not continue because a year, task category, or capability band is
sparse. Such gaps are findings. Search does not stop because Lane A appears
viable or a desired registry size is reached.

## Evidence and verification rules

- Prefer peer-reviewed papers or official benchmark documentation; retain
  preprints and official repositories when they are the authoritative release.
- Record source version and access/verification date.
- Every substantive registry field must have a primary-source evidence fact or
  be explicitly marked `unknown`.
- Never infer human time from robot runtime, timeout, or a demonstration video.
- Never infer binary completion from a normalized rubric or scalar reward.
- Conflicting primary sources remain visible and receive a resolution record.

## Outputs and Gate 3

The frozen landscape release must include:

- search and screening ledgers;
- deduplicated resource and version registry;
- evaluation-design and lane-readiness tables;
- relationship/version graph;
- field-level provenance;
- coverage matrix, timeline, and gap map;
- sourced narrative synthesis;
- explicit Lane A readiness and prospective-pilot assessment;
- limitations and search-coverage report.

Gate 3 freezes the registry and taxonomy before the historical result protocol
is updated. Landscape findings may inform that later protocol, but they do not
retroactively alter this census protocol.

