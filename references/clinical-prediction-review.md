# Joint review of observational prediction studies

Use the [usual review controls](joint-review-profiles-and-dependency-order.md)
for human selection, work units, writing order and reopening. Add these
packages only when an accountable human has selected clinical_prediction_v1
for a named eligible task. Do not auto-select, migrate an old plan, or reuse
an old decision for a new scope. When the fit is uncertain defer. Unsupported
designs still use additional_review_profile_required with no packages.

## Dependency order

1. R0: identify version, target, reporting context, applicable task branches
   and human profile decision. R1: confirm protocol, intended use, permissions,
   freeze, changes and analysis status.
2. P1: trace eligibility, timeline, outcome, predictability at each time and
   observed follow-up with edge cases. For diagnosis check the reference
   standard; for repeated predictions check recovery, censoring and re-entry.
3. P2: reconcile source definitions, overlap, denominators, availability,
   missing inputs and partitions. Verify no future information enters fitting
   or scoring. R2: trace authorized code, environment, transformations,
   completed run, QA and reproducibility, including a synthetic scoring example.
4. P3: check modeling, validation, precision, calibration and uncertainty.
   Separate original from updated model results, tuning from final evaluation,
   and apparent from independent performance. Cover all selected tasks.
5. P4: assess applicability, fairness, threshold and utility claims. If alerts
   apply, reconcile event and alarm accounting. No decision claim is needed
   just to fill a form. A stated limitation must constrain subsequent claims.
6. R3: reconcile accepted evidence to current result authority. Then R4:
   Results units, displays, captions and whole Results; R5: Methods; R6:
   Discussion and Conclusion; R7: Introduction; R8: title, abstract and keywords;
   R9: citations, declarations, supplement, response, release and access
   conditions; R10: reconcile revisions and archive. These are review steps,
   not a new publication layout or a second set of Study directories.

Reuse the existing manuscript, style, citation, ethics, repository, status
and release rules. If a new lab timestamp invalidates P2, record the change,
assess R2, P3, P4 and every dependent package through R10, and obtain a new
decision on affected items. Reopen affected work explicitly. A spelling fix
does not by itself justify re-running an analysis. Keep superseded history.

## Plan fields

Start with the existing blank plan only as a draft. For the selected profile
use schema_version 1.1.0, a safe project-relative selection reference, null
specialist_profile_need, and the 15 packages above. See the
[synthetic example](../assets/clinical-prediction-plan.example.json).
Never copy its decisions or IDs into real evidence. Earlier 1.0.0 plans are
not changed. Use scripts/validate_joint_review_plan.py --plan only on one
explicit human-supplied plan. No automatic disk read or write.

Add a prediction object. Set target to prognosis or diagnosis, tasks to one
or more of development, external_evaluation, update, comparison, incremental_value;
features is an array, empty if none. Use repeated for repeated forecasts,
alerts for a warning policy, multiple_sources for distinct datasets, time_to_event
or competing_events when relevant and machine_learning for ML. Do not infer
a task from its method. Declare every applicable check once in checks:

| Owner | Always | Add when applicable |
| --- | --- | --- |
| P1 | target_timing | diagnosis: reference_standard; repeated or alerts: risk_set; repeated, alerts, time_to_event or competing_events: outcome_observation |
| P2 | input_availability, partition_integrity, missing_inputs | multiple_sources: source_mapping |
| P3 | performance | development, update or incremental_value: development_information and internal_validation; external_evaluation: untouched_evaluation and precision; update: update_separation; comparison or incremental_value: comparison_fairness; machine_learning: tuning_isolation |
| P4 | applicability, clinical_claims | alerts: alarm_accounting |

Use pending, concern, reviewed or limited. A concern is not a pass. Record
a limitation and its downstream implications in package notes. Acceptance
requires earlier accepted packages, supporting references and human decisions;
conditions are not permission to proceed past an unresolved gate. Reconcile
Results units before acceptance. A unit citing a display must record completed
display reconciliation, even for parallel assembly. A text-only unit without
a display can use not_required unless its text was provisional.
A structurally valid plan can be incomplete,
wrong or entirely synthetic: the checker does not resolve references or
certify clinical validity, evidence, execution, acceptance or compliance.

## Reporting is not appraisal

Use [TRIPOD+AI](https://doi.org/10.1136/bmj-2023-078378) for transparent
reporting of regression and machine-learning prediction research. Distinguish
reported, missing report, not performed, unknown and not applicable.
Use [PROBAST+AI](https://doi.org/10.1136/bmj-2024-082505) separately for
development quality, risk of bias for each performance evaluation and
applicability. Do not convert a reporting score into a quality finding.
Check [TRIPOD-Cluster](https://doi.org/10.1136/bmj-2022-071058) for clustered
studies or centers, not as a solution for repeated measurements within one
person. Consider [STROBE](https://doi.org/10.1371/journal.pmed.0040296) and
[RECORD](https://doi.org/10.1371/journal.pmed.1001885) as appropriate.
Check applicable current editions, corrections and journal-specific rules
before use. This profile does not reproduce or complete any external checklist.
