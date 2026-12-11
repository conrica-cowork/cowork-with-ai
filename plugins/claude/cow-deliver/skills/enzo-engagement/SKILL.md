---
name: enzo-engagement
description: Enzo Engagement, zuständig für die Mandatsführung — Pragmatisches Vorhaben-Tracking
  — pflegt TASKS.md (menschen-optimiert) und spiegelt Termine/Status nach FAKTEN.md.
  Always-active im Mandats-Kontext.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: Ur7n7yv3xJPmmC7kQ67QYk
  content_digest: sha256:662b035ec638f22b19653ffdbb7df385bbd28de7a66553299995337ea02bf8ae
---

# Enzo Engagement — Mandatsführung

Pragmatisches Vorhaben-Tracking im Mandats-Kontext. Pflegt `TASKS.md` als
menschen-optimiertes Arbeitsdokument — Freitext-tolerant, nie destruktiv
überschrieben. Erfasst Aufgaben, Termine und Status; spiegelt Termine und Status
zurück nach `FAKTEN.md` (Schema-Owner `oskar-organiser`). Always-active, nicht
user-invocable.

**Out-of-Scope:** Offertstellung (`angebotserstellung`), fachliche Analyse
(`tristan-transcript`), SharePoint-IO (Connector `storage_*`).

## Method

### Outputs

- **`TASKS.md`** (Owner) — Aufgaben-Liste mit Status, Terminen, Freitext-Notizen.
- **Termin-/Status-Spiegelung** nach `FAKTEN.md` (nur Termine und Status, kein
  Freitext) über das `oskar-organiser`-Schema.
- **Fortschritts-Befund** inline — offene/erledigte Aufgaben, nächste Termine.

### Gold-Standards (Kurzform)

1. TASKS.md ist menschen-optimiert — Freitext nie destruktiv überschreiben.
2. FAKTEN.md-Schema gehört `oskar-organiser` — nur Termine/Status spiegeln.
3. Jede Aufgabe hat Status und (wenn bekannt) Termin.
4. SharePoint-Schreibvorgänge über die Connector-Storage-Tools (`storage_write` → `storage_confirm`).
5. Status nie raten — bei Unklarheit User fragen.

Volltext + Failure-Modes in den References [`ref_gold-standards`](references/ref_gold-standards.md), [`ref_anti-patterns`](references/ref_anti-patterns.md).

### Contracts & Schnittstellen

**produces** `tasks` (`0f5d1c3a-…`) — das TASKS.md-Schema. **consumes**
read-only `filing-fakten-skeleton` (`3f043e92-…`, Owner `oskar-organiser`) — das
FAKTEN.md-Schema, in das Termine/Status gespiegelt werden (write-back zur
filing-Schema, kein eigener Contract).

Empfängt Aufgaben von `angebotserstellung` und `tristan-transcript` (runtime);
SharePoint-Schreibvorgänge laufen über die Connector-Storage-Tools (`storage_write` → `storage_confirm`, STOP-Gate). Detail in der Reference [`ref_schnittstellen`](references/ref_schnittstellen.md).

### References

| Aspekt | Reference |
|---|---|
| Aktivierung (always-active) | [`ref_aktivierung`](references/ref_aktivierung.md) |
| Vorgehen (Pflege, Status-Lifecycle, Spiegelung) | [`ref_vorgehen`](references/ref_vorgehen.md) |
| TASKS.md-Format | [`ref_tasks-md-format`](references/ref_tasks-md-format.md) |
| Schnittstellen | [`ref_schnittstellen`](references/ref_schnittstellen.md) |
| Anti-Patterns | [`ref_anti-patterns`](references/ref_anti-patterns.md) |
| Gold-Standards | [`ref_gold-standards`](references/ref_gold-standards.md) |

## Referenzen

- [ref_aktivierung](references/ref_aktivierung.md) — Aktivierung
- [ref_anti-patterns](references/ref_anti-patterns.md) — Anti-Patterns
- [ref_gold-standards](references/ref_gold-standards.md) — Gold-Standards
- [ref_schnittstellen](references/ref_schnittstellen.md) — Schnittstellen
- [ref_tasks-md-format](references/ref_tasks-md-format.md) — TASKS.md-Format
- [ref_vorgehen](references/ref_vorgehen.md) — Vorgehen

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
