# Governed Research Workflow

Governed Research Workflow is a thin, human-governed Research System for
starting and routing research and manuscript work. Its `SKILL.md` is the Codex
entry adapter to the System. The System helps an AI agent identify the task,
load only relevant workflow guidance, record unknowns, and stop before
consequential decisions.

Status: v1.23.0 source adds [optional startup guidance](references/invocation-setup.md)
(`GRW-CAP-280-01`). **Downloading does not configure automatic use.** First
verify discovery and try `$governed-research-workflow` explicitly. To request
ordinary-language routing, review the [template](assets/AGENTS.research.template.md)
for the intended project. A global change is optional and requires separate
consent. The read-only check verifies text, not invocation.

The v1.22.0 scope includes `GRW-CAP-270-01`, a
[clinical prediction overlay](references/clinical-prediction.md) for eligible
new and continuing observational work. After navigation the assistant uses
the relevant checks within ordinary stages, including multi-source and
dynamic warning tasks. Use the [review order](references/clinical-prediction-review.md)
only after explicit profile selection. This is not model training, an
independent scientific review, or authorization to act.

The exact compatible Workspace Framework remains v0.6.0 at commit
`9793445a00764c4465a6292a928f50d29a71731b`. This source does not invoke the
Framework placement audit, scan a workspace, read material, create a report,
or move, archive, delete, rename, or repair a Study root. It retains the
v1.21.1 convention for a new local Study root:
`Research<number>-<lowercase-hyphenated-slug>`. The root, `study_id`,
`study_title`, and Framework Research Program identifier remain distinct. The
source also incorporates the v1.20 Study-status reconciliation
candidate and extends the existing generic manuscript route with writing and
linked-review guidance. It adds no data access,
external action, writer, research executor, or authority transfer. It retains
the v1.19.1 runtime-packaging correction source, derived from immutable public
v1.19.0, which places the existing Research Program guidance in the
runtime-installed `references/` surface and points `SKILL.md` to it. v1.19.0 aligned the
existing human-reviewed Research Program boundary with the optional Framework
v0.5.0 instance-local Program index. It does not move Study roots, rename
Study-level `project_id` records, discover Studies, transfer authority, or add
automation. v1.18.1 clarified
how a short repository name is selected, where the full research identity
remains recorded, and when an accepted clean candidate may be promoted to the
Framework-owned `Github/` worktree. It adds no capability or automatic action.
v1.18.0 absorbed the
accepted but unpublished v1.17
Study-status candidate as `GRW-CAP-250-01` and adds `GRW-CAP-260-01` for paper
repository preparation. It retains `GRW-CAP-240-01`: a generic manuscript-style-profile record,
blank template, structural schema, explicit caller-named read-only validator,
and source-free synthetic fixtures. The record keeps a declared discipline
profile, reporting-guidance status, target-journal requirement status,
precedence, conflicts, and source-boundary limits visible. It contains no AMA
or other style-manual content and cannot select, retrieve, or verify a profile.
It retains `GRW-CAP-230-01`: one generic default review profile for
observational empirical original research, a specialist-profile placeholder,
blank plan templates, a structural schema, and a caller-named read-only
validator. It retains the existing `GRW-CAP-150-01` guidance to
complete and review the Results evidence surface first, then work through
Methods, Discussion/Conclusion, Introduction, Abstract/Summary, and
submission-facing material. This is a drafting and review order, not a
required final manuscript layout. It preserves the frozen v1.0.0 contract,
`GRW-CAP-150-01`, and the 38 historical KGE-derived cards under
`GRW-CAP-160-01`. It adds `GRW-CAP-170-01`: two generic collaboration-guidance
documents, three public topics, and three new public-safe experience cards
without fabricated KGE origins. The cards and guidance are selective retrieval
navigation only; they are not a private archive, source library, RAG corpus,
current-requirement checker, approval mechanism, promotion mechanism, or
automatic recommendation service. They contain no private source, identifier,
path, hash, receipt, decision, or mapping. The package does not automatically
load all cards, synchronize them, or update them. Its only maintained
framework-integrated claim is the exact Workspace Framework `v0.5.0`
contract, validated only against commit
`30ba0f4032a90723612b6d213bd54faa7cce5aee` under separately controlled
candidate and release evidence. It adds no research-operation executor, public
intake, direct external-contributor flow, upload/download helper, network
action, real-content handling, data access, source-body read, source discovery,
source library, RAG capability, automatic tagging, real mapping decision,
promotion, rule integration, coordinator, agent runtime, delegation,
multi-agent orchestration, generic writer, recovery executor, dependency, or
release decision. `GRW-CAP-180-01` adds generic lifecycle routing, blank
design/classification, governance-readiness, and analysis-state/freeze records,
a v2 execution-contract reference profile, a caller-supplied read-only
validator, and synthetic tests. These controls do not prove a design,
governance condition, freeze, approval, execution, result, or publication
state. `GRW-CAP-190-01` adds generic natural-language new-Study navigation and
a human-confirmable route recommendation. v1.9.2 strengthens the System-entry
metadata for ordinary-language possible-new-Study requests and requires the
first substantive route response to begin `Route: <recommendation-code>`.
`GRW-CAP-200-01` adds one optional, explicit, metadata-only bridge from a
human-confirmed future-Study lifecycle route to a user-named compatible
China-Mainland ethics-preparation module. The user must name the module, exact
Study root, material mode, and permitted protocol/compliance inputs. The bridge
does not discover a module or project, invoke a Skill automatically, infer a
governance fact, create an application, submit/upload, or advance a lifecycle
gate. A module manifest, generated draft, template, or structural check never
proves ethics approval, registration, access, institutional compliance, or
human authorization.
`GRW-CAP-210-01` adds a narrow public boundary: an explicit request to read or
understand a specified scholarly paper is not a possible new Study unless the
same request also clearly asks to start, plan, explore, or create one. It may
name `research-paper-reading` as an optional compatible Skill, but it does not
discover or invoke that Skill, read a paper, download or copy a PDF, inspect a
reference manager, create a reading record, configure a knowledge service, or
infer a retention choice. The separate reading Skill remains responsible for
its own source, retention, and configuration boundaries.
`GRW-CAP-220-01` adds an optional consumer boundary for the user-selected,
reading-Skill-owned `scholarly-reading-knowledge` service. A named existing
Study may receive only separately human-approved metadata such as a citation
key, persistent identifier, title, year, and opaque knowledge-record reference.
It cannot receive a PDF, source excerpt, local path, manager database, dossier
content, knowledge-card content, or an inferred scientific conclusion. The
System cannot discover or configure the service, create a handoff, or treat a
metadata handoff as authority or evidence.
`GRW-CAP-230-01` records only a human-selected review profile, declared review
package order, Results work-unit assembly state, and later reopen metadata. It
does not select a profile, discover or read a Study, follow a reference,
inspect a result or manuscript, assess review quality, accept a package, rerun
work, or establish a scientific, governance, submission, or release decision.
It retains `GRW-CAP-240-01` as an inspectable style-requirement boundary
only. A private implementation may identify an AMA-derived default, but the
public package neither provides nor verifies that material.
`GRW-CAP-250-01` provides a blank Study-status snapshot, an 11-stage catalogue,
a structural schema, and a caller-named read-only validator. It records only a
declared operating status, current stage, focus, next action or human decision,
and status conditions. It does not discover a Study, write status, make a
transition, prove a gate, or decide that work may proceed.
`GRW-CAP-260-01` provides a generic standard and blank templates for one
paper-associated repository, an explicit file-only allowlist builder that
refuses overwrite, and a read-only candidate validator. It separates the
private Study authority, local release record, clean candidate, repository
worktree, and frozen release. It does not inspect a private Study automatically,
decide rights or privacy, create a repository, commit, push, tag, publish,
archive, or approve a release. Automated validation is supporting evidence,
not proof of scientific correctness, privacy, rights, or human authorization.
It does not create a Study, decide a scientific design, infer governance,
access material, execute research, replace human confirmation, or guarantee
host-level automatic System selection. This versioned source tree does not itself prove the release
or installation identity of any selected version.
Verify a selected public version only when its exact annotated tag and matching
GitHub Release resolve to the selected source commit. Never install a mutable
branch.

For the live release-verification procedure and retained historical snapshots,
read
[`CURRENT_RELEASE_STATUS.md`](system/11_distribution_installation_and_release/CURRENT_RELEASE_STATUS.md).

The v0.8.0 release-preparation records are historical pre-C4 snapshots:
[`V0_8_RELEASE_GATE.md`](system/11_distribution_installation_and_release/V0_8_RELEASE_GATE.md),
[`V0_8_RELEASE_EVIDENCE.md`](system/11_distribution_installation_and_release/V0_8_RELEASE_EVIDENCE.md),
and
[`V0_8_RELEASE_CONTROL_CANDIDATE.json`](system/11_distribution_installation_and_release/V0_8_RELEASE_CONTROL_CANDIDATE.json).
They describe the evidence, release-scope admission, and later C4 decision
available at that time. They do not override the selected-version
exact-tag-and-matching-Release rule or create a current installation/runtime
claim.

## Capability Truth

This source tree contains a single machine-checkable capability ledger at
`system/00_manifest_and_profiles/capability_truth_ledger.json`. It remains
the authority for each capability's promise, non-promise, admission, and
claim status. The V1 capability verification map separately names the
full-regression evidence required for the frozen contract. Neither record is
an installed-runtime statement. Admission and local candidate verification
prove neither local installation, runtime identity, hosted Release, nor C4
authorization.

The package manifest identifies the historical frozen contract as v1.0.0. The V1 Support Scope
Matrix at `system/00_manifest_and_profiles/v1_support_scope_matrix.json` is
the sole machine-readable authority for module-level posture. The companion
`v1_public_interface_manifest.json` is the sole inventory of frozen public
interfaces. They complement, but do not replace, the ledger's individual-
capability authority. The historical v0.12 scenario remains synthetic
integration assurance and does not create a `GRW-CAP-120-*` record.
`GRW-CAP-060-01` remains verified for its named v0.6.0 public Release.
`GRW-CAP-070-01` remains a historical admitted v0.7.0 scope. The three v0.8
records remain verified and admitted for their named v0.8.0 scope. Neither
historical verification nor scope admission is an installation claim, hosted
Release claim, or C4 authorization. Public availability for any selected
version remains determined only by the exact-tag-and-matching-Release rule.

The v0.4 baseline includes the ledger, current-versus-historical release
boundary, bounded-autonomy authorization record, metadata-only provenance
register, release-control record contract, and synthetic assurance route. The
role-card and agent-runtime route remains explicitly excluded. The published
v0.5 baseline adds one metadata-only provenance register set with an explicit
read-only validator. Exact-final-commit evidence, C4 authorization, tagging,
and hosted-release verification remain separate for every future release; the
live release-verification rule, rather than this paragraph, decides whether a
selected version is released or installed.

The v1.1 candidate preserves a byte-identical `v1_capability_truth_ledger.json`
for frozen v1 tests. Its current ledger additionally records
`GRW-CAP-111-01`: generic future-Study execution, run, result-authority, and
QA records with a bounded empty-bootstrap extension. Those templates describe
controls; they do not execute research, authorize dependency changes, make a
result authoritative, or prove a human decision.

### Historical v1.1 Source-Scope Note

Status: v1.1.0 versioned source scope. This historical source-scope note does not itself prove the
release or installation identity. A current candidate or later release must be
established by its own exact commit, tag, hosted Release, and controlled
installation evidence.

The published v1.2.0 capability baseline adds `GRW-CAP-120-01`: generic metadata-only contracts for
controlled experience terms, bounded source identities, represented human
mapping decisions, and retrieval links. A vocabulary term, source identifier,
decision representation, or valid index entry never proves a source, verifies
a person, grants source access, decides maturity or reuse, promotes an
experience, or changes a rule. The validators read only JSON files named by the
caller and never resolve a source pointer or discover a workspace.

The v1.2.1 maintenance source retains that capability boundary unchanged and
only corrects current-facing release narration. A selected v1.2.1 checkout
still requires exact tag-and-matching-Release verification before it can be
treated as a public installation target.

The v1.3.0 versioned source adds only a generic, metadata-only proportionate
historical-experience review contract. A named L1 batch can contain at most
twenty final accountable-human decisions, but every source retains its own
decision. The four recordable outcomes are `mapped`, `not_mapped`, `deferred`,
and `blocked`; only `mapped` may support an optional retrieval-index link. This
does not establish truth, currentness, authority, permission, maturity, reuse,
promotion, or any change to a rule, template, checklist, or skill.

README, SKILL, and module documentation explain routes and boundaries. The
ledger is the single capability truth source when those summaries conflict.

For a release decision, this source also provides a synthetic
release-control record contract at
[`RELEASE_CONTROL.md`](system/11_distribution_installation_and_release/RELEASE_CONTROL.md).
It separates candidate-review acceptance from C4 authorization of an exact
commit/tag/Release and from post-release verification. It does not publish or
certify a release.

This source also has a synthetic cross-record assurance route at
[`V0_4_SYNTHETIC_ASSURANCE.md`](system/12_synthetic_examples/V0_4_SYNTHETIC_ASSURANCE.md).
It tests only empty templates and public package records; it cannot prove
runtime parity, a hosted release, or release readiness.

It is Codex-first. The `v0.1.0` baseline was validated with the current Codex
workflow on Windows, and `v0.1.1` additionally forward-tested its new
retrospective route in an isolated Windows Codex session. It makes no
compatibility claim for every agent, platform, or operating system.

## Scope

The skill supports process routing for:

- new studies and feasibility planning;
- existing-study continuation and legacy-project bridging;
- manuscript drafting and reviewer revisions;
- declarations and AI-use documentation;
- source and citation control;
- retrospective learning.

For a selected released version that admits `GRW-CAP-111-01`, it may also
provide generic future-Study execution and reproducibility record guidance.
The local v1.1 candidate does not itself establish that selected released
version or an installed runtime.

For a selected released version that admits `GRW-CAP-120-01`, it may provide
generic controlled-experience-vocabulary and reference-index structural review
only when the caller names every metadata JSON file that may be read. It stops
before source content, pointers, discovery, real mapping, vocabulary
administration, promotion, rule change, or an unknown boundary. The local v1.2
candidate does not itself establish that selected released version or an
installed runtime.

For a selected released version that admits `GRW-CAP-140-01`, it may provide
generic L1 historical-experience review structure only when the caller names
each metadata JSON input and asks for structural validation. It stops before
source content, pointers, discovery, term inference, an actual human decision,
mapping, promotion, rule change, or an unknown boundary. A valid register or
index link is a retrieval aid only, not an approval or evidence claim.

For a selected released version that admits `GRW-CAP-140-02`, it may
provide generic controlled descriptor-profile structural review only when the
caller names one vocabulary registry, descriptor catalogue,
descriptor-decision register, and descriptor index. It stops before source
inventory or body access, pointer resolution, discovery, label inference,
human-decision creation, promotion, rule change, or an unknown boundary. A
descriptor profile is retrieval context only; it is not evidence, currentness,
approval, maturity, reuse, ownership, access, or authority.

For a selected released version that admits `GRW-CAP-150-01`, it may provide
the optional [manuscript operational checklists](system/03_workflows/MANUSCRIPT_OPERATIONAL_CHECKLISTS.md)
or [research-program boundary guidance](system/03_workflows/RESEARCH_PROGRAM_BOUNDARY_AND_SHARED_MATERIALS_CONTROL.md)
only after the caller explicitly asks within an existing manuscript, revision,
declaration, submission, or bounded relationship-review task. The guidance
does not establish project facts, current external requirements, permissions,
authorship, compliance, result authority, access, or submission readiness.

It does not perform clinical decision-making, process patient data, certify
ethics or compliance, validate scientific results, make final conclusions, or
release or submit work. Specialist role cards, multi-agent orchestration,
delegated authority, hidden background work, and agent runtime remain
excluded. One Codex conversation remains the interaction model; it may use
different review perspectives without creating separate agents.

This v0.9.0 source retains two historical v0.8.0 non-runnable role contracts:
`record_validation_reviewer` and `audit_boundary_reviewer`. They are
documentation records for caller-supplied bounded review only, not separate AI
actors or permission grants. They cannot replace M53 authorization, helper
admission, per-run write confirmation, or data/share evidence. The release
source also records the existing bootstrap helper's bounded admission contract;
it does not add a generic writer or a new helper.

The Workspace Framework's Private Lab Extended category is a private
descriptive overlay, not a v0.8 public profile, portability promise, or
service-discovery fallback.

The published v0.5.0 baseline additionally provides only a metadata-only
provenance register-set index and explicit structural validator. It does not read real
data, source locators, URLs, or credentials; it does not infer access,
permission, compliance, provenance truth, or scientific suitability.

The admitted v0.6 release scope adds only a metadata-only workflow/evidence
control bundle, optional baseline comparison, and read-only structural
validation. It records declared relationships and revision impact; it does not
open sources, establish semantic support, prove a human authorization, prevent
a same-authority rewrite, or decide scientific, compliance, Gate, submission,
or release status.

The v0.7 release-source scope adds only a metadata-only lesson-promotion
control bundle:
bounded observations, lesson candidates, represented human decisions, separate
integration verification, and visible correction, withdrawal, or supersession
events. It cannot automatically promote a lesson, modify any target, read
project material, or prove a human identity, actual authority, or target
correctness.

The v0.7.1 maintenance source preserves that scope while requiring supplied
review roots to be physical absolute paths with no link or reparse-point
component. It permits only schema `1.1.0` correction records to distinguish a
later `confirm_correction` decision from the candidate's original lifecycle
decision. Historical schema `1.0.0` bundles remain readable but reject the
schema `1.1.0` correction form.

The v0.9.0 integrity-audit source adds only a finite caller-supplied,
metadata-only audit bundle, correction/reassessment linkage, and operational
preflight descriptions. Its explicit validator reads one named JSON bundle and
the bundled schema, and writes only a bounded structural result to standard
output. It does not inspect hosts, Git, worktrees, receipts, runtime state,
data content, project folders, or external services; it does not execute
recovery, decide a conflict, establish truth or authorization, or create a
Release claim.

The v0.10.0 release source adds one voluntary metadata-only experience-package
contract. Its explicit validator reads one named manifest and the five JSON
records named by that manifest. It never scans the package directory, accepts a
contribution, creates an intake, uploads content, verifies consent/rights,
promotes a rule, or executes correction/withdrawal. A structural pass is not
evidence of truth, safe content, rights, consent, human review, cross-device
transfer, or recall of earlier copies. See
[`references/voluntary-experience-package.md`](references/voluntary-experience-package.md).

The v0.10.1 source adds one self-controlled synthetic exchange-pilot receipt
contract and explicit read-only validator. It can structurally check a caller-
named receipt, its named v0.10 manifest, and the five records named by that
manifest. It does not create an intake, transfer material, verify a person or
device, or execute correction/withdrawal. A same-host clean clone is a
clean-environment simulation, not physical Computer B evidence. See
[`references/synthetic-experience-exchange-pilot.md`](references/synthetic-experience-exchange-pilot.md).

The v0.11 source adds five optional blank templates for manuscript assembly and
claim/display review, reviewer-response and revision trace, declaration and
AI-use fact boundaries, submission-route/package provenance, and a
decision-ready human-review packet. It also adds 38 generic public
knowledge-governance experiences. These materials are human review aids only:
they do not read or contain a real manuscript, reviewer correspondence,
declaration, submission package, source payload, or project record. The
experience collection is not a public Knowledge package, source library,
registry, index, retrieval service, RAG capability, current-source finding, or
access permission. Current external requirements remain task-specific inputs.

## Use

Ask the agent to use the skill when beginning or continuing a research task.
Provide a workspace path or explain that one does not yet exist. For
consequential new-study work, confirm the collaboration mode when asked.

The skill uses blank assets for an intake, collaboration-mode authorization,
feasibility brief, evidence register, claim register, reference audit,
submission route, project retrospective register, and public-boundary review.

## Package Structure

```text
SKILL.md                 # Stable AI entry and routing instructions
references/              # Active route guidance and bounded metadata controls
assets/                  # Blank output templates and bootstrap assets
scripts/                 # Explicitly invoked deterministic helpers
tests/                   # Safety and regression checks
agents/openai.yaml       # Codex-facing skill metadata
system/                  # Public 13-module architecture and release-source records
```

Read `system/INDEX.md` for the 13-module public-system map and
`SYSTEM_MANIFEST.yaml` for its declared profile. Current runtime behavior
remains the thin skill plus `references/`,
`assets/`, `scripts/`, and `tests/`. A module marked foundation is an intended
boundary, not a current capability.

## Release Status

`v0.2.1` hardens the controlled bootstrap path. A reviewed plan now binds the
selected workspace root's filesystem identity, so replacement of that root
invalidates confirmation. It also uses distinct stable fallback IDs for
non-ASCII-only titles, and CI dependencies are pinned to reviewed Action
commits.

`v0.1.1` adds a generic retrospective-learning reference and a blank
project-retrospective register. It contains only routing instructions,
references, and blank templates; it has no executable helpers.

`v0.2.0` adds an explicitly invoked
controlled empty-workspace bootstrap helper. It uses Python 3.11+ standard
library only, requires a no-write preview and matching human confirmation, and
creates only an empty generic workspace plus a receipt. It does not process
data, make research or compliance decisions, or run automatically when the
skill loads. It passed the repository CI matrix on Windows, Ubuntu, and macOS
with Python 3.11 and 3.14.

`v0.3.0` is the released bounded system-foundation baseline. Its exact
framework-integration evidence is against Workspace Framework `v0.1.0`.

`v0.3.1` is the published compatibility and release-governance maintenance
patch. It corrects earlier v0.3.0 candidate wording and validates the
framework-integrated profile against the exact released Workspace Framework
`v0.1.1` tag while retaining the `0.1.0` framework-contract version. Its
pre-release gate, material review, evidence, and release-note records are
retained as historical snapshots under
[`system/11_distribution_installation_and_release/`](system/11_distribution_installation_and_release/).

The historical local `v0.3.2` maintenance candidate separated current
installation guidance from retained historical snapshots. It was not published
and is retained as an input to the published `v0.4.0` release source; it is
not the current candidate identity or an installation target.

`v0.4.0` is the published governance-and-records release. It remains a
historical public baseline for this release source and is never modified in place.

`v0.5.0` is the published metadata-only Data And Provenance Register Set
baseline. Its historical preparation records are retained under
`system/11_distribution_installation_and_release/` and do not override the
exact-tag and matching-Release verification rule. `v0.5.1` corrects
release-state wording only; it does not change that capability contract.

`v0.5.1` is the published release-state-maintenance patch for the v0.5.0
capability contract. It is verified independently by its exact annotated tag
and matching GitHub Release; it is not evidence that this v0.6 release source,
a private source, or an installed runtime is current.

## Public Evolution Roadmap

This is a planning summary, not a promise or a statement that a future module
is already available. The accountable maintainer may split, defer, narrow, or
supersede a band through a reviewed revision.

- `v0.4.0`: published governance records and control foundations; no real-data
  handling, autonomous research, credentialed network activity, or agent
  runtime.
- `v0.5.0`: metadata-only provenance register set; no data-content handling,
  source-locator access, credentialed network activity, or permission/
  compliance decision.
- `v0.5.x`: only corrections or compatibility maintenance for the released
  `v0.5.0` contract.
- `v0.6.0`: reviewable workflow and evidence controls release source; public
  availability requires the exact-tag-and-matching-Release rule, and the
  system makes no scientific, compliance, journal, or submission decision.
- `v0.7.0`: historical human-reviewed retrospective learning and knowledge
  promotion scope; no automatic promotion of project observations.
- `v0.8.0`: historical pre-C4 source record for portable profile boundaries,
  bounded non-runnable role contracts, and controlled bootstrap-helper
  admission; no delegated authority, external-evidence retrieval role, generic
  writer, or multi-agent runtime. Scope admission is not a public-availability
  claim.
- `v0.8.1`: maintenance source for dependency wording, current-versus-historical
  lifecycle wording, and installation-version semantics; no capability or
  behavior change. A source tree is not a hosted Release or runtime claim.
- `v0.9.0`: finite metadata-only integrity-audit bundle, correction/
  reassessment linkage, and operational-preflight records; no hosted-state
  verification, perfect-truthfulness claim, AI final academic approval,
  recovery executor, or data/project access.
- `v0.10.0`: voluntary metadata-only experience-package release source; no
  intake, upload, real contribution handling, Computer B validation, automatic
  review/promotion, or withdrawal executor.
- `v0.10.1`: self-controlled private synthetic exchange-pilot protocol; no
  external contributor, public intake, real material, or independent Computer
  B claim.
- `v0.10.2`: maintenance-only clarification of the future experience-sharing
  direction. A future user may send an explicitly consented, minimal candidate
  through a human-specified channel to Chenhaoran; Chenhaoran must manually
  screen rights and sensitivity, curate any derivative, and separately approve
  any publication. This source does not create a user-facing intake, repository
  access path, upload/download helper, automatic de-identification, automatic
  review, or automatic promotion.
- `v0.11.0`: generic manuscript/revision/declaration/submission templates and
  a 38-entry adapted/redacted public experience collection; no real manuscript
  handling, automatic journal-policy claim, submission, Knowledge package,
  source library, retrieval, RAG, or source-content action.
- `v0.12.0`: no-new-interface synthetic integration assurance across existing
  bounded modules; no actual runtime installation, data/manuscript action, or
  capability admission.
- `v0.13.x+`: pre-v1 scope closure; no automatic feature expansion or public
  claim without a separately reviewed scope.
- `v1.0.0`: stable bounded public-system contract, only after its interface,
  evidence, support, and release conditions are met.
- `v1.2.0`: controlled experience-vocabulary and reference-index versioned
  source scope; generic metadata-only structure only, with no source-body action,
  automatic mapping, promotion, rule integration, public intake, or release
  identity claim.
- `v1.1+`: separately reviewed post-v1 expansion; this roadmap grants no
  future capability automatically.
- `v1.15.0`: generic joint-review profile, dependency-order plan, structural
  validation, and synthetic fixtures; no Study discovery, project-material
  access, review acceptance, result assessment, rerun, submission, or release
  decision.

The detailed private planning baseline is not part of this public package.
The public package will add only generic, rights-cleared, reviewed material
for a band that has separately passed its release gate.

## Boundaries

Do not place restricted data, patient-derived data, credentials, unpublished
manuscripts, real project records, copyrighted source files, or personal
information in this skill or its issue tracker.

See SECURITY.md for responsible disclosure expectations and CONTRIBUTING.md
for contribution boundaries.

## License

Apache-2.0. See [LICENSE](LICENSE).
