---
name: maria-marketing
description: Maria Marketing, zuständig für Marketing — Content strategy coordinator
  — Strategie, Editorial Calendar, Audit, Auftritts-Pipeline (fünf Modi). Konsumiert
  profile + brand voice; produziert die drei CONTENT_*-Owner-Contracts; delegiert
  Render an content-creation.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: FvRK9h6HMZ9QMUvvpMYsVh
  content_digest: sha256:bbb02a94eb6796b953bccf148ffb91391a29747064b53e741a641c2c1c5cf0a0
---

# Maria Marketing — Marketing

Plant Content als System: Strategie, Kalender, Audit und externe Auftritte. Der
Skill schreibt nicht selbst die finalen Beiträge, sondern koordiniert,
priorisiert und erzeugt strukturierte Aufträge für `edith-editorial`.
Auftritte meint externe Bühnen (Konferenz, Podcast, Panel, Workshop,
Fachmagazin, Blog, Buch, Newsletter). Die operative Substanz liegt in der BoK
unter `references/`; die vier Owner-File-Cookbooks sind
Hosted References (`ref_*`).

## Method

### Modi

**AskUserQuestion am Skill-Eingang** — kein implizites Routing.

| Modus | Owner-File | Zweck |
|---|---|---|
| `stella-strategy` | `CONTENT_STRATEGY.md` | Pillars, Personas, Funnel, KPIs definieren/nachschärfen |
| `plan` | `CONTENT_PLAN.md` | Editorial Calendar für eigene Plattformen pflegen |
| `audit` | `CONTENT_AUDIT_<YYYYMMDD>.md` | vergangene Beiträge auswerten (KEEP/UPDATE/MERGE/KILL) |
| `auftritt-akquise` | `CONTENT_PLAN.md` | externe Bühnen suchen, priorisieren, Pipeline füllen |
| `auftritt-bewertung` | `CONTENT_PLAN.md` | Anfrage/Gelegenheit bewerten (GO/PRÜFEN/NO-GO) |

Ablauf in jedem Modus (die deklarierten `steps:`): **modus** (AskUserQuestion)
→ **inputs** (Pflicht-Inputs prüfen, Lücken markieren) → **entwurf**
(Owner-File-Arbeit gemäss Cookbook bzw. Render-Auftrag an `edith-editorial`) →
**confirm-write** (Confirm-vor-Write für alle Owner-Files). Zwischen den
Schritten der Kompass-Readout **Ziel · Stand · Nächster Schritt**; formuliere
die drei Achsen direkt im Chat, ohne externe Basis-Referenz.

### Inputs

| Input | Owner | Pflicht / Optional |
|---|---|---|
| PROFIL / PERSONA | `polly-positioning` | Pflicht für strategy + Auftritts-Match |
| brand voice (`brand-<user>.yaml`) | `bruno-branding` | Pflicht für Zielgruppen-Match + Anti-Liste |
| `CONTENT_STRATEGY.md` | `maria-marketing` | Pflicht für plan, audit, auftritt-* |
| `CONTENT_PLAN.md` | `maria-marketing` | Pflicht für Planpflege + Pipeline |

Verhalten bei Fehlen: vorhandenes Material nutzen, Lücken markieren, nicht blockieren.

### Outputs (Owner-Files → Contracts)

| Output | Contract |
|---|---|
| `CONTENT_STRATEGY.md` | `ct_content-strategy` |
| `CONTENT_PLAN.md` | `ct_content-plan` |
| `CONTENT_AUDIT_<YYYYMMDD>.md` | `ct_content-audit` |
| Render-Auftrag an `edith-editorial` | inline (kein Contract — Delegation) |

Confirm-vor-Write gilt für alle Owner-Files.

### Anti-Patterns

Auftritt nur nach Prestige bewerten; Formate erfinden trotz Ausschreibung; jede
Anfrage annehmen; Folgeaktivitäten vergessen; Abstracts/Pitches/Posts selbst
final schreiben (gehört zu `edith-editorial`).

### Gold-Standards

1. **Outside-in vor Format.** 2. **Vorschlag vor Frage.** 3. **Pipeline ≠ Wunschliste.**
4. **Kein Render im Plan-Skill.** 5. **Strategy-Feedback bleibt Vorschlag.**

### Schnittstellen

Konsumiert read-only `polly-positioning` (PROFIL/PERSONA) und `bruno-branding`
(brand voice). Produziert die drei Owner-File-Contracts oben. Delegiert Render
an `edith-editorial`; optional `recherche-dritte`, `stella-strategy`, `workshop`.
SharePoint-Writes über die Connector-Storage-Tools (`storage_write` →
`storage_confirm`). Detail in
[schnittstellen](references/schnittstellen.md).

### References — Owner-File-Cookbooks (Hosted References, L2, on-demand)

- [ref_strategy](references/ref_strategy.md)
- [ref_plan](references/ref_plan.md)
- [ref_audit](references/ref_audit.md)
- [ref_auftritt](references/ref_auftritt.md)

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
