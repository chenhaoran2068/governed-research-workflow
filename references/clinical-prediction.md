# Clinical prediction in a Study

Use this overlay inside the existing stages. It supplies questions and
evidence checks, not a model executor, medical advice or an authorization.
Recognition is an instruction to the assistant, not a background watcher.
Never inspect a directory, open data, run a helper, contact a service or
change a Study merely to identify a task.

## Identify the requested output

On a new Study, preserve the navigator's exact first response, stop rules and
human route choice. Use this document for substantive work only afterwards.
For a continuation or revision, use the named task and authorized facts.
Confirm collaboration mode and require an exact Study root before local reads.
For a missing fact ask one focused question; do not invent an answer.

- An association estimate or a prognostic factor alone is not a prediction
  model. A regression, machine learning method or mention of AUC alone is
  insufficient. Ask: does the user need a factor estimate, a person's
  current probability, future risk, or a comparison of treatment strategies?
- For an individual probability distinguish **diagnosis** (present now,
  possibly confirmed later) from **prognosis** (future outcome). For a
  diagnostic model also check the reference standard, blinding, differential
  and partial verification. A standalone test accuracy study is not this route.
- Retrospective development, evaluation, updating, comparison and incremental
  value of models can share this overlay. Name each applicable task. Add
  repeated prediction, alerts, multiple sources, survival or competing
  events when warranted. An alert is a policy on top of predictions.
- Separate treatment-benefit or causal claims for causal-design or target-trial
  review; do not infer benefit from predicted baseline risk. Keep prospective,
  assigned, randomized, real-world intervention, product or device decisions
  on their specialist routes. Do not let prediction bypass a stop.
- Continue an existing Study where it is. Compare current decisions with
  relevant checks as **covered / missing / conflict / not applicable**.
  Preserve prior versions, approvals, accepted work and claims. Report the
  smallest affected unit and obtain a human decision before any change.

## Applying the overlay in conversation

Use the language of the request. Identify the current deliverable rather
than scanning for keywords. For an eligible task use the corresponding
guidance without waiting for the user to name this feature. For example:

- "Continue our hourly six-hour risk alerts" -> repeated + alerts. At
  design, ask when patients re-enter after recovery; at review, reconcile
  alert episodes and events separately. Do not restart intake.
- "Review this other hospital's performance after re-estimating the
  intercept" -> distinguish original evaluation from local updating. Ask
  for the original results before allowing an unchanged-model claim.
- "Does the new biomarker add value?" -> ask whether the aim is a factor
  association or individual prediction beyond an existing model. For the
  latter compare identical time points, baseline, coverage and uncertainty.
- "Which treatment benefits high-risk patients?" -> specialist causal stop,
  not a prediction exercise. "Polish this table caption only" -> stay in
  formatting unless a substantive error needs separate human review.

## At the current stage only

Use the [worksheet](../assets/clinical-prediction-worksheet.md) selectively.
Return the stage, likely task(s) with the facts supporting them, the most
important unresolved risk, and the next decision with its owner. If all checks
are satisfied proceed only under the existing stage rules. Do not read every
linked resource or produce an entire questionnaire by default.

| Stage | Add to the existing work | Evidence to carry forward |
| --- | --- | --- |
| 01-02 | Keep intake, route confirmation, scope, mode and permissions unchanged. | No new authority from a prediction label. |
| 03 | Who needs which risk, when, to inform what action? Is a usable model available? Why develop rather than evaluate or update? | Intended use, existing alternatives, comparator, justification. |
| 04 | Use [design checks](clinical-prediction-design.md) for the applicable branches. | Time diagram, eligibility, data roles, candidate parameters and precision assumptions. |
| 05 | Use the same protocol, governance, registration and ethics route. Include the prediction-specific plan and deviations policy; keep preparation separate from approval. | Versioned protocol/SAP, decisions, actual permissions or gaps. |
| Critical check | Before inspecting results, agree on limited scope and continue/conditional/reframe/stop criteria. With permission check observability, availability, independent counts, reproducibility of the original model, viable evaluation and added value. | Feasibility only. Do not spend the independent test set to decide whether a paper looks attractive. Never require a positive result. |
| 06 | After human freeze and data/execution gates apply [evaluation checks](clinical-prediction-evaluation.md). | Versioned model, splits, QA, original and updated results kept separate. |
| 07 | Reuse the [writing and linked review rules](manuscript-writing-and-linked-review.md). Results first: cohort/coverage, main performance with uncertainty, relevant calibration displays, decision or alert evidence if applicable, robustness. Then complete the remaining manuscript and submission materials in the existing order. | Each claim linked to the reviewed run, denominator, display and result authority. |
| 08 | Propose [prediction review](clinical-prediction-review.md); selection and acceptance stay human. | Review dependencies, unresolved facts, decisions and affected downstream work. |
| 09-11 | Reuse submission, revision, repository and archive controls. Recheck applicable reporting, external requirements and source corrections. Identify reproducible model access or justified restrictions, versions and monitoring responsibility. | Share only authorized material. A published model is not a deployment decision. |

When resuming after a change, check only affected dependencies. A reviewer
asking for recalibration triggers update checks, not automatic retraining.
Keep exploratory results labelled, including checks used to choose a model.
For a local freshness policy use the relevant supplied record; missing or
stale facts remain unknown. Do not grant the AI authority to fetch or adopt
new guidance automatically.

Method references: [development guide](https://doi.org/10.1136/bmj-2023-078276),
[prognostic factors](https://doi.org/10.1371/journal.pmed.1001380),
[prognostic models](https://doi.org/10.1371/journal.pmed.1001381),
[treatment during prediction](https://doi.org/10.1007/s10654-020-00636-1).
These are reading pointers, not automatic project citations.
