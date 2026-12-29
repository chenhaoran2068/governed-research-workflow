# Roadmap

This roadmap records expected sequence, not delivery dates, promises, or a
live public-release identity. It describes source scope and historical release
context only; it does not declare a current published version. Verify any
selected public version through its exact annotated tag and matching GitHub
Release.

## v1.23.0 (optional invocation setup)

`GRW-CAP-280-01` separates installation, discovery, manual use and tested
ordinary-language routing. The [setup guide](references/invocation-setup.md)
covers scope, preservation, fresh-session checks and rollback. No installer,
host mutation, workspace discovery or universal trigger guarantee is added.

## v1.22.0 (clinical prediction within the existing lifecycle)

`GRW-CAP-270-01` adds selective clinical prediction guidance and an
explicitly selected joint review profile. The profile extends the package
order and uses versioned review metadata. It adds no background watcher,
automatic project access, model fitting, clinical deployment or approval.

## v1.21.2 (Framework v0.6.0 compatibility maintenance source)

This maintenance source updates the System's exact compatible Workspace
Framework contract to published v0.6.0. The Framework's optional
placement-integrity auditor remains explicitly caller-invoked and owns its own
scope, report, and execution boundaries. This source adds no System
capability, automatic audit, workspace scan, report write, cleanup, move,
archive, deletion, or repair.

## v1.21.1 (new Study-root naming maintenance source)

This maintenance source adds an optional documentation-only convention for a
new local Study root: `Research<number>-<lowercase-hyphenated-slug>`. It does
not select a number, discover, create, rename, move, or migrate a Study root.
It also does not change any separate `study_id`, `study_title`, or Framework
Research Program identifier. Existing roots remain caller-supplied historical
locations.

## v1.21.0 (Study-status reconciliation and manuscript-writing guidance source)

This source incorporates the local v1.20 Study-status reconciliation candidate
as a read-only preview route for a caller-named Study-status snapshot. It also
extends the existing `GRW-CAP-150-01` manuscript route with generic guidance
on narrative weight, Results roles, information placement, limitations,
eligibility and flow displays, claim/display linkage, and candidate-package
reconciliation. The guidance is a controlled enhancement of the existing
route, not a new capability identifier or automatic writing, study discovery,
data access, external action, scientific decision, submission, or release
authority.

## v1.18.1 (paper repository naming and worktree-promotion maintenance source)

This maintenance source derives from immutable public v1.18.0. It adds no new
capability. It refines `GRW-CAP-260-01` with a research-type-aware repository
naming contract, fuller research-identity fields in the reader-facing
template, machine-checkable human naming confirmation, and the controlled
promotion boundary from a Study-owned clean candidate to the Framework-owned
`Github/<repository-name>/` worktree. The Study remains authoritative; there
is no whole-Study copy, bidirectional sync, repository creation, or GitHub
action.

## v1.18.0 (Study status and paper repository governance source)

This source is derived from immutable public v1.16.0. It absorbs the accepted
but unpublished v1.17 Study-status candidate as `GRW-CAP-250-01`: a blank
status snapshot, 11-stage catalogue, structural schema, explicit caller-named
read-only validator, and synthetic fixtures.

It adds `GRW-CAP-260-01`: a generic paper repository standard, four release
profiles, blank reader-facing and release-governance templates, two structural
schemas, a collision-refusing file-only allowlist builder, a read-only
candidate validator, and synthetic tests. The package does not discover a
Study, determine status, read restricted data, decide scope or rights, create
a repository, run Git/GitHub actions, publish, archive, or grant release
authority. The unpublished v1.17 candidate has no separate public identity.

## v1.16.0 (manuscript-style-profile source)

This source is derived from immutable public v1.15.0. It adds
`GRW-CAP-240-01`: a generic record for a named manuscript style profile,
reporting-guidance status, target-journal requirement status, declared
precedence, conflicts, and source-boundary limits. It provides a blank JSON
interchange template, a Draft 2020-12 schema, an explicit caller-named
read-only validator, and source-free synthetic fixtures.

It does not include an AMA Manual or another proprietary source, select or
retrieve a profile, discover or read a Study, follow references, determine a
reporting guideline, verify journal currentness, rewrite manuscript facts,
resolve a conflict, or make a scientific, governance, submission, release, or
installation decision. A private implementation may supply an AMA-derived
profile only under its separate source-access and currentness controls.

## v1.15.0 (joint-review-profile and dependency-order source)

This source is derived from immutable public v1.14.0. It adds
`GRW-CAP-230-01`: one generic default review profile for observational
empirical original research, a specialist-profile placeholder, blank plan
templates, a structural schema, an explicit caller-named read-only validator,
and source-free synthetic fixtures.

The plan records declared package order, Results work-unit assembly state, and
reopen metadata only. It does not select a profile, discover or read a Study,
follow references, assess review completeness, accept or reopen a package,
rerun work, verify a human decision, or make a scientific, governance,
submission, release, or installation decision.

## v1.14.0 (manuscript work-sequence guidance source)

This source is derived from immutable public v1.13.0. It extends the existing
`GRW-CAP-150-01` guidance without a new capability identifier, schema,
template, validator, dependency, Framework contract, or Skill bridge. It
states a generic Results-first drafting and review order: complete the Results
evidence surface and its nested review cycle, then work through Methods,
Discussion/Conclusion, Introduction, Abstract/Summary, and submission-facing
material.

The source does not write a manuscript, read a project, make a result
authoritative, decide a scientific claim, verify an external requirement,
create a package, submit material, or install itself. The work sequence may be
adapted for an explicitly documented article-type or journal-format exception;
the evidence and human-decision boundaries remain unchanged.

## v1.13.0 (future-Study lifecycle-decision clarification source)

This source is derived from immutable public v1.12.0. It retains
`GRW-CAP-180-01` without a new capability identifier, schema, template,
validator, dependency, Framework contract, or Skill bridge. It clarifies that
Stage 5 forms a candidate protocol and governance readiness, while Stage 6
begins with a bounded decision-critical check. The accountable human then
chooses `go`, `go_with_conditions`, `reframe`, or `stop`; only a continuing
decision permits protocol lock, analysis-state declaration, an appropriate
freeze, and formal analysis.

The clarification does not authorize a real-material probe, protocol, ethics
or access decision, analysis, result, submission, release, or installation.
`go_with_conditions` requires its named conditions to be resolved before its
specified later gate, and no outcome makes a result authoritative by itself.

## v1.12.0 (managed reading knowledge-service consumer source)

This source is derived from immutable public v1.11.0. It adds
`GRW-CAP-220-01`: generic routing, an empty metadata-handoff template, and
source-free validation for an optional `scholarly-reading-knowledge` service.
The Framework provides the generic opt-in service boundary and the separate
reading Skill owns configuration, source authorization, retention, and any
manager interaction. This System only consumes a caller-supplied,
accountable-human-approved metadata handoff for one named existing Study.

The consumer does not discover a service or Study, inspect a manager, open or
transfer a paper/PDF/dossier/card, synchronize a manager, create a handoff,
infer relevance, or make a source-support, governance, design, result, or
release claim. It adds no data access, research execution, RAG, automatic
loading, network action, manager action, agent runtime, or installed-runtime
claim.

## v1.11.0 (explicit paper-reading boundary and optional-Skill bridge source)

This source is derived from immutable public v1.10.0. It adds
`GRW-CAP-210-01`: generic text that prevents an explicit request to read,
understand, annotate, discuss, or critically appraise a specified scholarly
paper from being misclassified as a possible new Study. It may identify the
separately maintained `research-paper-reading` Skill as an optional route only
after the user explicitly chooses paper reading.

The bridge does not discover or invoke a Skill, read, download, copy, or retain
a source; inspect a manager or a workspace; create a dossier, knowledge card,
experience record, or Framework knowledge service; infer a retention choice;
or make a research, governance, or release decision. It adds no Framework
behavior, data access, execution, credential handling, network action, agent
runtime, or installed-runtime claim.

## v1.10.0 (explicit research-ethics-preparation bridge source)

This source is derived from immutable public v1.9.2. It adds
`GRW-CAP-200-01`: a generic, explicit, metadata-only route from a
human-confirmed future-Study lifecycle to a user-named compatible
ethics-preparation module.

The route requires an exact Study root, material mode, and caller-permitted
protocol/compliance inputs. It does not discover a module or Study, invoke a
Skill automatically, read a real project, infer ethics/access/registration,
create an application, submit/upload, or advance a governance gate. The first
compatible module is limited to China Mainland, researcher-initiated
observational research. Causal/treatment-effect, prospective,
researcher-assigned, randomized, interventional, product, device, IVD, and
non-China routes remain outside this bridge and require their existing
specialist or future Charter routes.

It adds no Framework behavior, data access, execution, credential handling,
network action, public intake, agent runtime, or installed-runtime claim.

## v1.9.2 (System-entry and route-code maintenance source)

This maintenance source is derived from immutable public v1.9.1 and retains
`GRW-CAP-190-01` without adding a capability. It strengthens the public
System-entry metadata for ordinary-language possible-new-Study requests and
requires the first substantive navigator response to begin with the literal
form `Route: <recommendation-code>`.

It preserves the human-confirmable route, including its stop before methods,
lifecycle guidance, external sources, citations, links, data-access
suggestions, or project creation. It does not guarantee host-level System
selection, add a schema, validator, dependency, bootstrap behavior, Framework
change, data access, network action, agent runtime, or installed-runtime
claim.

## v1.9.1 (new-Study navigation stop-boundary maintenance source)

This maintenance source is derived from immutable public v1.9.0 and retains
`GRW-CAP-190-01` without adding a capability. It makes the possible-new-Study
navigator the first substantive response and requires a fixed,
human-confirmable recommendation before methods, lifecycle guidance, external
sources, citations, links, data-access suggestions, or project creation.

For causal or treatment-effect wording, the navigator names the separate
causal-design or target-trial-emulation review and stops. For prospective,
researcher-assigned, or randomized wording, it names the specialist trial route
and stops. It adds no schema, validator, dependency, bootstrap behavior,
Framework change, data access, network action, agent runtime, or
installed-runtime claim.

## v1.9.0 (new-Study navigation source scope)

This versioned source is derived from immutable public v1.8.0. It adds
`GRW-CAP-190-01`: generic navigation for natural-language possible-new-Study
intent and a visible, human-confirmable route recommendation. The four outcomes
are a primary v1.8 lifecycle candidate, lifecycle with specialist review,
specialist module required, or insufficient information.

The navigator identifies visible facts, material unknowns, and route-limiting
risks. It does not create a Study, determine a scientific design or governance
fact, read real material, access data, run a feasibility probe or analysis,
select a reporting standard, or replace accountable-human confirmation. It
adds no schema, validator, dependency, bootstrap behavior, Framework change,
agent runtime, network action, or installed-runtime claim.

## v1.8.0 (future-Study lifecycle source scope)

This versioned source is derived from immutable public v1.7.0. It adds
`GRW-CAP-180-01`: a generic eleven-stage future-Study lifecycle guide, three
blank metadata record contracts, a v2 execution-contract reference profile, an
explicit caller-supplied read-only validator, and synthetic tests. It keeps
design/classification, governance readiness, analysis-state/freeze, and
execution-contract metadata separate.

The generic guide is initially scoped to existing individual-level
observational research, especially retrospective cohort work, addressing
descriptive, association, prognostic, clinical-prediction, or diagnostic
questions. Causal/treatment-effect questions require a separate design or
target-trial-emulation route. The materials do not validate any real Study,
ethics/access/registration fact, scientific design, analysis, result,
submission, or publication decision. They add no bootstrap executor, data
action, network action, agent runtime, Framework change, or installed-runtime
claim.

## v1.7.0 (public collaboration-guidance derivative source scope)

This versioned source is derived from immutable public v1.6.0. It adds
`GRW-CAP-170-01`: two generic System-owned collaboration-guidance documents,
three public navigation topics, and three selectively readable public
experience cards. The new cards have no KGE predecessor; the original
38-card KGE-derived library remains intact under `GRW-CAP-160-01`.

The guidance covers substantive reader-facing delivery before a supporting
material reference, visible plan state and controlled plan changes, and
governed task initiation. It is generic guidance only. It does not disclose
private sources, decisions, mappings, paths, receipts, projects, Studies, or
unpublished material; establish current external requirements or approval;
grant access; automatically load or recommend material; execute a task; or
create delegation, agent-runtime, Framework, release, or runtime-installation
capabilities. Exact candidate, CI, protected-main, annotated tag, matching
GitHub Release, and local adoption remain separate evidence classes.

## v1.6.0 (public-safe shared-experience derivative source scope)

This versioned source is derived from immutable public v1.5.2. It adds
`GRW-CAP-160-01`: one read-only public vocabulary, catalogue, and exactly 38
generic experience cards. Each card has one public primary topic, optional
public secondary topics, a public KGE backward reference, generic experience,
recommended behavior, and a stop boundary. The new library supersedes the
public KGE entrypoint while retaining the older Releases as historical source
scope.

The public package uses only already-public KGE text. It does not read or
publish private Shared sources, Study-local material, private vocabulary terms,
source identifiers, local paths, hashes, receipts, mapping decisions, or human
decision records. It is not a private archive, source library, RAG capability,
current-source checker, approval mechanism, promotion mechanism, or automatic
recommendation service. Cards are installed only with an explicit selected
System version and are not automatically loaded in full, synchronized, or
updated.

This source adds a read-only structural validator and synthetic positive and
negative fixtures. It adds no data action, external service action, public
intake, automatic tagging, real mapping, promotion, helper, agent runtime,
release, or installed-runtime claim. Exact candidate, CI, protected-main,
annotated tag, matching GitHub Release, and local adoption remain separate
evidence classes.

## v1.5.2 (exact Framework v0.2.0 compatibility-maintenance source scope)

This maintenance source is derived from immutable public v1.5.0. It retains
`GRW-CAP-150-01` unchanged and updates only the framework-integrated contract
to the exact released Workspace Framework `v0.2.0` tag and commit
`69c76f84a5b0913b26c17ea48f152dbc50b4bec6`. Its integration test must prove
that an empty `framework_integrated` workspace can register this System without
creating a `Papers/` root. It adds no new capability, interface, helper,
schema, validator, dependency, material access, sharing mechanism, external
action, publication action, or installed-runtime claim.

The exact source tree, candidate commit, three-platform CI, protected-main
merge, annotated tag, matching GitHub Release, and local adoption remain
separate evidence classes. This roadmap does not state that v1.5.2 is released
or installed.

## v1.5.0 (manuscript-operation and research-program-boundary guidance source scope)

This versioned source is derived from immutable public v1.4.0. It adds
`GRW-CAP-150-01`: two generic, optional, human-review-only guidance documents
for manuscript operations and explicitly bounded relationships among research
work units.

The manuscript guidance makes requirement uncertainty, section/display/
paragraph boundaries, claim/evidence/citation visibility, revision traceability,
declaration and AI-use fact limits, and required human review visible. The
boundary guidance keeps research work units isolated by default, requires human
review before grouping or sharing stable material, and permits only narrow,
explicit references. Neither document accesses material, grants permission,
determines authorship, verifies external requirements, makes a result
authoritative, or authorizes submission.

This source adds no schema, validator, helper, agent, dependency, data action,
external service action, sharing mechanism, writer, submission service, public
intake, Release, or installed-runtime claim. A selected public version remains
available only when its exact annotated tag and matching GitHub Release resolve
to the selected source commit.

## v1.4.0 (controlled experience-descriptor profiles versioned source scope)

This versioned source is derived from immutable public v1.3.0. It adds
`GRW-CAP-140-02`: a generic controlled descriptor-catalogue schema, blank
catalogue/decision/index templates, a caller-named read-only validator,
synthetic positive and negative fixtures, and guidance for five retrieval
facets: domain, record kind, task trigger, target object, and scope.

It keeps this retrieval-context layer separate from `GRW-CAP-140-01` final
historical-review dispositions and optional exact topic links. It does not
publish any real descriptor values, source identifiers, inventory, decisions,
index entries, mappings, paths, hashes, or local history. It cannot read a
source body or pointer, infer labels, create a human decision, establish
currentness, evidence, approval, maturity, reuse, promotion, ownership,
access, authority, a Release, or an installed runtime.

## v1.3.0 (proportionate historical-experience-review versioned source scope)

This versioned source is derived from immutable public v1.2.1. It adds
`GRW-CAP-140-01`: a generic metadata-only L1 decision register, blank template,
caller-named read-only validation, synthetic positive and negative fixtures,
and an optional v2 reference-index link to a named final `mapped` decision.

The register represents `mapped`, `not_mapped`, `deferred`, or `blocked` for
one source at a time. A named L1 batch has a maximum of twenty decisions, but
this is not bulk approval: each source still requires its own accountable-human
decision. The contract never opens source bodies, pointers, locators, paths,
hashes, or hidden inventory; it cannot infer terms, create a real mapping,
prove currentness or authority, promote/integrate an experience, accept an
external contribution, or make a Release or runtime claim.

## v1.2.1 (release-narrative maintenance source)

This maintenance source corrects current-facing release narration after the
published v1.2.0 controlled experience-vocabulary baseline. It adds no
capability, schema, validator, dependency, helper, Framework behavior, data
action, source action, mapping, promotion, runtime behavior, or public intake.
The v1.2.0 Release body is retained as immutable historical evidence and is not
rewritten. A selected v1.2.1 public checkout must still be verified through its
own exact annotated tag and matching GitHub Release.

## v1.2.0 (controlled experience-vocabulary and reference-index versioned source scope)

This versioned source scope is derived from the immutable v1.1.0 public source. It
adds `GRW-CAP-120-01`: generic schemas and blank templates for a controlled
experience vocabulary, bounded source inventory, represented accountable-human
mapping decision, and reference index. It also adds explicit caller-named,
read-only structural validators and synthetic positive and negative tests.

The structures keep terminology, source identity, human decision
representation, and retrieval links separate. A valid term, source descriptor,
decision record, or index entry does not establish source truth, human identity
or authority, access, maturity, reuse, promotion, rule integration, a Release,
or an installed runtime. The validators do not open source pointers, discover
files, infer terms, create mappings, write records, or contact external
services. This source is not a tag, GitHub Release, or installed runtime;
verify a selected public version only through the exact-tag-and-matching-Release
rule.

## v1.1.0 (future-Study execution and reproducibility source scope)

This versioned source is derived from the immutable v1.0.0 public source. It
adds `GRW-CAP-111-01`: five generic metadata-only records and schemas for an
execution contract, formal run, result manifest, result-authority pointer, and
analysis-run QA record. It also extends the existing controlled empty-workspace
bootstrap with reviewed empty child directories and two non-authoritative
template records.

It does not execute research, read or copy data, install or change
dependencies, create a generic writer, infer approval, make a result
authoritative, or replace project-specific controls. This source is not a tag,
GitHub Release, or installed runtime; verify any selected public version only
through the exact-tag-and-matching-Release rule.

## v1.0.0 (frozen public-interface source)

This source freezes the bounded public contract established through v0.13.0.
It adds a machine-readable V1 Public Interface Manifest and V1 Capability
Verification Map alongside the evolved Support Scope Matrix. Together they
make public interfaces, effect boundaries, module posture, evidence
requirements, exclusions, and refusal behavior reviewable without treating a
directory, green test, or historical record as an operational authority.

The frozen contract adds no research-operation interface, data handler, source
corpus, retrieval service, RAG system, agent runtime, coordinator, delegated
authority, generic writer, installer, migration executor, recovery executor,
project workflow executor, automatic release, or local-runtime replacement.
It does not prove external requirements, scientific truth, data access,
compliance, human approval, hosted Release, or installed runtime identity.

The released v0.13.0 tag remains the historical pre-V1 support-scope closure
baseline. A selected v1.0.0 source becomes publicly available only when its
exact annotated tag and matching GitHub Release resolve to the reviewed commit.

## v0.12.0 (synthetic integration-assurance maintenance source)

This source adds no new public capability interface. It adds a synthetic-only
integration scenario and regression evidence that composes the existing empty
bootstrap, metadata-only provenance, workflow/evidence, lesson-promotion, and
blank manuscript-governance surfaces with a test-owned temporary
update/rollback simulation.

The scenario does not access real data, manuscripts, external sources, URLs,
credentials, or projects. It does not prove truth, access, compliance, human
authority, Release readiness, or a real local installation/update/rollback.
It does not add a schema, validator, dependency, helper, agent, runtime, or
new capability-ledger identifier.

## v0.11.0 (manuscript-governance and public-experience source)

This source adds five generic blank templates for manuscript assembly and
claim/display review, reviewer-response and revision trace, declaration and
AI-use fact boundaries, submission-route/package provenance, and a
decision-ready human-review packet. It also adds exactly 38 generic public
knowledge-governance experience entries: 14 adapted public experience rules
and 24 redacted historical experience notes.

It does not read, retain, or publish real manuscripts, reviewer or editorial
correspondence, declarations, submission packages, project material, source
payloads, extracted or transformed source content, local records, or private
approval evidence. The experience collection is not a public Knowledge
package, source library, registry, index, retrieval service, RAG capability,
current-source checker, access grant, or production-readiness claim. Current
external requirements and all consequential decisions remain human-controlled,
task-specific inputs.

## v0.10.2 (human-mediated experience-curation maintenance source)

This maintenance source corrects the future experience-sharing direction only.
It adds no capability, schema, validator, dependency, receiving endpoint, or
automation. Any future user contribution must be explicitly consented and sent
through a human-specified channel to Chenhaoran. Chenhaoran must manually
screen rights and sensitivity, curate any derivative, and separately approve a
public-safe publication. This source creates no user-facing intake, repository
access path, upload/download helper, automatic de-identification, automatic
review, automatic promotion, or external-contributor service.

## v0.10.1 (self-controlled synthetic experience-exchange pilot)

This source adds one generic private-pilot receipt contract and one explicit
read-only validator. It checks only one caller-named receipt, its named v0.10
package manifest, and the five records declared by that manifest. The receipt
represents a synthetic pre-transfer approval reference, structural maintainer
receipt, exact retrieval revision, and correction/future-use relationship.

It does not create a public or external-contributor intake, transfer real
content, verify consent/rights/identity/device, prove a real Computer B,
perform a network action, accept/promote a package, or execute correction,
withdrawal, deletion, or recall. A same-host clean clone is only a
clean-environment simulation. At this historical v0.10.1 scope, further
experience-sharing governance was deferred to a later charter.

## v0.10.0 (voluntary metadata-only experience package)

This release source adds one finite metadata-only experience-package contract.
It contains a root manifest, five generic records, blank templates, synthetic
fixtures, and one explicit read-only validator. It may structurally read the
manifest and exactly its five named records; it does not enumerate a directory
or inspect an unlisted attachment.

It does not create an intake, transfer a real contribution, process real
content, identify a person, verify consent/rights, accept/promote/publicize a
package, or execute correction/withdrawal. Same-host clean-environment receipt
is synthetic local assurance, not Computer B or cross-device validation. A
future v0.10.1-or-later Charter would be required for those deferred actions.

## v0.9.0 (integrity-audit source)

This source adds three bounded record/control capabilities: a finite
metadata-only integrity-audit bundle, correction/reassessment linkage, and
operational-integrity preflight records. It provides one explicit read-only
validator that reads a named bundle and the bundled schema, then writes a
bounded structural result only to standard output.

It does not contact a host, run Git, inspect a worktree, receipt, runtime,
data payload, project directory, or external service. It cannot establish
truth, human identity or authorization, hosted Release state, tamper-proof
history, access, compliance, Gate/submission readiness, or an AI approval. It
does not execute recovery, delete a worktree, alter a receipt, add a generic
writer, or add an agent runtime. Like every source revision, it is not itself a
hosted Release or installation target; verify a selected version through its
exact annotated tag and matching GitHub Release.

## v0.7.1 (release-state and control-hardening maintenance source)

This maintenance source corrects current roadmap and navigation records after
the immutable v0.7.0 publication. It makes the future roadmap begin after
v0.7, adds regression controls against listing v0.7 as an uncompleted future
candidate, aligns active source metadata with the retained historical v0.7.0
capability scope, hardens supplied-root indirection refusal, and adds a
backward-compatible schema `1.1.0` correction-review representation that is
explicitly rejected when declared as schema `1.0.0`.

It does not add a new `GRW-CAP-070-01` capability category, data-content
handling, external access, new dependency, write helper, role card, agent
runtime, or local installation behavior. It strengthens the existing
metadata-only validator contract and keeps schema `1.0.0` readable. Like every
source revision, it is not itself a hosted Release or installation target;
verify a selected version through its exact annotated tag and matching GitHub
Release.

## v0.8.1 (dependency and lifecycle maintenance source)

This maintenance source retains the v0.8.0 bounded capability scope without
adding a capability, dependency version, validator behavior, schema, template,
profile, framework contract, helper, role, agent runtime, data action, network
action, or CI architecture.

It corrects direct-dependency wording, separates current source guidance from
historical v0.8.0 pre-C4 records, and clarifies that framework-integrated
installation compares the selected Release's declared `system_version` rather
than requiring literal equality with its Git tag. It still requires an exact
annotated tag and matching GitHub Release for any selected public version.

The v0.8.1 candidate records are planning and source-review material only.
They do not establish a candidate commit, hosted test result, tag, GitHub
Release, installation target, or runtime identity.

## v0.8.0 (historical pre-C4 portability, role-contract, and helper-admission source)

This historical pre-C4 source record added three release-scope-admitted records: evidence for the existing public
`standalone` and `framework_integrated` profiles; two non-runnable role
contracts for structural record review and boundary auditing; and a bounded
admission record for the existing empty-workspace bootstrap helper.

The source adds no coordinator, external-evidence retrieval role, agent
runtime, delegation, multi-agent orchestration, generic writer, new helper,
data-content action, network action, or automatic Release/runtime update. A
role contract is not M53 authorization, helper admission, per-run confirmation,
data/share authority, or an AI approval. Scope admission does not establish
public availability until an exact tag, matching GitHub Release, and C4
evidence exist.

The corresponding pre-C4 release gate, evidence, rights review, dependency and
workflow review, release-control record, and release-notes source are retained
under `system/11_distribution_installation_and_release/` as historical
snapshots. They record the review, scope admission, and later C4 decision at
that point; they do not override selected-version tag/Release verification or
create an installation claim.

## v0.7.0 (historical human-reviewed lesson-promotion release source)

The v0.7 release source defines one metadata-only capability,
`GRW-CAP-070-01`: a human-reviewed lesson-promotion control bundle with five
record types, a blank template, synthetic fixtures, and an explicitly invoked
read-only structural validator. It makes an observation, candidate, represented
human decision, integration verification, and correction/withdrawal/
supersession event distinguishable.

The release source does not access project material, follow references, prove a
human identity or authority, automatically promote or integrate a lesson,
modify a target rule, or decide scientific, compliance, Gate, submission, or
release status. Capability admission is not public availability; only
exact-tag-and-matching-Release verification can establish public availability
for a selected version.

## v0.6.1 (release-state maintenance source)

This maintenance source removes the prior dynamic assertion that `v0.5.1` was
the current published patch. It adds a source-level regression control against
reintroducing a current/latest public-version assertion in current-facing
documentation.

It does not alter `GRW-CAP-060-01`, the six-record Workflow And Evidence
Control Bundle, its validator, schemas, templates, dependency, data boundary,
permissions, CI architecture, or local-runtime installation behavior.

## v0.5.1 (published release-state maintenance)

This maintenance revision corrects current-facing release-state wording after
the immutable `v0.5.0` publication. It does not alter the provenance-register
set validator, schemas, dependency, data boundary, permissions, or CI
architecture. A selected version is an installation target only after its own
exact annotated tag and matching GitHub Release are externally verified.

## v0.6.0 (workflow/evidence-control release source)

The v0.6 release source defines one metadata-only capability,
`GRW-CAP-060-01`: an opt-in six-record Workflow And Evidence Control Bundle,
optional canonical JSON baseline comparison, blank templates, synthetic
fixtures, and an explicitly invoked read-only structural validator.

It records declared assertions, evidence references, relationships, scoped
verification, human decision records, and revision/downstream-impact states.
It does not read data or source content, open URLs, establish semantic source
support, verify a human identity or actual authorization, prevent a process
with equivalent write authority from changing both a bundle and baseline, or
make a scientific, compliance, Gate, submission, or release decision.

The capability is verified and accountable-human admitted for the named v0.6.0
release scope. Its source admission does not establish public availability or
an installation target. The exact annotated tag and matching GitHub Release
remain the sole live public-availability evidence for a selected version.

## v0.5.0 (published metadata-only provenance register set)

This published baseline contains one accountable-human-admitted capability,
`GRW-CAP-050-01`: a bounded register index for v0.4-compatible metadata
records and an explicitly invoked read-only structural validator. It checks
only the supplied index and listed metadata JSON entries for schema shape,
safe paths, unique identities, and reciprocal declared lineage relationships.

The capability does not read data content, locate a source, resolve a URL,
contact a service, use credentials, calculate a data hash, infer permission,
or decide provenance truth, access, ethics, consent, DUA, privacy, legal,
clinical, scientific, Gate, submission, or release status. It requires the
fixed direct dependency `jsonschema==4.26.0` only for JSON Schema validation.

`GRW-CAP-050-01` is verified and admitted for the published v0.5.0 scope. Its
capability record is not an installed-runtime claim. The v0.5.0 tag and
matching GitHub Release must still be verified at the time of any installation;
future maintenance releases require their own exact-commit review, CI, C4,
immutable tag/Release, and post-release verification.

The immutable v0.5.0 Release retains some pre-C4 static wording. This v0.5.1
maintenance revision records that limitation and corrects the current-source
guidance without modifying the historical tag.

## Planned After v0.11 (not current capability)

- `v0.5.x`: corrective or compatibility maintenance only for the released
  v0.5.0 contract.
- `v0.8.x`: continue only reviewed maintenance of the bounded v0.8 profile,
  role-contract, and helper-admission contract; no delegated authority or
  multi-agent runtime.
- `v0.10.0`: voluntary metadata-only experience-package release source; no
  intake,
  upload, real-content handling, Computer B validation, automatic review/
  promotion, or withdrawal executor.
- `v0.10.1`: self-controlled private synthetic exchange-pilot protocol; no
  public intake, external contributor, real content, or independent Computer B
  claim.
- `v0.10.2`: maintenance-only clarification of a future human-mediated route:
  explicitly consented minimal candidates may later be sent through a
  human-specified channel to Chenhaoran for manual screening, curation, and
  separate approval of any public-safe derivative. No user-facing intake,
  repository access, upload/download helper, automatic de-identification,
  automatic review, automatic promotion, or hidden telemetry is provided.
- `v0.12.0`: no-new-interface synthetic integration assurance across existing
  bounded modules; it does not establish a real installation or new capability.
- `v0.13.x+`: post-v0.13.0 stabilization only. Any correction requires current
  evidence and review; new operational capability needs a separate scope.
  `v1.0.0` remains a later evidence-and-stability threshold, not an automatic
  feature deadline.

## v0.4.0 (published governance-and-records baseline)

`v0.4.0` introduced the R40 capability truth ledger, release-state boundary,
bounded-autonomy authorization record, metadata-only single-entry provenance
register, release-control record contract, and synthetic assurance route. It
explicitly excludes named specialist role cards and agent runtime.

The release's capability admission, gate, evidence, rights review, and release
notes remain historical snapshots under
`system/11_distribution_installation_and_release/`. They explain the v0.4.0
decision but do not override the current exact-tag and matching-Release
verification procedure.

At every point in the release lifecycle, determine a normal installation
target using the exact-tag and matching-Release verification procedure in
`system/11_distribution_installation_and_release/CURRENT_RELEASE_STATUS.md`.

## v0.3.2 (historical local release-state correction candidate)

This unpublished historical candidate:

- corrects current-facing documents that still describe published `v0.3.1` as
  release-gated or uninstalled;
- labels v0.3.1 candidate, gate, material-review, evidence, and release-note
  files as historical pre-release snapshots; and
- replaces tests that enforce stale candidate wording with tests that separate
  current installation guidance from preserved historical evidence.

It has no public tag or Release. Its release-state correction work is retained
as an input to the v0.4.0 release source, not as the current source identity
or installation target.

## v0.3.1 (released 2026-07-16)

This patch does not add workflow capability. It:

- corrected v0.3.0 candidate wording that had remained in the source branch;
- validated the framework-integrated profile against the exact released
  Workspace Framework `v0.1.1` tag while retaining the `0.1.0` framework
  contract version; and
- added patch-release material-review, gate, evidence, and release-note
  records.

The pre-release records for this published version are retained as historical
snapshots. They are not the current release state or normal installation
guidance.

## v0.3.0 (released 2026-07-15)

This release establishes the module boundaries for a future complete generic
research-collaboration system while keeping `SKILL.md` as the small entry and
routing layer.

- maps all 13 public system modules: manifest and profiles; governance;
  workspace and bootstrap; workflows; evidence and knowledge; data and
  provenance; memory and learning; tools and integrations; agent contracts;
  schemas and templates; assurance; distribution; and synthetic examples;
- adds a system manifest and module-boundary records, plus synthetic
  cross-repository framework-integration validation against the exact released
  framework `v0.1.0` tag;
- retains `references/`, `assets/`, `scripts/`, and `tests/` as the active
  `v0.2.1` implementation surface;
- adds manual installation, update, rollback, public-material review,
  release-integrity policy, and release-evidence records; these records do not
  authorize a merge, tag, or release;
- adds no new specialist agent, knowledge corpus, execution authority, or
  claim of compatibility; and
- is a bounded system-foundation release, not evidence that a full public
  system already exists.

## v0.2.1 (released 2026-07-14)

Patch release:

- bound reviewed bootstrap plans to the selected root's filesystem identity;
- hardened Windows reparse-point refusal in the local and public bootstrap
  designs;
- added stable, distinct fallback workspace IDs for non-ASCII-only titles;
- added regression coverage for root replacement, Windows junctions, and
  non-ASCII titles;
- pinned CI actions to reviewed full commit SHAs and added a job timeout;
- corrected released-version wording in contributor guidance.

## v0.2.0 (released 2026-07-14)

Minor release:

- added an explicitly invoked controlled empty-workspace bootstrap helper;
- added generic workspace, initial-state, and receipt templates;
- retained no-write preview, matching human confirmation, no-overwrite, and
  no-data-copy boundaries;
- added read-only CI coverage on Windows, Ubuntu, and macOS with Python 3.11
  and 3.14;
- added no clinical decision-making, patient-data processing, scientific
  analysis, compliance certification, or autonomous release capability.

## v0.1.1 (released 2026-07-14)

Maintenance release:

- added public retrospective-learning guidance;
- added a blank project retrospective and lesson register;
- clarified retrospective routing and public/private boundaries;
- retained the human approval requirement for any lesson promotion;
- added no executable helper, real-project content, or new compatibility claim.

## v0.1.0 (released 2026-07-14)

Initial public release:

- thin routing skill;
- five focused references;
- one workspace marker and eight blank templates;
- README, contribution, security, license, and ignore-file governance;
- human-governed default and explicit stop boundaries;
- no executable helpers.

This release completed material-boundary review and clean-environment
validation. It is Codex-first and does not claim compatibility with every agent
or operating system.

## Long-Term Direction (Not Current Release Scope)

The package may evolve from a thin startup skill into a complete, installable
generic research-collaboration system. In that future design, `SKILL.md`
remains a small AI entry and routing layer while detailed generic modules live
in clearly separated rules, workflows, templates, scripts, agent contracts,
knowledge/source-pointer, example, and test areas.

This direction does not authorize copying a private research workspace into
the public repository. A public system may contain only independently
understandable, generic, rights-cleared, privacy-reviewed, and validated
materials. Real project data, unpublished artifacts, restricted materials,
credentials, project-local audit records, and private memory remain outside
the public package.

Future journal support will provide a controlled procedure for retrieving and
recording current official requirements. It will not treat bundled journal or
publisher instructions as permanently current facts.

The intended distribution model is:

- a generic public system for external users;
- separately authorized private lab distributions where needed; and
- isolated workspaces for real studies.

No release is entitled to claim this complete-system scope until its included
modules, supported runtimes, tests, and public/private boundary have been
separately reviewed and released.

## Planned Candidates

Completed planned candidates are recorded in their release sections above.
`REL-008` was completed by the released `v0.3.0` system-foundation release on
`2026-07-15`; its historical gate remains available for traceability only.

| ID | Candidate | Earliest review | Promotion conditions |
| --- | --- | --- | --- |
| REL-002 | Bounded wording, link, template-field, or installation corrections | v0.1.x | Reviewed defect or feedback, material review, regression check, and release note. |
| REL-004 | Optional structured-record helpers for mode, state, route, or source registration | v0.3.0+ review | Public data model, privacy and migration review, tests, and demonstrated user need. |
| REL-005 | Contributor issue forms and dependency or security automation | deferred | A maintainer-owned support process and safe disclosure route. |
| REL-006 | Code of conduct and citation metadata | deferred | Deliberate term selection and maintainable enforcement or credit process. |
| REL-007 | Broader compatibility statement or 1.0.0 | unscheduled | Repeated clean-install evidence, stable contract, controlled release history, and explicit maintainer decision. |

## Not Public Capability Candidates

- clinical decision support;
- patient-data processing;
- autonomous scientific analysis;
- final scientific conclusions;
- autonomous compliance approval;
- autonomous manuscript or submission release;
- bundled databases, papers, journal instructions, or third-party skills;
- real-project demonstrations or project-derived content.

Any reconsideration requires a separate scope, rights, privacy, and safety
decision. It is not an automatic roadmap promotion.
