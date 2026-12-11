---
name: perla-personality
description: Perla Persönlichkeit (Perla Personality), Helferin für das Persönlichkeitsprofil
  — The personality-profile Owner-Module migrated to v0.4 — composes the atom and
  produces the ct_personality-profile contract consumed by profile, vision, and brand-voice-generator.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: Eg6AnQAnttBZbKQdAsvMLH
  content_digest: sha256:f6cdc3a591712a197cb97eea60b74fa5898405ef2516ebbb55ed6d9dfe700e1f
---

# Perla Persönlichkeit — Persönlichkeit

Das **psychologische Selbst-Profil** eines Subjekts (migriert aus dem v0.3
Owner-Modul `perla-personality`). Blickt **nach innen** — auf Werte,
intrinsische Motivation, Wahrnehmungs-Stil, Identitäts-Kern und wiederkehrende
psychologische Muster. Das Subjekt ist eine **Person** oder eine **Firma**;
`subject_type` entscheidet die Auspraegungs-Logik. Trägt das Schema, das
Quality-Gate und die Methodik des `ct_personality-profile`-Contracts.

## Method

Ablauf (die deklarierten `steps:`): **subjekt** (`subject_type` +
`subject_name` klären — Person oder Firma) → **erfassung** (die 10
Pflicht-Felder in Schema-Reihenfolge, eine Entscheidung nach der anderen) →
**quality-gate** (alle sechs Pflicht-Tests PASS) → **confirm-write**
(Confirm-vor-Write durch das Gate). Zwischen den Schritten der Kompass-Readout
**Ziel · Stand · Nächster Schritt**; formuliere die drei Achsen direkt im Chat,
ohne externe Basis-Referenz.

### Abgrenzung (drei Blickrichtungen)

- **PROFIL** (CV) — aussen, vergangen: belegbare Werdegang-Fakten.
- **POSITIONING** — aussen, jetzt: die Käuferlinse.
- **PERSONA** — aussen, auf den Käufer: Job-to-be-done, Trigger, Pain.
- **PERSONALITY-PROFILE** — **innen, auf das Subjekt selbst**.

Häufigste Verwechslung: PERSONALITY-PROFILE mit PERSONA. Beide tragen
archetypisch-anmutende Felder, beschreiben aber nie dieselbe Entität
(Pflicht-Test PP-NOT-PERSONA-001).

### Core-Schema

10 Pflicht-Felder in Reihenfolge: `subject_type` → `subject_name` →
`identity_core` → `values` → `anti_self` → `intrinsic_motivation` →
`disg_color` → `psychological_patterns` → `personality_colors` → `evidence`.
Volldefinition + Color-Derivation in [ref_methodology](references/ref_methodology.md);
Person-vs-Firma-Logik in [ref_subject-types](references/ref_subject-types.md).

### Quality-Gate (sechs Pflicht-Tests)

Alle sechs PASS vor Confirm-vor-Write — PP-EVIDENCE-001, PP-NOT-LABEL-001,
PP-VALUES-001, PP-ANTI-001, PP-SUBJECT-001, PP-NOT-PERSONA-001. Jedes FAIL trägt
einen konkreten Korrektur-Vorschlag. Detail in
[ref_quality-gate](references/ref_quality-gate.md); Failure-Modes in
[ref_anti-patterns](references/ref_anti-patterns.md).

### Owner-Modul → Contract

In v0.3 ein **Owner-Modul**: mehrere Skills (`polly-positioning`, `vivian-vision`,
`bruno-branding`) komponieren es und schreiben durch dasselbe Gate. In
v0.4 ist das Schema/Gate der Contract `ct_personality-profile`; dieser Atom trägt
die Substanz. Konsumenten deklarieren `consumes: ct_personality-profile`.
Es gibt genau eine Instanz pro Subjekt (`personality-profile_{{SUBJECT}}.md`),
durch das Gate geschrieben — kein Skill schreibt den Contract direkt.

### References — operative Substanz (Hosted References, L2, on-demand)

- [ref_methodology](references/ref_methodology.md)
- [ref_subject-types](references/ref_subject-types.md)
- [ref_quality-gate](references/ref_quality-gate.md)
- [ref_anti-patterns](references/ref_anti-patterns.md)

## CoWork artifact resolution (write profile)

Use this profile only for contract-typed artifacts declared by this skill. Do not run artifact discovery for ordinary inline text or ad hoc files.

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
