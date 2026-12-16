# Landscape Taxonomy and Controlled Vocabulary

**Version:** 1.0  
**Frozen:** 2026-09-05

Missing information is recorded as `unknown`; it is never replaced with an
analyst guess.

## Resource type

- `benchmark_suite`
- `challenge_competition`
- `leaderboard`
- `remote_evaluation_service`
- `distributed_evaluation_network`
- `standard_test_method`
- `reporting_framework`
- `evaluation_dataset`
- `evaluation_platform`

Multiple types may be stored as pipe-delimited values.

## Evaluation setting

- `real_controlled_lab`
- `real_semi_structured`
- `real_in_the_wild`
- `remote_real_robot`
- `distributed_real_robot`
- `simulation`
- `digital_twin`
- `hybrid_sim_real`

## Embodiment

- `fixed_single_arm`
- `fixed_bimanual`
- `mobile_single_arm`
- `mobile_bimanual`
- `dexterous_hand`
- `humanoid_upper_body`
- `humanoid_whole_body`
- `surgical_robot`
- `industrial_cell`
- `multi_embodiment`

## Task structure

- `primitive`
- `single_skill_closed_loop`
- `multi_stage_sequential`
- `nested_composite`
- `continuous_operation`
- `open_ended`

## Capability dimensions

- `long_horizon`
- `generalization_object`
- `generalization_scene`
- `generalization_task`
- `generalization_instruction`
- `memory`
- `precision`
- `dexterity`
- `deformables`
- `articulated_objects`
- `tool_use`
- `assembly`
- `mobile_manipulation`
- `bimanual_coordination`
- `whole_body_control`
- `robustness`
- `recovery`
- `safety`
- `human_robot_interaction`
- `throughput`

## Horizon structure

- `designed_duration_ladder`
- `shared_natural_duration_variation`
- `incidental_duration_variation`
- `single_duration`
- `timeout_bounded_only`
- `continuous_runtime`
- `no_duration_information`

## Outcome semantics

- `binary_end_to_end`
- `binary_stage`
- `rubric_progress`
- `scalar_reward`
- `preference_pairwise`
- `automated_proxy`
- `throughput`
- `uptime_or_intervention_rate`
- `safety_violation`

## Scoring authority

- `automatic_state_check`
- `automatic_learned_judge`
- `human_single_judge`
- `human_multi_judge`
- `operator_report`
- `self_reported_by_submitter`

## Time semantics

- `matched_human_trials`
- `unmatched_human_trials`
- `teleoperator_time`
- `human_video_timing`
- `analyst_estimate`
- `robot_runtime`
- `episode_timeout`
- `continuous_operating_time`
- `unknown`

## Autonomy and intervention

- `fully_autonomous`
- `safety_stop_only`
- `human_exception_recovery`
- `teleoperation_fallback`
- `human_subtask`
- `teleoperated`
- `not_applicable`
- `unknown`

Reset handling is recorded separately as `all_attempts_counted`,
`failed_reset_counted`, `failed_reset_excluded`, `manual_reset_between_trials`,
`autonomous_reset`, or `unknown`.

## Training/evaluation relation

- `exact_task_trained`
- `task_specific_finetune`
- `held_out_instance`
- `held_out_scene`
- `held_out_instruction`
- `held_out_task`
- `zero_shot`
- `mixed_or_aggregate`
- `unknown`

## Access and reproducibility

Record separate booleans or `unknown` values for:

- task specification
- evaluation code
- simulator/assets
- hardware bill of materials
- reset/layout protocol
- scoring code
- raw trial outcomes
- evaluation videos
- model checkpoints
- external submission pathway
- stable leaderboard snapshots
- explicit license

## Lane classifications

Lane A:

- `A_ready`
- `A_promising_missing_data`
- `A_enabler_only`
- `A_sim_only`
- `A_not_fit`

Lane B landscape relevance:

- `B_direct_source`
- `B_candidate_generator`
- `B_calibration_enabler`
- `B_context_only`

Prospective evaluation relevance:

- `pilot_ready`
- `pilot_adaptable`
- `infrastructure_only`
- `not_suitable`
- `unknown`

## Screening exclusion codes

- `E01_NO_MANIPULATION_OUTCOME`
- `E02_TRAINING_DATA_ONLY`
- `E03_GENERIC_PLATFORM_ONLY`
- `E04_ONE_OFF_PRIVATE_EVAL`
- `E05_MARKETING_OR_DEMO_ONLY`
- `E06_PERCEPTION_OR_NAVIGATION_ONLY`
- `E07_NO_REUSABLE_PROTOCOL`
- `E08_NO_PRIMARY_SOURCE`
- `E09_OUTSIDE_DATE_OR_LANGUAGE_SCOPE`
- `E10_DUPLICATE_OR_VERSION_RECORD`
- `E11_SECONDARY_SOURCE_ONLY`
- `E12_AWAITING_INFORMATION`

