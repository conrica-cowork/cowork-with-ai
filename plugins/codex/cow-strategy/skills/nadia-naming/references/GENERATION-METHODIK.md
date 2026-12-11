---
name: naming-generation-methodik
date: 2026-05-31
content_digest: sha256:b5cc303bb51de6095594ec73f6fce3c48945a2aa026b179840955a0792703f16
---

# Naming-Generation — Methodik

Generation produziert in Breite. Zielmenge: **300–1500 Kandidaten** pro Lauf. Wer mit 20 Kandidaten startet, hat zu frueh selektiert. Filterung passiert in `research` und `validation`, nicht in der Generation.

## Volumen-Disziplin

| Zielmenge | Begruendung |
|---|---|
| < 300 | unterschoepft — Mittelmass dominiert das Sample |
| 300–500 | Minimum fuer Pre-Screen-Reduktion 50:1 |
| 500–1500 | Standard fuer ernsthafte Corporate-/Produkt-Namen |
| > 1500 | nur bei globalen Marken mit Linguistic-Panel-Filter |

**Pflicht-Akzeptanz-Kriterium der `generation`-Referenz:** ≥ 300 Kandidaten pro Lauf. Wird das Kriterium unterschritten, re-generiert die Referenz mit zusaetzlichen Techniken oder Phonem-Variationen.

## 8 Generation-Techniken

Jede Technik mit Input, Prompt-Skelett, typischem Output, und wann sie traegt.

### Technik 1 — Morphologische Konstruktion

**Input:** Brief-Onlyness + 1–2 Latein-/Griechisch-/Germanisch-Stamm-Listen.

**Prompt-Skelett:**
> "Kombiniere Wortbestandteile (Praefix + Stamm + Suffix) aus Latein, Griechisch und germanischen Sprachen, um Kandidaten zu bilden, die das Konzept '{onlyness-kurz}' tragen. Erzeuge 50 Kandidaten, je mit Bestandteilen-Aufschluesselung."

**Typischer Output:** Invented-Namen mit semantischer Wurzel. Beispiel: `accent` + `-ure` → Accenture; `veri` + `horizon` → Verizon.

**Wann traegt:** Wenn Differenzierung und semantische Anschlussfaehigkeit gleichermassen wichtig sind. Funktioniert quer ueber Kategorien.

### Technik 2 — Metaphern-Mapping

**Input:** Brand-Wirkung (z. B. "Sieg", "Naehe", "Geschwindigkeit") + Metaphern-Felder (Tierwelt, Naturkraefte, Mythologie, Geometrie, Mechanik, Kosmos).

**Prompt-Skelett:**
> "Die Marke soll '{wirkung}' transportieren. Erzeuge 50 Kandidaten als Evocative-Namen, die diese Wirkung ueber eine Metapher aufrufen. Pro Kandidat: Metapher-Quelle nennen."

**Typischer Output:** Evocative-Namen mit Tiefe. Beispiel: Nike (Sieg) → Siegesgoettin; Tesla (Elektrizitaets-Erfinder) → Geschwindigkeit + Vision.

**Wann traegt:** Premium-Marken, Lifestyle-Kategorien, Marken mit Storytelling-Anspruch.

### Technik 3 — Sound-First

**Input:** Klang-Achsen aus dem Brief (Geschwindigkeit, Waerme, Praezision, Register, Ernsthaftigkeit). Phonem-Pool aus `SOUND-SYMBOLISM.md`.

**Prompt-Skelett:**
> "Erzeuge 50 Kandidaten mit folgenden Klang-Eigenschaften: dominante Phoneme '{phonem-liste}', Vokal-Charakter '{kurz/lang}', Silben-Zahl '{n}'. Bedeutung ist sekundaer; Klang ist primaer."

**Typischer Output:** Phonetisch differenzierte Kandidaten, die spaeter mit Bedeutung aufgeladen werden. Beispiel: Klang-vor-Bedeutung wie BlackBerry (Plosive + Beere-Assoziation).

**Wann traegt:** Wenn die Klang-Wirkung wichtiger ist als die direkte Bedeutung — typisch Konsumgueter, Tech-Produkte.

### Technik 4 — Konzept-Verschiebung

**Input:** Liste von Konzept-Worten aus fremden Kategorien (z. B. Tier, Frucht, Geografie, Mythologie), die ins eigene Kategorie-Feld verschoben werden.

**Prompt-Skelett:**
> "Erzeuge 50 Kandidaten, indem du Worte aus folgenden fremden Kategorien in die Ziel-Kategorie '{kategorie}' uebertraegst: '{fremd-kategorien}'. Maximaler Distinktions-Beitrag."

**Typischer Output:** Apple in Computer-Kategorie, Amazon im Buchhandel, Caterpillar im Bauwesen, Twitter (Vogel-Gezwitscher) im Social-Media.

**Wann traegt:** Wenn die Ziel-Kategorie ueberbevoelkert ist mit funktionalen Namen. Konzept-Verschiebung schafft Aufmerksamkeit durch Bruch.

### Technik 5 — Persoenliche Mythologie / Founder-Geschichte

**Input:** Gruendungs-Story, Heimat, Anekdote, Wertesystem des Founders / der Foundress.

**Prompt-Skelett:**
> "Aus folgender Story / Heimat / Anekdote — erzeuge 30 Kandidaten, die einen Authentizitaets-Anker tragen: '{story}'. Erlaubt: Founder-Name-Mutationen, Ortsnamen, Story-Schluesselworte."

**Typischer Output:** Haeagen-Dazs (erfundener Skandinavismus fuer US-Eis), Patagonia (Yvon Chouinards Klettergebiet).

**Wann traegt:** Bei persoenlich-getragenen Marken, Manufakturen, Beratungs-Brands.

### Technik 6 — Linguistische Schoepfung

**Input:** Zielsprachen und Sprach-Familien, Lautmalerei-Pool, Mischformen-Logik (zwei Sprachen verschmolzen).

**Prompt-Skelett:**
> "Erzeuge 50 Kandidaten als Wortbildungen aus fremden Sprachen, Mischformen aus zwei Sprachen, oder Lautmalerei. Sprachfamilien: '{sprachen}'. Pro Kandidat: linguistische Herkunft."

**Typischer Output:** Haeagen-Dazs (faux-Skandinavisch), Swiffer (lautmalerisch), Spotify (`spot` + `identify` verschmolzen).

**Wann traegt:** Globale Marken mit Sprach-Spielraum, Marken mit klanglichem Differenzierungs-Anspruch.

### Technik 7 — KI-gestuetzte Breitgeneration

**Input:** Brief-Constraints (Typ + Tonalitaet + Anti-Liste) als Prompt.

**Prompt-Skelett:**
> "Generiere 200 Naming-Kandidaten unter folgenden Constraints: Typen '{typen}', Tonalitaet '{tonalitaet}', Anti-Liste '{anti}'. Pro Kandidat: Typ-Tag."

**Typischer Output:** Volumen-Lieferant. Liefert in 1–2 Prompt-Calls 200–500 Kandidaten. Risiko: Mittelmass-Bias des LLM ohne harte Anti-Liste.

**Wann traegt:** Als **Volumen-Boost**, immer in Kombination mit anderen Techniken — nie als Einzel-Technik.

### Technik 8 — Etymologie-Mining

**Input:** Konzept-Wort (z. B. "Klarheit", "Geschwindigkeit", "Vertrauen") + Liste relevanter Sprachen.

**Prompt-Skelett:**
> "Suche in folgenden Sprachen ('{sprachen}') die Wortwurzel(n) fuer '{konzept}'. Pro Sprache 5 Variationen / Ableitungen / Verkleinerungen. Output: 30 Kandidaten mit Sprach- und Wurzel-Tag."

**Typischer Output:** Lexicon-typische Recherche-Ergebnisse, oft mit interessanten Klang-Eigenschaften. Beispiel: "Lumen" (Latein: Licht) → fuer Klarheits-Marke.

**Wann traegt:** Wenn ein Konzept-Anker im Brief klar ist und der Suchraum semantisch tief sein soll.

## Multi-Technik-Mix-Logik

**Goldstandard:** Nie nur eine Technik. Drei bis fuenf Techniken pro Lauf, mit dokumentierter Verteilung:

| Mix-Profil | Typische Aufteilung | Wann |
|---|---|---|
| **Default-Mix** | 30 % Morphologie + 25 % Metaphern + 20 % Sound-First + 15 % Konzept-Verschiebung + 10 % LLM-Breit | Standard fuer KMU/Startup |
| **Premium-Mix** | 25 % Metaphern + 25 % Etymologie + 20 % Sound-First + 15 % Konzept-Verschiebung + 15 % Linguistik | Premium-Marken, Globale Vermarktung |
| **B2B-Tech-Mix** | 35 % Morphologie + 25 % Sound-First + 20 % Konzept-Verschiebung + 20 % LLM-Breit | B2B-Tools, SaaS, Enterprise-Tech |
| **Authentizitaets-Mix** | 40 % Founder-Geschichte + 25 % Geografie/Mythologie + 20 % Morphologie + 15 % Lexical | Manufakturen, Beratungs-Brands, Familienunternehmen |

## Tagging-Schema

Jeder Kandidat wird mit zwei Tags versehen:

- **Typ-Tag:** einer der 8 Igor-Typen (`functional`, `invented`, `experiential`, `evocative`, `lexical`, `acronymic`, `geographic`, `founder`).
- **Technik-Tag:** eine der 8 Techniken (`morphology`, `metaphor`, `sound-first`, `concept-shift`, `founder-mythology`, `linguistic`, `llm-broad`, `etymology`).

Tagging passiert in der Generation, nicht im Pre-Screen.

## Pre-Screen-Vorbereitung

Generation-Output ist Eingangs-Material fuer Pre-Screen (erster Sub-Schritt in `research`). Pre-Screen reduziert 300–1500 → ca. 50 ueber:

- Brand-Architektur-Konformitaet (passt der Name unter die Mutter?)
- Typen-Mix gemaess Briefing (sind verlangte Typen vertreten?)
- Sprachraum-Passung (grobe Klang-Pruefung — wirkt der Name in den Zielsprachen plausibel?)
- Anti-Liste-Treffer (Konkurrenz-Echos und verbotene Klang-Raeume raus)
- Subjektive Resonanz im Entscheider-Kreis

Pre-Screen ist **subjektiv-deskriptiv**. Erst danach beginnt die externe Pruefung in `research`.

## Anti-Patterns in der Generation

- Eine einzige Technik (oft "LLM-Breit" als Komplettloesung) — produziert Mittelmass.
- Volumen-Unterschreitung (< 300 Kandidaten) — Sample zu klein fuer 50:1-Reduktion.
- Sofort filtern statt erst sammeln — Pre-Screen ist eigener Schritt, nicht Teil der Generation.
- Anti-Liste ignorieren — Konkurrenz-Echos und Tabu-Klang-Raeume kommen in die Liste.
- Keine Typ-/Technik-Tags — Output ist nicht analysierbar.

## Quellen

- Igor International: "Naming Brands". https://www.igorinternational.com/
- Lexicon Branding: David Placek, Methodologie-Uebersichten. https://www.lexiconbranding.com/
- Lippincott: Naming-Case-Studien. https://lippincott.com/insight/category/naming/

<!-- Stage-1a-Stub: Phonem-Pool-Listen fuer Technik 3 koennten in Stage-1b als IPA-tabellarische Ergaenzung in SOUND-SYMBOLISM.md ausgebaut werden. -->
