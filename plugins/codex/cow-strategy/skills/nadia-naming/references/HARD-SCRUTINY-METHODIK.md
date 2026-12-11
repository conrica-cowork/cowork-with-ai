---
name: naming-hard-scrutiny-methodik
date: 2026-05-31
content_digest: sha256:5e08f6b58862d859a3fa2d8d1e7b23280e83e66f69f5aab47c98239f547ae469
---

# Hard-Scrutiny-Methodik

Hard-Scrutiny ist die letzte Aussen-Brille vor Final-Empfehlung. Sieben Pflicht-Tests pruefen den Namen aus **Kaeufer-, Markt- und Zukunfts-Perspektive**. Wer hier abkuerzt, schickt den Namen ungeprueft in die Welt.

**Hinweis zur Trennlinie:** Validation ist Inside-Out (Berater-Bewertung gegen Raster). Hard-Scrutiny ist Outside-In (was haelt der Kaeufer / Markt / die Zukunft aus). Beide Stufen sind nicht-substituierbar.

**Stage-1a-Operationalisierung:** Die Tests sind **heuristisch-LLM-basiert** in Stage-1a. Statistische Tools (Soundex, Metaphone, Levenshtein) sind Stage-1b-Ergaenzung (`soundex-metaphone-tool.py`). Bis dahin: LLM-Beurteilung mit ehrlicher Methoden-Kennzeichnung.

## Die 7 Pflicht-Tests

### Test 1 — Bumper-Sticker-Test (Neumeier)

**Frage:** Wenn der Name in 40 mm Schrift auf einem Aufkleber an einem vorbeifahrenden Auto vorbei kommt, wird er erfasst, erinnert, ausgesprochen?

**Heuristische PASS-Kriterien:**

- ≤ 12 Zeichen (Standard-Bumper-Sticker-Lesbarkeit)
- Klare Buchstaben-Form (keine Ziffern, keine Sonderzeichen, keine ungewoehnlichen Umlaute in Hauptmaerkten)
- Einsilbig oder zweisilbig in der dominanten Sprache des Briefs

**FAIL-Beispiele:**

- "Klar-Plus-Solutions GmbH" (21 Zeichen, drei Wortteile) — FAIL
- "Verticai" (8 Zeichen, zweisilbig, klare Buchstaben) — PASS
- "X-7CompTech" (Ziffer, Bindestrich) — FAIL

**Korrektur-Vorschlag bei FAIL:** Kuerzen, Sub-Element streichen, Initialform pruefen (z. B. "K+S" statt "Klar-Plus-Solutions").

### Test 2 — Mom-Test / Friends-Test

**Frage:** Wenn der Name am Telefon einer Person ohne Domaenen-Vorkenntnis genannt wird, kann sie ihn (a) nachsprechen, (b) buchstabieren, (c) eine Hypothese formulieren, was die Marke macht?

**Heuristische PASS-Kriterien:**

- (a) Aussprechbar auf den ersten Versuch — nicht > 2 plausible Aussprachen
- (b) Buchstabierbar nach 1× Hoeren — keine Doppel-Konsonanten in unklarer Position, keine versteckten stummen Buchstaben
- (c) Hypothese-faehig — der Name traegt einen Anker zur Kategorie oder zum Affekt

**LLM-Operationalisierung:** Pro Kandidat simuliert das LLM einen "naiven Hoerer" — keine Naming-Vorbildung, kein Brief-Wissen. Liefert: Aussprache-Versuch, Buchstabier-Hypothese, Kategorie-Hypothese. Mindestens 2 von 3 PASS.

**FAIL-Beispiel:**

- "Phytoceutiqua" → naive Aussprache divergiert (Phy-to-ZEU-ti-kua vs. PHIT-o-zoo-TIK-wa), Buchstabier-Schwierigkeit, Kategorie-Hypothese unklar.

**Korrektur-Vorschlag:** Vereinfachen, Konsonanten-Cluster aufloesen, Anker-Bedeutung naeher legen.

### Test 3 — Confusion-Risk-Analyse

**Frage:** Wie nahe ist der Kandidat phonetisch oder visuell an existierenden Marken in derselben Kategorie und angrenzenden Kategorien?

**Stage-1a-Heuristik (LLM):**

- LLM listet die 10 phonetisch oder visuell aehnlichsten existierenden Marken (in Brief-Kategorie + 1 angrenzender Kategorie).
- Pro aehnlicher Marke: Distanz-Bewertung (sehr nah / nah / mittlere Distanz).
- PASS: keine Marke "sehr nah" in Brief-Kategorie.

**Stage-1b-Tool-Variante (mit `soundex-metaphone-tool.py`):**

- Soundex-Code und Metaphone-Code pro Kandidat berechnen.
- Levenshtein-Distanz zu Top-10-Konkurrenten.
- Schwelle: Soundex-Match in Kategorie → FAIL. Levenshtein < 3 → Watch.

**FAIL-Beispiel:**

- "Klar-Plus" in Beratungs-Kategorie — phonetisch nahe an "ClearPlus", "PlusKlar", "Klaerwerk Plus" → Confusion-Risk hoch.

**Korrektur-Vorschlag:** Phonem-Variation, Silben-Aenderung, Suffix-Wechsel.

### Test 4 — Pronouncability Across Languages

**Frage:** Kann ein durchschnittlicher Sprecher in jeder Brief-Zielsprache den Namen ohne Hilfe aussprechen?

**Heuristische PASS-Kriterien:**

- Pro Zielsprache maximal eine plausible Aussprache.
- Wenn zwei plausible Aussprachen existieren: explizite Aussprache-Lenkung im Brand-Setup (Logo-Anhaeger, IPA in Press-Kit).
- Keine Tonsprachen-Konflikte (Mandarin, Vietnamesisch — der gleiche Klang traegt drei Bedeutungen je nach Ton).

**LLM-Operationalisierung:** Pro Zielsprache eine Aussprache-Hypothese, mit Annotation "konsistent / variabel".

**FAIL-Beispiel:**

- "Verticai" — im Englischen "vur-TI-kai", im Deutschen "ver-ti-KAI", im Franzoesischen "ver-ti-SAY". Drei Aussprachen, alle plausibel → FAIL ohne Lenkung.

**Korrektur-Vorschlag:** Schreibweise so anpassen, dass eine Aussprache dominiert, oder Aussprache-Lenkung im Brief verankern.

### Test 5 — Memorability (Coding-Theory)

**Frage:** Wird der Name nach 24h und 7d von einer Probanden-Gruppe erinnert?

**Stage-1a-Heuristik (LLM):**

- **Distinctiveness-Score gegen Kategorie-Norm:** Wie unterschiedlich ist der Name vom durchschnittlichen Kategorie-Namen? LLM liefert 1–5-Bewertung.
- **Klang-Eingaengigkeit:** Wenige Silben, klare Rhythmen, kein Schwa-Kollaps in unbetonten Silben.

**PASS-Kriterium:** Distinctiveness ≥ 3 + Klang-Eingaengigkeit ≥ 3.

**Stage-1b-Tool-Variante:** Levenshtein-Mittel gegen Top-10-Kategorie-Konkurrenten ≥ 4.

**FAIL-Beispiel:**

- "Klar-Plus-Solutions" in Beratungs-Kategorie — Distinctiveness 2/5 (generischer Stapel), Klang-Eingaengigkeit 2/5 (drei Substantive ohne Rhythmus) → FAIL.

**Korrektur-Vorschlag:** Verdichten auf eine Wurzel, Klang-Profil anpassen.

### Test 6 — Negative-Sweep

**Frage:** Welche negativen Echos, Wortspiele, Verballhornungen sind im Namen?

**Stage-1a-Heuristik (LLM):**

- Pro Zielsprache: Slang-Echos, Vulgaer-Echos, politische / historische Echos.
- Reddit-/Forum-Suche-Simulation: "Was wuerde ein Internet-Wortspieler aus diesem Namen machen?"
- LLM-Prompt: "Welche negativen Konnotationen, Wortspiele, Verballhornungen sind mit dem Namen 'X' in Sprache 'Y' moeglich? Liste alle plausiblen."

**PASS-Kriterium:** Keine kritischen Echos in Brief-Zielsprachen.

**FAIL-Beispiel:**

- "Cumshot" als Markenname (real existierendes Beispiel im Vor-Web-Zeitalter) — Slang-Echo offensichtlich.
- Subtiler: "Phoebus" — in Tag-Slang-Lexika belegt mit unklarem Echo.

**Korrektur-Vorschlag:** Phonem-Variation, andere Wortwurzel, Cultural-Sensitivity-Pruefung.

### Test 7 — 5-Year-Future-Test

**Frage:** Traegt der Name in 5 Jahren noch — bei Skalierung, Internationalisierung, Produkt-Erweiterung?

**Drei Szenarien (alle zu pruefen):**

1. **Skalierung:** Die Marke waechst um Faktor 10. Traegt der Name? (Boston-Chicken-Frage)
2. **Internationalisierung:** Die Marke geht in 3 neue Maerkte. Traegt der Name dort?
3. **Produkt-Erweiterung:** Die Marke launcht in einer angrenzenden Kategorie. Traegt der Name?

**PASS-Kriterium:** Name traegt in **mindestens 2 von 3 Szenarien**. Wenn zwei Szenarien Wahrscheinlichkeit > 30 % haben und der Name in ihnen nicht traegt, FAIL.

**LLM-Operationalisierung:** Pro Szenario eine Hypothese mit Pass/Fail-Bewertung und Begruendung.

**FAIL-Beispiel:**

- "Boston Chicken" → Internationalisierung (Bosch ist DE-Sache), Produkt-Erweiterung (Steak/Pasta in Boston Chicken unmoeglich) → FAIL in 2 von 3.
- "Klar-Plus-Solutions GmbH" → Skalierung (GmbH-Anhang macht globale Skalierung muehsam), Internationalisierung ("Klar" ist deutsch, in EN unklar), Produkt-Erweiterung (Solutions sagt nichts ueber Erweiterungs-Faehigkeit) → FAIL in 3 von 3.

**Korrektur-Vorschlag:** Restriktive Elemente entfernen (Geografie, Kategorie-spezifische Sub-Worte), Skalierungs-Fit pruefen.

## Pflicht-Eigenschaften des Hard-Scrutiny-Gates

- **Alle 7 Tests laufen.** Kein Test wird uebersprungen.
- **Pro Kandidat alle Tests dokumentiert** — PASS oder FAIL mit Begruendung.
- **FAIL traegt Korrektur-Vorschlag** — entweder Kandidat anpassen oder Kandidat ausschliessen.
- **Confirm-vor-Write erst nach 7×PASS pro finalem Kandidat.**
- Reduktion 3–5 → 1–2 Finalisten.
- Das Gate **berichtet**; die `hard-scrutiny`-Referenz schreibt den Hard-Scrutiny-Bericht.

## Beispiel-Bericht-Struktur

```
Kandidat: Lumen
  Test 1 — Bumper-Sticker:  PASS — 5 Zeichen, klare Buchstaben, einsilbig
  Test 2 — Mom-Test:         PASS — eine Aussprache; Buchstabierbar; Hypothese "etwas mit Licht"
  Test 3 — Confusion-Risk:   WATCH — 'Lumen' ist als Software-Marke belegt (anderer Kategorie); pruefen
  Test 4 — Pronouncability:  PASS — DE/EN/FR alle "LU-men"
  Test 5 — Memorability:     PASS — Distinctiveness 4/5 in Beratungs-Kategorie
  Test 6 — Negative-Sweep:   PASS — Lumen ist Latein-Licht; keine Slang-Echos
  Test 7 — 5-Year-Future:    PASS in 3/3 — skalierbar, international tragend, Produkt-erweiterungsfaehig
  Empfehlung: FINALIST 1 (mit Trademark-Klassen-Klaerung wegen Software-Treffer)

Kandidat: Klar-Plus-Solutions GmbH
  Test 1 — Bumper-Sticker:  FAIL — 21 Zeichen, drei Wortteile
  Test 2 — Mom-Test:         FAIL — Aussprache klar, aber Hypothese-Schritt schwach
  Test 3 — Confusion-Risk:   FAIL — phonetisch nahe an "ClearPlus", "Klaerwerk Plus"
  Test 4 — Pronouncability:  PASS in DE; FAIL in EN (Klar?)
  Test 5 — Memorability:     FAIL — Distinctiveness 2/5
  Test 6 — Negative-Sweep:   PASS
  Test 7 — 5-Year-Future:    FAIL in 3/3
  Empfehlung: AUSSCHEIDEN — 6/7 FAIL
```

## Anti-Patterns

- Hard-Scrutiny als "schnellen Check" durchfuehren — alle 7 Tests sind Pflicht.
- Validation-Score als Ersatz fuer Hard-Scrutiny — Inside-Out ersetzt nicht Outside-In.
- Soundex-/Metaphone-Werte naiv vom LLM rechnen lassen — heuristische Klang-Beurteilung ist Stage-1a-Realismus, Tool ist Stage-1b.
- FAIL ohne Korrektur-Vorschlag stehen lassen.
- Hard-Scrutiny ueberspringen "weil das Brief klar war" — Brief-Klarheit korreliert nicht mit Aussenwelt-Tauglichkeit.

## Quellen

- Neumeier, Marty: "Zag — The Number-One Strategy of High-Performance Brands". New Riders, 2006. ("Bumper Sticker Test")
- Lippincott, "Naming Process" — Mom-Test-Methodik.
- Soundex, Metaphone, Double-Metaphone — Lawrence Philips, 1990 / 2000.
- "Coding-Theory" Distinctiveness: Recall-Studien in Sprachpsychologie (Sapir, Lockwood/Dingemanse).

<!-- Stage-1a-Stub: Soundex/Metaphone/Levenshtein-Berechnung erfolgt in Stage-1a heuristisch ueber LLM-Bewertung. Stage-1b ergaenzt `soundex-metaphone-tool.py` mit Bash-Tool-Aufruf und konkreten Schwellenwerten. -->
