---
name: ref_scrutiny-ideation-exit
conrica_dev_id: 20260622-193214645-5YP2J6FDhU18p
purpose: BMD scrutiny-Referenz 'ideation-exit'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:303c8225d13f56f89c756c5d6e884b6be3f5b33b4f1fbf21661bdf74fe580863
---

# ideation-exit

Quality-Gate (Scrutiny) zwischen Process-Phase `ideation` und `research`. Prueft,
ob die Kandidaten-Generierung **divergent genug** war — strukturell
unterschiedliche Kandidaten, kein Variations-Konvergenz, "offensichtlicher
Kandidat" explizit gehandelt. Liefert einen Befund; **schreibt selbst nicht**;
die `process/ideation`-Referenz fuehrt die Transition aus.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `candidates` | ja | die Kandidaten-Liste aus `ideation` (mind. drei) |
| `flow_context` | ja | der gewaehlte Flow (steuert Strenge — bei `flow-startup` mittel, bei `flow-konzern` streng) |

## Outputs

| Output | Inhalt |
|---|---|
| Gate-Befund | pro Pflicht-Test PASS/FAIL; bei FAIL ein konkreter Korrektur-Vorschlag |

## Akzeptanzkriterien

- Alle fuenf Pflicht-Tests geprueft.
- Jedes FAIL traegt einen konkreten Korrektur-Vorschlag — kein blosses Verdikt.
- Confirm-vor-Transition erst nach **5×PASS**; bei FAIL Korrektur-Iteration mit
  User-Bestaetigung.
- Berichtet — die Phase-Transition (Status-/Flow-Change) wird von der Process-Referenz
  vollzogen.

## Pflicht-Tests

### Test 1 — Kandidaten-Mindestzahl

**Frage:** liegen mindestens **drei** Kandidaten vor?
**FAIL:** weniger als drei; oder drei Kandidaten, aber zwei sind eindeutig
Variations-Faelle (z. B. derselbe Mechanismus mit unterschiedlichem Pricing).
**PASS:** drei oder mehr strukturell verschiedene Kandidaten.
**Korrektur:** zwei zusaetzliche Kandidaten generieren, die sich strukturell
(Customer Segment, Revenue Stream, Key Resource, Channel) unterscheiden.

### Test 2 — Struktureller Diversitaets-Test

**Frage:** unterscheiden sich die Kandidaten **strukturell**, nicht nur in
Pricing oder Branding?
**FAIL:** drei Kandidaten teilen Customer Segment, Channels und Key Activities;
unterschieden nur in Pricing-Modell oder UI-Stil.
**PASS:** pro Kandidaten-Paar mindestens zwei der vier Dimensionen (Customer
Segment, Revenue Stream, Key Activities/Resources, Channels) unterschiedlich.
**Korrektur:** identische Kandidaten zusammenfassen, neue strukturell-anders
generieren.

### Test 3 — Offensichtlicher-Kandidat-Test

**Frage:** wurde der **naheliegende** Kandidat explizit formuliert und
entweder begruendet beibehalten oder begruendet verworfen?
**FAIL:** der naheliegende Kandidat fehlt in der Liste; oder er ist da, aber
ohne Begruendung warum er ueberlebt hat.
**PASS:** naheliegender Kandidat explizit benannt, mit Begruendung
(Beibehalten/Verworfen).
**Korrektur:** den naheliegenden Kandidaten explizit aufnehmen; Begruendung
schreiben.

### Test 4 — Flow-Konsistenz-Test (Anti-Pattern A6)

**Frage:** passt der gewaehlte Flow zu den Kandidaten? Werden Konzern-Kandidaten
nicht in `flow-startup` gefuehrt?
**FAIL:** ein Kandidat hat klare Konzern-Charakteristika (Compliance, Partner-
Netzwerk, Legacy-Integration) und wird in `flow-startup` gefuehrt.
**PASS:** Kandidaten und Flow sind konsistent; oder Flow-Wahl wird mit
Korrektur-Vorschlag ueberdacht.
**Korrektur:** Flow wechseln (zu `flow-kmu` oder `flow-konzern`); Kandidaten ggf.
neu skizzieren.

### Test 5 — Pattern-Pick-and-Mix-Filter (Anti-Pattern A3)

**Frage:** wenn BMN-Pattern eingebracht wurden — wurden sie auf Aktivitaets-
Logik und Faehigkeiten gepruft, oder als attraktive Etiketten kombiniert?
**FAIL:** zwei oder mehr Patterns aus dem BMN ohne Pruefung der zugehoerigen
Aktivitaets-Anforderungen ("wir machen Freemium plus Razor-Blade").
**PASS:** kein Pattern verwendet, oder pro Pattern Aktivitaets-Konsequenz-Notiz.
**Korrektur:** pro Pattern: Aktivitaets-Anforderung pruefen; wenn Mismatch,
Pattern entfernen oder begruendet ueberdenken.

## Befund-Form

| Test | Status | Befund | Korrektur |
|---|---|---|---|

Bei FAIL in einem Test: konkreter Korrektur-Vorschlag plus User-Bestaetigung.
Erst nach **5×PASS** gibt das Gate die Phasen-Transition zu `research` frei.

## Anti-Patterns dieser Referenz

- Ein FAIL ohne Korrektur-Vorschlag stehen lassen.
- Confirm-vor-Transition freigeben vor 5×PASS.
- "Drei Variations-Kandidaten sind genug" durchwinken — strukturelle Diversitaet
  ist die Pflicht-Eigenschaft.
- Den Flow ohne Pruefung uebernehmen — Flow-Konsistenz ist Pflicht-Test 4.
