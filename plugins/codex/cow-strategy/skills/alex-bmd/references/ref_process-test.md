---
name: ref_process-test
conrica_dev_id: 20260622-193214645-45gHrABY2iSJ2
purpose: BMD process-Referenz 'test'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:c417053d51903d8cf4a6310a6c6e81458698d3dd761a0f7f597dfe3422039682
---

# test

Vierte Phase des Double Diamonds. **Die internal/external seam wird ueberquert.**
Das in `outline` formulierte Modell wird **in die Aussenwelt** gefuehrt:
Customer-Interviews mit Kauf-/Vorvertrags-Frage, Pricing-Tests, Partner-
Verhandlungen, regulatorische Frueh-Pruefung. **Negative Befunde sind hier
wertvoller als positive** — sie zeigen die Bruchstellen.

## Phase-Frage

Traegt das Modell **in der Aussenwelt**, nicht nur im Workshop?

## Eingangs-Bedingung

- `outline-exit`-Scrutiny mit PASS.
- Riskiest Assumptions sind im BMC pro Block markiert.

## Ausgangs-Bedingung

- **Mindestens drei reale Customer-Interaktionen** mit Kauf-Frage (Pre-Order,
  Letter-of-Intent, Pilot-Vertrag) — Ergebnis dokumentiert.
- **Pricing-Test** mit realen Customer-Preis-Reaktionen.
- **Mindestens ein Partner-Commit** (oder Absage, mit Begruendung).
- **Regulatorische Pruefung** durchgefuehrt (wenn relevant: Datenschutz,
  Branche-Vorschriften).
- **Negative Befunde explizit erfasst** — was hat **nicht** funktioniert?
- **Jenga-Stelle dokumentiert** — wo wurde die riskanteste Annahme getestet, wo
  wurde sie umgangen?
- Scrutiny `test-exit` aufgerufen; PASS Pflicht.

## Models in dieser Phase

- **Riskiest Assumption Test (Lean/Maurya)** — pro identifizierte
  Riskiest-Assumption ein Test.
- **VPC-Fit-Re-Check** — passt der Fit unter Aussenwelt-Bedingungen?
- **JTBD-Forces** — Anxiety und Habit der realen Kunden? Was bremst?
- **Activity-System-Pruefung** (Stage-1b) — haelt die Aktivitaets-Konfiguration
  unter Belastung?

## Vorgehen

1. **Test-Plan ableiten.** Pro Riskiest-Assumption aus dem `outline`-BMC: was
   ist der konkrete Test? Wer ist die Test-Population? Wann ist der Befund da?
2. **Pre-Mortem.** Bevor der Test laeuft: was waere ein FAIL? Welche Reaktion
   wuerde das Modell **nicht** ueberleben? Schriftlich.
3. **Customer-Tests fahren.** Pre-Order-Pages, Letter-of-Intent-Gespraeche,
   Pilot-Vertraege, Sandbox-Implementationen. **Reale Kauf-Frage** — nicht "wuerden
   Sie kaufen?", sondern "kaufen Sie?".
4. **Pricing-Test.** Mehrere Pricing-Varianten gegen echte Kunden. Willingness-to-
   Pay als reale Zahl, nicht als Schaetzung.
5. **Partner-Verhandlung.** Pro Key Partner eine echte Verhandlungs-Session;
   Outcome: commit, conditional commit, oder Absage mit Begruendung.
6. **Regulatorischer Frueh-Check.** Wenn das Modell daten-, branche- oder
   compliance-sensitiv ist: erste rechtliche Pruefung.
7. **Negative Befunde sammeln.** **Pflicht.** Was hat nicht funktioniert? Welche
   Annahme ist gekippt? Welche Pivot-Hypothese folgt?
8. **Jenga-Stelle pruefen.** Wurde die riskanteste Annahme tatsaechlich
   getestet, oder wurde sie umgangen?
9. **Scrutiny `test-exit`.** Aufrufen.

## Anti-Patterns dieser Phase

- **Workshop-Konsens statt Aussenwelt.** Validierung wird intern gefahren
  (`anti-patterns.md` A8).
- **Lippenbekenntnis-Customer-Test.** "Wuerden Sie kaufen?"-Fragen statt
  Kauf-Handlung; freundliche Bestaetigungen ohne Verbindlichkeit.
- **Negative Befunde unter den Teppich.** Tests laufen, FAIL-Resultate werden
  als "Edge Cases" abgetan.
- **Jenga-Stelle umgangen.** Tests laufen an einfacheren Annahmen; die wirklich
  riskante Annahme bleibt unbetestet.
- **Pricing-Schaetzung statt Pricing-Test.** "Wir verlangen X" als Annahme
  statt als Markt-Reaktion.
