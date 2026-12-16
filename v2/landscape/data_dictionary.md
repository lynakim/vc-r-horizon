# Landscape Registry Data Dictionary

**Schema version:** 1.1  
**Evidence cutoff:** 2026-09-05

The registry is relational. A resource family is recorded once in
`data/resources.csv`; materially different releases appear in
`data/versions.csv`; and an evaluation design is attached to the release whose
tasks, protocol, hardware, and scoring it describes. `unknown` means that the
field was not established from a primary source. It is not a negative value.

## Boolean vocabulary

Fields describing availability or design properties use `yes`, `no`,
`partial`, `unknown`, or `not_applicable`. Pipe-delimited values are used only
for controlled multi-value fields.

## `resources.csv`

- `resource_id`: stable local identifier for the resource family.
- `family_name`, `acronym`: source-facing name and abbreviation.
- `resource_types`: one or more values from the frozen taxonomy.
- `first_release_date`: earliest verified public release; year-only values do
  not imply January 1.
- `status`: `active`, `inactive`, `superseded`, `proposed`, or `unknown` at the
  evidence cutoff.
- `primary_domain`, `scope_summary`: compact subject and task coverage.
- `settings`, `embodiments`: pipe-delimited controlled vocabulary.
- `maintainer_orgs`: organizations named by the primary source.
- URL fields: primary paper, project, repository, and leaderboard links.
- `included`: whether the family passed the landscape inclusion criteria.
- `last_verified_at`: date the row was checked against its primary source.

## `versions.csv`

- `version_id`: stable local release identifier.
- `resource_id`: parent family.
- `version_name`, `release_date`: source-facing release label and date.
- `relation_to_prior`: `initial`, `successor`, `extension`, `track`,
  `annual_release`, or `unknown`.
- `task_count_real`, `task_count_sim`: exact counts when established;
  otherwise `unknown` or `0` where absence is explicit.
- `material_changes`: task, hardware, scoring, or protocol changes that make
  the release analytically distinct.
- `primary_source_url`: release-specific primary source.

## `evaluation_designs.csv`

- `design_id`, `version_id`: stable design identifier and parent release.
- `task_families`, `capability_dimensions`: pipe-delimited task and capability
  coverage.
- `horizon_structure`, `outcome_semantics`, `scoring_authority`, `autonomy`,
  `reset_handling`, `training_eval_relations`: controlled vocabulary from the
  frozen taxonomy.
- `shared_tasks`, `shared_hardware`, `per_task_results`,
  `exact_trial_denominators`, `raw_trials_available`: design/evidence fields
  using the boolean vocabulary above.
- `human_baseline_semantics`: controlled time semantics; it distinguishes
  direct competent-human trials from teleoperation and other proxies.
- `human_baseline_coverage`: scope and sample information, not a yes/no flag.
- `duration_span_reported`: source-reported task-duration range only. Robot
  timeouts, demo lengths, and analyst estimates are not promoted to human
  duration.
- `n_systems_reported`, `n_independent_labs`: exact counts when established.
- `external_submission`, `stable_result_history`: accessibility and
  longitudinal-comparability indicators.
- `lane_a_class`, `lane_b_relevance`, `pilot_relevance`: classifications from
  the frozen protocol.
- `lane_a_missing_gates`: pipe-delimited hard gates that fail or remain
  unknown. An empty value is permitted only for `A_ready`.
- `design_notes`: concise interpretation and caveats.

## `relationships.csv`

`relationship_type` uses `successor_of`, `extension_of`, `implements`,
`uses_tasks_from`, `digital_twin_of`, `real_counterpart_of`, `track_of`, or
`hosted_by`. Every relationship needs a primary-source URL.

## `evidence_facts.csv`

This is the provenance layer. Each row records one extracted field or compact
fact, its exact source and locator, who extracted/reviewed it, and one of
`verified`, `single_checked`, `conflicted`, or `awaiting_information`.

## `screening_log.csv`

- `screening_stage`: `title_summary` or `full_source`.
- `decision`: `include`, `exclude`, `awaiting_information`, or
  `version_record`.
- `exclusion_code`: controlled code from the frozen taxonomy; blank for an
  included family.
- `second_reviewer`: required for all borderline decisions and the frozen
  deterministic exclusion sample.

## `search_log.csv`

Each row is an executed search or hand-search action, not a reconstructed
claim about coverage. `result_count_screened` is the number of exposed records
actually inspected; `unknown` is used when an interface does not disclose a
stable count.

## `closure_pass_screening.csv`

The complete bounded P11/P12 result ledger. `pass_id`, `block_id`, and `lane`
identify one of the 48 frozen search cells; `rank` preserves exposed engine
order within the ten-result cap. A cell with no retained exposed result has
one rank-0 `no_results_exposed` marker. `decision` records the one-time screen,
and `linked_family_or_exclusion` points to a resolved family/version,
exclusion, or residual unresolved record when applicable.

## `version_reconciliation.csv`

Exactly one owner-source history check per included family. `outcome` is one
of `material_versions_already_captured`, `new_material_version_found`,
`no_material_version_found`, or `history_unavailable`. Only
`new_material_version_found` may carry pipe-delimited
`new_material_version_ids`; each ID resolves to `versions.csv`.

## `exclusion_review_log.csv`

The frozen independent quality-control sample. It preserves the original
exclusion code, reviewer, independent decision, primary evidence URL,
agreement state, and final adjudication. The v1.1 release requires 13 reviews
against the frozen denominator of 62 pre-amendment decided exclusions.

## `unresolved_resolution_log.csv`

One final-check record for each pre-existing unresolved candidate plus any new
bounded-pass unresolved record. Included and excluded decisions link to their
resulting IDs. A `retain_unresolved` row must state exact missing evidence,
checked primary URLs, and a concrete recheck trigger.

## `coverage_gaps.csv`

Published limitations for inaccessible, unpublished, dynamic, incomplete, or
historically uncounted source interfaces. `accessible_scope` states what was
actually inspected, and `interpretation` prevents an unavailable interface
from being treated as a zero-yield search.

## `coverage_matrix.csv`

Family-level counts by setting, embodiment, resource type, lane class, pilot
relevance, horizon structure, human-baseline semantics, and outcome semantics.
`family_share_pct` always uses all included families as the denominator.
Multi-label dimensions are identified in `count_basis`, so their rows need not
sum to 100%.

## `lane_a_gap_counts.csv`

Counts and shares of `A_promising_missing_data` resource families that fail or
leave unknown each hard Lane A gate. The denominator is fixed to the promising
family set in the same registry release.

## `deep_audit_shortlist.csv`

A planning-oriented comparison of the closest Lane A, Lane B, and prospective
measurement resources. It records the physical task scope, system/trial
matrix, outcome and time semantics, artifacts, contribution, decisive blocker,
frozen Lane A class, missing gates, and recommended use. It is not a historical
frontier table and contains no derived trend observation.

## Missing Lane A gates

The following compact tokens are used in `lane_a_missing_gates`:

- `real_world`: no primary physical execution evidence.
- `common_tasks`: systems did not execute an identical task version.
- `binary_outcomes`: outcome is not compatible end-to-end binary success.
- `trial_counts`: no per-task numerator/denominator or raw trials.
- `human_times`: no task-matched competent-human completion times.
- `duration_spread`: insufficient spread in matched human task duration.
- `threshold_bracketing`: no observed task-level performance around 50%.
- `matrix_completeness`: sparse or changing system-by-task matrix.
- `autonomy_consistency`: autonomy/intervention rules differ or are unclear.
- `dated_systems`: insufficient dated releases and independent organizations.
- `protocol_stability`: task/scoring/version continuity is insufficient.
