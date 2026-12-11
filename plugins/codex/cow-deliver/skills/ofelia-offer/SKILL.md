---
name: ofelia-offer
description: Ofelia Offerte (Ofelia Offer), zuständig für Angebote — Proposal process
  orchestrator — steuert ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL in verbindlicher
  Reihenfolge. Konsumiert die Discovery-Destillation, das FAKTEN-Skelett und optional
  TASKS.md read-only; produziert die vier ANGEBOT-*-Owner-Contracts.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 9iGkG8vBSzxUYSKU6tJbiL
  content_digest: sha256:f58fd2710cdb7ce84fbfc0c511c697ab40ae9b70b9fd0ae57ec09377f10f494f
---

# Ofelia Offerte — Angebote

Steuert den Angebotsprozess von der Anfrage bis zum versandfertigen
Angebot. Produziert vier Angebotsdokumente in verbindlicher Reihenfolge:
ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL. Typisch kombiniert mit den
Fach-Skills `workshop` und `stella-strategy`; typisch vorgelagert `tristan-transcript`
(Discovery). Out-of-Scope: Discovery selbst, Durchfuehrung (`enzo-engagement`),
Publikationstexte (`edith-editorial`). Die operative Substanz liegt in der BoK
unter `references/`.

## Method

### Inputs

| Input | Owner | Pflicht / Optional |
|---|---|---|
| `FAKTEN.md` | `oskar-organiser` (Schema-Owner) | Pflicht |
| `ANGEBOTSGRUNDLAGE` oder `INTERN-DISCOVERY-AUSWERTUNG` | `tristan-transcript` | Pflicht fuer ANFRAGE |
| Fach-Skill-Output (Playbook, Methodenwahl) | `workshop`, `stella-strategy` | Pflicht fuer KONZEPT |
| Preisansatz / Budget-Indikation | User | Pflicht fuer KOMMERZIELL |
| `TASKS.md` (Meilenstein-Stand) | `enzo-engagement` | optional |

Verhalten bei Fehlen: `FAKTEN.md`-Skelett anlegen, offene Punkte als `unklar`
markieren, gezielt nachfragen (max. 2 Fragen pro Durchlauf) — nichts erfinden.
Detail in `references/fakten-pflichtquelle.md`.

### Outputs (Owner-Files → Contracts)

| Output | Contract |
|---|---|
| `ANGEBOT-ANFRAGE.md` | `ct_proposal-anfrage` |
| `ANGEBOT-KONZEPT.md` | `ct_proposal-konzept` |
| `ANGEBOT-VORGEHEN.md` | `ct_proposal-vorgehen` |
| `ANGEBOT-KOMMERZIELL.md` | `ct_proposal-kommerziell` |
| `FAKTEN.md`-Eintraege (Lieferobjekte, Mengen, Preise) | `filing-fakten-skeleton` (read/append; Transport ueber die Connector-Storage-Tools `storage_write` → `storage_confirm`) |

Confirm-vor-Write gilt fuer alle Owner-Files. Pflichtfelder, Quellen, Stil und
Reihenfolge je Datei in `references/datei-specs.md`.

### Anti-Patterns

Reihenfolge ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL ignorieren und KOMMERZIELL
beginnen ohne KONZEPT; Preise schaetzen ohne den User zu fragen; User-Worte 1:1
in Kundendokumente kopieren statt destillieren; unklare Entitaeten stillschweigend
bereinigen statt in `FAKTEN.md` zu markieren; Werbedeutsch und KI-Floskeln in
Kundendokumenten zulassen.

### Gold-Standards

1. **FAKTEN.md ist Pflichtquelle.** Kein kundennahes Dokument ohne FAKTEN-Abgleich (Personen, Firmen, Orte, Termine, Produkte/Brands).
2. **Reihenfolge ist verbindlich.** ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL. Keine Datei beginnen ohne Entwurf der Abhaengigkeit.
3. **Preise bestaetigen lassen.** Der Skill schlaegt vor, der User entscheidet — nie blind kalkulieren.
4. **anti-ai vor Speichern.** Self-Check fuer jedes `ANGEBOT-*.md` als Kundendokument.
5. **Offen markieren statt erfinden.** Luecken benennen, nicht fuellen.

### Schnittstellen

Konsumiert read-only `tristan-transcript` (Discovery-Destillation,
`ct_transcript-distillation`), `oskar-organiser` (FAKTEN-Schema/Skelett,
`filing-fakten-skeleton`) und optional `enzo-engagement` (`TASKS.md`, `tasks`).
Produziert die vier `ANGEBOT-*`-Owner-File-Contracts oben. Fach-Skills
`workshop`/`stella-strategy` und der Output-Filter `anti-ai` sind Service-Abhaengigkeiten
(kein Contract-Edge); ebenso das nachgelagerte `cowork-review`. SharePoint-Transport
laeuft ueber die Connector-Storage-Tools. Detail in `references/schnittstellen.md`.

### References

L3-Knowledge (BoK) — on-demand:

| Aspekt | Datei |
|---|---|
| Ablauf des Angebotsprozesses und anti-ai-Bindung | [ablauf](references/ablauf.md) |
| Spezifikation der vier Angebotsdokumente (Pflichtfelder, Quellen, Stil) | [datei-specs](references/datei-specs.md) |
| FAKTEN.md als Pflichtquelle (Schema-Bezug, Pruefpflicht, Schreibrolle) | [fakten-pflichtquelle](references/fakten-pflichtquelle.md) |
| Qualitaetspruefung vor Ablieferung (Checkliste) | [qualitaetspruefung](references/qualitaetspruefung.md) |
| Outgoing-Schnittstellen (Quellen, Output-Filter, nachgelagerte Skills) | [schnittstellen](references/schnittstellen.md) |

Dieser Process-Skill fuehrt keine In-Atom L2-Cookbooks (`ref_*`) — die v0.3-Quelle
hatte kein `references/`-Verzeichnis.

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
