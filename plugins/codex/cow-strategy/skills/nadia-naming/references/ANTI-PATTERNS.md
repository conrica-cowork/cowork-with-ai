---
name: naming-anti-patterns
date: 2026-05-31
content_digest: sha256:36196620dd1abf8a47cb8699bd9ab59a8b7c65b8db43611ca5ac8a38ac62e93c
---

# Naming — Anti-Patterns

Anti-Patterns sind Muster, die Skill-Qualitaet und Naming-Qualitaet brechen. Diese Liste vereint methodische Anti-Patterns (aus Igor, Watkins, Neumeier) mit prozessualen Patterns aus Naming-Pathologien (Lippincott, Interbrand) und Skill-spezifischen Patterns (aus Stage-1a-Review).

Jedes Pattern hat **Symptom** (woran erkennbar), **Diagnose** (warum es bricht), **Korrektur** (was stattdessen gilt).

## Methodische Anti-Patterns (Naming-Disziplin)

### 1. Generation ohne Brief

**Symptom:** Endloser Brainstorm ohne Brief-Konstanten. Kandidaten driften vom Konzept ab.

**Diagnose:** Brief ist die Sucherraum-Definition. Ohne Brief generiert das LLM (oder das Team) gegen einen impliziten Goldstandard, der niemandes Goldstandard ist.

**Korrektur:** Brief-Quality-Gate-Pass vor jeder Generation. Kein Skip.

### 2. Typen-Mix unkontrolliert

**Symptom:** Alle 8 Igor-Typen gleichzeitig in der Generation, Output-Kandidaten nicht vergleichbar.

**Diagnose:** Ohne Typen-Vorgabe wird der Auswahl-Filter beliebig. Pre-Screen kann nicht greifen.

**Korrektur:** 1–4 Typen explizit deklariert, andere ausgeschlossen. Default-Mix fuer KMU/Startup: Invented + Evocative + Experiential.

### 3. Shortlist ohne Trademark-Check

**Symptom:** 10 Kandidaten in die Validation, kein Trademark-Knock-out gelaufen.

**Diagnose:** Validation gegen rechtliche Realitaet ist Pflicht-Vorlauf. Ohne Knock-out validierst du Kandidaten, die rechtlich nicht waehlbar sind.

**Korrektur:** `research`-Quality-Gate-Pass (RESEARCH-TRADEMARK-001) Pflicht vor Validation.

### 4. Validation = Bauchgefuehl

**Symptom:** "Mir gefaellt 'Lumen' besser als 'Verticai'." Keine Raster-Anwendung.

**Diagnose:** Subjektive Praeferenz ohne Kriterien ist Voting-Trap-Vorstufe. Die geteilte Bewertungs-Sprache fehlt.

**Korrektur:** Neumeier-7 + SMILE/SCRATCH Pflicht. Jeder Kandidat traegt einen Score.

### 5. Hard-Scrutiny als Beigabe

**Symptom:** Bumper-Sticker- und Mom-Test als "mal eben". Tests werden nicht dokumentiert.

**Diagnose:** Hard-Scrutiny ist Pflicht-Pass, nicht Optionsraum. Outside-In ist die Aussenwelt-Brille; wer abkuerzt, schickt den Namen ungeprueft hinaus.

**Korrektur:** 7×PASS pro Finalist mit dokumentierter Begruendung. Eval-Negativ-Fall sichert das ab.

## Prozessuale Anti-Patterns (Naming-Pathologien)

### 6. Voting-Trap

**Symptom:** Naming-Mehrheits-Entscheid in einer Gruppe von 8+ Personen. Der durchschnittlichste Name gewinnt.

**Diagnose:** Mehrheits-Voting belohnt Konsens, nicht Mut. Distinctive Namen polarisieren — sie verlieren das Voting strukturell.

**Korrektur:** Entscheider-Kreis ≤ 3 Personen, im Brief deklariert. Kein Skill-Modus aktiviert Naming bei groesseren Gruppen.

### 7. Default-zur-Sicherheit

**Symptom:** Am Ende waehlt der Vorstand den langweiligsten Namen "weil keiner widerspricht".

**Diagnose:** Naming-Final ist Risiko-Akt. Die sichere Wahl ist die schwache Wahl. Lippincott und Igor stimmen darin ueberein — der "safe choice" ist der "lost opportunity".

**Korrektur:** Hard-Scrutiny-Bericht macht die Schwaeche der sicheren Wahl sichtbar (Distinctiveness, Memorability). Kein Final-Confirm-vor-Write ohne Bericht.

### 8. Domain-Held-Hostage

**Symptom:** Guter Name wird verworfen, weil `.com` belegt ist.

**Diagnose:** `.com`-Dogma ist 2026 aufgebrochen. Country-TLDs, Modifier-Strategien, Sub-Domain-Architekturen sind vollwertig. Wer Naming an Domain-Verfuegbarkeit knuepft, verliert die besten Kandidaten.

**Korrektur:** Domain-Strategie im Brief deklarieren (BRIEF-DOMAIN-001). Pruefe Modifier und Country-TLDs, bevor du einen Kandidaten verwirfst.

### 9. Domain-First-Trap

**Symptom:** Generation startet mit "verfuegbaren Domain-Namen" statt mit Brief-konformen Kandidaten.

**Diagnose:** Variante von Domain-Held-Hostage — Domain treibt die Generation, Brief ist nachrangig. Ergebnis: Kandidaten, die zur Domain passen, nicht zur Marke.

**Korrektur:** Brief vor Generation. Domain-Check ist `research`-Schritt, nicht Generation-Constraint.

### 10. Trademark-Full-Search im Skill leisten

**Symptom:** Skill behauptet, einen Trademark-Full-Search zu liefern. Empfehlung wirkt rechtlich verbindlich.

**Diagnose:** Full-Search ist anwaltliche Taetigkeit (Edit-Distanz-Pruefung, ähnliche Klassen, Common-Law-Recherche). Kostet 1500–5000 USD pro Jurisdiktion, dauert 2–4 Wochen.

**Korrektur:** Skill liefert **Knock-out**. Output enthaelt explizit den Hinweis: "Trademark-Full-Search durch Markenanwaeltin / Markenanwalt vor Anmeldung Pflicht."

### 11. Sprach-Screen ueberspringen fuer "nur DACH"

**Symptom:** Naming-Brief fuer Schweiz/Deutschland/Oesterreich, Sprach-Screen nur in Deutsch.

**Diagnose:** Auch im DACH-Markt schicken Kaeufer den Namen ins Englische — Pitch-Decks, Konferenz-Talks, internationale Verhandlungen. Englisch ist sekundaerer Sprachraum-Default.

**Korrektur:** BRIEF-LANGUAGE-001 verlangt mindestens 2 Sprachen — selbst bei DACH-only EN als sekundaere Pruefung.

## Skill-spezifische und Stage-1a-Anti-Patterns

### 12. Skill als Naming-Black-Box benutzen

**Symptom:** User aktiviert `end-to-end`-Modus ohne Brief-Substanz und erwartet einen Namen.

**Diagnose:** Skill ist kein Magie-Generator. Brief ist Substanz-Quelle.

**Korrektur:** Brief-Quality-Gate blockt. Modus `brief-only` wird vorgeschlagen, wenn Brief-Substanz fehlt.

### 13. Naming-Pass ohne Iteration

**Symptom:** Skill produziert einmal eine Empfehlung. User akzeptiert oder verwirft. Kein zweiter Lauf.

**Diagnose:** Naming-Goldstandard sind 2–3 Iterations-Runden. Die erste Generation legt Brief-Luecken offen, die geschaerft werden muessen.

**Korrektur:** Skill bietet nach Hard-Scrutiny-Bericht explizit eine Iteration an — "moechtest du das Brief schaerfen und einen zweiten Lauf?".

### 14. Vorab-Praeferenz fuer einen Namen

**Symptom:** User hat einen Favoriten im Kopf und manipuliert das Brief, damit der Favorit gewinnt.

**Diagnose:** Klassisches Naming-Pathology. Das Brief wird Diener der Vor-Wahl, nicht Filter des Such-Raums.

**Korrektur:** Briefing-Konsistenz-Test gegen Vorab-Statements. Bei Erkennung: Hinweis an User, das Brief unabhaengig vom Favoriten zu schaerfen.

### 15. Nice-but-naive-Trap

**Symptom:** Generation produziert einen Namen, der schoen klingt, aber im Brief nicht verlangt war. Skill nimmt ihn auf "weil er nett ist".

**Diagnose:** Briefing-Konformitaet ist Hart-Filter. "Nett" ist kein Brief-Kriterium.

**Korrektur:** Pre-Screen pruft Briefing-Konformitaet strikt — Brand-Architektur, Typ-Vorgabe, Sprachraum, Anti-Liste. Was nicht konform ist, faellt raus, auch wenn schoen.

### 16. Kultur-Test im DACH erfunden

**Symptom:** DACH-Skill macht Sprach-Screen nur Deutsch, vergisst Englisch oder andere Beziehungen.

**Diagnose:** Variante von 11, hier explizit als eigenstaendiges Pattern. Kultureller Pre-Screen ist mehr als Sprach-Screen — religioese, historische, symbolische Echos sind auch im DACH-Markt aktiv.

**Korrektur:** Cultural-Screen Pflicht in der `research`-Referenz, auch bei DACH-Brief.

### 17. Ungefilterte User-Worte uebernehmen

**Symptom:** User schlaegt einen Namens-Kandidaten vor; Skill nimmt ihn 1:1 in die Shortlist, ohne durch Quality-Gates zu schicken.

**Diagnose:** Pflicht-Regel 4 (Input-Challenge, `SKILL-GOLDSTANDARD.md` §11). User-Worte sind oft Schnellschuss — Marketing-Voice, Insider-Begriffe, Vor-Praeferenz. Sie sind kein Goldstandard.

**Korrektur:** User-vorgeschlagene Kandidaten durchlaufen Generation-Pre-Screen, Research-Gate, Validation, Hard-Scrutiny wie LLM-generierte Kandidaten. Kein Sonder-Pfad.

## Quellen

- Igor International: "Building the Perfect Beast" — Naming-Process-Anti-Patterns.
- Lippincott: Naming-Case-Studien.
- Neumeier, Marty: "Zag" Kapitel 13: "How to Name a Brand" — Anti-Pattern-Liste.
- Watkins, Alexandra: "Hello, My Name is Awesome" — SCRATCH-Negative-Pattern.
- Anti-Patterns und Input-Challenge gemäß `spec_skill-dev`.

<!-- Erweitert um Patterns 9 (Domain-First-Trap), 13 (Naming-Pass ohne Iteration), 14 (Vorab-Praeferenz), 15 (Nice-but-naive-Trap), 16 (Kultur-Test im DACH erfunden), 17 (Ungefilterte User-Worte) — Befund aus REVIEW-NAMING.md §9. -->
