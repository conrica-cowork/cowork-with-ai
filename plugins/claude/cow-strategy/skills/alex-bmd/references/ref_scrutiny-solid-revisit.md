---
name: ref_scrutiny-solid-revisit
conrica_dev_id: 20260622-193214643-BJyD611TENbNr
purpose: BMD scrutiny-Referenz 'solid-revisit'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:56afad889f0b87bfa255a18ef83b3d67381467ace3a5b1bc32dbdaad04e91afd
---

# solid-revisit

**Re-Entry-Gate** (nicht Forward-Gate). Wird gerufen, wenn ein `solid`-Modell
geoeffnet werden soll — Status `living` oder `approved` wird in Frage gestellt,
der Flow soll von `solid` zurueck zu `ideation` oder `research` springen
(per `RFC-STATUS-AND-FLOW` §Backward transitions). Das Gate prueft, ob der
Trigger **extern** (Marktshift, Regulation, Customer-Wanderung) oder **intern**
(Praeferenz, neue Berater, Strategie-Schwung) ist. Interne Trigger sind kein
Reopening-Grund (`anti-patterns.md` A9 — Pivot-aus-Praeferenz).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `current_business_model` | ja | das aktuell `solid` gefuehrte Modell |
| `reopening_request` | ja | die Begruendung fuer das Reopening — wer hat es initiiert, wann, was ist das Argument |
| `existing_reentry_triggers` | nein | die in `solid` benannten Reopen-Trigger (falls dokumentiert) |

## Outputs

| Output | Inhalt |
|---|---|
| Gate-Befund | pro Pflicht-Test PASS/FAIL; bei FAIL ein konkreter Korrektur-Vorschlag (Trigger nachweisen oder Reopening verwerfen) |

## Akzeptanzkriterien

- Alle vier Pflicht-Tests geprueft.
- Jedes FAIL traegt einen konkreten Korrektur-Vorschlag.
- Confirm-vor-Reopening erst nach **4×PASS**; sonst bleibt das Modell `solid`.

## Pflicht-Tests

### Test 1 — Externer-Trigger-Test (Anti-Pattern A9)

**Frage:** ist der Trigger **extern** (Marktshift, Regulation,
Customer-Wanderung) oder **intern** (Praeferenz, neue Strategie-Beratung,
Vorstands-Wechsel)?
**FAIL:** Reopening-Begruendung ist intern — "neuer Vorstand denkt anders",
"Strategie-Berater empfiehlt Pivot", "wir fuehlen uns nicht mehr ganz wohl
mit dem Modell".
**PASS:** Reopening-Trigger ist extern; mit Datum, Quelle, Mess-Anker
dokumentiert.
**Korrektur:** externen Trigger konkret benennen (z. B. neuer Wettbewerber X
trat ein 2026-04, neue Regulierung Y wurde verabschiedet 2026-03,
Customer-Akquisitions-Rate fiel von Z auf W). Wenn kein externer Trigger
identifiziert werden kann: Reopening verwerfen, `solid` behalten.

### Test 2 — Trigger-Mess-Anker-Test

**Frage:** ist der externe Trigger **messbar** dokumentiert (Zahl, Datum,
Quelle), oder ist er anekdotisch?
**FAIL:** "der Markt verschiebt sich", "Kunden fragen nach anderem" — ohne
Zahlen oder Quellen.
**PASS:** konkrete Daten (Verkaufszahlen, Customer-Survey-Resultate,
regulatorische Texte mit Datum).
**Korrektur:** Mess-Anker nachziehen; Anekdoten zu Datenbeweisen verdichten,
oder Reopening verschieben bis Datenlage klar ist.

### Test 3 — Re-Entry-Trigger-Konsistenz (falls in `solid` definiert)

**Frage:** wenn in `solid` Re-Entry-Trigger benannt wurden: passt der jetzige
Trigger zu der ex-ante definierten Trigger-Logik?
**FAIL:** der jetzige Trigger gehoert nicht zu den ex-ante benannten Triggern;
oder ex-ante wurden keine benannt.
**PASS:** Trigger ist auf der ex-ante Liste (oder die Liste fehlte, was selbst
ein `solid`-Findung war).
**Korrektur:** wenn Trigger nicht auf Liste: pruefen, ob die ex-ante Liste
unvollstaendig war — dann erst aktualisieren, dann Reopening pruefen. Wenn
Liste komplett fehlte: nachholen in der Reopen-Iteration.

### Test 4 — Pivot-Scope-Test

**Frage:** ist der Reopening-Scope angemessen — wird das ganze Modell
geoeffnet, oder nur der vom Trigger betroffene Block?
**FAIL:** Trigger betrifft Customer Segments (Marktshift), aber das gesamte
BMC wird neu aufgemacht.
**PASS:** Scope passend zum Trigger; minimum-viable Reopening.
**Korrektur:** Scope eingrenzen auf die vom Trigger betroffenen Bloecke;
Re-Entry zu `research` (statt `ideation`) wo moeglich.

## Befund-Form

| Test | Status | Befund | Korrektur |
|---|---|---|---|

Bei FAIL: konkreter Korrektur-Vorschlag plus User-Bestaetigung. Erst nach
**4×PASS** wird die Reopening-Entscheidung freigegeben — `flow` regrediert von
`solid` zu `research` (Default) oder `ideation` (bei tiefem Reopening). Status
wird per `RFC-STATUS-AND-FLOW` §Backward transitions **gelogt**, nicht still
gesenkt.

## Anti-Patterns dieser Referenz

- Internen Trigger als extern verkleiden — Test 1 (A9).
- "Wir fuehlen uns nicht wohl"-Reopens durchwinken — Test 1.
- Anekdotische Trigger akzeptieren — Test 2.
- Volles BMC-Reopening bei punktuellem Trigger — Test 4.

## Hinweis zur Status-Logik

Per `RFC-STATUS-AND-FLOW`: ein Reopen wird **gelogt** (nicht still vollzogen).
Das ist die Form, die `living` ehrlich macht — Modell bleibt dependable
waehrend Flow sichtbar reopened wird. Das Gate ist die Pflicht-Pruefung **vor**
dem Log.
