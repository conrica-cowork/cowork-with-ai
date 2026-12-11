---
name: ref_briefing
conrica_dev_id: 20260622-193214635-2mMBKAt8NJb3a
purpose: Strukturiert das 12-Element-Naming-Brief und prüft 12 Pflicht-Tests (Brief-Quality-Gate)
  vor Generation.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:897c816cfadbcef0e13c01e7cc6d066d6056811abaa8df0799d8ae7fecc6615d
---

# briefing

Strukturiert das Naming-Brief (12 Pflicht-Elemente) und prueft es gegen das Brief-Quality-Gate (12 Pflicht-Tests). Pflicht-Vorlauf fuer jede Generation. Liefert einen Befund mit Korrektur-Vorschlag pro FAIL; schreibt das Brief-Artefakt nach **12×PASS** im Confirm-vor-Write.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `entity_type` | ja | Eine von sechs Kategorien (Corporate / Produktlinie / Produkt / Feature / Service / Projekt) |
| `buyer_persona` | ja | Rolle + Sprache + Kauf-Kontext (mindestens 3 Attribute) |
| `category_competitors` | ja | Mindestens 3 Wettbewerber-Namen mit Naming-Charakter-Hypothese |
| `positioning` | ja | Onlyness-Statement (max. 2 Saetze) — optional aus Workspace-POSITIONING-File geladen |
| `brand_architecture` | ja | Eine von vier Optionen (Monolithic / Endorsed / Branded / Hybrid) |
| `igor_types` | ja | 1-4 Typen aus den 8 Igor-Typen explizit (Default-Mix: Invented + Evocative + Experiential) |
| `tonality` | ja | Pro Klang-Achse eine Position (Geschwindigkeit, Waerme, Praezision, Register, Ernsthaftigkeit) |
| `language_realms` | ja | Mindestens 2 Sprachen (selbst bei DACH-only: DE + EN als sekundaer) |
| `domain_strategy` | ja | Eine von vier Strategien (.com-Pflicht / Country-TLD / Modifier / Sub-Domain) |
| `trademark_classes` | ja | Mindestens eine Nizza-Klasse mit Heute + 5-Jahres-Hypothese |
| `anti_list` | optional | Verbotene Namen, Klang-Raeume, Konkurrenz-Echos — mindestens 3 Eintraege oder explizit "keine" |
| `decision_architecture` | ja | Entscheider-Kreis ≤ 3 Personen + Final-Datum |
| `positioning_file` | optional | Existierendes POSITIONING-File im Workspace (fuer Konsistenz-Test BRIEF-POSITIONING-002) |

## Outputs

| Output | Inhalt |
|---|---|
| `naming-brief-[entity-slug]-[YYYY-MM-DD].md` | Brief mit allen 12 Elementen + Brief-Quality-Gate-Pass-Vermerk |
| Brief-Gate-Befund | pro Element und pro Pflicht-Test PASS/FAIL; bei FAIL ein konkreter Korrektur-Vorschlag |

## Akzeptanzkriterien

- Alle 12 Brief-Elemente erfasst.
- Alle 12 Brief-Quality-Gate-Tests gelaufen.
- Jedes FAIL traegt einen konkreten Korrektur-Vorschlag — kein blosses Verdikt.
- Confirm-vor-Write erst nach **12×PASS**; bei FAIL Korrektur-Iteration mit User-Bestaetigung.
- Bei vorhandenem POSITIONING-File: Konsistenz-Test gelaufen (BRIEF-POSITIONING-002).
- User-Wort-Filter aktiv: kein User-Begriff wandert 1:1 ins Brief ohne Brief-Quality-Gate-Pruefung.

## Vorgehen

### A — Erfassung der 12 Brief-Elemente

Sequenziell, je mit AskUserQuestion. Bei jedem Element gegen Anti-Patterns pruefen (siehe `ANTI-PATTERNS.md`):

1. Entitaet-Typ deklarieren
2. Kaeufer-Persona mit 3 Attributen erfassen
3. Wettbewerber-Liste (≥3) mit Naming-Charakter-Hypothese
4. Onlyness-Statement (max. 2 Saetze) — bei POSITIONING-File-Vorhandensein: dort lesen, konsistent halten
5. Brand-Architektur waehlen
6. Typen-Vorgabe (1–4 Igor-Typen) — Default-Mix vorschlagen, bestaetigen lassen
7. Tonalitaets-Achsen (5 Positionen)
8. Sprachraeume (≥2 Sprachen — Pflicht-Sub-Element Englisch bei DACH)
9. Domain-Strategie waehlen
10. Trademark-Klassen (Nizza) mit Heute + 5-Jahres-Hypothese
11. Anti-Liste (≥3 Eintraege oder explizit "keine")
12. Entscheidungs-Architektur (Kreis ≤ 3 + Datum)

### B — Brief-Quality-Gate (12 Pflicht-Tests)

Alle PASS vor Confirm-vor-Write. Bei FAIL Korrektur-Iteration mit User.

| # | Test | PASS-Kriterium | Korrektur bei FAIL |
|---|---|---|---|
| BRIEF-ENTITY-001 | Entitaet-Typ einer der sechs | konkrete Kategorie | nachfragen mit Kategorien-Liste |
| BRIEF-BUYER-001 | Kaeufer mit 3 Attributen | Rolle + Sprache + Kauf-Kontext | konkrete Rolle einfordern, nicht "B2B" |
| BRIEF-COMPETITION-001 | ≥3 Wettbewerber mit Hypothese | je Hypothese, warum der Name funktioniert | 3 Konkurrenten nachfordern |
| BRIEF-POSITIONING-001 | Onlyness-Statement vorhanden | max. 2 Saetze, kein Buzzword-Stapel | konkrete Onlyness einfordern |
| BRIEF-POSITIONING-002 | Konsistenz mit POSITIONING-File | bei vorhandenem File: kein Widerspruch zu POSITIONING.WOW | Brief anpassen oder POSITIONING revidieren |
| BRIEF-ARCHITECTURE-001 | Brand-Architektur deklariert | eine der vier Optionen | Default Monolithic vorschlagen |
| BRIEF-TYPES-001 | 1-4 Typen explizit | aus den 8 Igor-Typen | Default-Mix vorschlagen |
| BRIEF-TONALITY-001 | 5 Klang-Achsen-Positionen | je eine Position pro Achse | Achsen-Fragen stellen |
| BRIEF-LANGUAGE-001 | ≥2 Sprachen | bei DACH: EN als sekundaer | EN ergaenzen |
| BRIEF-DOMAIN-001 | Domain-Strategie explizit | eine der vier Strategien | Strategie ausformulieren |
| BRIEF-TRADEMARK-001 | ≥1 Nizza-Klasse mit Heute + 5J | konkrete Klassen-Nummer | mindestens primaere Klasse benennen |
| BRIEF-DECISION-001 | Entscheider ≤ 3 + Datum | konkret benannt | 3-Personen-Sub-Komitee bestimmen |

### C — User-Wort-Filter

Jeder vom User vorgeschlagene Begriff (insbesondere bei Element 4 Onlyness, Element 7 Tonalitaet, Element 11 Anti-Liste) durchlaeuft den User-Wort-Filter (analog `outside-in-gate` Test 6):

1. Anti-Wording-Pruefung (gegen `brand_definition` falls vorhanden)
2. Kaeufer-Mund-Test (Element 2-konform?)
3. Tautologie-Filter

Bei FAIL: Korrektur-Variante vorschlagen, User entscheidet. **Nie 1:1 uebernehmen.**

### D — Confirm-vor-Write

Erst nach 12×PASS und User-Bestaetigung: Brief-Artefakt schreiben (`naming-brief-[entity-slug]-[YYYY-MM-DD].md`).

## Anti-Patterns dieser Referenz

- Brief als Checkliste abhaken statt Discovery-Arbeit leisten.
- POSITIONING-File ignorieren, wenn vorhanden (Konsistenz-Test).
- User-Worte 1:1 ins Brief uebernehmen (Test 17 in ANTI-PATTERNS.md).
- "Wir entscheiden das spaeter" — Brief-Element offen lassen.
- Implizite `.com`-Annahme.
- Confirm-vor-Write vor 12×PASS.

## Vertiefung

Volle Methodik (Detail, Quality-Gate, Beispiele): [Naming-Briefing — Methodik](BRIEFING-METHODIK.md).
