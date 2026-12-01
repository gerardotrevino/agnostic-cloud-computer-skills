# Universal agent governance — v2.9

**Project:** agnostic-cloud-computer-skills
**Organization:** Independent standards
**Author:** Unverified historical README origin; not inferred
**Contributors:** Gerardo Treviño
**Last Modified:** 2026-11-30

A reviewed, organization-neutral operating contract for software, documentation and hybrid projects. Common security, identity, authorization, publication and memory requirements live here; an adopted organization/host profile supplies concrete networking, Git hosts, credential aliases, ingress and optional integrations. Product AGENTS.md and HANDOFF.md own live product rules/state.

## Layered loading

Thin task field → verified adopted governance/profile → complete universal contract and credential policy → repository AGENTS/required skills/HANDOFF. Read every mandatory resource, not just the short skill entrypoint. A personal project on a shared corporate host still obeys that host's policy; a separate personal environment does not acquire corporate VPN/provider requirements by default.

This public repository is reviewed upstream. An organization's explicitly adopted, organization-controlled governance checkout remains canonical. Compare UNIVERSAL-RELEASE.json during adoption rather than maintaining independently drifting master policies. This release is source-only; no automatic remote rollout, service restart, credential change or scheduler activation occurs.

## Start safely

Do not replace or clone over an existing ~/skills or governance directory. On a genuinely new computer, obtain this public source in a separate absent destination:

```bash
mkdir -p ~/governance
# Only when this destination does not exist:
git clone https://github.com/gerardotrevino/agnostic-cloud-computer-skills.git ~/governance/agnostic-cloud-computer-skills
```

No PAT is required for this public clone. Resolve GOVERNANCE_DIR to that verified checkout only when it is your explicitly selected adoption. Existing organizations retain their selected source. Use templates/ORGANIZATION-PROFILE.md as a checklist for missing confirmed profile values; never use it as an adopted live configuration. A private organization must publish its trusted pre-clone access guide where a new computer can reach it, with agent-filled private-terminal credential instructions.

Read agent-operating-contract/SKILL.md (including all numbered rules, credential and Git references), session-bootstrap/SKILL.md and the selected profile. Provision only when requested/authorized; cloud-computer-setup and infra-onboarding are compatibility delegates to cloud-computer-provisioning1.4, not independent stale procedures.

## Reviewed release

- Contractv2.9; credential-policy-v1.4; git-sync-policy-v1.
- Session bootstrap3.4; software-engineering-standards2.2; provisioning1.4.
- Compatibility entrypoints cloud-computer-setup3.1 and infra-onboarding1.1.
- Shared edge only as declared; all product data services stay project-owned.
- Exact named approved public ports; no blanket blocks/Adminer or default shared network.
- Safe existing-origin/history preservation, declared branch workflow, framework-neutral migrations, original-language credential-redacted transcripts and finite record/scan/publish/index closeout.
- Legacy git-auto-pull.sh remains prohibited, including manual test invocation; manual_transition is valid.

The manifest enumerates the reviewed byte-identical universal files synchronized with the originating adopted package. Other catalog skills and old example resources are not part of this governance release or a whole-repository security audit; select them only after their own current review. Do not treat a code example, historical Git version or a filename as deployed authority.

## Verify

Run `python3 scripts/test-contract-release.py --root . --skills-root .` for the universal regression, then the selected profile's canonical secret scanner and behavioral/liveness canaries. Disposable checkout fixtures test classification/preservation; they do not provision a real new computer. Local source validation is not remote CI or runtime acceptance. Keep new/edited reviewed paths and credentials separate before publication/indexing.
