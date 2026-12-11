---
name: stella-strategy
description: Stella Strategie (Stella Strategy), zuständig für Strategie — Fachliche
  Strategie-Unterlegung — Strategie-Pyramide, Frameworks, Umfeldanalyse, Strategility-Konzepte
  und 3-Phasen-Prozessführung. Wissenslieferant, kein Owner-File.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: WFQKf5f2J11wTYUecAyLVm
  content_digest: sha256:19debf7ec8beb649c6e1042f4329f4d22455e9dcb277d879613a80d151fcf400
---

# Stella Strategie — Strategie

Unterlegt Strategie-Arbeit fachlich — als Frameworks-Nachschlagewerk und als
Prozessführung. Einsetzbar für Angebote, Retraiten (parallel mit `workshop`),
Strategie-Konzepte für Organisationen, Dokumente und fachliche
LinkedIn-Artikel. **Wissenslieferant — kein eigener Owner-File.**

**Out-of-Scope:** Durchführung/Moderation, Stakeholder-Korrespondenz,
Offertstellung; didaktische Retraite-Konzeption (`workshop`); Publikationstexte
(`edith-editorial`); Profil-Texte (`polly-positioning`).

## Method

### Use-Case-Routing

| Use Case | Schwerpunkt |
|---|---|
| Angebot | fachliche Vorgehens-Begründung, Framework als Argument-Gerüst |
| Retraite | Frameworks pro Tagesblock (parallel mit `workshop`) |
| Konzeption | Strategie-Pyramide + Frameworks als gedankliches Gerüst |
| Unterlegung | einzelnes Framework zur Argument-Schärfung |
| Publikation | Framework als Anker; optional an POSITIONING/PROFIL geankert |

### Gold-Standards (Kurzform)

1. Framework als Argument-Gerüst, nicht als Imponiermenü.
2. Slot vor Framework — Pyramiden-Ebene und Slot zuerst benennen.
3. Slot/Variante/Wahl-Triplett explizit machen.
4. Wirkungsorientierung Pflicht — Aktivitäten ohne Wirkungsbezug sind unfertig.
5. Quellen sauber zitieren (Hambrick/Fredrickson, Lafley/Martin, Strategility).

Volltext in `references/gold-standards.md`. Anti-Patterns in `references/anti-patterns.md`.

### Contracts

`stella-strategy` **produces** nichts (Wissenslieferant). Es **consumes** optional und
read-only die zwei `polly-positioning`-Contracts `ct_positioning` (`8eecb8fd-…`) und
`ct_profil` (`8a3d8a89-…`) für die Publikations-Ankerung — fehlen sie, wird ohne
Ankerung weitergearbeitet. (`polly-positioning` lieferte in v0.4 kein PERSONA-Contract;
sobald vorhanden, kann er ergänzt werden.)

### References

| Aspekt | Reference |
|---|---|
| Strategie-Pyramide (Meta-Framework, Slots 1a-4f) | [`ref_pyramide`](references/ref_pyramide.md) |
| 3-Phasen-Prozess | [`ref_prozess`](references/ref_prozess.md) |
| Frameworks (Diamant, Play to Win, SWOT, TOWS, BCG, …) | [`ref_frameworks`](references/ref_frameworks.md) |
| Umfeldanalyse (PESTEL, 5 Forces, Stakeholder, Szenarien) | [`ref_umfeld`](references/ref_umfeld.md) |
| Strategility-Konzepte | [`ref_strategility`](references/ref_strategility.md) |
| Praxis-Beispiele | [`ref_cases`](references/ref_cases.md) |

Die vollständige Framework-Tiefe — 18 Frameworks je mit Beispielen, Prüffragen und Arbeitsvorlagen, plus Framework-Auswahl-Canvas und Pyramide-Diagnose — liegt als Wissensbaum unter `references/` (Einstieg: `references/INDEX.md`).

## Referenzen

- [ref_cases](references/ref_cases.md)
- [ref_frameworks](references/ref_frameworks.md)
- [ref_prozess](references/ref_prozess.md)
- [ref_pyramide](references/ref_pyramide.md)
- [ref_strategility](references/ref_strategility.md)
- [ref_umfeld](references/ref_umfeld.md)

Operative Substanz (BoK, on-demand):

- [aktivierung](references/aktivierung.md) — Aktivierung (wann triggern, wann nicht)
- [vorgehen](references/vorgehen.md) — Vorgehen (3-Phasen-Ablauf)
- [gold-standards](references/gold-standards.md) — Gold-Standards (Volltext)
- [anti-patterns](references/anti-patterns.md) — Anti-Patterns
- [schnittstellen](references/schnittstellen.md) — Schnittstellen (outgoing)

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
