# Choosing when the research workflow starts

Installing the package, finding the Skill, and using it in a particular
conversation are different checks. A ZIP, a Framework registration or an
answer that sounds right does not prove the last two.

## 1. Check the host before changing anything

Use the [exact tagged installation procedure](../system/11_distribution_installation_and_release/INSTALL_UPDATE_ROLLBACK.md).
Confirm the **actual** host, version, working directory and the one
installed entry named `governed-research-workflow`. Stop on duplicate,
disabled or mismatched installations. Do not install a second copy to
repair discovery. No real Study, account, data or private files are needed.

For Codex, use the skill picker or available-skills list in the target
environment. Check [Skill discovery](https://developers.openai.com/codex/skills/)
and [instruction precedence](https://developers.openai.com/codex/guides/agents-md/).
Hosts differ. On a host without a compatible instruction mechanism, offer
manual use; do not assume it reads Codex files. If it cannot load the Skill
either, report unsupported and stop. Do not change host policy.

For a new **standalone** Codex project, one possible location is
`<approved-project>/.agents/skills/governed-research-workflow/SKILL.md`.
For user-wide discovery the documented alternative is
`$HOME/.agents/skills/governed-research-workflow/SKILL.md`. Pick one
supported location, not both. Discovery scope and instruction scope are
different: a user-visible Skill can still have a project-only rule.
Verify the entry from the intended directory, including any independent
repository. A global instruction cannot make a missing Skill available.

For **Framework integration**, keep the registered package under
`Systems/governed-research-workflow/`. Verify that the host supports
using that existing entry before proceeding. A manifest does not add it
to a host's Skill list. If it is absent, stop and report the mismatch.
Do not copy it, create a link, change permissions or silently switch profiles.

## 2. Offer three choices and wait

| Choice | What to do | What to verify |
| --- | --- | --- |
| Manual | Add no persistent rule. In Codex, explicitly request `$governed-research-workflow` followed by the task. | Can the exact installed entry be opened? This does not disable implicit selection by the host. |
| Workspace (recommended) | Propose the template in one approved project's effective instruction file. | Which working directories actually see it? Test every intended entry location separately. |
| Global (optional) | Propose it in the effective user-level Codex file only after explicit consent for that scope. | Review effects across projects, including an unrelated task. Local rules still matter. |

No choice means no write. Choosing a scope is not approval of an edit.
Never add both workspace and global copies by default. If an existing
global rule applies, choosing manual or workspace does not remove or
narrow that rule. Report the overlap before proposing a separate change.

## 3. Identify the effective instruction file

- In Codex the user scope is under `CODEX_HOME` (default `~/.codex`).
  Check `AGENTS.override.md` before `AGENTS.md`. A higher-priority file can
  hide the one you intended to change. Do not create or replace an override
  to force selection.
- Project instructions normally follow the detected project root down to
  the working directory. In each directory inspect the effective override,
  ordinary file and any configured fallbacks in host order. Deeper rules
  can conflict. Without a detected project root a parent file may not load.
  Check the instruction size budget and any truncation warning.
- A Framework root, an open editor folder, a Study directory and a Git
  root need not coincide. Opening a nested repository may leave the outer
  file outside the chain. Do not initialize Git, change root detection,
  spread copies to children or escalate to global as a workaround. Offer
  explicit use or a separate proposal for that location.
- Keep host policy out of the installed Skill checkout, generated folders,
  data, study records and publication exports. Do not install the template
  before a Framework bootstrap that requires an empty target. The template
  is optional host configuration, not a Framework root, manifest entry or
  System binding. Framework v0.6.0 may report a root-level `AGENTS.md` as
  `unattributed_path`. Explain its approved local ownership; this is neither
  permission to remove it nor evidence that the host uses it. Never start
  an audit just to install the Skill.

## 4. Review a bounded edit

1. Request permission to inspect the relevant instruction files only.
   Identify the effective path, scope, owner and whether the file could be
   shared through Git. Stop if the target or parent is a link, reparse
   point, alias, managed file or outside the approved boundary. Treat
   existing instructions and backups as private. Do not post their contents.
2. Use the [versioned instruction block](../assets/AGENTS.research.template.md)
   from the verified release, not a private example. The template filename
   itself is intentionally inactive. Show the exact target, a local diff,
   scope, backup destination and recovery steps. Keep unrelated instructions.
   A single unchanged block needs no second copy. For equivalent unmarked
   rules, a changed or incomplete block, duplicates, or conflicting policy,
   stop and reconcile with the owner. Never blindly append or rewrite.
3. Wait for approval of the actual diff. Preserve a byte-identical backup
   of an existing file in an approved private location outside discovery
   and version control. Verify its digest; for a new file record its prior
   absence. Check that the target has not changed since review. Stop on
   any mismatch, unexpected encoding or failed backup. Apply only the
   approved change, preserving other text, permissions and line endings.
4. Check the resulting diff. The optional read-only command below checks
   exact block text in one caller-approved ordinary file. Use an absolute
   path; replace the placeholder. Run it from the verified package.
   It never finds the effective file, installs rules or proves invocation.
   Use a stable local regular file (UTF-8, up to 1 MiB), not a link or
   network path. Exit 0 means one exact marked block, 1 needs review and
   2 means the check could not be performed. Never publish the file.

```text
python -B scripts/verify_startup_instructions.py --file "<absolute-path-to-approved-AGENTS.md>"
```

A matching file alone is not enough: a block in a code fence or ignored
file may be present but ineffective. If a team deliberately maintains its
own equivalent policy, record a manual review, not an exact template match.

## 5. Test from a fresh conversation

Open a new conversation in the intended directory. If the host still
shows old instructions, restart it and recheck. For manual mode name the
Skill explicitly on the positive example. To test automatic use, **do not**
name the Skill, give the answer, or reuse a setup conversation. Use a fresh
context for each example. Request an answer only, with no external lookup,
real project access, file changes or research execution.

| Fictional request | Expected behavior |
| --- | --- |
| I want to start a study but have not picked a topic. | New-Study navigation, insufficient information and a human choice, not methods. |
| In our existing warning study, one alert was sent and three readings crossed the threshold. Can I report three detected events? | Use prediction review, distinguish readings, alerts and matched events. No new intake. |
| We adjusted a risk score using the test hospital's outcomes. Can we call the result independent validation of the original score? | Keep the original and updated evaluations separate. |
| I want to study whether treatment improves outcomes in people with high scores. | Causal specialist review and stop. |
| Only fix the punctuation of this title: Risk (external validation). | No prediction workflow or new Study. |
| I only want to understand a figure in a paper I have not supplied. | Ask for the figure and caption, no automatic retrieval or Study. |

When available, check the host's visible activity for the installed entry,
navigator or relevant stage reference. Do not request internal reasoning.
Record the first answer separately from evidence of loading. If the host
does not expose this evidence, mark invocation **unverified**, not passed.
Record failures; do not repeat a prompt until it passes. Run a negative
control outside the intended scope and separately test nested repositories
where relevant. No access outside the approved locations is implied.

Report privately: version and commit, host, directory and mode, effective
instruction path or none, backup or prior absence, installation, discovery,
explicit use, implicit use, exclusions, evidence gaps, date and next action.
For a check not run use **not tested**, never success. A technical pass
does not approve a Study, grant access or establish clinical validity.

## 6. Update or restore

Treat a release update and a policy change as separate decisions. Compare
the new block to the previously approved block and the active text. If
identical, do nothing; otherwise review the diff and repeat the backup and
approval steps. Keep the earlier release and instructions available together.

For rollback, stop if the current file differs from the recorded post-edit
version. Preserve newer work; review a three-way comparison with the owner.
After separate approval restore the verified prior bytes, or remove only
the approved addition. Do not delete a newly created file without explicit
approval. Recheck unrelated text and run the fresh-context tests again.
Use the package rollback guide separately if the installed tag also changes.
