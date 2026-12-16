# Landscape Sweep Protocol Amendment v1.1

**Status:** Accepted before amended closure work  
**Approval date:** 2026-09-05  
**Applies to:** Remaining Stage 3 closure work only  
**Parent protocol:** `landscape_sweep_protocol.md`, version 1.0

## Reason for amendment

Protocol version 1.0 required literal exhaustion of every named interface,
complete venue-year coverage, an empty unresolved queue, and two consecutive
zero-yield discovery passes. The closure audit established that this endpoint
is not finitely certifiable: several official historical indexes are
inaccessible or unpublished, all discovery passes P1–P10 were positive, and
the first closure citation pass was also positive.

This amendment changes only the completeness and stopping rules. The frozen
objective, evidence cutoff, unit of analysis, inclusion and exclusion rules,
resource-family policy, evidence standards, taxonomy, and Lane A/Lane B gates
remain unchanged. The amendment is justified by interface availability and
stopping-rule feasibility, not by any benchmark's result or its effect on a
later trend.

## Permitted release claim

The finished product may be described only as a **bounded systematic
high-recall landscape as of 2026-09-05**. It may not be described as exhaustive
or as proof that no unlocated benchmark exists.

## Frozen closure interface matrix

### A. Existing search record

Discovery passes P1–P10 and search-log rows Q001–Q029 remain the immutable
pre-amendment record. Missing screened-result denominators are reported as a
limitation and are not reconstructed after the fact.

CoRL 2017–2025 and RSS 2015–2026 are the only venue series considered fully
closed. The accessible ICRA, IROS, NeurIPS, CVPR, ICCV, ECCV, AAAI, IJCAI,
RoboCup, World Robot Summit, NIST, and ASTM interfaces listed in the closure
audit form the finite venue/official-source matrix. Inaccessible, denied,
dynamic, or unpublished indexes are recorded as `coverage_gap`; they are not
interpreted as zero-yield and do not trigger unbounded replacement searching.

### B. Bounded discovery pass P11

Run each of the eight frozen conceptual query blocks in exactly three lanes:

1. `site:arxiv.org`
2. `site:openreview.net`
3. unrestricted web search, retaining only primary papers, official resource
   sites, maintainer repositories, standards bodies, and organizer pages

For each of the 24 block-by-lane cells, screen the first **10 unique results**
returned in engine order, or every result when fewer than 10 are exposed.
Apply the original 2015-01-01 through 2026-09-05 date bound and the unchanged
inclusion/exclusion rules. Log pass, block, lane, rank, title, URL, screening
decision, linked family where applicable, and rationale. A query adaptation
may change syntax only; its conceptual block must not change.

### C. Final update pass P12

After candidate triage, exclusion review, and version reconciliation, repeat
the same 24 cells and 10-result cap. P12 is the final update search. Screen and
adjudicate every newly exposed result once, incorporate eligible resources and
material versions, record marginal yield, and stop without recursively adding
another pass. P12 need not be zero-yield.

## Frozen candidate-triage rule

Give each candidate already coded `awaiting_information` one final targeted
check of its primary paper plus the best available official project,
repository, documentation, or organizer page. Decide `include` or `exclude`
when the unchanged criteria permit. When decisive public evidence is still
missing, retain `awaiting_information` in a published unresolved appendix with:

- the exact missing evidence;
- all checked primary URLs;
- the last-checked date; and
- a concrete recheck trigger, such as a promised evaluator, code release,
  task manifest, ruleset, or results publication.

A documented residual unresolved record does not prevent v1.1 closure.

## Frozen exclusion-review rule

Complete the original 20% minimum against the 62 decided exclusions. The five
additional deterministic review targets are `X040`, `X045`, `X050`, `X055`,
and `X060`, continuing the every-fifth-record pattern after the previously
reviewed sample and its documented replacements. Preserve the independent
decision, evidence URL, disagreement, and adjudication. Closure requires at
least 13 independently reviewed exclusions.

## Frozen version-reconciliation rule

Every included family receives exactly one documented release-history pass:

1. inspect the best available owner-controlled project, repository, rules, or
   standards page already linked in the registry;
2. inspect its releases, tags, version history, or annual rules/results index
   when exposed;
3. if the owner-controlled page is inaccessible or contains a version signal
   without a clear history, run one exact-name query combining the family name
   with `version OR release OR rules OR challenge` and screen at most the first
   five primary/official results;
4. add only releases that materially change tasks, hardware, scoring, or
   protocol under the original family policy; and
5. otherwise record `no material version found`, `history unavailable`, or an
   explicit `unknown` rather than recursing through minor releases.

Log one reconciliation row for every included family, including the source
checked, outcome, any new version IDs, and notes. Completion of the single pass,
not discovery of a complete historical archive, satisfies this condition.

## Amended closure conditions

Gate 3 may freeze only when all of the following hold:

1. All 24 P11 cells and all exposed results within their caps are logged and
   screened.
2. Every pre-existing unresolved candidate has received the frozen final
   check and is decided or retained with a complete unresolved record.
3. At least 13 of the 62 decided exclusions have an independent review.
4. Every included family has one completed version-reconciliation row and all
   material versions found by that pass are incorporated.
5. All 24 P12 cells are logged and screened after conditions 2–4; all P12
   candidates are adjudicated once.
6. All 18 sentinels remain retrieved or explained.
7. Registry foreign keys, uniqueness constraints, derived counts, the
   narrative synthesis, closure report, and workbook pass final verification.
8. The release carries the bounded high-recall claim and publishes all
   coverage gaps and residual unresolved cases.

No historical result-level extraction, Lane B frontier construction, or Stage
4 protocol drafting may begin before this amended Gate 3 freeze.
