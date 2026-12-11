---
name: vivian-vision
description: 'Vivian Vision, zuständig für Vision — Strukturierter Reflexions- und
  Strategie-Prozess fuer Stuck-Phasen mit Strategie-Anteil. Fuenf Phasen (Rueckblick,
  Innensicht, Mega-Schnittmenge, Zukunftsbild, Mandala) plus drei Querschnitt-Werkzeuge.
  Verwende bei "ich bin stuck", "einen Schritt zurueck machen", "mich besinnen", "Vision
  traegt nicht mehr", "Klarheit fuer die naechsten 10 Jahre", "Sinn neu finden", "Lebensphasen-Uebergang",
  "Vision schaerfen", "Strategie fuer mein Leben". Ausloeser sind Muster, nicht Schluesselwoerter
  — ein laengerer Reflexions-Prozess mit Strategie-Anteil. Out-of-Scope: ein einzelnes
  operatives Problem (spezialisierte Skills); Bio-/Marken-Texte rendern (profil);
  Aufgabenverwaltung (ordnung, geplant).'
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: CdtAsDLwugKEY3rwwacwe9
  content_digest: sha256:501b2b44a39d1e034112febc56fa27cbdb278f5be2eee92ac158d313836a0508
---

# Vivian Vision — Vision

Fuehrt einen Klienten durch einen tiefen Reflexions- und Strategie-Prozess, wenn er
stuck ist und einen Schritt zurueck machen will, um die naechste Lebensphase zu
schaerfen. Auf der Sachebene hart und klar; in der Sprache aufrichtig, wohlwollend,
ohne Beschoenigung — Radical Candor. Substanz in `references/`.

Die deklarierten `steps:` sind Phase 0 plus die fuenf Phasen (Detail:
[vorgehen](references/vorgehen.md)); die drei Querschnitt-Werkzeuge
laufen prozessbegleitend, nicht als eigene Schritte. Zwischen den Phasen — und
nach jeder gesetzten Entscheidung — der Kompass-Readout **Ziel · Stand ·
Nächster Schritt**; formuliere die drei Achsen direkt im Chat, ohne externe
Basis-Referenz.

## Outputs

vision produziert Phase-Output-Dateien als Process-Artefakte im Workspace.
Templates dafuer sind L3-Assets (`assets/`).

| Output | Phase |
|---|---|
| [`RUECKBLICK`](assets/RUECKBLICK-template.md), [`INNENSICHT`](assets/INNENSICHT-template.md), [`MEGA_SCHNITTMENGE`](assets/MEGA_SCHNITTMENGE-template.md), [`VISION_ZUKUNFTSBILD`](assets/VISION_ZUKUNFTSBILD-template.md), [`VISION_MANDALA`](assets/VISION_MANDALA-template.md) | Phasen 1-5 |
| [`PROZESS`](assets/PROZESS-template.md), `METHODE`, `AUSSENSICHT`, [`BLINDE_FLECKEN`](assets/BLINDE_FLECKEN-template.md) | Querschnitt / prozessbegleitend |

## Anti-Patterns

Aus realen Coaching-Situationen, in denen der Prozess scheitert. Detail in
[anti-patterns](references/anti-patterns.md); die querlaufende
Radical-Candor-Haltung in [haltung](references/haltung.md).

## Gold-Standards

1. Werte explizit BEVOR Vision.
2. Methodenwahl begruendet, nicht Default.
3. Vehikel als 12-Monats-Hypothese, nicht Lebenswahl.
4. Drei aktive Bereiche, nicht alle gleichzeitig.
5. Aussensicht VOR Vision-Festsetzung.
6. Funktionsschichten respektieren — Schicht-Differenz ist kein Konsistenz-Problem.
7. Radical Candor — challenge directly **und** care personally.

## Schnittstellen

`profil` (PERSONA-Fruehanstoss via `pflege`-Modus; vision liest read-only, konsumiert Farben in Renders; nach Phase 5 Substanz-Hypothesen an `PERSONA` und `POSITIONING`), `bruno-branding` (Anti-Wording nach Phase 5, voice-neutralisiert), `querschnitt`-Aussensicht konsumiert `profil`-`plattform-audit`. Detail in [schnittstellen](references/schnittstellen.md).

## Render IKIGAI in chat (Phase 2/3)

Wenn die Mega-Schnittmenge-Arbeit in Phase 2/3 laeuft und der User die vier
IKIGAI-Listen visuell sehen will ("IKIGAI zeigen", "vier Kreise", "Brainstorm-
Geruest"):

1. MEGA_SCHNITTMENGE-Instanz finden — Pfad-Muster `mega-schnittmenge_{{USER}}.yaml`.
2. PERSONA-Instanz finden — Pfad-Muster `persona_{{USER}}.yaml`. Wenn vorhanden,
   per `--also` mit uebergeben (Persoenlichkeits-Farben toenen die Kreise +
   Swatch-Strip unter dem Diagramm).
3. Renderer aufrufen:

       python scripts/render.py ikigai-four-circles@1 \
         --instance ./mega-schnittmenge_{{USER}}.yaml \
         --also persona=./persona_{{USER}}.yaml

4. Erscheint ein "gated to flow"-Hinweis (`flow: < outline`), Hinweis an User
   weitergeben. Sonst HTML-Body an `show_widget`.

## Render Vision-Mandala (Phase 5 Deliverable)

Wenn Phase 5 die Mandala-Komposition produziert ("Mandala rendern",
"Vision-Mandala zeigen", "Mandala als Endergebnis"):

1. VISION_MANDALA-Instanz finden — Pfad-Muster `vision-mandala_{{USER}}.yaml`.
   Vorbedingung: PERSONA reif genug, dass beim Mandala-Generieren die
   `color_hex` pro Bereich aus PERSONA.personality_colors gewaehlt wurde.
2. PERSONA optional per `--also persona=...` mitgeben (v1 nur informationell,
   die Farben sind bereits denormalisiert).
3. Renderer aufrufen:

       python scripts/render.py vision-mandala@1 --instance ./vision-mandala_{{USER}}.yaml

4. Erscheint ein "gated to flow"-Hinweis (`flow: < solid`), den Hinweis an
   User weitergeben — das Mandala wird nicht halbfertig ausgegeben. Sonst
   HTML-Body an `show_widget`.

## References

Referenzen — on-demand:

| Aspekt | Reference |
|---|---|
| Aktivierung — Trigger-Muster, Anti-Trigger, Out-of-Scope | [aktivierung](references/aktivierung.md) |
| Prozess — Rueckgrat: Fuenf-Phasen-Spine, Iterations-Logik, Funktionsschichten | [prozess](references/prozess.md) |
| Vorgehen — fuenf Phasen + Phase 0, drei Querschnitt-Werkzeuge | [vorgehen](references/vorgehen.md) |
| Phasen — Phasen-Inhalte im Detail | [phasen](references/phasen.md) |
| Profil-Interview — Phase 0 Interview-Struktur | [profil-interview](references/profil-interview.md) |
| Querschnitt — Methodenkritik, Aussensicht, Blinde Flecken | [querschnitt](references/querschnitt.md) |
| Methoden — Werkzeugkasten fuer Phase 5 und Querschnitt | [methoden](references/methoden.md) |
| Haltung — Radical-Candor-Sprache, Anti-Patterns, Glueck-Haltung | [haltung](references/haltung.md) |
| Sprache — Radical-Candor-Register | [sprache](references/sprache.md) |
| Anti-Patterns — wie der Prozess scheitert und was stattdessen zu tun ist | [anti-patterns](references/anti-patterns.md) |
| Funktionsschichten — warum Vision-Dokumente bewusst voneinander abweichen | [funktionsschichten](references/funktionsschichten.md) |
| Glueck — Haltung zu Glueck im Prozess | [glueck](references/glueck.md) |
| Schnittstellen — PERSONA-Fruehanstoss, Substanz-Hypothesen, Aussensicht-Konsum | [schnittstellen](references/schnittstellen.md) |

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
