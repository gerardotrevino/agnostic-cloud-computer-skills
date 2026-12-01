# Git Synchronization Policy

**Project:** project-instructions
**Organization:** Independent standards
**Author:** Gerardo Treviño
**Role:** Founder and CEO
**Contributors:** None
**Last Modified:** 2026-11-30


**Policy:** `git-sync-policy-v1`
**Contract:** v2.9; original manual-transition and retirement controls unchanged
**Adoption:** reviewed organization profile; manual-transition retirement controls retained
**Scope:** All agents reading canonical governance; machine activation remains separately authorized.

## Legacy automation is prohibited

Do not install, manually execute (including as a test/dry run), or re-enable legacy `git-auto-pull.sh`. Its combined staging, auto-commit, push and running-project rebuild behavior is not synchronization. Older project launchers, provisioning text, saved preferences and examples do not authorize it. This rule supersedes every conflicting legacy cron requirement in these instructions. The legacy file remains unchanged for historical/compatibility evidence, not as an approved executable.

If an existing machine still schedules it, report the exact capability and request that machine owner's migration approval. Do not disable another machine's jobs, kill a current run or infer organization-wide activation authority. A dated named-host activation record establishes any actual scheduler retirement. A contract change alone does not stop existing schedulers.

## Manual transition is an approved baseline

Keep scheduling disabled unless a separately recorded named-host approval exists. Use manual verified Git synchronization and explicit reviewed task-owned commits/pushes under contract Section8 and the project's declared branch policy. Do not reinstall the old cron to satisfy bootstrap. A fresh computer may complete its approved setup with `git_sync=manual_transition`; report it accurately, not as an unexplained skipped phase or a fully automated machine.

## Safe synchronization capability

Replacement `scripts/git-sync.py` is released separately after acceptance; do not run an unpublished candidate. Once released it is a staged pull-only CLI, not an installed scheduler. `--check` and `--dry-run` are local-only read-only validation; `--apply` is an explicit, scoped manual capability, not permission for unattended scheduling. Use an explicit reviewed repository allowlist, canonical credential-free URL, declared branch and cooperative task lock. Fast-forward only clean, idle checkouts. Skip/report dirty, ahead/diverged, detached/wrong branches, interrupted Git operations, unsafe configuration and mismatched origins. Never stage/commit/push, stash/reset/discard, rebase local work, switch branch, resolve conflicts, or execute deployment hooks/tools. Preserve unrelated repositories and work.

Read access does not imply write authorization. A local lock serializes cooperating processes on one computer only; do not claim it protects against uncooperative edits or other computers. Report source/deployed-artifact differences instead of silently redeploying. Git is the shared durable layer; local MemPalace/CodeGraph indexes are not the synchronization mechanism.

## Canonical source

Resolve the canonical adopted governance source, branch and owner from the selected profile. A reviewed public universal repository is upstream, not an automatic replacement for an organization's adopted governance. Preserve old checkouts/history before any authorized migration; never relabel an incompatible checkout, force-reset, merge unrelated history or display a secret-bearing URL. Diagnose declared network/DNS/protected host access before retries. A stale platform pointer does not make an archived mirror current.

## Scope and exceptions

Distinguish inspection/synchronization, publication, deployment, monitoring and remediation capabilities. None grants the next implicitly. Blanket compliance enforcement, clone/setup or rebuild language operates only inside the explicitly approved machine role, projects and action classes. A control-plane/read-only clone does not authorize product deployment, schema changes, firewall openings, restarts or reboots. Automatic security remediation requires its own tested update-class/rollback/health policy; pending CI is not approval to bypass it.

Record preferences/exceptions by stable capability names such as `git_sync`, not phase numbers: owner, machine/project, behavior, reason, date and expiry/review trigger. An unspecific conflicting saved preference requires one scoped clarification while independent work continues. Do not repeatedly re-ask an unchanged approved decision. Exceptions cannot weaken credential policy or non-waivable safety rules. Configure each developer's own identity and each machine's own VPN/credentials; never copy another developer's profile or infer identity from a token.

## Installed automation and activation

Future unattended synchronization must use an integrity-checked installed version outside an auto-pulled checkout, with recorded source/version/hash, allowlist, lock policy, installed permissions, exact scheduler state and named owner approval. Publishing source does not authorize or install it. Stage/test before each separately approved host activation; retain prior installed-version rollback evidence. Do not point cron at a mutable Git checkout. The new CLI has not been installed or scheduled merely because its source/tests are present.

## Acceptance and handoff

Verify disposable-repository tests for dirty/index/ref preservation, clean fast-forward, unsafe/mismatched origins/config, locks/in-progress state, concurrent fetch changes and nonexecution of hooks/push/deployment. `--dry-run` must not fetch or mutate refs/worktree/index. Preserve applicable secret/bootstrap gates and report unexecuted CI separately. Provide fresh agents the canonical contract/this policy and the truthful machine state; do not promise zero clarification where real authorization is missing.
