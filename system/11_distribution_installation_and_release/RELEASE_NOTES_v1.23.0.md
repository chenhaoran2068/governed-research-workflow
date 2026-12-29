# Governed Research Workflow v1.23.0

## What changes

- Choose explicit use, a reviewed project instruction (recommended for one project), or separately approved user-wide instructions. Downloading alone does not enable automatic routing.
- Follow `references/invocation-setup.md` to check discovery, nested repositories, overrides, existing rules, backups and rollback. The optional `assets/AGENTS.research.template.md` is inert. Never overwrite an existing instruction file.
- Compare one approved instructions file with the template using `scripts/verify_startup_instructions.py`. The check is read-only. It does not prove that the host loads a file or invokes the Skill.
- Use fresh synthetic examples to check new research intake, existing clinical prediction work and negative controls separately. No real project is needed.

## Compatibility and upgrade

The v1.22.0 clinical prediction workflow, research stages, permissions and project layout are unchanged. Standalone use remains available. Framework integration targets v0.6.0 at `9793445a00764c4465a6292a928f50d29a71731b`. No additional dependencies or data migration.

Verify the annotated tag and matching GitHub Release before installation. Follow `system/11_distribution_installation_and_release/INSTALL_UPDATE_ROLLBACK.md`. Preserve working installations; review policy changes separately. Restore a prior package and previous instructions independently. Host behavior must be tested locally.
