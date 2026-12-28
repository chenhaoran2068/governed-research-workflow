# Prediction design checks (03-05 and material changes)

Use only sections that fit the task. Proposals are not locked decisions.

## Task, population and time

Specify clinical setting, target population, eligibility, index encounter,
repeat admissions, exclusions, intended user and action, current practice,
endpoint, ascertainment and horizon. Draw history start -> information cutoff
-> prediction -> actionable window -> outcome ascertainment. Define inclusivity
and time zones. For diagnosis distinguish condition time from confirmation;
record who received which reference test and whether predictors informed it.

For each feature and eligibility criterion compare clinical occurrence, entry,
release, correction and actual availability at prediction. A sample drawn at
07:45 but reported at 09:30 is not an 08:00 input. A discharge code may help
ascertain a label but must not silently select a real-time eligible population.
Test just-before, equal, just-after and late-backfill examples. Document
uncertain timestamps and a sensitivity or stop decision.

For time-to-event tasks specify time origin, target time, cumulative risk or
other estimand, censoring and competing events. Ask whether discharge prevents
the defined in-hospital event or merely ends observation. Do not silently turn
an unobservable future into a negative label. Distinguish risk under observed
care from a hypothetical treatment strategy.

## Choose data roles before fitting

- **Existing model:** obtain the exact version, population, feature mappings,
  transformations, intercept or baseline survival as applicable, missing-input
  behavior and reproducible calculation. If unavailable, state what cannot
  be validated. A reconstruction is not the unchanged model.
- **Development:** record rationale, candidate predictors, clinically relevant
  ranges and measurement quality. Prefer informative continuous forms; justify
  grouping. Avoid univariable significance filters and data-chosen cutoffs
  outside resampling. Account for nonlinearity and interactions.
- **Comparison or added marker:** predefine baseline, alternatives, same
  eligible comparison population, access to inputs, candidate search budget,
  paired estimates and incremental usefulness. Separately show lost coverage
  and acquisition cost of a new test.
- **Multiple sources:** map hospitals, periods, linkage, overlaps, definitions,
  units, instruments and missingness. Same field names do not prove equivalence.
  Declare development, tuning, updating and independent evaluation roles.
  Separate patients across partitions for new-patient prediction, including
  repeated stays. State the alternative target and chronology for within-person
  forecasting. If overlap is unknown, limit independence claims.

## Is the information sufficient?

List independent people, encounters, at-risk intervals, outcomes, events,
sites and candidate parameter count separately. Development planning links
event frequency, model complexity, anticipated fit, shrinkage and stability.
For fixed data assess feasible complexity. For flexible algorithms or dependent
records consider simulation of the full strategy, not an independent-row
formula. For external evaluation target precision of key performance estimates,
including calibration near decision ranges, anticipated risk distribution,
follow-up and relevant subgroups. Stress-test assumptions. Do not hard-code an
events-per-variable rule or borrow a development calculation for evaluation.

## Repeated forecasts and alerts

A history of measurements used once is not necessarily dynamic prediction.
For repeated predictions define the first eligible time, update cadence,
lookback, data gap, prediction horizon, current event exclusion, persistence,
recovery, risk-set re-entry, recurrence, terminal events and end of monitoring.
Check one timeline per edge case. Consider summary features, landmark or
joint methods according to clinical use and measurement process. For alerts
also predefine the alert policy and matching described in
[evaluation](clinical-prediction-evaluation.md). Do not pick it on the test set.

## Source anchors and limits

[Development sample size overview](https://doi.org/10.1136/bmj.m441);
[binary and time-to-event derivation](https://doi.org/10.1002/sim.7992)
and [its correction to survival equation 13](https://doi.org/10.1002/sim.8409);
[development or update](https://doi.org/10.1186/s12874-026-02856-7);
[validation precision](https://doi.org/10.1136/bmj-2023-074821);
[leakage](https://doi.org/10.1093/jamia/ocad178);
[dynamic EHR preparation](https://doi.org/10.2196/73987);
[repeated measurements](https://doi.org/10.1186/s41512-020-00078-z);
[measurement heterogeneity](https://doi.org/10.1002/sim.8183).
No cited formula establishes adequacy for a new dependent sampling design.
