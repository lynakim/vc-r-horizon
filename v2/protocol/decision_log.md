# Research Decision Log

Decisions are recorded when they constrain later collection, analysis, or
claims. Changes require a new dated entry; prior entries are not rewritten.

## D-001 — Reboot rather than repair

- **Date:** 2026-09-05
- **Status:** Accepted
- **Decision:** Rebuild the research project from first principles. Preserve
  the legacy implementation as an audit artifact, but treat its papers and
  numbers only as discovery leads.
- **Reason:** The principal defects concern the estimand, evidence provenance,
  human-time measurement, outcome compatibility, and research sequencing—not
  only implementation quality.

## D-002 — Two analytical lanes

- **Date:** 2026-09-05
- **Status:** Accepted in principle; definitions under charter review
- **Decision:** Maintain Lane A for genuinely METR-compatible system-level
  horizons and Lane B for a descriptive reported-capability frontier. Lane B
  must not inherit Lane A's interpretation.
- **Reason:** The literature may support a useful frontier without supporting
  comparable within-system success curves.

## D-003 — Add a benchmark and evaluation landscape census

- **Date:** 2026-09-05
- **Status:** Accepted in principle; scope under charter review
- **Decision:** Complete a comprehensive, bounded, systematic map of relevant
  robotics benchmarks and evaluation infrastructure before the historical
  feasibility pilot.
- **Reason:** Existing shared suites, leaderboards, remote labs, human
  baselines, or historical result matrices may materially affect Lane A
  feasibility and the project's novelty and positioning.

## D-004 — Preserve the pre-reboot worktree

- **Date:** 2026-09-05
- **Status:** Complete
- **Decision:** Store a verified archive of the full pre-reboot working tree
  under `legacy_v1/` before creating reboot artifacts.
- **Reason:** The worktree contained uncommitted audit findings and negative
  analyses that would be costly to lose, even though they are not trusted
  research inputs.

## D-005 — Approve charter and proceed through the landscape sweep

- **Date:** 2026-09-05
- **Status:** Accepted
- **Decision:** Approve research charter version 1.0. Freeze the landscape
  protocol before collection, then execute the benchmark/evaluation sweep
  without an additional pause between Stages 2 and 3.
- **Reason:** The landscape findings are expected to inform the later
  historical-review protocol and may change the Lane A feasibility assessment.

## D-006 — Treat the current landscape as a working release

- **Date:** 2026-09-05
- **Status:** Accepted
- **Decision:** Release the current 123-family registry as a high-recall
  planning artifact, but do not call the landscape protocol-closed until every
  preregistered closure condition is satisfied.
- **Reason:** The current sweep retrieved all sentinels and is broad enough to
  expose a stable measurement gap, while exhaustive venue-year screening,
  unresolved-candidate adjudication, independent exclusion review, saturation
  passes, and the final update search remain incomplete.

## D-007 — Revise the post-sweep execution sequence

- **Date:** 2026-09-05
- **Status:** Proposed for Gate 3 approval
- **Decision:** Replace the single combined historical-review sequence with:
  three frozen protocols (Lane A audit, two-arm Lane B search, and prospective
  Track P); a bounded audit of all Lane A-promising resources; an independent
  Lane B corpus search; and conditional feasibility pilots. Keep prospective
  robot outcomes separate from retrospective evidence.
- **Reason:** No located family is Lane A-ready. The closest resources provide
  complementary pieces rather than one compatible dataset, so retrospective
  Lane A can be decided earlier and mechanically without delaying or narrowing
  Lane B.

## D-008 — Apply independent landscape quality-control corrections

- **Date:** 2026-09-05
- **Status:** Accepted
- **Decision:** Reverse the TERM-Bench exclusion; include the AgiBot World and
  ICRA robotic-surgery challenges; retain the corrected RoboRewardBench and
  NIST humanoid-proposal exclusions; independently confirm 8 of 38 exclusions;
  and tighten unsupported dates, rater counts, raw-artifact claims, task
  counts, and version-continuity fields in the closest-resource audit.
- **Reason:** Primary-source reinspection found one wrong resource identifier,
  two resolvable competition records, one mislabeled exclusion, and several
  fields whose prior coding was more certain than the sources allowed. The
  regenerated registry contains 126 families, 149 versions, and no unresolved
  candidates; its zero-`A_ready` conclusion is unchanged.

## D-009 — Approve the post-sweep execution sequence

- **Date:** 2026-09-05
- **Status:** Accepted
- **Decision:** Approve execution-plan version 0.3. Complete every remaining
  Stage 3 closure condition and freeze Gate 3 before drafting the Lane A,
  Lane B, and Track P protocols in Stage 4.
- **Reason:** The benchmark landscape supports the revised sequence: treat
  retrospective Lane A as a bounded feasibility census, search Lane B
  independently at the exact-result level, and keep prospective measurement
  design analytically separate.

## D-010 — Amend the landscape closure rule before Gate 3

- **Date:** 2026-09-05
- **Status:** Accepted
- **Decision:** Do not freeze Gate 3 under landscape-protocol version 1.0.
  Replace literal exhaustiveness with a reproducible bounded high-recall rule:
  freeze named source interfaces and exposed year ranges, retain complete
  P1–P10 and sentinel accounting, declare result-depth caps, record inaccessible
  interfaces as coverage limitations, resolve the finite candidate queue and
  required exclusion reviews, reconcile declared version chains, and run one
  final update search. Keep Stage 4 unstarted until this amendment is approved
  and completed.
- **Reason:** The expanded working release contains 277 families and 347
  versions, yet every discovery pass P1–P10 produced a new eligible family,
  the official/citation pass was also positive, and several historical venue
  interfaces are inaccessible or unpublished. Twenty-four candidates and five
  required exclusion reviews remain open. The version-1.0 stopping rule
  therefore has no defensible finite endpoint; treating the working map as
  exhaustive would overstate the evidence.
- **Approval:** User approved proceeding with the bounded amendment on
  2026-09-05. The frozen implementation is recorded in
  `landscape_sweep_protocol_amendment_v1.1.md`.

## D-011 — Freeze Gate 3 under landscape protocol v1.1

- **Date:** 2026-09-06
- **Status:** Complete
- **Decision:** Freeze the benchmark/evaluation family registry and taxonomy
  at 305 included families and 418 version/design records. Release it only as
  a **bounded systematic high-recall landscape as of 2026-09-05**. Preserve
  three residual unresolved records and eleven interface/history gaps as
  explicit limitations. Do not begin result-level historical collection until
  the Stage 4A Lane A, Stage 4B Lane B, and Stage 4P prospective protocols are
  aligned and frozen.
- **Reason:** All 48 amended P11/P12 cells and 396 exposed results were
  screened; P12 added no new family or material version. Candidate triage,
  13/13 exclusion reviews, 305/305 family release-history passes, 18/18
  sentinels, registry constraints, narrative reconciliation, and workbook
  formula/render verification are complete. No located family is Lane A-ready,
  while system-specific company releases remain an explicit target of the
  later independent Lane B system-anchored search.
