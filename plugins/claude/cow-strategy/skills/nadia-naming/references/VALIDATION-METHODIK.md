---
name: naming-validation-methodik
date: 2026-05-31
content_digest: sha256:02578726de7f8e0b5b9eaac242b24c301dcefb8d44ccfc0079a69008bc046024
---

# Validation-Methodik

Validation reduziert die Shortlist (10–20 Kandidaten aus `research`) auf 3–5 Kandidaten ueber **Inside-Out-Bewertung** — der Berater bewertet jeden Kandidaten gegen ein vorgegebenes Raster. Zwei Raster werden kombiniert: Neumeier-7 und SMILE/SCRATCH.

**Hinweis zur Trennlinie:** Validation ist Inside-Out (Berater-Bewertung). Hard-Scrutiny ist Outside-In (Kaeufer-/Markt-/Zukunfts-Pruefung). Beide sind noetig — Validation filtert nach Kriterien, Hard-Scrutiny stresst nach Aussenwelt.

## Raster 1 — Neumeier-7

Aus Marty Neumeiers "Zag" (2006). Sieben Kriterien, je 1–5 Punkte. Maximalpunktzahl 35.

| Kriterium | Definition | Skala-Anker (1 / 3 / 5) |
|---|---|---|
| **Distinctiveness** | Hebt sich der Name von Konkurrenz ab? | 1 = generisch im Kategorie-Sound / 3 = unterscheidbar / 5 = singulaer in Kategorie |
| **Brevity** | Kurz, einpraegsam, easy-to-type? | 1 = > 12 Zeichen / 3 = 7–12 / 5 = ≤ 6 |
| **Appropriateness** | Passt zum Business ohne es einzuschraenken? | 1 = restriktiv (Boston-Chicken-Problem) / 3 = passend, aber begrenzt / 5 = passend und skalierbar |
| **Easy Spelling and Pronunciation** | Ohne Erklaerung lesbar und aussprechbar? | 1 = drei plausible Aussprachen / 3 = zwei / 5 = eindeutig |
| **Likability** | Klang sympathisch? (Hier fliesst Sound-Symbolism-Heuristik ein.) | 1 = abstossend oder steril / 3 = neutral / 5 = warm/krachend/anziehend (je nach Brief) |
| **Extendibility** | Spielraum fuer Slogans, Sub-Lines, Wortspiele? | 1 = abgeschlossen, keine Slogans denkbar / 3 = einige Slogans denkbar / 5 = Slogan-Generator |
| **Protectability** | Trademark-sicherbar? | 1 = generisch oder belegt / 3 = klassen-belegt aber anders / 5 = clear in allen Brief-Klassen |

**Scoring-Konvention:**

- Pro Kandidat 7 Werte (1–5), Summe 7–35.
- Mindest-Schwelle fuer Final-Auswahl-Erlaubnis: **≥ 25 (5er-Durchschnitt > 3.5)**.
- Kein Kriterium darf < 2 sein (Hard-Block).
- Likability ist subjektiv — durch Mom-Test (Hard-Scrutiny) korrigiert.

**Anti-Pattern:** Neumeier-7 als alleinige Validation. Kriterien ueberschneiden sich teilweise (Brevity ↔ Easy Pronunciation). Daher SMILE/SCRATCH ergaenzend.

## Raster 2 — SMILE / SCRATCH (Alexandra Watkins)

Aus "Hello, My Name is Awesome — How to Create Brand Names That Stick" (Berrett-Koehler, 2014). 13 Pass/Fail-Kriterien — 5 was der Name HABEN soll (SMILE), 7 was er NICHT haben soll (SCRATCH).

### SMILE (Pass = positive Eigenschaft erfuellt)

| Kuerzel | Kriterium | PASS-Kriterium |
|---|---|---|
| **S**uggestive | evoziert die Brand-Erfahrung | Hoerer ahnt, was die Marke macht, ohne Erklaerung |
| **M**eaningful | Kaeufer "kriegen es" | Bedeutung ist im Mund des Kaeufers, nicht des Beraters |
| **I**maginative | kreativ, distinkt | nicht Trittbrett auf existierende Kategorie-Norm |
| **L**egs | traegt Story, Kampagnen, Visualitaet | mindestens 2 plausible Visual-/Story-Aufhaenger |
| **E**motional | resoniert | Affekt ist eindeutig (Brief-Tonalitaet trifft) |

### SCRATCH (Pass = negative Eigenschaft NICHT vorhanden)

| Kuerzel | Kriterium | PASS-Kriterium (Negative-Check) |
|---|---|---|
| **S**piling-challenged | Buchstabier-Probleme ("looks like a typo") | maximal eine plausible Schreibweise |
| **C**opycat | generisch, Trittbrett | kein Konkurrenz-Echo in Klang oder Schrift |
| **R**estrictive | kategorial oder geografisch zu eng (Boston Chicken-Problem) | Skalierungs-Test in Brief-5-Jahres-Hypothese besteht |
| **A**nnoying | gezwungen, forciert | Klingt nicht aufgesetzt, kein Wortspiel-Bemuehen |
| **T**ame | flach, vergessbar | Distinctiveness ≥ 3 (Neumeier-Vergleich) |
| **H**ard-to-pronounce | phonetisch unklar | nicht > 2 plausible Aussprachen |
| **C**rude | vulgaer oder peinlich | kein Slang-Echo, kein Tabu-Treffer |

**Scoring-Konvention:**

- Pro Kandidat: 5 SMILE-Bewertungen (PASS/FAIL) + 7 SCRATCH-Bewertungen (PASS/FAIL).
- Mindest-Schwelle: **≥ 4/5 SMILE PASS + ≥ 6/7 SCRATCH PASS** fuer Final-Auswahl-Erlaubnis.
- Crude-FAIL ist Hard-Block (Kandidat raus).
- Copycat-FAIL ist Hard-Block.

## Validation-Matrix (Kombination)

Output von `validation` ist eine **Validation-Matrix** — Tabelle mit Kandidaten in Zeilen, allen 20 Kriterien (7 Neumeier + 13 SMILE/SCRATCH) in Spalten. Beispiel:

```
Kandidat   | N-Sum | SMILE PASS | SCRATCH PASS | Empfehlung
-----------|-------|------------|--------------|--------------
Lumen      | 29    | 5/5        | 7/7          | Top-3
Verticai   | 26    | 4/5        | 6/7          | Top-3
Brox       | 22    | 3/5        | 5/7          | Out (N-Sum < 25)
Klar-Plus  | 18    | 2/5        | 3/7          | Out (multi-FAIL)
```

Reduktion auf 3–5 nach kombiniertem Score. Bei Patt-Situationen: Brief-Tonalitaets-Naehe entscheidet.

## Sound-Symbolism-Sub-Schritt

Pro Kandidat eine kurze Klang-Charakterisierung (siehe `SOUND-SYMBOLISM.md`):

> "Lumen — 2 Sonoranten (l, m, n), offener Vokal (u). Klang-Charakter: weich, vertraut, hell. Brief-Tonalitaet 'warm + premium' → passt."

Diese Notiz fliesst in den Neumeier-7-Punkt "Likability" als beratender Input ein. **Kein separater Test** — der Hinweis ist Inside-Out-Heuristik, nicht messbarer Pflicht-Pass.

## Anti-Patterns in Validation

- Neumeier-7-Score ohne SMILE/SCRATCH — Kriterien ueberlappen, Bewertung wird unschaerfer.
- Likability als Solo-Test — subjektiv, braucht Korrektur durch Mom-Test (Hard-Scrutiny).
- Bauchgefuehl-Validation — ohne Raster bleibt Validation Geschmackssache.
- Validation als Voting in grosser Gruppe — Anti-Pattern "Voting-Trap", siehe `ANTI-PATTERNS.md`.

## Quellen

- Neumeier, Marty: "Zag — The Number-One Strategy of High-Performance Brands". New Riders, 2006.
- Watkins, Alexandra: "Hello, My Name is Awesome — How to Create Brand Names That Stick". Berrett-Koehler, 2014.
