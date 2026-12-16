# Landscape Sweep Closure Audit

**Audit date:** 2026-09-05  
**Protocol audited:** [Benchmark and Evaluation Landscape Sweep Protocol v1.0](../protocol/landscape_sweep_protocol.md)  
**Evidence cutoff:** 2026-09-05

## Decision

Formal closure under protocol v1.0 is unattainable and must not be claimed. The
current work is a large, evidence-backed, high-recall landscape map, but several
of v1.0's nine conjunctive stopping conditions are false and two are not
verifiable from the available official interfaces. Continuing to search
literally until every v1.0 condition is true would be open-ended and still
could not repair inaccessible or unpublished venue indexes.

The defensible next step is to preserve this audit as an incomplete v1.0 run,
adopt a prospective **bounded systematic high-recall amendment**, finish its
finite quality-control steps, and label the resulting release accordingly. It
should not be relabeled an exhaustive census.

## Evidence snapshot

The dated registry contains **277 included resource families** and **347
version records** ([resources](data/resources.csv), [versions](data/versions.csv)).
All 18 predeclared sentinels were retrieved ([sentinels](data/sentinels.csv)),
so v1.0 condition 7 is satisfied.

Only condition 7 is fully satisfied. The live
[closure checklist](closure_checklist.md) applies the nine formal conditions as
follows:

| v1.0 condition | Status | Current evidence |
|---|---|---|
| 1. Frozen queries exhausted in every applicable source | Not satisfied | Twenty-two of 29 search-ledger rows lack a screened-result denominator, and Q001-Q008 do not establish every block-by-source combination. |
| 2. Every named venue-year hand-searched | Not satisfied / structurally blocked | CoRL and RSS close; several other historical official interfaces are inaccessible or unpublished. |
| 3. Families and versions reconciled | Partial | The current 277-family/347-version graph still has open annual-series and successor work. |
| 4. Citation chaining saturated | Failed | Q029 found nineteen eligible families plus a material LIBERO version. |
| 5. Unresolved queue is zero | Failed | **24** candidates remain `awaiting_information`. |
| 6. Exclusions coded and required independent review complete | Partial | All 62 decided exclusions are coded, but only **8 of the required 13** have a second review; the unresolved borderlines also remain open. |
| 7. Sentinels retrieved or explained | **Complete** | 18 of 18 sentinels map to included families. |
| 8. Two consecutive zero-yield discovery passes | Failed | **P1-P10 were all positive**. |
| 9. Final update search immediately before freeze | Not run | It cannot yet function as a closing search. |

The field-level provenance output is also not release-complete. The evidence
table contains 569 facts, but none is attached to a version entity, and 554 are
single-checked with reviewer recorded as `unknown`
([evidence facts](data/evidence_facts.csv)). This is a separate limitation from
the nine stopping conditions and should remain visible in any release claim.

## Venue-search audit

Two proceedings series reached a defensible year-by-year hand-search boundary:

- **CoRL 2017-2025:** every published PMLR volume was screened—
  [2017](https://proceedings.mlr.press/v78/),
  [2018](https://proceedings.mlr.press/v87/),
  [2019](https://proceedings.mlr.press/v100/),
  [2020](https://proceedings.mlr.press/v155/),
  [2021](https://proceedings.mlr.press/v164/),
  [2022](https://proceedings.mlr.press/v205/),
  [2023](https://proceedings.mlr.press/v229/),
  [2024](https://proceedings.mlr.press/v270/), and
  [2025](https://proceedings.mlr.press/v305/). CoRL began in 2017; the
  [2026 official OpenReview group](https://openreview.net/group?id=robot-learning.org%2FCoRL%2F2026%2FConference)
  did not expose an accepted-paper list by the cutoff.
- **RSS 2015-2026:** the complete official proceedings sequence from
  [RSS XI (2015)](https://www.roboticsproceedings.org/rss11/) through
  [RSS XXI (2025)](https://www.roboticsproceedings.org/rss21/) and the
  [RSS 2026 accepted-paper program](https://roboticsconference.org/2026/program/papers/)
  were screened.

The remaining named-venue requirement is only partially satisfied:

- ICRA was exhaustively exposed only through the
  [2026 PaperCept program](https://ras.papercept.net/conferences/conferences/ICRA26/program/);
  official 2015-2025 historical program interfaces were unavailable or denied
  access.
- IROS was exhaustively exposed only through the
  [2025 PaperCept program](https://ras.papercept.net/conferences/conferences/IROS25/program/);
  2015-2024 historical programs were inaccessible and the 2026 program was not
  public.
- The formal NeurIPS competition track was checked for 2017-2026, including the
  [2025 competition announcement](https://blog.neurips.cc/2025/06/27/neurips-2025-competitions-announced/)
  and [2026 competition call](https://neurips.cc/Conferences/2026/CallForCompetitions),
  but no exhaustive official index exists for every robot-learning or embodied
  workshop contribution in 2015-2026.
- The annual CVPR Embodied AI challenge rosters were checked from
  [2020](https://embodied-ai.org/cvpr2020/) through
  [2026](https://embodied-ai.org/cvpr2026/), with papers through 2025. The 2026
  accepted-paper section was unpopulated, and broader CVPR workshop catalogs do
  not provide a single exhaustive embodied-challenge index.
- Relevant official ICCV, ECCV, AAAI, and IJCAI workshop/competition pages were
  searched, including the [ICCV 2025 workshop index](https://iccv.thecvf.com/virtual/2025/events/workshop),
  [ECCV 2024 workshop index](https://eccv2024.ecva.net/virtual/2024/events/workshop),
  [AAAI-25 workshop list](https://aaai.org/conference/aaai/aaai-25/workshop-list/),
  and [IJCAI 2026 competition list](https://2026.ijcai.org/competitions/).
  Historical indexes and individual workshop challenge rosters were not
  exhaustively exposed for all requested years.

These are interface-availability gaps, not evidence that the missing years had
zero relevant resources. Therefore v1.0 condition 2 cannot honestly be marked
complete.

## Why literal exhaustive continuation is the wrong endpoint

| Dimension | Literal v1.0 continuation | Bounded high-recall amendment |
|---|---|---|
| Source coverage | Execute every frozen block in every applicable source and screen every exposed result. | Freeze a finite source/interface matrix and document each interface's result cap and accessible years. |
| Missing official indexes | Remain a permanent closure blocker. | Preserve them as explicit `coverage_gap` records; never reinterpret them as zero-yield. |
| Discovery stopping rule | Continue until two consecutive complete passes yield no new family. Ten positive passes provide no finite completion bound. | Run at most two additional complete passes over the frozen matrix, report marginal yield, and stop at the declared cap even if the long tail remains positive. |
| Unresolved records | All 24 must reach a binary decision even when owners have not released promised artifacts. | Give each one final targeted primary-source check; retain genuinely unknowable cases in a published unresolved appendix, outside included-family counts. |
| Version depth | Reconcile every family/version without a finite evidentiary depth rule. | Perform one documented official-source reconciliation pass per included family, record material releases, and retain explicit `unknown` values. |
| Release claim | “Complete census.” | “Bounded systematic high-recall landscape as of 2026-09-05.” |

## Recommended amendment and finite completion plan

Adopt a protocol v1.1 amendment prospectively with these closure rules:

1. **Freeze the interface matrix.** Enumerate the exact scholarly, proceedings,
   competition, standards, and official-project interfaces searched, their
   accessible years, and any API/UI result caps. Unavailable and unpublished
   indexes become documented coverage gaps rather than silent negatives.
2. **Finish candidate triage once.** Run one final primary-source check for each
   of the 24 unresolved candidates. Include or exclude when evidence permits;
   otherwise retain the candidate with its missing-evidence reason and a
   concrete recheck trigger.
3. **Complete the frozen exclusion QC target.** Independently review five more
   exclusions, bringing the recorded sample from 8 to 13, and preserve every
   disagreement and adjudication.
4. **Reconcile versions once.** Give every included family one official-source
   release-history pass. Record material versions found and explicitly mark
   unavailable attributes `unknown`; do not recurse indefinitely through minor
   releases.
5. **Bound saturation.** Execute no more than two additional complete discovery
   passes, P11 and P12, over the frozen interface matrix. Report candidates
   screened and included-family yield for each. P12 should double as the final
   update search when run immediately before freeze.
6. **Freeze with the correct claim.** Publish the unresolved and coverage-gap
   appendices and describe the product as systematic and high-recall, not
   exhaustive. Future discoveries become dated post-freeze updates rather than
   evidence that the 2026-09-05 release was mischaracterized.

This amendment preserves the protocol's most important safeguards—predeclared
scope, primary-source verification, transparent exclusions, sentinels,
independent review, explicit unknowns, and a final update pass—while replacing
an impossible exhaustiveness certificate with a finite and auditable research
execution standard.
