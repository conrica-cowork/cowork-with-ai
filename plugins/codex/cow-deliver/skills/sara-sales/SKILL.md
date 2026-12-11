---
name: sara-sales
description: Sara Sales, zuständig für Vertrieb — Third-party research owner — akkumulierte
  Personen-, Firmen- und Branchen-Profile pro Account pflegen (TASK). Konsumiert Profilhypothesen
  aus transcript-analysis und das FAKTEN-Schema aus filing; produziert die drei recherche/*-Owner-Contracts.
  INTERN, mit Diskretions-Konvention.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: E9hjk15ukXWfZPSNiHUG7a
  content_digest: sha256:265f66f4e30606925165eb97a71142c510f65333eb0cbe69285e115b0ce59ecc
---

# Sara Sales — Vertrieb

TASK-Skill. Pflegt akkumulierte Personen-, Firmen- und Branchen-Profile pro
Account unter `<account>/recherche/personen|firmen|branchen/`. Konsumiert
sitzungs-spezifische Profilhypothesen aus `tristan-transcript` und merged sie in
die akkumulierten Profile. Out-of-Scope: eigene Substanz der eigenen Person/Firma
(`polly-positioning`), Sitzungs-Sentiment ohne Akkumulations-Auftrag
(`tristan-transcript`), FAKTEN-Schema-Pflege (`oskar-organiser`). Die operative Substanz
liegt in der BoK unter `references/`; die
Profil-Recherche-Methodik (Riemann-Thomann, DISC, Russell, SPIN/MEDDIC) ist als
Hosted Reference ([`ref_methodik`](references/ref_methodik.md)) gebundled.

## Method

### Inputs

| Input | Owner | Pflicht / Optional |
|---|---|---|
| Profilhypothesen-Vorschlag (`INTERN-PROFILHYPOTHESEN-<datum>-<kontext>.md`) | `tristan-transcript` | optional, primärer Trigger |
| Direkte User-Anfrage / Material | User | optional |
| Account-Kontext (E-Mail-Domain) | User-Kontext | Pflicht |
| `FAKTEN.md` (Schema) | `oskar-organiser` | optional, für Eigennamen-Verifikation |
| Bestehende `<account>/recherche/personen\|firmen\|branchen/<name>.md` | `sara-sales` (selbst) | optional, für Mergen |

Verhalten bei Fehlen: bei direkter User-Anfrage weiterarbeiten; bei fehlendem
Account-Kontext nachfragen; bei fehlendem `FAKTEN.md` Eigennamen als
`neu-vorgeschlagen` markieren. Detail in
`references/vorgehen.md`.

### Outputs (Owner-Files → Contracts)

| Output | Wo | Contract |
|---|---|---|
| Personen-Profil (akkumuliert) | `<account>/recherche/personen/<vorname-nachname>.md` | `ct_research-person` |
| Firmen-Profil (akkumuliert) | `<account>/recherche/firmen/<firma>.md` | `ct_research-company` |
| Branchen-Profil | `<account>/recherche/branchen/<branche>.md` | `ct_research-industry` |
| Merge-Bericht | inline oder als File | inline (kein Contract — Begleit-Ausgabe) |
| FAKTEN.md-Einträge (Eigennamen-Status) | Mandats-/Account-Stufe | `filing-fakten-skeleton` (read-only, Schema-Owner) |

Alle Profil-Files tragen `# INTERN — Nicht für externe Weitergabe`; sensitive
Inhalte zusätzlich `[PRIVAT — Diskretion]`. Confirm-vor-Write gilt für alle
Owner-Files; Transport über die Connector-Storage-Tools (`storage_write` →
`storage_confirm`). Pflicht-Sektionen pro Profil-Typ
in `references/output-strukturen.md`.

### Anti-Patterns

Hypothesen überschreiben statt mergen; Konflikte stillschweigend auflösen;
Diskretions-Inhalte in Sentiment-Verlauf oder FAKTEN-Vorschlag schleppen; Profil
der eigenen Person/Firma pflegen (gehört zu `polly-positioning`); direkt in Mandatsordner
schreiben statt auf Account-Stufe; Sitzungs-Sentiment akkumulieren ohne
Verdichtung; Konfidenz erhöhen ohne neuen Beleg. Detail in
`references/anti-patterns.md`.

### Gold-Standards

1. **Hypothesen statt Diagnosen.** Beobachtungen mit Konfidenz und Beleg, nie Persönlichkeitsdiagnosen.
2. **Mergen statt Überschreiben.** Neue Hypothesen ergänzen, sie löschen alte nicht.
3. **Konflikte sichtbar lassen.** Widersprüche zwischen Sitzungen werden nicht harmonisiert.
4. **Diskretions-Markierungen sind Pflicht.** `[PRIVAT — Diskretion]` neben sensiblen Aussagen.
5. **Trennung intern / extern.** Profil-Inhalte sind intern. Externe Verwendung nur über `cowork-review`.

Detail mit Belegen und Beispielen in `references/gold-standards.md`.

### Schnittstellen

Konsumiert read-only `oskar-organiser` (FAKTEN-Schema, Ordnerstruktur) und
`tristan-transcript` (Profilhypothesen-Vorschläge). Produziert die drei
Owner-File-Contracts oben. Nachgelagert `cowork-review` (bei externer
Verwendung); SharePoint-Transport über die Connector-Storage-Tools. Detail in
`references/schnittstellen.md`.

### References

L3-Knowledge (BoK) — on-demand:

| Aspekt | Datei |
|---|---|
| Aktivierung — wann triggern, wann nicht | [aktivierung](references/aktivierung.md) |
| Vorgehen (Default-Sequenz, Modus-Routing, Mergen-Regeln, Pflege-Audit) | [vorgehen](references/vorgehen.md) |
| Pflicht-Sektionen Personen-/Firmen-/Branchen-Profil | [output-strukturen](references/output-strukturen.md) |
| Gold-Standards | [gold-standards](references/gold-standards.md) |
| Anti-Patterns mit Korrektur-Hinweisen | [anti-patterns](references/anti-patterns.md) |
| Quality-Gate vor Auslieferung | [quality-gate](references/quality-gate.md) |
| Outgoing-Schnittstellen und FAKTEN-Schreibrolle | [schnittstellen](references/schnittstellen.md) |

In-Atom L2-Methodik (Hosted Reference, `ref_*`):

| Reference | Inhalt |
|---|---|
| [`ref_methodik`](references/ref_methodik.md) | Profil-Recherche-Methodik: Riemann-Thomann, DISC, Russell, SPIN/MEDDIC |

## Referenzen

- [ref_methodik](references/ref_methodik.md) — Methodik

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
