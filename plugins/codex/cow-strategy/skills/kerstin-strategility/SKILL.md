---
name: kerstin-strategility
description: Kerstin Strategility, Helferin für agile Strategiearbeit — Strategility
  — agile Strategiearbeit als Prozess-Skill, geführt durch den Strategility-Flow (Ausrichtung
  · Entwicklung · Umsetzung). Drei Referenzen — Flow, Rollen, Experimentieren mit
  Entscheidungen. Wissenslieferant, kein Owner-File; zieht Frameworks read-only aus
  strategy.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: WZCzhWXTokYaFLtqWCwM2q
  content_digest: sha256:7411038777d3ebb915d5e1e1ce082931cdce241ac4c44038e9126795a203d2af
---

# Kerstin Strategility — Strategility

Führt agile Strategiearbeit nach **Strategility** (Pichel/Haas/Kruschitz 2024) als
methodisch disziplinierten Prozess — geführt durch den **Strategility-Flow** statt durch
ein einzelnes Framework. Drei Referenzen: **Flow** (das Prozess-Rückgrat: Ausrichtung ·
Entwicklung · Umsetzung mit Rückfluss, Iteration, Review & Planning, Board), **Rollen**
(die fünf Rollen, Verantwortungsarten, mitwirken ≠ mitentscheiden) und **Experimentieren**
(hypothesenbasiert entscheiden bei Ungewissheit). **Wissenslieferant — kein Owner-File.**

**Out-of-Scope:** Allgemeine Strategie-Frameworks und die Strategie-Pyramide (`stella-strategy`);
Geschäftsmodell (`alex-bmd`); didaktische Workshop-Konzeption (`workshop`); Profil-/Positionierungs-
Texte (`polly-positioning`). Nicht duplizieren — siehe `schnittstellen`.

## Method

### Modi

| Modus | Zweck | Eintritt |
|---|---|---|
| `flow-end-to-end` | Strategiearbeit vom Prozessdesign + strategischer Herausforderung durch alle drei Teilprozesse | Flow-Start in der Ausrichtung |
| `eintritt-phase` | User benennt den Teilprozess (Ausrichtung/Entwicklung/Umsetzung), in dem weitergearbeitet wird | gewählter Teilprozess |
| `review-iteration` | Re-Entry in eine laufende Strategiearbeit über ein «Review & Planning» — Erkenntnisse, Priorisierung, nächste Iteration | Steuerungs-Ereignis |

Modus-Routing: `AskUserQuestion` am Skill-Eingang, kein implizites Routing.

### Referenz-Router

- **Flow** ([`ref_flow`](references/ref_flow.md)) — Prozess-Spine: Teilprozesse, strategische Herausforderung,
  Storytelling, Wirkungsindikatoren, Risikoorientierung, Iteration, Review & Planning, Board.
- **Rollen** ([`ref_rollen`](references/ref_rollen.md)) — fünf Rollen, Wirkungs-/Ergebnis-/Prozessverantwortung,
  mitwirken ≠ mitentscheiden, Rollenkumulation, Konflikttypen.
- **Experimentieren** ([`ref_experimentieren`](references/ref_experimentieren.md)) — Kontext (Cynefin/Stacey), Annahmen
  (Risiko-Turm), Hypothesen, Testformate, Entscheidungsverfahren, Hypothesen-Test-Canvas.

Trigger-Tabellen je Referenz stehen in den Reference-Bodies. Substanz in der BoK:
`bok_strategility-flow`, `bok_strategility-rollenmodell`, `bok_strategility-entscheidungsexperimente`.

### Gold-Standards (Kurzform)

1. Wirkung vor Aktivität — an Wirkungsindikatoren steuern.
2. Annahmen explizit, folgenschwerste zuerst (Risiko-Turm).
3. Evidenz vor Meinung — experimentieren bei Komplexem, analysieren bei Kompliziertem.
4. Schrittweise vor grossem Wurf (WSJF, kurze Lerniterationen).
5. Rollen klar, Verantwortung getrennt; mitwirken ≠ mitentscheiden.
6. Rückfluss offen halten.
7. Frameworks aus `stella-strategy` ziehen — nicht duplizieren.

Volltext in `gold-standards`. Anti-Patterns in `anti-patterns`.

### Schnittstellen

Zieht Framework-Substanz (SWOT, Umfeldanalyse, Storytelling-/Stossrichtungs-Tools,
Strategie-Pyramide) **read-only aus `stella-strategy`** — keine Duplikate. Konsumiert optional
`polly-positioning` POSITIONING/PROFIL read-only für die Storytelling-Ankerung; fehlen sie, wird
ohne Ankerung gearbeitet. Übergänge zu `alex-bmd` (Geschäftsmodell) und `workshop`
(Ereignis-Didaktik). Detail in `schnittstellen`.

### Assets

Canvas-Vorlagen unter `assets/`: [`storytelling-canvas-template.md`](assets/storytelling-canvas-template.md),
[`annahmen-risiko-turm-template.md`](assets/annahmen-risiko-turm-template.md), [`hypothesen-test-canvas-template.md`](assets/hypothesen-test-canvas-template.md),
[`rollen-uebersicht-template.md`](assets/rollen-uebersicht-template.md), [`strategility-board-template.md`](assets/strategility-board-template.md). Original-Abbildungen
unter `assets/figures/` (Index: `assets/figures/INDEX.md`).

## Referenzen

- [ref_flow](references/ref_flow.md)
- [ref_rollen](references/ref_rollen.md)
- [ref_experimentieren](references/ref_experimentieren.md)

Operative Substanz (on-demand):

- [aktivierung](references/aktivierung.md) — Aktivierung (wann triggern, wann nicht)
- [anti-patterns](references/anti-patterns.md) — Anti-Patterns
- [gold-standards](references/gold-standards.md) — Gold-Standards (Volltext)
- [schnittstellen](references/schnittstellen.md) — Schnittstellen (Koexistenz mit `stella-strategy`)

## CoWork artifact resolution (read profile)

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
