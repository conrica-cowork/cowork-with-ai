---
name: ref_research
conrica_dev_id: 20260622-193214635-CASL1vWMSriBZ
purpose: Reduziert den Generation-Output über Pre-Screen / Trademark / Domain / Sprach-Screen
  auf 10–20 Kandidaten.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:68c95b207b2c581efae6cb4480252e5a76859d6ea151ef8b1e2b17dc02120cfc
---

# research

Reduziert Naming-Kandidaten von 300–1500 (aus `generation`) auf 10–20 Kandidaten ueber **externe** Pruefung: Pre-Screen, Trademark-Knock-out, Sprach-Screen, Domain-Check, Cultural-Screen. **Quality-Gate-Referenz** mit 3 Pflicht-Tests — die Shortlist ist persistentes Artefakt und folgt der Quality-Gate-Disziplin (`SKILL-GOLDSTANDARD.md` §11).

Pflicht-Vorlauf: Brief-Quality-Gate-Pass (aus `briefing`) und Generation-Output-Pass (aus `generation`, ≥ 300 Kandidaten).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `brief` | ja | Brief-Artefakt aus `briefing` |
| `candidates` | ja | Kandidaten-Liste aus `generation` (≥ 300, mit Typ- und Technik-Tag) |

## Outputs

| Output | Inhalt |
|---|---|
| `naming-shortlist-[entity-slug]-[YYYY-MM-DD].md` | 10–20 Kandidaten mit Trademark-Status, Domain-Status, Sprach-Pre-Screen-Vermerk pro Sprache, Cultural-Notiz |
| Research-Gate-Befund | Pro Pflicht-Test PASS/FAIL pro Kandidat; bei FAIL ein konkreter Korrektur-Vorschlag |

## Akzeptanzkriterien

- Pre-Screen-Reduktion 300–1500 → ca. 50 dokumentiert.
- Pro Shortlist-Kandidat alle drei Pflicht-Tests gelaufen.
- 3×PASS pro Kandidat vor Confirm-vor-Write der Shortlist.
- Bei FAIL Korrektur-Iteration (Kandidat anpassen / ausschliessen / Status nachholen).
- Pflicht-Hinweis im Output: Trademark-Full-Search ist anwaltliche Taetigkeit (Pflicht-Invariante 6 des Skills).
- Output-Reduktion auf 10–20 Kandidaten.

## Vorgehen

### A — Pre-Screen (Schritt 0)

Reduktion 300–1500 → ca. 50 ueber interne Kriterien:

- Brand-Architektur-Konformitaet
- Typen-Mix gemaess Briefing
- grobe Sprachraum-Passung
- Anti-Liste-Treffer (sofort raus)
- subjektive Resonanz im Entscheider-Kreis

Pre-Screen-Output: ca. 50 Kandidaten, je mit Typ-Tag, Technik-Tag, Pre-Screen-Begruendung.

### B — Trademark-Knock-out (Schritt 1)

Pro Pre-Screen-Kandidat einen dokumentierten Trademark-Status ermitteln. Vier Register-Werkzeuge minimum (USPTO TESS, EUIPO TMview, WIPO Brand DB, IGE/IPI Swissreg).

**Stage-1a-Operationalisierung:** User-delegierter Check mit dokumentiertem Status pro Kandidat (clear / belegt-andere-Klasse / Konflikt / TODO).

Output pro Kandidat: Status + Such-String + URL-Liste.

### C — Domain-Check (Schritt 2)

Pro Kandidat:

- `.com` (immer)
- Brief-primaere TLD
- 1–3 Brief-sekundaere TLDs
- Modifier-Variante bei `.com`-Beleg

**Stage-1a-Operationalisierung:** User-delegierter WHOIS-Check.

Output pro Kandidat: Domain-Status (clear-com / clear-country / modifier-needed / blocked).

### D — Sprach-Screen (Schritt 3)

Pro Kandidat in jeder Brief-Zielsprache LLM-Pre-Screen:

- Phonotaktik
- Phonologie
- Semantik
- Pragmatik
- Aussprache-Variation
- Tabu

Markierung Pass / Watch / Fail. Bei Watch: "Muttersprachler-Validation empfohlen".

### E — Cultural-Screen (Schritt 4)

Pro Kandidat in jeder Brief-Kulturraum-Kombination LLM-Pre-Screen:

- Historisch belastete Begriffe
- Religioese Konnotationen
- Symbol-Assoziationen
- Marktspezifische Tabus
- Gender- und Diversity-Sensitivitaet

### F — Research-Quality-Gate (3 Pflicht-Tests)

Alle PASS pro Shortlist-Kandidat. Bei FAIL: Korrektur-Iteration.

| # | Test | PASS-Kriterium | Korrektur bei FAIL |
|---|---|---|---|
| RESEARCH-TRADEMARK-001 | Trademark-Knock-out gelaufen | Status (clear / belegt-andere-Klasse / Konflikt / TODO mit Such-String) dokumentiert | Knock-out nachholen oder Kandidat ausschliessen |
| RESEARCH-DOMAIN-001 | Domain-Check gelaufen | Status (clear-com / clear-country / modifier-needed / blocked) dokumentiert | WHOIS-Check nachholen oder Modifier-Strategie definieren |
| RESEARCH-LANGUAGE-001 | Sprach-Pre-Screen in jeder Brief-Zielsprache | Pre-Screen-Notiz mit Pass/Watch/Fail pro Sprache | Pre-Screen nachholen |

### G — Reduktion auf 10–20

Nach 3×PASS pro Kandidat: Reduktion durch Score-Aggregation (Status-Qualitaet + Pre-Screen-Pass-Rate). Output 10–20 Kandidaten.

### H — Confirm-vor-Write

Erst nach 3×PASS pro Shortlist-Kandidat und User-Bestaetigung: Shortlist-Datei schreiben.

## Anti-Patterns dieser Referenz

- Knock-out ohne Klassen-Logik — "den Namen gibt es schon" ohne Klassen-Pruefung.
- Full-Search im Skill leisten — anwaltliche Taetigkeit.
- Sprach-Screen nur Deutsch im DACH-Skill — EN ist Pflicht.
- Cultural-Screen ueberspringen "weil DACH".
- Domain-Held-Hostage — `.com` belegt = Kandidat raus.
- Pre-Screen mit Generation vermischen.
- Confirm-vor-Write vor 3×PASS pro Kandidat.
- Trademark-Knock-out-Status nicht dokumentieren (nur "ok / nicht ok" ohne Such-String und URL).

## Vertiefung

Volle Methodik (Detail, Pre-Screen, Trademark/Sprach-Screening): [Research-Methodik](RESEARCH-METHODIK.md).
