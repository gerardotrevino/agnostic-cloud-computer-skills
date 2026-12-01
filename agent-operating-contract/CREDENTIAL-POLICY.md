# Credential Handling Policy

**Project:** agent-operating-contract
**Organization:** Independent standards
**Author:** Gerardo Treviño
**Contributors:** None
**Last Modified:** 2026-11-30

**Policy version:** `credential-policy-v1.4`
**Revision:** v1.4 (2026-11-30) preserves all v1.3 credential/transcript controls while moving concrete organization aliases and machine history into the selected profile.
**Status:** Active
**Applies to:** every agent, every machine, every project, every session
**Canonical location:** `${GOVERNANCE_DIR}/agent-operating-contract/CREDENTIAL-POLICY.md`
**Authority:** This file is canonical. Project instructions may *strengthen* it but MUST NOT weaken it.

---

## Scope of "credential"

This policy covers every secret that authenticates or authorizes: personal access
tokens (PATs), API keys, passwords, private keys, SSH keys, session cookies, bearer
headers, signed URLs, database connection strings containing a password, webhook
signing secrets, TOTP seeds, and account recovery codes.

If it grants access and you did not compute it yourself, treat it as a credential.

---

## Part 1 — Storage (where credentials live)

Credentials live in exactly two kinds of place:

| Location | Use | Mode |
|----------|-----|------|
| `$HOME` keyfiles outside every repo working tree | machine-level tokens (provider-scoped keyfiles and `~/.git-credentials`) | `600` |
| `.env` files, gitignored, inside the project | application/service secrets | `600` |

**Never** write a raw credential into any file inside a repo working tree — not
temporarily, not in notes, not in scratch files, not in a `docs/` page, not in a skill
file, not in a commented-out line.

**A gitignored file inside a repo is NOT a safe location for a pasted secret.** It is
one `git add -f`, one `git add -A`, or one automated commit away from a remote. Store
pasted secrets in `$HOME`, outside every working tree, or not at all.

### 1.1 Naming convention

New keyfiles/provider aliases use `<provider>_<owner>_<scope>[_<purpose>]`, describing issuer and access without a secret substring. Existing working compatibility paths are grandfathered: do not rename them during unrelated onboarding; migration happens only during a deliberate authorized rotation. Git's fixed store filename is exempt. The organization/host profile declares concrete aliases and compatibility paths. Names describe scope, never the secret, a prefix/suffix or its length.

---

## Part 2 — Conversation Discipline (credentials in messages)

### 2.1 Never solicit a credential in chat

Do not ask the user to paste a credential into a message. Direct them to write it to
the documented `$HOME` keyfile at mode `600` and confirm when done; then read it from
disk. If a project needs a credential the machine does not have, name the exact file
path the user should create.

**Use the selected profile's trusted credential-setup guide for actual fresh- or existing-machine steps.** The developer enters a PAT directly in their assigned computer's private terminal with hidden input; the agent verifies only status/permissions.
Configure Git's credential helper and use clean repository URLs. Never put a PAT
in a `git clone`, `git remote set-url`, shell-history command, or Manus prompt.
Request only the credential for the project's canonical provider and authorized
scope. GitHub CLI browser login can avoid a manually entered GitHub PAT entirely.
Home-directory keyfiles and Git's `store` helper are plaintext protected by
filesystem permissions; an agent with unrestricted access as the same Unix user
can still read them. Do not present this as a technical non-disclosure boundary.

### 2.2 A credential disclosed in chat is a security incident

A pasted credential is **burned**. The value persists in the conversation record,
which is outside the agent's control and cannot be retracted. Moving it, deleting the
message, or storing it elsewhere does not undo the disclosure.

On disclosure, the agent MUST:

1. **Not repeat it.** Never echo the value, any prefix, any suffix, or its length.
2. **Assign a neutral alias** (`cred-gitlab-gov`, or the provider's own key alias) and
   refer to it only by that alias thereafter.
3. **Initiate or require rotation** — not "recommend". A recommendation the user
   declines leaves the exposure open indefinitely.
4. **Tier its use by blast radius** (see 2.3).
5. **Investigate the exposure window**: provider audit logs, repo history, session
   logs, shell history, memory/semantic index, and any sub-agent that inherited context.

### 2.3 Tiering: may the disclosed credential be used?

| Blast radius | Behaviour |
|---|---|
| Admin or write scope, or multi-repo/multi-project, or reaching governance, CI, billing, package publishing, identity, or production | **Do not use the disclosed value.** State that this specific credential is unavailable until rotated. Continue all work that does not require it — do not declare a general work stoppage. |
| Read-only, single resource, spend-capped, low value | May be persisted to its `$HOME` keyfile and used, on condition that the agent re-raises rotation at the start of every subsequent session until it is done. |
| Scope unknown or unverified | Treat as the **highest plausible scope** until proven otherwise. |

One narrow exception: a disclosed credential MAY be used for the single purpose of
revoking or replacing itself, when no other administrative path exists.

### 2.4 The rotation must not pass through chat either

After rotation, the replacement MUST be written by the user directly to its `$HOME`
keyfile. If the user pastes the *new* credential into chat, the replacement is burned
too and the cycle restarts. Say this explicitly when requesting rotation.

### 2.5 Never expose a credential during execution

Beyond chat, credentials leak through paths that are easy to overlook:

- **Command-line arguments** — visible in `ps` output to any same-user process, and
  recorded in shell history. Never `curl -H "Authorization: Bearer sk-..."`. Read from
  the keyfile into a variable, or pass via a file or stdin.
- `cat`/`echo` of a keyfile, `set -x` traces, verbose or debug output, stack traces
- Environment dumps, URLs with embedded credentials, tool-call arguments
- Session logs, ADRs, incident documents, commit messages
- Sub-agent prompts and background job context

### 2.6 Identify credentials without disclosing them

To distinguish one key from another in an audit trail, use in descending preference:

1. The **provider-native key alias or ID** from the authoritative key list.
2. A **random internal alias** (`cred-7f91c2`).
3. A **SHA-256 fingerprint**, first 8 hex characters, computed without placing the
   value on a command line.

Do **not** use first/last characters ("masked prefixes"), token length, encodings, or
plaintext partial forms. Masked prefixes are correlation handles, the habit is unsafe
for short or human-chosen secrets, and prefixes in committed documents correctly trip
the secret scanner, producing alert noise that trains everyone to ignore it.

### 2.7 Durable records reference credentials by alias only

Session logs, ADRs, incident documents and MemPalace records record the **alias,
location, scope, and status** — never the value or any portion of it. Where a project
instruction says to log "conversation context", it means the session log plus the
credential-redacted conversation transcript defined in contract Section21.4 — never a
credential value or any portion of it.

### 2.8 Sub-agents and background jobs

Child agents, parallel fan-outs and scheduled runs receive the minimum sanitized
context and **opaque references only** — never raw credential values. A background run
with no human watching must not be handed a disclosed credential.

### 2.9 Semantic memory must not ingest credentials

Do not mine raw (unredacted) transcripts, shell history, credential files/`.env`,
server or tool logs, or raw tool output into MemPalace or any semantic index. Mine
`docs/`, including conversation transcripts only after they pass contract Section21.4
redaction and the canonical secret scan. If a credential is
suspected to have been indexed, treat removal as incomplete until a retrieval query
for it returns nothing.

---

## Part 3 — Issuance (limits are part of the credential)

Every credential this fleet issues MUST carry, at creation:

- a **spend budget** where the provider supports one (`max_budget` + `budget_duration`)
- a **rate limit** (`rpm_limit`)
- an **expiry** where the provider supports one

Rationale: an unlimited credential turns any leak into an unbounded liability. Limits
are editable after issuance, so there is no reason to defer them. Start conservative
(roughly 10x observed usage) and raise on evidence.

Audit limits from the **provider's authoritative key list**, not by scanning repos.
Scanning finds *exposed* keys; only the key list finds *uncapped* ones. These are
different questions and both must be asked.

---

## Part 4 — When a credential reaches a remote

**Rotation is the fix.** History rewrite is a nice-to-have.

1. Rotate/revoke immediately; verify revocation against the provider (a revoked key
   should be absent from the key list, not merely rejected).
2. Issue the replacement with limits (Part 3) into a `$HOME` keyfile.
3. Scrub the working tree, converting hardcoded values to file-based loading so the
   code keeps working.
4. Record the incident by alias, with the exposure window and what was verified.
5. Do not claim the exposure is closed because the working tree is clean — the value
   remains recoverable from history until it is revoked.

---

## Part 5 — Limits of this policy

This is behavioral guidance, not a technical non-disclosure boundary. Same-user agents can read plaintext mode600 keyfiles. Assess actual installed scanner/canary/hook/server-side/broker/ingress/egress controls in the organization/host profile; never claim a control is deployed merely because this policy names it. Provider-side limits remain mandatory where supported.

## Part 6 — Verification

Use the selected profile's canonical secret scanner and its behavioral/liveness tests before publication and indexing. It must report files inspected and patterns exercised. A clean result without coverage is not evidence. Keep raw credentials and logs out of Git and indexes; the profile names the trusted implementation and safe invocation.

---

## Change history

v1.4 retains protected storage, no-chat/private-terminal discipline, disclosed-secret rotation/use tiering, no secret command arguments, aliases, spend/rate/expiry controls and credential-redacted transcripts from v1.3. Organization-specific incidents and path compatibility are recorded only in the selected profile, never exported from a private archive as universal history.
