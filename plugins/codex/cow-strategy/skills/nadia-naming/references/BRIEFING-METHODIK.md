---
name: naming-briefing-methodik
date: 2026-05-31
content_digest: sha256:93abd32b613393412dd1a8d7b0d2a441cd965b3c73f6272a0dc43bdc538e1771
---

# Naming-Briefing — Methodik und Quality-Gate

Ein Naming-Brief ist **kein Formular**, sondern Discovery-Arbeit. Lippincott nennt das "Discovery-Phase". Igor sagt "Brief vor Generation, oder es ist Raten". Marty Neumeier fordert "Where to Play"-Klarheit als Brief-Fundament.

Dieses File definiert die **12 Brief-Elemente** und das **12-Tests-Quality-Gate**, das vor jeder Generation laeuft.

## 12 Brief-Elemente

### 1. Entitaet

**Was wird benannt?** Eine von sechs Kategorien:

- Corporate (Konzern oder Holding)
- Produktlinie (Familie von Produkten)
- Produkt (einzelnes Produkt)
- Feature (Funktion innerhalb eines Produkts)
- Service (Dienstleistung)
- Projekt (intern, befristet)

Begruendung: Die Entitaet bestimmt Trademark-Klassen, Brand-Architektur-Wahl, und Skalierbarkeits-Anforderungen. Ein Feature-Name darf restriktiver sein als ein Corporate-Name.

### 2. Kaeufer-Persona

**Wer kauft?** Rolle, Sprache, Kaufprozess, kulturelle Verortung. Drei Attribute minimum:

- Funktions-Rolle (z. B. "Verwaltungsrat", "Tech-Founder", "Marketing-Manager im KMU")
- Sprache und Sprachraum (z. B. "DE-CH, schreibt EN im Pitch")
- Kauf-Kontext (z. B. "kauft auf VR-Empfehlung", "Self-Service-Sign-up")

Begruendung: Naming ist Outside-In — der Name muss im Mund des Kaeufers leben. "B2B" oder "Mid-Market" reichen nicht.

### 3. Kategorie und Wettbewerb

**In welcher Kategorie spielt die Marke? Welche Namen besetzen sie schon?**

Minimum: 3 Wettbewerber-Namen, je mit Hypothese, warum der Name funktioniert (oder nicht).

Begruendung: Wettbewerbs-Mapping ist Pflicht-Vorlauf fuer Differenzierungs-Anker. Wer die Kategorie nicht kennt, baut Doppel-Klang.

### 4. Positionierung / Onlyness

**Worin ist die Marke einzig?** Onlyness-Statement nach Neumeier: max. 2 Saetze, kein Buzzword. Beispiel: "Die einzige Strategie-Beratung in der DACH-Region, die Tech-Implementierung im selben Mandat fuehrt."

Begruendung: Naming ist Verdichtung der Positionierung. Ohne klares Onlyness → Naming raet.

### 5. Brand-Architektur

**Steht der Name unter einer Mutter?** Vier Optionen:

- Monolithic (alles unter einem Namen, z. B. Virgin)
- Endorsed (Mutter sichtbar als Endorsement, z. B. Nescafe — "by Nestle")
- Branded (Mutter im Hintergrund, z. B. Tide — Procter & Gamble)
- Hybrid

Default fuer Solo / Startup: Monolithic.

Begruendung: Brand-Architektur ist strategische Vorab-Entscheidung, die den Naming-Spielraum vollstaendig praegt (Olins).

### 6. Typen-Vorgabe

**Welche der 8 Igor-Typen sind im Suchraum?** 1–4 Typen explizit, andere explizit ausgeschlossen.

Default-Mix fuer KMU/Startup: Invented + Evocative + Experiential.

Begruendung: Ungezielte Mehrtypen-Generation produziert Mittelmass. Detail siehe `IGOR-TYPES.md`.

### 7. Tonalitaets-Vorgabe

**Soll der Name kraftvoll, praezise, warm, technisch, verspielt, vertraut wirken?**

Klang-Achsen, die abgefragt werden:

- Geschwindigkeit-Achse: langsam ↔ schnell
- Waerme-Achse: kuehl ↔ warm
- Praezisions-Achse: weich ↔ scharf
- Register-Achse: alltaeglich ↔ premium
- Ernsthaftigkeits-Achse: spielerisch ↔ ernst

Pro Achse eine Position. Begruendung: Sound-Symbolism (siehe `SOUND-SYMBOLISM.md`) braucht eine Affekt-Vorgabe, gegen die Klang-Hypothesen entwickelt werden.

### 8. Sprachraeume

**Welche Maerkte? Welche Sprachen?** Minimum: alle Maerkte, in denen der Name in den naechsten 5 Jahren leben soll. **Pflicht-Sub-Element:** Englisch als sekundaerer Sprach-Check auch fuer DACH-Skill (Anti-Pattern "Kultur-Test im DACH erfunden" — Kaeufer schicken den Namen ins Englische).

Begruendung: Sprachraum-Liste steuert das Sprach-Screening in `research`.

### 9. Domain-Strategie

**.com-Pflicht? Country-TLD akzeptabel? Modifier erlaubt?**

Vier Strategien:

- `.com`-Pflicht (Default fuer globale B2B/B2C)
- Country-TLD primaer (`.ch`, `.de`, `.io`, `.ai` — Country-Skill traegt mit)
- Modifier-Strategie (`get<name>.com`, `try<name>.com`, `<name>app.com`)
- Sub-Domain-Strategie (Produkt unter Master-Domain)

Begruendung: Domain-Strategie ist explizit zu deklarieren, nicht implizit `.com` annehmen. Implizite `.com`-Pflicht ist Anti-Pattern "Domain-Held-Hostage".

### 10. Trademark-Klassen (Nizza)

**Welche Nizza-Klassen sind relevant?** Mindestens eine Klasse benannt. Pro Klasse: Heute-Bedarf + 5-Jahres-Hypothese.

Begruendung: Trademark-Schutz ist klassengebunden. Naming muss Klassen-strategisch sein — Apple Inc. vs. Apple Records ist die Lehrgeschichte.

### 11. Anti-Liste

**Welche Namen, Klang-Raeume, Konkurrenz-Echos sind verboten?** Mindestens drei Eintraege oder explizite Markierung "keine Anti-Liste vorhanden".

Begruendung: Anti-Liste eliminiert Trittbrett-Kandidaten und Konkurrenz-Echos fruehzeitig.

### 12. Entscheidungs-Architektur

**Wer waehlt aus, wann?** Maximaler Entscheider-Kreis: **3 Personen**. Datum der Final-Entscheidung im Brief.

Begruendung: Voting-Trap (Anti-Pattern) entsteht in Mehrheits-Entscheid grosser Gruppen — der durchschnittlichste Name gewinnt. Igor-Lehre: kleiner Kreis, klares Datum.

## 12 Quality-Gate-Tests der `briefing`-Referenz

Alle PASS vor Confirm-vor-Write des Briefs. Jeder FAIL traegt einen Korrektur-Vorschlag.

| # | Test | PASS-Kriterium | FAIL-Diagnose |
|---|---|---|---|
| BRIEF-ENTITY-001 | Entitaet-Typ deklariert | einer der sechs Typen (Corporate / Produktlinie / Produkt / Feature / Service / Projekt) | "Ich will einen Namen" — Entitaet-Typ fehlt; Korrektur: nachfragen |
| BRIEF-BUYER-001 | Kaeufer-Persona mit drei Attributen | Rolle + Sprache + Kauf-Kontext | "B2B" oder "Mid-Market" allein — Korrektur: konkrete Rolle einfordern |
| BRIEF-COMPETITION-001 | Mindestens 3 Wettbewerber genannt | je mit Naming-Charakter-Hypothese | leere Wettbewerber-Liste — Korrektur: 3 Konkurrenten + warum ihre Namen funktionieren |
| BRIEF-POSITIONING-001 | Onlyness-Statement vorhanden | max. 2 Saetze, kein Buzzword-Stapel | "Wir sind innovativ und ganzheitlich" — Korrektur: konkrete Onlyness mit Beleg |
| BRIEF-POSITIONING-002 | Onlyness gegen Positionierungs-Files konsistent | wenn POSITIONING-File vorhanden, kein Widerspruch | Brief-Onlyness widerspricht POSITIONING.WOW — Korrektur: Brief an Positionierung anpassen oder Positionierung explizit revidieren |
| BRIEF-ARCHITECTURE-001 | Brand-Architektur explizit deklariert | eine der vier Optionen | "Wir denken noch ueber Branding nach" — Korrektur: Default Monolithic vorschlagen und bestaetigen lassen |
| BRIEF-TYPES-001 | Typen-Vorgabe explizit, 1–4 Typen | aus den 8 Igor-Typen | "alle Typen pruefen" — Korrektur: Default-Mix vorschlagen (Invented + Evocative + Experiential) und bestaetigen lassen |
| BRIEF-TONALITY-001 | Pro Klang-Achse eine Position | 5 Achsen (Geschwindigkeit, Waerme, Praezision, Register, Ernsthaftigkeit) | "kraftvoll" als einziger Begriff — Korrektur: 5 Achsen-Fragen stellen |
| BRIEF-LANGUAGE-001 | Sprachraeume mit Zielsprachen-Liste deklariert | mindestens 2 Sprachen (selbst bei DACH-only: DE + EN) | "DACH" allein — Korrektur: EN als sekundaer ergaenzen |
| BRIEF-DOMAIN-001 | Domain-Strategie explizit | eine der vier Strategien | implizite `.com`-Annahme — Korrektur: Strategie ausformulieren |
| BRIEF-TRADEMARK-001 | Mindestens eine Nizza-Klasse | mit Heute + 5-Jahres-Hypothese | "klaert der Anwalt" — Korrektur: Brief-Pflicht, mindestens primaere Klasse benennen |
| BRIEF-DECISION-001 | Entscheider-Kreis ≤ 3 + Datum | konkret benannt | "die Geschaeftsleitung entscheidet" (5+ Personen) — Korrektur: 3-Personen-Sub-Komitee bestimmen |

**Pflicht-Eigenschaften des Gate:**

- FAIL traegt konkreten Korrektur-Vorschlag — nicht blosses Verdikt.
- Bei FAIL Korrektur-Iteration mit User-Bestaetigung, dann erneute Pruefung.
- Confirm-vor-Write erst nach **12×PASS**.
- Das Gate **berichtet**; die `briefing`-Referenz schreibt das Brief-Artefakt.

## Anti-Patterns im Briefing

- Brief als Checkliste abhaken statt Discovery-Arbeit leisten.
- POSITIONING-Files ignorieren, wenn sie vorhanden sind (Konsistenz-Test).
- "Wir entscheiden das spaeter" — Brief-Element offen lassen.
- Implizite `.com`-Annahme.
- "B2B" als Kaeufer-Persona.

## Quellen

- Igor International: "Naming Brands". https://www.igorinternational.com/
- Lippincott: Naming-Case-Studien. https://lippincott.com/insight/category/naming/
- Lafley, A. G. / Martin, Roger L.: "Playing to Win — How Strategy Really Works". HBR Press, 2013.
- Neumeier, Marty: "Zag — The Number-One Strategy of High-Performance Brands". New Riders, 2006.
