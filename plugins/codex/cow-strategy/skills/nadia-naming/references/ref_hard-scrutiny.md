---
name: ref_hard-scrutiny
conrica_dev_id: 20260622-193214635-DdrSRhVDX11WK
purpose: Prüft Finalisten gegen 7 Outside-In-Pflicht-Tests (Hard-Scrutiny-Gate) und
  reduziert auf 1–2 Finalisten.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:1154d7375011ce71fa2b3a74c5ed9f3e934b2a16ac7cbd4df6fd39e40621fde2
---

# hard-scrutiny

Outside-In-Pflicht-Pass vor jeder Final-Empfehlung. Sieben enumerierte Tests, je PASS/FAIL mit Korrektur-Vorschlag. **Quality-Gate-Referenz** (`SKILL-GOLDSTANDARD.md` §11). Confirm-vor-Write der Final-Empfehlung ist erst nach **7×PASS pro Finalist** zulaessig.

Wird auch direkt von der `audit`-Referenz aufgerufen (Modus `audit`).

Pflicht-Vorlauf bei `end-to-end`-Modus: `validation`-Output (3–5 Kandidaten). Pflicht-Vorlauf bei `audit`-Modus: `audit`-Referenz mit Mini-Brief und bestehendem Namens-Kandidat.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `brief` | ja (`end-to-end`) bzw. Mini-Brief (`audit`) | Brief-Artefakt aus `briefing` oder Mini-Brief aus `audit` |
| `candidates` | ja | 3–5 Kandidaten aus `validation` oder 1 Kandidat aus `audit` |

## Outputs

| Output | Inhalt |
|---|---|
| `naming-recommendation-[entity-slug]-[YYYY-MM-DD].md` (im end-to-end-Modus) | 1–2 Finalisten mit Hard-Scrutiny-Bericht, Empfehlung, Aktivierungs-Hinweise |
| `naming-audit-[name]-[YYYY-MM-DD].md` (im audit-Modus) | Hard-Scrutiny-Bericht fuer bestehenden Kandidaten, FAIL → Action-Liste |
| Hard-Scrutiny-Gate-Befund | Pro Kandidat alle 7 Tests mit PASS/FAIL/WATCH und Begruendung |

## Akzeptanzkriterien

- Alle 7 Tests pro Kandidat dokumentiert (kein Test ueberspringbar).
- Jeder FAIL traegt konkreten Korrektur-Vorschlag — kein blosses Verdikt.
- Confirm-vor-Write erst nach **7×PASS** (oder explizit dokumentierter Schwellen-Begruendung bei WATCH).
- Reduktion 3–5 → 1–2 Finalisten (`end-to-end`-Modus).
- Aktivierungs-Hinweise im Output: Trademark-Full-Search-Auftrag, Domain-Erwerb, Brand-Architektur-Einbettung, Voice-Generator-Uebergabe.
- Das Gate **berichtet**; die Referenz schreibt das Final-Artefakt (`hard-scrutiny` selbst schreibt im `end-to-end`-Modus, `audit` schreibt im `audit`-Modus).

## Die 7 Pflicht-Tests

### Test 1 — HARD-BUMPER-001 (Bumper-Sticker-Test)

PASS-Kriterien: ≤ 12 Zeichen, klare Buchstaben, einsilbig oder zweisilbig in Brief-dominanter Sprache.

FAIL: > 12 Zeichen oder Ziffern/Sonderzeichen — Korrektur: kuerzen, Sub-Element streichen.

### Test 2 — HARD-MOM-001 (Mom-Test)

PASS-Kriterien: aussprechbar auf den ersten Versuch (≤ 2 plausible Aussprachen), buchstabierbar nach 1× Hoeren, hypothese-faehig (Anker zur Kategorie / zum Affekt).

LLM-Operationalisierung: Skill simuliert "naiven Hoerer" pro Kandidat — Aussprache-Versuch, Buchstabier-Hypothese, Kategorie-Hypothese. Mindestens 2 von 3 PASS.

FAIL: Aussprache divergiert oder Hypothese-Schritt schwach — Korrektur: vereinfachen, Konsonanten-Cluster aufloesen.

### Test 3 — HARD-CONFUSION-001 (Confusion-Risk)

PASS-Kriterien: keine "sehr nahe" Marke in Brief-Kategorie.

Stage-1a-Heuristik: LLM listet Top-10 phonetisch/visuell aehnlichste existierende Marken. Stage-1b-Tool: Soundex/Metaphone/Levenshtein-Schwellenwerte.

FAIL: Hohes Confusion-Risk — Korrektur: Phonem-Variation, Silben-Aenderung, Suffix-Wechsel.

### Test 4 — HARD-PRONOUNCE-001 (Pronouncability Across Languages)

PASS-Kriterien: pro Brief-Zielsprache eine plausible Aussprache (oder explizit deklarierte Aussprache-Lenkung).

FAIL: drei oder mehr Aussprachen in einer Sprache — Korrektur: Schreibweise anpassen oder Aussprache-Lenkung im Brand-Setup.

### Test 5 — HARD-MEMORY-001 (Memorability)

Stage-1a-Heuristik: Distinctiveness ≥ 3 + Klang-Eingaengigkeit ≥ 3.

Stage-1b-Tool: Levenshtein-Mittel gegen Top-10-Kategorie-Konkurrenten ≥ 4.

FAIL: niedrige Distinctiveness oder schlechte Klang-Eingaengigkeit — Korrektur: verdichten, Klang-Profil anpassen.

### Test 6 — HARD-NEGATIVE-001 (Negative-Sweep)

PASS-Kriterien: keine kritischen Echos in Brief-Zielsprachen.

LLM-Operationalisierung: pro Sprache LLM-Prompt fuer Slang/Vulgaer/politische/historische Echos und Wortspiele.

FAIL: kritisches Echo — Korrektur: Phonem-Variation oder Cultural-Sensitivity-Pruefung.

### Test 7 — HARD-FUTURE-001 (5-Year-Future-Test)

Drei Szenarien:

1. Skalierung (Faktor 10)
2. Internationalisierung (3 neue Maerkte)
3. Produkt-Erweiterung (angrenzende Kategorie)

PASS-Kriterien: traegt in ≥ 2 von 3 Szenarien.

FAIL: trifft in 2+ Szenarien Wahrscheinlichkeit > 30 % und traegt nicht — Korrektur: restriktive Elemente entfernen.

## Vorgehen

### A — Pro Kandidat die 7 Tests durchlaufen

Pro Kandidat alle 7 Tests dokumentieren (PASS / WATCH / FAIL mit Begruendung).

### B — Hard-Scrutiny-Bericht

Konsolidierter Bericht pro Kandidat (Format siehe `library/assets/naming/hard-scrutiny-report-template.md`).

### C — Reduktion und Empfehlung

`end-to-end`-Modus: Reduktion 3–5 → 1–2 Finalisten. Pro Finalist: PRIMAER / SEKUNDAER-Empfehlung mit Begruendung.

`audit`-Modus: Bericht fuer den einen User-Kandidaten. Bei FAIL: Action-Liste (was korrigieren? Neu-Naming notwendig? Strategie-Anpassung?).

### D — Aktivierungs-Hinweise (`end-to-end`)

Im Final-Output:

1. Trademark-Full-Search-Auftrag an Markenanwaeltin / Markenanwalt fuer Finalist 1 (Klassen aus Brief).
2. Domain-Erwerb / Sub-Domain-Architektur fuer den gewaehlten Strategie-Pfad.
3. Brand-Architektur-Einbettung — konkret (Mutter-Marke-Anker, Endorsement-Logik).
4. Uebergabe an `bruno-branding` fuer Voice-Anker rund um Final-Namen.

### E — Confirm-vor-Write

Erst nach 7×PASS pro Finalist und User-Bestaetigung: Final-Output schreiben.

## Anti-Patterns dieser Referenz

- Hard-Scrutiny als "schnellen Check" durchfuehren — alle 7 Tests sind Pflicht.
- Validation-Score als Ersatz fuer Hard-Scrutiny — Inside-Out ersetzt nicht Outside-In.
- Soundex-/Metaphone-Werte naiv vom LLM rechnen lassen ohne Tool.
- FAIL ohne Korrektur-Vorschlag stehen lassen.
- Hard-Scrutiny ueberspringen "weil das Brief klar war".
- Confirm-vor-Write vor 7×PASS.
- Default-zur-Sicherheit: den langweiligsten Finalisten waehlen, weil keiner widerspricht.

## Vertiefung

Volle Methodik (Bumper-Sticker-Test, Mom-Test, 7×PASS-Detail): [Hard-Scrutiny-Methodik](HARD-SCRUTINY-METHODIK.md).
