---
name: naming-research-methodik
date: 2026-05-31
content_digest: sha256:2fca5c660ac61ee45ae332619f3189a91cc87546e19dddd60ba27647554b074d
---

# Research-Methodik

Research reduziert von ca. 50 (Pre-Screen-Output) auf 10–20 Kandidaten ueber **externe** Pruefung: Trademark, Sprache, Domain, Kultur. Jeder Schritt liefert Daten, kein Geschmack.

**Quality-Gate-Charakter:** Die Shortlist ist persistentes Artefakt. Drei Pflicht-Tests muessen PASSEN, bevor Validation startet (Pflicht-Invariante 4 des `nadia-naming`-Skills).

## Sub-Schritte

### 0. Pre-Screen (von der Generation uebernommen)

Erster Sub-Schritt in der `research`-Referenz. Reduziert 300–1500 → ca. 50 ueber interne Kriterien:

- Brand-Architektur-Konformitaet
- Typen-Mix gemaess Briefing
- grobe Sprachraum-Passung
- Anti-Liste-Treffer (sofort raus)
- subjektive Resonanz im Entscheider-Kreis

Output: Pre-Screen-Liste mit ca. 50 Kandidaten, je mit Typ-Tag und Technik-Tag aus der Generation.

### 1. Trademark-Knock-out

**Ziel:** Pro Kandidat einen dokumentierten Trademark-Status ermitteln.

**Werkzeuge (alle vier minimum):**

- **USPTO TESS** (https://www.uspto.gov/trademarks/search) — US-Register, sehr offen, breit gepflegt.
- **EUIPO eSearch plus / TMview** (https://www.tmdn.org/tmview/) — EU-Register, deckt 75+ nationale Register weltweit.
- **WIPO Global Brand Database** (https://www3.wipo.int/branddb/) — international, 60+ Jurisdiktionen, Madrid-Protokoll.
- **IGE/IPI Swissreg** (https://www.swissreg.ch/) — Schweiz-Register.

**Klassen-Logik (Nizza):** 45 Klassen. Trademark-Schutz ist klassengebunden. Apple Inc. vs. Apple Records ist die Lehrgeschichte — Klasse "Computer" vs. Klasse "Musik".

**Status-Schema pro Kandidat:**

- `clear` — keine Treffer in den Brief-Klassen.
- `belegt-andere-Klasse` — Treffer existiert, aber in Klassen, die nicht im Brief stehen. Risiko bei Klassen-Erweiterung in 5 Jahren.
- `Konflikt` — Treffer in einer Brief-Klasse oder einer phonetisch nahen Marke. Kandidat ist out, ausser Full-Search durch Markenanwaeltin / Markenanwalt zeigt anderes.
- `TODO` — Pruefung steht noch aus.

**Stage-1a-Operationalisierung:**

In Stage-1a delegiert der Skill den Knock-out-Check an den User: er gibt pro Kandidat die vier URLs und den Such-String aus. Der User fuehrt die Suche, traegt den Status ein, der Skill dokumentiert.

```
Kandidat "Verticai"
- USPTO TESS: https://tmsearch.uspto.gov/search/search-information → "verticai"
- EUIPO TMview: https://www.tmdn.org/tmview/ → "verticai" (alle Klassen pruefen, primary: Klasse 9 Software)
- WIPO Brand DB: https://www3.wipo.int/branddb/ → "verticai"
- Swissreg: https://www.swissreg.ch/ → "verticai"
- Status: TODO
```

In Stage-1b/2 (wenn Trademark-Search-MCP-Server verfuegbar): direkter Tool-Aufruf, automatische Status-Eintragung.

**Pflicht-Hinweis:** Knock-out ist KEIN Full-Search. Full-Search ist anwaltliche Taetigkeit, kostet typisch 1500–5000 USD pro Jurisdiktion, dauert 2–4 Wochen. Der Skill liefert Knock-out — Markenanwaeltin / Markenanwalt liefert Full-Search vor Marken-Anmeldung.

### 2. Sprach-Screen

**Ziel:** Pro Kandidat in jeder Brief-Zielsprache eine Pre-Screen-Notiz erzeugen.

**Pro Sprache pruefen:**

- **Phonotaktik** — ist der Name in der Zielsprache aussprechbar? (Konsonanten-Cluster, Vokal-Laengen, Tonsprachen-Konflikte)
- **Phonologie** — wie klingt der Name in der Sprache (nicht in der Ursprungs-Sprache)?
- **Semantik** — gibt es lexikalische Bedeutung oder Anklaenge? (Beispiel: Chevy Nova in Spanisch — Anekdote apokryph, Risikomuster real)
- **Pragmatik** — Konnotation, Register, Soziolekt
- **Aussprache-Variation** — wie viele plausible Aussprachen gibt es? Mehr als zwei → Anti-Pattern.
- **Tabu-Woerter und Slurs** — Slang-Lexika konsultieren.

**Stage-1a-Operationalisierung:**

LLM-Pre-Screen pro Kandidat und pro Sprache mit explizitem Prompt:

> "Pruefe den Namen 'X' in der Sprache 'Y'. Pro Aspekt (Phonotaktik, Phonologie, Semantik, Pragmatik, Aussprache-Variation, Tabu) eine kurze Notiz mit Pass/Watch/Fail-Markierung. Wenn du nicht sicher bist: 'Watch — Muttersprachler-Validation empfohlen'."

Pflicht-Hinweis im Output: **LLM-Pre-Screen ersetzt keinen Muttersprachler**. Bei Premium-Marken oder kritischen Zielmaerkten: Lexicon-Panel oder lokales Linguistic-Panel beauftragen.

### 3. Domain-Check

**Ziel:** Pro Kandidat dokumentieren, welche Domains verfuegbar / belegt sind und mit welcher Modifier-Strategie.

**Pflicht-Check pro Kandidat:**

- `<name>.com` (Default, unabhaengig von Brief-Strategie)
- Brief-primaere TLD (z. B. `.ch` bei Schweizer Marke)
- Brief-sekundaere TLDs (1–3 weitere, wenn relevant: `.de`, `.io`, `.ai`)
- Modifier-Variante, wenn `.com` belegt: `get<name>.com`, `try<name>.com`, `<name>app.com`, `<name>hq.com`

**Werkzeuge:**

- WHOIS-Lookup: https://whois.icann.org/, https://whois.is/, Registrar-Tools (Namecheap, GoDaddy, Hover).
- Premium-Domain-Broker (Sedo, Squadhelp) — bei belegten `.com`-Domains zur Erwerbs-Hypothese.

**Status-Schema pro Kandidat:**

- `clear-com` — `.com` ist frei.
- `clear-country` — primaere Country-TLD frei, `.com` belegt aber Modifier-Variante frei.
- `modifier-needed` — alle direkten Domains belegt, Modifier-Variante notwendig.
- `blocked` — keine plausible Domain-Loesung verfuegbar.

**Stage-1a-Operationalisierung:**

Analog Trademark: Skill formuliert pro Kandidat einen WHOIS-Check-Auftrag. User antwortet mit Status-Eintragungen. In Stage-1b/2: WHOIS-MCP-Server-Integration.

**Anti-Pattern (Domain-Held-Hostage):** Kandidaten verwerfen, weil `.com` belegt ist, statt eine Domain-Strategie zu waehlen. Modifier-Strategie und Sub-Domain-Architektur sind 2026 vollwertig.

### 4. Cultural-Screen

**Ziel:** Pro Kandidat in jeder Brief-Kulturraum-Kombination Risiken pruefen.

**Pruef-Achsen:**

- **Historisch belastete Begriffe** — politisch (z. B. NS-Echo im deutschsprachigen Markt), kolonial, religioes.
- **Religioese Konnotationen** in den Zielmaerkten.
- **Symbol-Assoziationen** — Tiere, Farben, Zahlen haben kulturspezifische Bedeutungen (4 in China nahe "Tod"; weiss als Trauerfarbe in Ostasien).
- **Marktspezifische Tabus** — Beispiele: "Vier" in chinesischen Maerkten, Vulgaer-Echos in nicht-westlichen Sprachen.
- **Gender- und Diversity-Sensitivitaet** in westlichen Maerkten.

**Stage-1a-Operationalisierung:**

LLM-Cultural-Screen mit explizitem Tabu-Prompt:

> "Pruefe den Namen 'X' fuer Kulturraum 'Y'. Welche historischen, religioesen, symbolischen oder marktspezifischen Risiken sind plausibel? Pro Achse eine Notiz mit Watch/Fail-Markierung."

Pflicht-Hinweis: LLM-Cultural-Screen ist Vor-Pruefung. Bei Premium-Marken in Maerkten mit hoher Kultur-Sensitivitaet (China, Mittlerer Osten, Indien): lokale Insider-Befragung Pflicht.

## Die 3 Pflicht-Tests des `research`-Quality-Gates

Alle PASS vor Confirm-vor-Write der Shortlist. Jeder FAIL traegt einen Korrektur-Vorschlag.

| # | Test | PASS-Kriterium | FAIL-Diagnose |
|---|---|---|---|
| RESEARCH-TRADEMARK-001 | Pro Shortlist-Kandidat Trademark-Knock-out gelaufen | Status dokumentiert (clear / belegt-andere-Klasse / Konflikt / TODO mit Such-String) | Kandidat in der Shortlist ohne Trademark-Status — Korrektur: Knock-out nachholen oder Kandidat ausschliessen |
| RESEARCH-DOMAIN-001 | Pro Shortlist-Kandidat Domain-Check gelaufen | Status dokumentiert (clear-com / clear-country / modifier-needed / blocked) | Kandidat ohne Domain-Status — Korrektur: WHOIS-Check oder Modifier-Strategie definieren |
| RESEARCH-LANGUAGE-001 | Pro Shortlist-Kandidat in jeder Brief-Zielsprache ein Pre-Screen-Vermerk | Pre-Screen-Notiz mit Pass/Watch/Fail-Markierung pro Sprache, mit Hinweis "Muttersprachler-Validation empfohlen" wo Watch | Sprach-Pre-Screen fehlt in einer Brief-Zielsprache — Korrektur: Pre-Screen nachholen |

**Pflicht-Eigenschaften:**

- FAIL traegt konkreten Korrektur-Vorschlag.
- Bei FAIL Korrektur-Iteration; Re-Run der Pruefung.
- Confirm-vor-Write erst nach **3×PASS pro Kandidat**.
- Das Gate **berichtet**; die `research`-Referenz schreibt die Shortlist.

## Anti-Patterns in Research

- Knock-out ohne Klassen-Logik — "den Namen gibt es schon" ohne zu pruefen, in welcher Klasse.
- Full-Search im Skill leisten — anwaltliche Taetigkeit, nicht Skill-Aufgabe.
- Sprach-Screen nur Deutsch im DACH-Skill — Englisch ist Pflicht, weil Kaeufer den Namen ins Englische schicken.
- Cultural-Screen ueberspringen "weil DACH" — religioese und Diversity-Achsen sind im DACH-Markt aktiv.
- Domain-Held-Hostage — `.com` belegt = Kandidat raus. Modifier-Strategie und Country-TLD pruefen.
- WHOIS-Check vergessen — Domain-Status ist pro Kandidat dokumentiert, nicht implizit.

## Quellen

- USPTO TESS, EUIPO TMview, WIPO Brand DB, IGE/IPI Swissreg (siehe Werkzeug-URLs oben).
- Nizza-Klassifikation. WIPO. https://www.wipo.int/classifications/nice/en/
- Lexicon Branding: Linguistic Screening-Methodik. https://www.lexiconbranding.com/

<!-- Stage-1a-Stub: Die User-delegierte Trademark- und Domain-Check-Variante ist Stage-1a. Stage-1b/2 ergaenzt WHOIS-MCP und Trademark-Search-MCP-Integration. -->
