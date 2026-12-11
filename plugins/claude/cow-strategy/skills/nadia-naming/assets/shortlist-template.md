# Naming-Shortlist — [Entitaet-Slug] — [YYYY-MM-DD]

Dieses Template wird durch die `research`-Referenz des `nadia-naming`-Skills instanziiert.
Output: 10–20 Kandidaten nach Pre-Screen + Trademark-Knock-out + Domain-Check +
Sprach-Pre-Screen + Cultural-Screen, mit Research-Quality-Gate-Pass-Vermerk.

---

## Brief-Referenz

- Brief-Datei: `naming-brief-[entity-slug]-[YYYY-MM-DD].md`
- Brand-Architektur: [Monolithic / Endorsed / Branded / Hybrid]
- Typen-Vorgabe: [1–4 Igor-Typen]
- Sprachraeume: [Liste]
- Domain-Strategie: [.com / Country-TLD / Modifier / Sub-Domain]
- Trademark-Klassen (Nizza): [Klassen-Liste]

---

## Generation-Statistik

- Generation-Output: [N] Kandidaten
- Mix-Profil: [Default / Premium / B2B-Tech / Authentizitaet]
- Techniken verwendet: [Liste]
- Pre-Screen-Output: ca. [50] Kandidaten

---

## Shortlist (10–20 Kandidaten)

| # | Kandidat | Igor-Typ | Generation-Technik | Trademark-Status | Domain-Status | Sprach-Pre-Screen | Cultural-Screen | Empfehlung fuer Validation |
|---|---|---|---|---|---|---|---|---|
| 1 | [Name] | [Typ] | [Technik] | [clear / belegt-andere-Klasse / Konflikt / TODO] | [clear-com / clear-country / modifier-needed / blocked] | [DE: PASS/WATCH/FAIL — EN: ...] | [PASS / WATCH / FAIL je Achse] | [TOP / WATCH / OUT] |
| 2 | [Name] | [Typ] | [Technik] | [Status] | [Status] | [...] | [...] | [...] |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

---

## Research-Quality-Gate — Pass-Stand pro Kandidat

| Kandidat | RESEARCH-TRADEMARK-001 | RESEARCH-DOMAIN-001 | RESEARCH-LANGUAGE-001 | Gate-Status |
|---|---|---|---|---|
| [Name 1] | [PASS] | [PASS] | [PASS] | 3×PASS |
| [Name 2] | [PASS] | [PASS] | [PASS] | 3×PASS |
| [Name N] | [...] | [...] | [...] | [...] |

Confirm-vor-Write erst nach 3×PASS pro Kandidat.

---

## FAIL-Aktionen (falls noch offen)

| Kandidat | Test | FAIL-Grund | Korrektur-Vorschlag |
|---|---|---|---|
| [Name] | [Test] | [Begruendung] | [konkrete Korrektur — Knock-out nachholen / WHOIS-Check / Sprach-Pre-Screen / Kandidat ausschliessen] |

---

## Trademark-Such-Strings (User-delegierte Pruefung in Stage-1a)

Pro Kandidat mit Status `TODO` der Knock-out-Auftrag:

```
Kandidat: [Name]
- USPTO TESS:    https://tmsearch.uspto.gov/search/search-information → "[name]"
- EUIPO TMview:  https://www.tmdn.org/tmview/ → "[name]" (alle Klassen)
- WIPO Brand DB: https://www3.wipo.int/branddb/ → "[name]"
- Swissreg:      https://www.swissreg.ch/ → "[name]"
- Primaere Brief-Klassen: [Liste]
- Status: TODO — User-Pruefung notwendig vor Validation
```

---

## Domain-Check-Strings (User-delegierte Pruefung in Stage-1a)

Pro Kandidat:

```
Kandidat: [Name]
- [name].com — WHOIS-Lookup
- [name].ch  — WHOIS-Lookup
- get[name].com / try[name].com — Modifier-Variante bei .com-Beleg
- Status: TODO — User-Pruefung notwendig
```

---

## Pflicht-Hinweis

**Trademark-Full-Search ist anwaltliche Taetigkeit.** Dieser Skill liefert
Knock-out, nicht Full-Search. Vor Marken-Anmeldung Markenanwaeltin /
Markenanwalt beauftragen. Kosten typisch 1500–5000 USD pro Jurisdiktion,
Dauer 2–4 Wochen.

**LLM-Sprach-Pre-Screen ersetzt keinen Muttersprachler.** Bei Premium-Marken
oder kritischen Zielmaerkten: Lexicon-Panel oder lokales Linguistic-Panel
beauftragen.
