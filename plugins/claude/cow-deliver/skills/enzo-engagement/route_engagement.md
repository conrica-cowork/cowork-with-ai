---
description: Engagement mandate-context router — detects an engagement context (the user names a Mandat, Kunde or Projekt in the first message), resolves the customer folder for the mandate/account concern via route_filing, and hands the folder to the bundled skills. The filed briefing concern is resolved like any other contract — "none filed" is a valid answer. No context signal → silent skip.
lifecycle: o1:new
name: cow-engagement
locale: en
conrica_dev_id: 20260702-220137420-1tqq9sHswWACH
---

# route_engagement

The **mandate-context router** of the client-engagement plugin
(RFC-CONRICA-SKILL-COMPASS-V1 D1). It rides with `cowork-review` (the plugin's
always-active session-start gate) so that on engagement context the bundled
skills (ofelia-offer, enzo-engagement, cowork-review, tristan-transcript,
…) learn the customer folder from the registry/codex via the connector — never
from a hand-maintained file. It **detects and resolves; it never designs**:
folder resolution — including whether filing is even available — is entirely
`route_filing`'s job.

```yaml
content_type: router
name: engagement-context
skill_type: process
trigger: ["work on a Mandat/Kunde/Projekt", "resolve the customer folder", "which folder does this engagement use", "load the mandate context"]
steps: [detect, resolve, handoff]
consumes:
  - { name: context_signal, required: true }   # the engagement context signal — the user names a Mandat, Kunde or Projekt
produces: [mandate-context]
```

## Method

### 1. Detect — the Kontext-Signale

Run once per session, on the first user message. The engagement context is
**signalled, never guessed**:

- The user names a **Mandat**, **Kunde** or **Projekt** in the first message.

No signal → **silent skip**, no action, no question. A present signal that then
fails to resolve is never a silent skip — report the failure (one line) and
continue without a folder.

### 2. Resolve — the customer folder, via the filing machinery

Hand the named Mandat/Kunde/Projekt straight to `route_filing` as the
**mandate/account concern** — connector presence and filing state are
`route_filing`'s own detection to make, not a prerequisite this router checks
first. With filing available, the concern resolves against the registered
area (`cowork_resolve` under the hood, or the serverless equivalent) and
returns the customer folder's locator. Connector absent or filing
`greenfield` → `route_filing` reports that and falls back to its own
bootstrap invitation (this router never runs bootstrap) — continue with the
user's task either way. Also resolve the **`briefing`** concern like any
other contract — a filed briefing replaces the old session-start briefing
payload, and **"none filed" is a valid answer** (no question, no
scaffolding).

### 3. Hand off

Hand the resolved folder (and the briefing, when one is filed) to the bundled
skill that continues the task. Emit the compass readout
(Ziel / Stand / Nächster Schritt) so the user sees which mandate context is
active and what happens next.

## Acceptance criteria

- A first message naming a Mandat/Kunde/Projekt yields the resolved customer
  folder via the connector — never from a local or hand-maintained index file.
- No context signal → the router skips silently; a failed resolution on a
  present signal is reported, never silently skipped.
- Filing absent or greenfield → the router defers to `route_filing`'s
  fallback/bootstrap invitation; it never designs folders or runs bootstrap.
- The `briefing` concern is resolved like any other contract; "none filed" is
  accepted without follow-up.
