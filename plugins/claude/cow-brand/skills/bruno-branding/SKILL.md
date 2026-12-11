---
name: bruno-branding
description: Bruno Branding, zuständig für Branding — Persona-agnostic meta-skill
  — generate or audit a brand voice for any person or organisation. Produces the brand-voice
  contract; consumes the profile contracts read-only.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 2JSUtijmzjqiQf7Qb4HGUP
  content_digest: sha256:5b711158c2b1fc1ee4424b9d1d6d45b90b7dfaffd828bd30b85561f4cab062b1
---

# Bruno Branding — Branding

Meta-Skill für Brand-Voices — für die eigene Person oder Organisation. **Persona-agnostisch** — der Skill hat selbst keine Persona;
er erzeugt und bewertet Brands mit Persona-Substanz. Produziert den
**`ct_brand-voice`**-Contract (`brand-{{USER}}.yaml`); konsumiert die drei
profile-Contracts read-only für die Cross-Konsistenz.

## Method

### Modi

AskUserQuestion am Eingang — kein implizites Routing.

| Modus | Zweck |
|---|---|
| **audit** | bestehende Brand gegen die Hard-Tests prüfen, Sprachraum-Check, Cross-Konsistenz mit PROFIL/PERSONA, Entwicklungs-Backlog ([ref_modus-audit](references/ref_modus-audit.md), [ref_audit-workflow](references/ref_audit-workflow.md)) |
| **generate** | neuen `brand-voice-{{USER}}`-Skill aus Interview-Antworten erzeugen ([ref_modus-generate](references/ref_modus-generate.md), [ref_interview](references/ref_interview.md), [ref_generation](references/ref_generation.md)) |

Ablauf (die deklarierten `steps:`): **modus** (AskUserQuestion) → **substanz**
(generate: Interview-Antworten erheben · audit: bestehende Brand einlesen) →
**pruefung** (Hard-Tests + Sprachraum-Check; im audit zusätzlich
Cross-Konsistenz mit PROFIL/PERSONA) → **ergebnis** (generate: Skill-Generierung
hinter dem Pre-Hard-Test-Gate · audit: Befund + Entwicklungs-Backlog). Zwischen
den Schritten der Kompass-Readout **Ziel · Stand · Nächster Schritt**; formuliere
die drei Achsen direkt im Chat, ohne externe Basis-Referenz.

Substanz-Grundlagen: [ref_goldstandard](references/ref_goldstandard.md) (vier konstitutive Bedingungen),
[ref_hard-tests](references/ref_hard-tests.md) (Pflicht-Pruefkriterien
binär), [ref_sprachraum](references/ref_sprachraum.md) (KMU/Konzern/Startup/Custom — Käufer-Mund-Test).

### Contracts

- **produziert** `ct_brand-voice` — die Brand-Definition `brand-{{USER}}.yaml`.
- **konsumiert** (read-only) `ct_positioning`, `ct_profil`, `ct_persona`
  (Owner: `polly-positioning`) für die Cross-Konsistenz im audit.

### Anti-Patterns

Test-Inflation, Test-Erweichung (Schwelle senken), LLM-judge-Drift, Audit ohne
Cross-Konsistenz, Generate ohne Pre-Hard-Test-Gate, Sprachraum-Test überspringen.
Detail in der BoK (`anti-patterns`, `pflicht-invarianten`).

### Schnittstellen

Out-of-Scope: optionale Dach-Brand (`brand-voice-<dach>`: Anti-Wording-Union und
Rahmen-Kompatibilität, falls die Marke unter einer Dach-Brand steht),
CV/PERSONA-Pflege (`polly-positioning`), Voice-Render-Anwendung (`brand-voice-{{USER}}`).

## CoWork artifact resolution (read-write profile)

Use this profile only for contract-typed artifacts declared by this skill. Do not run artifact discovery for ordinary inline text or ad hoc files.

### Artifact resolution: bundled hints first

Use this block when the current skill declares contract-typed inputs or outputs
and ships artifact resolver hints, cached locators, or packaged snapshots.

```yaml
content_type: router
name: artifact-hints
skill_type: process
trigger: ["an artifact for a declared contract is needed", "bundled hints are present"]
steps: [load, classify, verify, continue]
```

#### Method

1. Load bundled hint files and packaged snapshots carried by the current skill,
   prompt, app, or area.
2. Classify each bundled item as a locator hint, area hint, preferred instance,
   or packaged artifact snapshot.
3. Never treat a hint as authority. Verify any live candidate before use.
4. Use a packaged snapshot only when the consuming skill explicitly allows it
   and no better live artifact is available.

See [resolution profiles](references/ref_cow-artifact-resolution-profiles.md) and
[bundling rules](references/ref_cow-artifact-bundling.md) for profile and precedence
rules.

### Artifact resolution: discovery

Use this block when hints do not resolve an artifact for a contract or when the
task requires live storage state.

```yaml
content_type: router
name: artifact-discovery
skill_type: process
trigger: ["no verified hint candidate", "discover CoWork artifacts", "find artifact for contract"]
steps: [bound, discover, descend, collect]
```

#### Method

1. Bound discovery by explicit user context, current folder, selected file/URL,
   known workspace, or bundled area hint.
2. Look for CoWork area files at bounded roots.
3. Apply `domain root -> path -> target` recursively until the target context is
   specific enough for the requested contract type.
4. For sparse contract types, read registry entries. For dense contextual
   contract types, test local naming rules inside the resolved target.
5. Pass every candidate to verification before use.

See [tool-independent algorithm](references/ref_cow-artifact-tool-independent-algorithm.md)
and [area model](references/ref_cow-artifact-area-model.md).

### Artifact resolution: verify candidate

Use this block before a candidate file, provider item, sidecar, or packaged
snapshot is consumed as an artifact for a contract.

```yaml
content_type: router
name: artifact-verify
skill_type: process
trigger: ["candidate artifact found", "before using artifact for contract"]
steps: [existence, marker, context, freshness, decision]
```

#### Method

1. Confirm the candidate exists and is readable in the acting user's context.
2. Check artifact metadata: frontmatter, sidecar, provider metadata, or bundled
   snapshot marker.
3. Confirm the artifact declares or otherwise matches the expected contract type.
4. Confirm context keys match the task, such as brand, account, project, or area.
5. If ambiguity remains, ask the user to choose. Do not guess.

See [artifact verification](references/ref_cow-artifact-verification.md).

### Artifact resolution: write artifact

Use this block when the current skill produces an artifact that satisfies a
contract and should persist in user-owned or Conrica-owned storage.

```yaml
content_type: router
name: artifact-write
skill_type: process
trigger: ["produce artifact for contract", "persist resolved output", "register artifact"]
steps: [resolve-target, place, describe, write, register]
```

#### Method

1. Resolve the target context before writing. Placement follows the area model,
   not a private filename convention.
2. Write the artifact with frontmatter when the format supports it.
3. For binary or provider-native formats, write a sidecar metadata artifact.
4. Register sparse artifacts or exceptional contextual artifacts according to
   local area rules. Do not register every dense project-local file by default.
5. Preserve provider permissions and never bypass required write gates.

See [area model](references/ref_cow-artifact-area-model.md) and
[artifact verification](references/ref_cow-artifact-verification.md).
