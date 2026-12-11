---
name: ref_scrutiny-test-exit
conrica_dev_id: 20260622-193214645-84vb9H2WWmGqy
purpose: BMD scrutiny-Referenz 'test-exit'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:d98baeac5b69c8f5988a1804e21e0b47967d5a1e3cdac400b76c70cce4396a2d
---

# test-exit

Quality-Gate zwischen Process-Phase `test` und `solid`. Prueft, ob die
Validierung **outside-in** war (reale Kunden zahlen, reale Partner committen,
reale Reaktionen der Aussenwelt), ob **negative Befunde** explizit erfasst
und verarbeitet wurden, und ob die **Jenga-Stelle** (die riskanteste Annahme)
tatsaechlich getestet — nicht umgangen — wurde.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `customer_interactions` | ja | mindestens drei reale Customer-Interaktionen mit Kauf-Frage (Pre-Order, Letter-of-Intent, Pilot) — pro Interaktion dokumentiertes Outcome |
| `pricing_test_results` | ja | Pricing-Test mit realen Preis-Reaktionen |
| `partner_commits` | ja | mindestens ein Partner-Commit (oder Absage mit Begruendung) |
| `regulatory_check` | ja wo relevant | erste rechtliche Pruefung |
| `negative_findings` | ja | explizite Liste negativer Befunde |
| `riskiest_assumption_test_log` | ja | pro Riskiest-Assumption: was wurde getestet, was war das Outcome |

## Outputs

| Output | Inhalt |
|---|---|
| Gate-Befund | pro Pflicht-Test PASS/FAIL; bei FAIL ein konkreter Korrektur-Vorschlag |

## Akzeptanzkriterien

- Alle sechs Pflicht-Tests geprueft.
- Jedes FAIL traegt einen konkreten Korrektur-Vorschlag.
- Confirm-vor-Transition erst nach **6×PASS**.

## Pflicht-Tests

### Test 1 — Aussenwelt-Customer-Test (Anti-Pattern A8)

**Frage:** wurden **mindestens drei** reale Customer-Interaktionen mit
**Kauf-Frage** durchgefuehrt (Pre-Order, Letter-of-Intent, Pilot-Vertrag)?
**FAIL:** Validierung lief intern — Workshop-Konsens, Aufsichtsrat,
Team-Sounding. Oder: "Wuerden Sie kaufen?"-Fragen ohne Kauf-Handlung.
**PASS:** drei oder mehr reale Customer-Interaktionen mit verbindlichem
Outcome (Kauf, Pre-Order, LOI, signed Pilot, dokumentierte Absage).
**Korrektur:** mindestens drei Aussenwelt-Tests nachholen mit
verbindlicher Kauf-Frage; "Wuerden Sie kaufen?" nicht akzeptiert.

### Test 2 — Pricing-Markt-Reaktions-Test

**Frage:** ist das Pricing gegen reale Customer-Reaktionen getestet — nicht
nur intern angenommen?
**FAIL:** Pricing als Annahme im BMC, keine reale Reaktion.
**PASS:** mindestens ein Pricing-Test mit zwei oder mehr Pricing-Varianten
gegen reale Customers; Willingness-to-Pay als reale Zahl.
**Korrektur:** Pricing-Test mit echten Customer-Reaktionen nachholen.

### Test 3 — Partner-Commit-Test

**Frage:** liegt mindestens **ein** echter Partner-Commit (oder dokumentierte
Absage mit Begruendung) vor?
**FAIL:** alle Key Partners noch im "wir haben gesprochen, sehen Potential"-
Status. Keine verbindliche Antwort.
**PASS:** mindestens ein klares Commit (signed agreement, LOI, oder
verbindliche Absage mit Begruendung).
**Korrektur:** Verhandlung mit mindestens einem Key Partner zur Verbindlichkeit
fuehren.

### Test 4 — Negative-Befunde-Admittiert-Test

**Frage:** sind **negative Befunde** explizit erfasst — was hat **nicht**
funktioniert?
**FAIL:** kein einziger negativer Befund dokumentiert. "Tests liefen alle gut"
ist verdaechtig.
**PASS:** mindestens ein konkreter negativer Befund mit Konsequenz-Analyse
(Pivot durchgefuehrt, Pivot abgelehnt mit Begruendung).
**Korrektur:** Test-Resultate kritisch durchgehen; was passte nicht, was wurde
"als Edge Case" abgetan, was waere ein FAIL.

### Test 5 — Jenga-Stellen-Test

**Frage:** wurde die **riskanteste Annahme** (aus der Riskiest-Assumption-
Liste in `outline`) **tatsaechlich** getestet, oder wurden nur einfachere
Annahmen getestet?
**FAIL:** Test-Plan hat einfachere Annahmen abgearbeitet; die Jenga-Stelle
(z. B. "Customer ist bereit, eine Black-Box-AI im regulierten Geschaeft zu
nutzen") wurde umgangen oder verschoben.
**PASS:** pro Riskiest-Assumption ein dokumentierter Test mit klarem Outcome
(Bestaetigt / Widerlegt / Inconclusive mit naechstem Schritt).
**Korrektur:** Jenga-Stelle namentlich benennen; Test nachholen, bevor `solid`
betreten wird.

### Test 6 — Regulatorische-Frueh-Pruefung (wo relevant)

**Frage:** wenn das Modell daten-, branche- oder compliance-sensitiv ist:
liegt eine erste rechtliche Pruefung vor?
**FAIL:** Datenschutz/Branche/Compliance ist relevant, aber nicht geprueft.
**PASS:** dokumentierte erste rechtliche Pruefung; identifizierte Risiken; ggf.
Anpassungs-Hypothesen.
**Korrektur:** rechtliche Pruefung nachziehen vor `solid`.

## Befund-Form

| Test | Status | Befund | Korrektur |
|---|---|---|---|

Bei FAIL: konkreter Korrektur-Vorschlag plus User-Bestaetigung. Erst nach
**6×PASS** gibt das Gate die Phasen-Transition zu `solid` frei.

## Anti-Patterns dieser Referenz

- Workshop-Konsens als Aussenwelt-Beleg akzeptieren — Test 1 (A8).
- "Wuerden Sie kaufen?"-Fragen als Customer-Test durchwinken — Test 1.
- "Alles lief gut"-Berichte ohne negative Befunde akzeptieren — Test 4.
- Jenga-Stelle umgangen — Test 5.
- Regulatorische Pruefung "spaeter" akzeptieren bei sensitiven Modellen —
  Test 6.
