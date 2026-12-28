# Prediction execution review (06-08 and revisions)

Read this only for the relevant authorized task. This checklist never fits a
model or authorizes a run. Bind every result to a frozen analysis, dataset
role, version, environment, reproducible run, QA and current result authority.

## Separate learning from evaluation

1. Reconcile person, encounter, prediction, event and exclusion counts.
   Test unit conversions and availability cutoffs on synthetic cases. Check
   independence at the appropriate patient, time and site level. Account for
   correlated observations in uncertainty; state how patients or windows are
   weighted. Identify missing outcomes separately from unavailable predictors.
2. Specify missingness and abstention during training, validation and actual
   prediction. Never require the future outcome when scoring a new patient.
   Fit learned preprocessing, imputation, selection, resampling for imbalance,
   tuning, calibration and threshold choice within the appropriate training
   layer. Validate the whole procedure. Report coverage and assess calibration
   on a representative distribution, not a rebalanced test sample.
3. Distinguish apparent performance, internal resampling or split, temporal
   and geographic evaluation, internal-external rotation and independent
   external evaluation. Match method to information and computation. A random
   holdout from one source is not external. A site used to choose methods
   cannot also provide untouched final evidence for that choice.
4. For external evaluation reproduce unchanged predictions first. Keep original
   results even if weak. Distinguish implementation errors, baseline adjustment,
   recalibration, coefficient revision, extension and retraining. Record any
   adaptation as a separate version and evaluate that procedure appropriately.
   Monitoring drift does not authorize an automatic update.

## Performance and use

State target, horizon, dataset, eligible denominator, coverage, uncertainty
and applicable limitations for every estimate. For probabilities consider
overall prediction error, discrimination, risk distribution and calibration
(plot, intercept or observed/expected ratio and slope as appropriate).
AUC alone cannot show reliable probabilities. Brier score is not a standalone
calibration assessment. Inspect stability and relevant subgroups, including
uncertain estimates, missing groups and possible access disparities.

Match survival metrics to horizon, censoring and competing events. Do not
apply a binary metric ignoring incomplete observation. For decisions specify
the action, tradeoffs, plausible threshold range and relevant alternatives
including current practice. Compare net benefit where appropriate. A peak on
a decision curve cannot choose the threshold. If utility is unassessed,
restrict claims. Retrospective accuracy, simulated net benefit, actual
workflow response and improved patient outcomes require distinct evidence.

## Continuous warning

Keep score times, threshold crossings, emitted alarm episodes and clinical
events separate. Predefine start/stop, threshold, persistence, suppression,
reset, event matching, lead window, repeated alarms, missed events, uncertain
onset and observation time without events. Replay the intended monitoring
period, not just retrospectively selected pre-event windows. Report eligible
events alerted in time / all eligible events, matched alerts / emitted alerts,
misses, lead-time distribution with its denominator, and false alerts per
stated monitored time. Identify late and premature alerts; zero denominators
mean undefined, not zero. Compare against usual recognition when available.

Example: three hourly crossings before one event may be one emitted episode
under a declared merging policy. They cannot count as three events detected.
If the event was first documented at noon after a negative check at 10:00,
an 08:00 alert precedes documentation by four hours, not necessarily biological
onset by four hours. Do not impose an alert metric on a non-alert forecast.

## Source anchors

[Validation choices](https://doi.org/10.1136/bmj-2023-074819);
[external evaluation](https://doi.org/10.1136/bmj-2023-074820);
[missing predictors](https://doi.org/10.1177/09622802231165001);
[calibration](https://doi.org/10.1186/s12916-019-1466-7);
[competing risks](https://doi.org/10.1136/bmj-2021-069249);
[decision curves](https://doi.org/10.1186/s41512-019-0064-7);
[sepsis evaluation example](https://doi.org/10.2196/72083);
[continuous monitoring example](https://doi.org/10.1038/s41591-020-0789-4).
Examples are not default monitoring or treatment policies.
