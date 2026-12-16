# Landscape Sweep Closure Report — Protocol v1.1

**Freeze date:** 2026-09-06  
**Evidence cutoff:** 2026-09-05  
**Release claim:** Bounded systematic high-recall landscape as of 2026-09-05  
**Gate decision:** Gate 3 frozen; Stage 4 remains unstarted

## Decision

All eight amended Gate 3 conditions in
[`landscape_sweep_protocol_amendment_v1.1.md`](../protocol/landscape_sweep_protocol_amendment_v1.1.md)
are satisfied. The family registry and taxonomy are frozen for the next planning
gate. This release is not exhaustive and does not imply that no unlocated
benchmark exists.

The frozen release contains 305 included resource families, 418 version
records (one base record per family plus 113 additional material editions),
418 structured evaluation-design records, 56 explicit family relationships,
625 evidence facts, 104 decided exclusions, and 3 documented residual
unresolved records.

## Amended closure accounting

| Closure component | Result | Release evidence |
|---|---:|---|
| P11 bounded discovery | 24/24 cells; 194 exposed results | Eight new families, one material version, and one new unresolved record; complete row-level ledger in [`closure_pass_screening.csv`](data/closure_pass_screening.csv) |
| Final checks of U001-U024 | 24/24 adjudicated | 20 included, 2 excluded, 2 retained unresolved in [`unresolved_resolution_log.csv`](data/unresolved_resolution_log.csv) |
| Independent exclusion review | 13/13 required | All 13 reviews confirmed the final exclusion decision; denominator remains the frozen 62 pre-amendment exclusions |
| Family version reconciliation | 305/305 families | 35 histories already captured, 25 with new material versions, 88 with no material version found, and 157 with history unavailable |
| New material versions from reconciliation | 40 across 25 families | Linked in [`version_reconciliation.csv`](data/version_reconciliation.csv); one over-split navigation-only patch was removed during final audit |
| P12 final update | 24/24 cells; 202 exposed results | Zero new family and zero material version; existing unresolved U024 and U025 reappeared without decisive evidence |
| Combined bounded closure search | 48/48 cells; 396 exposed results | Five standardized zero-result markers and 401 total ledger rows |
| Sentinels | 18/18 retrieved | [`sentinels.csv`](data/sentinels.csv) |

P12 is the declared stopping point. Its zero new-family yield is useful evidence
that the bounded pass was stable, but closure does not depend on a zero-yield
claim and no P13 was run.

## Gate 3 conditions

| v1.1 condition | Status | Evidence |
|---|---|---|
| All P11 cells and exposed results logged | Complete | 194 exposed results across 24 cells |
| Pre-existing unresolved candidates finally checked | Complete | U001-U024 each has a decision or complete residual record |
| At least 13 independent exclusion reviews | Complete | 13 reviews recorded with evidence, agreement, and adjudication |
| One version pass per included family | Complete | 305 unique reconciliation rows cover all 305 families |
| P12 run after triage, QC, and reconciliation | Complete | 202 exposed results across 24 cells; every result screened once |
| All sentinels retrieved or explained | Complete | 18 of 18 retrieved |
| Keys, counts, synthesis, report, and workbook verified | Complete | No duplicate primary IDs, no core foreign-key failures, exactly one design per version, complete closure-cell/rank checks, and zero workbook formula errors |
| Bounded claim, coverage gaps, and unresolved cases published | Complete | This report, [`coverage_gaps.csv`](data/coverage_gaps.csv), and [`unresolved_resolution_log.csv`](data/unresolved_resolution_log.csv) |

## Residual unresolved appendix

Three records remain outside included and excluded counts because the frozen
final check did not expose decisive public evidence:

- **U012 — Long-Horizon Mobile Manipulation in Multi-Room Dynamic
  Environments.** The official abstract is plausibly in scope, but a public
  task manifest, execution interface, scorer, evaluator, and detailed
  multi-system protocol were not inspectable. Recheck when an open author
  manuscript or official implementation is released.
- **U024 — ARC Action-Reasoning Corpus.** The owner page remained unavailable
  or non-inspectable, and no archival paper or owner-controlled artifact
  established a frozen embodied task and scoring protocol. Recheck when the
  site and primary artifact become available.
- **U025 — anonymous ICLR 2026 OpenReview record.** Search snippets indicate
  use of seven robot data or benchmark sources, but the title, owner,
  independent benchmark identity, protocol, and artifact could not be
  established. Recheck when the forum or artifact metadata becomes public.

Exact checked URLs, missing fields, and recheck triggers are preserved in the
machine-readable unresolved log.

## Published coverage limitations

CoRL 2017-2025 and RSS 2015-2026 are the only venue series closed from complete
official proceedings or program interfaces. ICRA, IROS, NeurIPS, CVPR, ICCV,
ECCV, AAAI, and IJCAI have inaccessible, unpublished, dynamic, or incomplete
historical indexes. Early P1-P10 interfaces also did not retain complete
screened-result denominators. In the version pass, 157 owner-controlled
interfaces did not expose a usable material-version history.

These are explicit unknowns, not zero-yield observations. The complete
interface-level ledger is [`coverage_gaps.csv`](data/coverage_gaps.csv), with
supporting detail in the preserved
[`v1.0 closure audit`](closure_audit_2026-09-05.md).

## Substantive conclusion and next gate

No located resource is `A_ready`. Of the 305 families, 62 are
`A_promising_missing_data`, 61 are `A_enabler_only`, 159 are `A_sim_only`, and
23 are `A_not_fit`. Every promising family lacks eligible matched competent-
human time, meaningful human-duration spread, task-level threshold bracketing,
and stable protocol continuity.

This freezes the landscape but not the later evidence rules. The next step is
to align on and freeze the Stage 4A Lane A audit protocol, Stage 4B two-arm
Lane B search protocol, and Stage 4P prospective measurement requirements.
Individual company system releases remain a required Lane B system-anchored
search target even when their private one-off evaluations were correctly
excluded from this reusable-resource landscape.
