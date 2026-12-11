---
name: ref_validation
conrica_dev_id: 20260622-193214635-7FPa5TJdtrqiK
purpose: Bewertet die Shortlist gegen Neumeier-7 und SMILE/SCRATCH und reduziert auf
  3–5 Kandidaten.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:7c64546dd65fe7e38be7af3caf90ff7f2155f37a48f4ca6a945d7ab37e7c2c17
---

# validation

Bewertet Shortlist-Kandidaten (aus `research`, 10–20) gegen die kombinierte Validation-Matrix (Neumeier-7 + SMILE/SCRATCH) und reduziert auf 3–5 Kandidaten. **Inside-Out-Bewertung** — der Berater bewertet gegen ein Raster. Kein Quality-Gate; deskriptive Score-Matrix als Output.

Pflicht-Vorlauf: `research`-Quality-Gate-Pass (3×PASS pro Kandidat).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `brief` | ja | Brief-Artefakt aus `briefing` |
| `shortlist` | ja | Shortlist aus `research` (10–20 Kandidaten mit Status-Annotationen) |

## Outputs

| Output | Inhalt |
|---|---|
| `naming-validation-[entity-slug]-[YYYY-MM-DD].md` | 3–5 Kandidaten nach Validation, mit Neumeier-7-Score, SMILE/SCRATCH-Pass-Matrix, Sound-Symbolism-Notiz |

## Akzeptanzkriterien

- Pro Shortlist-Kandidat ein vollstaendiger Neumeier-7-Score (7 Werte, Summe 7–35).
- Pro Shortlist-Kandidat eine vollstaendige SMILE/SCRATCH-Pass-Matrix (5 SMILE + 7 SCRATCH).
- Pro Shortlist-Kandidat eine Sound-Symbolism-Notiz (heuristisch, kein PASS/FAIL).
- Mindest-Schwellen fuer Final-Auswahl-Erlaubnis: Neumeier-7-Summe ≥ 25, kein Einzelkriterium < 2, ≥ 4/5 SMILE PASS, ≥ 6/7 SCRATCH PASS.
- Crude-FAIL und Copycat-FAIL sind Hard-Blocks (Kandidat raus).
- Reduktion auf 3–5 Kandidaten.

## Vorgehen

### A — Neumeier-7-Scoring pro Kandidat

7 Kriterien, je 1–5 Punkte (Skala-Anker siehe [VALIDATION-METHODIK.md](VALIDATION-METHODIK.md)):

- Distinctiveness
- Brevity
- Appropriateness
- Easy Spelling and Pronunciation
- Likability
- Extendibility
- Protectability

### B — SMILE/SCRATCH-Pass-Matrix pro Kandidat

5 SMILE-Bewertungen (PASS/FAIL):

- Suggestive, Meaningful, Imaginative, Legs, Emotional

7 SCRATCH-Bewertungen (PASS/FAIL, Negative-Check):

- Spiling-challenged, Copycat, Restrictive, Annoying, Tame, Hard-to-pronounce, Crude

### C — Sound-Symbolism-Sub-Schritt

Pro Kandidat eine kurze Klang-Charakterisierung (heuristisch):

- Phonem-Kategorisierung (plosiv-lastig / sonorant-lastig / frikativ-lastig)
- Vokal-Charakter (kurz / lang, hell / dunkel)
- Affekt-Brief-Abgleich (passt der Klang zur Brief-Tonalitaet?)

Diese Notiz fliesst in Neumeier-7-Likability als beratender Input ein. Kein separater Test.

### D — Validation-Matrix konsolidieren

Tabelle mit Kandidaten in Zeilen, allen 20 Kriterien in Spalten. Empfehlungs-Spalte (Top-3 / Top-5 / Out).

### E — Reduktion auf 3–5

Nach kombiniertem Score und Hard-Block-Filter (Crude-FAIL, Copycat-FAIL, Neumeier-Einzel < 2): Reduktion auf 3–5 Kandidaten fuer `hard-scrutiny`.

### F — Confirm-vor-Write

Validation-Datei nach User-Bestaetigung schreiben.

## Anti-Patterns dieser Referenz

- Neumeier-7-Score ohne SMILE/SCRATCH.
- Likability als Solo-Test.
- Bauchgefuehl-Validation ohne Raster.
- Validation als Voting in grosser Gruppe (Anti-Pattern Voting-Trap).
- Sound-Symbolism als Pflicht-Test missdeuten — er ist heuristisch, beratender Input.
- Crude- oder Copycat-FAIL nicht als Hard-Block durchsetzen.
