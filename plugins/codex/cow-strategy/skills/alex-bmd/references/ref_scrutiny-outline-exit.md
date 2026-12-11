---
name: ref_scrutiny-outline-exit
conrica_dev_id: 20260622-193214642-57kznh2CyKjXL
purpose: BMD scrutiny-Referenz 'outline-exit'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:7f3a4e67759d6a4641f0e5857ba1c57880a24587ae264903ac566d26536ff236
---

# outline-exit

Quality-Gate zwischen Process-Phase `outline` und `test`. **Das haerteste Gate
im Set.** Prueft, ob das Modell **eindeutig** ist (keine drei parallelen
BMC-Shapes), **numerate** (Revenue-Logik mit Preis-Mengen-Margen), **kohaerent**
(Aktivitaets-System-Logik), **wettbewerbs-differenziert** (mindestens drei
Cluster), **partner-getragen** (Commit-Faehigkeit gepruft), und in Tech-/
Plattform-Mandaten Wardley-konsistent (Komponenten im richtigen
Evolutions-Stadium).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `bmc` | ja | das in `outline` erzeugte BMC mit allen neun Bloecken und Risiko-Markierungen |
| `vpc_per_segment` | ja | pro Customer Segment eine VPC mit Fit-Dokumentation |
| `revenue_model` | ja | Pricing-Modell, Mengen-Hypothese, Margen-Hypothese, 12-36-Monats-Hochrechnung |
| `cost_structure` | ja | Activities und Resources zu Kostenpositionen gemappt |
| `partner_assessment` | ja | pro Key Partner: konkrete Identifikation, Commit-Faehigkeit-Einschaetzung |
| `wardley_sketch` | ja bei Tech/Plattform-Flow | Component-Position-Skizze |
| `competitor_clusters` | ja | aus `research-exit` uebernommen, hier auf Differenzierung pro BMC-Block gepruft |

## Outputs

| Output | Inhalt |
|---|---|
| Gate-Befund | pro Pflicht-Test PASS/FAIL; bei FAIL ein konkreter Korrektur-Vorschlag |

## Akzeptanzkriterien

- Alle sieben Pflicht-Tests geprueft.
- Jedes FAIL traegt einen konkreten Korrektur-Vorschlag.
- Confirm-vor-Transition erst nach **7×PASS**.

## Pflicht-Tests

### Test 1 — Eindeutigkeits-Test

**Frage:** ist **genau eine** BMC-Shape vorgelegt, nicht zwei oder drei
Varianten als "wir entscheiden noch"?
**FAIL:** mehrere BMC-Shapes nebeneinander.
**PASS:** eine BMC-Shape mit klarer Begruendung, warum diese und nicht eine
andere.
**Korrektur:** Konvergenz erzwingen; eine Shape mit Begruendung, andere
verworfen.

### Test 2 — BMC-Folklore-Test (Anti-Pattern A1)

**Frage:** sind die Bloecke aus JTBD-Substanz gespeist, oder mit
Marketing-Voice gefuellt?
**FAIL:** Customer Segments wie "KMU im DACH-Raum" ohne Job-Anker; Value
Propositions wie "Innovative AI-Loesungen" ohne konkretes Outcome.
**PASS:** pro Block JTBD-/VPC-Spur erkennbar.
**Korrektur:** Block neu aus JTBD-Substanz formulieren; Marketing-Voice
entfernen.

### Test 3 — Revenue-Numerate-Test

**Frage:** ist Revenue-Logik **numerate** — Preis-Modell, Mengen-Hypothese,
Margen-Hypothese?
**FAIL:** "Wir verdienen mit Software-Subscription" — keine Zahlen, keine
Mengen-Hypothese.
**PASS:** Preis × Menge × Frequenz ueber 12-36 Monate. Margen-Hypothese pro
Segment.
**Korrektur:** Pricing-Modell konkretisieren; Mengen-Hypothese mit
Customer-Akquisitions-Rate; Margen-Rechnung explizit.

### Test 4 — Cost-Traceability-Test

**Frage:** sind Kostenpositionen zu Key Activities und Key Resources
zurueckfuehrbar?
**FAIL:** Kostenpositionen aus Bauchgefuehl ("Personal: 1 Mio., Marketing:
500k"); keine Verbindung zu Activities.
**PASS:** pro Activity/Resource eine Kostenposition; Fix vs. variabel
unterschieden.
**Korrektur:** Mapping Activity → Kostenposition explizit nachziehen.

### Test 5 — Wettbewerbs-Differenzierungs-Test

**Frage:** ist pro Value-Proposition-Linie eine **konkrete Differenzierung**
zu mindestens drei Wettbewerber-Cluster dokumentiert?
**FAIL:** Value Propositions ohne Wettbewerbs-Bezug; oder allgemeines "wir
sind besser" ohne Achse.
**PASS:** pro VP-Linie konkrete Differenzierung gegen jeden der drei Cluster.
**Korrektur:** Strategy Canvas (Blue Ocean, Stage-1b) oder explizite
Wettbewerbs-Achsen ergaenzen.

### Test 6 — Partner-Commit-Faehigkeits-Test

**Frage:** sind Key Partners konkret identifiziert **und** auf Commit-
Faehigkeit eingeschaetzt?
**FAIL:** Phantom-Partner ("wir arbeiten mit grossen Cloud-Anbietern") ohne
konkrete Identifikation und Verhandlungs-Hypothese.
**PASS:** pro Key Partner: konkrete Firma/Person, Commit-Faehigkeits-
Einschaetzung (warm/lukewarm/cold), naechster Schritt fuer Verhandlung.
**Korrektur:** Partner namentlich; Commit-Faehigkeit basieren auf
Vor-Kontakt; naechster Verhandlungs-Schritt definiert.

### Test 7 — Wardley-Dependencies-Test (wo Flow erfordert)

**Frage:** bei Tech-/Plattform-Mandaten: sind Komponenten im richtigen
Evolutions-Stadium (Custom-Built nicht dort wo Commodity sein sollte)?
**FAIL:** Eigenbau wo Commodity verfuegbar ist, ohne Begruendung; oder
Commodity-Annahme wo der Markt noch Custom-Built ist.
**PASS:** pro Komponente Position dokumentiert; Mismatches markiert mit
Build-vs-Buy-Begruendung.
**Korrektur:** Wardley-Skizze nachziehen; Position pro Komponente begruenden.
Bei Non-Tech-Mandaten: Soft-PASS.

## Befund-Form

| Test | Status | Befund | Korrektur |
|---|---|---|---|

Bei FAIL: konkreter Korrektur-Vorschlag plus User-Bestaetigung. Erst nach
**7×PASS** gibt das Gate die Phasen-Transition zu `test` frei.

## Anti-Patterns dieser Referenz

- Mehrere BMC-Shapes als "Optionen" akzeptieren — Test 1.
- BMC-Folklore durchwinken — Test 2.
- "Wir verdienen mit X" als Revenue-Modell akzeptieren — Test 3.
- Phantom-Partner durchwinken — Test 6.
- Wardley-Pflicht als "nicht relevant" abtun bei Tech-Mandaten — Test 7.
