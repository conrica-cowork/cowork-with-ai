---
name: ref_flow-startup
conrica_dev_id: 20260622-193214644-9oFEgnVgDq8UM
purpose: BMD flow-Referenz 'startup'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:e6081f2f2d470c9bd9b8bc0cc788a6e1b0c463e77fc5a1b1ab7101ebd39a1dc7
---

# startup

Sequenz-Plan fuer Startup-/Fruehphase-Mandate. **Charakter:** hohe
Hypothesenlast, keine etablierten Maerkte, kein bestehendes Partner-Netzwerk.
Lean Canvas als primaere Modell-Form (statt klassischem BMC), JTBD-Light in
`research` (volle JTBD-Tiefe erst nach erster MVP-Iteration), und **mandatorisch
ein Outside-In-Test in `test`** — kein Modell verlaesst Startup-BMD ohne reale
Customer-Kauf-Frage.

## Engagement-Charakter

Mandat passt in `startup` wenn:

- Das Unternehmen ist neu oder ein Geschaeftsfeld ist neu — kein etabliertes
  Modell zum Auditieren.
- Hohe Hypothesenlast: Customer Segment unklar, Value Proposition unklar,
  Revenue-Logik unklar.
- Geringes Partner-Netzwerk (kein Konzern-Compliance-Apparat, keine bestehende
  Lieferanten-Struktur).
- Schnelle Iteration moeglich und gefordert (Wochen, nicht Monate pro Phase).
- Investor-Druck oder Bootstrap-Druck — der Loop muss schnell konvergieren.

Mandat passt **nicht** wenn:

- Konzern oder etabliertes KMU mit Compliance-, Partner- oder Legacy-
  Komplexitaet → `flow-kmu` oder `flow-konzern`.
- Multi-Sided-Plattform mit eigener Trust-Mechanik → `flow-platform`.
- Sustainability-Pivot mit ESG-Vorgaben → `flow-sustainability`.

## Sequenz pro Phase

| Phase | Pflicht-Models | Optional-Models | Scrutiny-Notiz |
|---|---|---|---|
| **ideation** | JTBD-Hypothesen, Lean Canvas (3 Kandidaten), BMN-Pattern-Inspiration (Stage-1b) | BMC als grobe Skizze | Divergenz ueber drei strukturell verschiedene Kandidaten |
| **research** | JTBD-Switch-Interviews (mind. 3), Wettbewerber-Mapping | VPC-Light auf JTBD-Substanz | Switch-Interview-Substanz Pflicht — JTBD-Light wird hier gestoppt |
| **outline** | Lean Canvas (Final-Form, alle 9 Bloecke), VPC (Customer Profile + Value Map mit Fit), Pricing-Hypothese, Cost-Hypothese | BMC als spaetere Form, wenn Modell traegt | BMC-Folklore-Filter aktiv (`anti-patterns.md` A1); BMC noch nicht Pflicht |
| **test** | Reale Pre-Order oder Letter-of-Intent (mind. 3), Pricing-Test, Riskiest-Assumption-Test | Sandbox-Pilot, Partner-Frueh-Verhandlung | Outside-In Pflicht — kein Workshop-Konsens (`anti-patterns.md` A8) |
| **solid** | Aggregations-Contract `BUSINESS-MODEL` (Stage-1b), Onepager-Render | Investoren-Pitch-Substanz | Re-Entry-Trigger benannt — Markt-Pivot-Bedingungen explizit |

## Scrutiny-Profil

- `ideation-exit` — **mittel-streng.** Divergenz pruefen; "offensichtlicher
  Kandidat" muss begruendet beibehalten oder verworfen werden.
- `research-exit` — **streng.** JTBD-Light ist die haeufigste Startup-Falle. Hier
  feuert das Gate erfahrungsgemaess zuerst.
- `outline-exit` — **mittel.** Bei `startup` ist Lean Canvas die Form;
  BMC-Folklore-Test ist trotzdem aktiv (auch fuer Lean koennen Bloecke
  Marketing-Voice tragen).
- `test-exit` — **streng.** Pre-Order oder Letter-of-Intent sind Pflicht; keine
  "wuerden Sie kaufen?"-Pseudo-Validierung.
- `solid-revisit` — **mittel.** Re-Entry ist bei Startups haeufig (Pivot ist
  die Regel) — Trigger-Pruefung muss konkret bleiben, nicht laxer.

## Modell-Wahl-Logik

- **Lean Canvas zuerst, BMC spaeter.** Lean ersetzt Key Partners, Activities,
  Resources, Customer Relationships durch Problem, Solution, Key Metrics,
  Unfair Advantage — passt fuer Startup-Fruehphase. BMC kommt, wenn das Modell
  in `test` traegt und in `solid` das Aktivitaets-System reift.
- **JTBD-Light in `research`, voller JTBD in `outline`/`test`.** Erste
  Interviews dienen der Kandidaten-Wahl; spaetere Interviews schaerfen die
  Customer-Profile-Seite der VPC.
- **BMN-Pattern als Hypothesen-Treiber, nicht als Loesung.** Patterns aus dem
  St. Galler Navigator inspirieren die Kandidaten-Generierung; sie ersetzen
  keine Pattern-Adaption-Logik.

## Anti-Patterns dieses Flows

- **BMC-zu-frueh-Pflicht.** Berater drueckt BMC schon in `ideation`; Lean
  Canvas waere der passendere Anfang.
- **JTBD-Light bleibt JTBD-Light.** Switch-Interviews werden geplant, aber nicht
  durchgefuehrt; "Jobs" werden aus Workshops abgeleitet. `research-exit` faengt
  das.
- **Pivot-aus-Lust.** Startup-Kultur erlaubt Pivots — aber jeder Pivot ist
  Re-Entry, nicht "wir denken halt neu". `solid-revisit` (wenn das Modell
  schon `living`) prueft den Trigger.
- **Lean-Canvas-als-Endform.** Lean ist Fruehphase. Wenn das Modell in `solid`
  geht, sollte BMC die finale Form sein — Lean ist die Etappe, nicht das Ziel.
- **Investor-Pitch statt Test.** Investorenprasentation wird als Customer-Test
  fehlgedeutet. Investor-Conviction ist nicht Customer-Willingness-to-Pay.

<!-- Stage-1a-Hinweis: Komposition (welche Models wann konkret summoned werden)
ist Stage-1b im skills/bmd/SKILL.md und in modules-used.yaml. Stage-1a fixiert
nur die Sequenz-Beschreibung. -->
