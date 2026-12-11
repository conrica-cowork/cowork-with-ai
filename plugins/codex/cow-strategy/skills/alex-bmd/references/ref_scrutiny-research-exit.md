---
name: ref_scrutiny-research-exit
conrica_dev_id: 20260622-193214645-BYcBhVZVrthVS
purpose: BMD scrutiny-Referenz 'research-exit'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:ea1401fed418d9f74e52fbfe67a98a7744b29490b33980ea8bce49df7e2d8ace
---

# research-exit

Quality-Gate zwischen Process-Phase `research` und `outline`. Prueft, ob die
Customer- und Markt-Evidenz **first-hand** ist (Interviews, Beobachtungen,
transaktionale Daten — nicht Branchen-Studien als "Evidenz"), ob die JTBD-Substanz
**primaer** statt paraphrasiert ist, und ob die Wettbewerber- und
Wertkette-Hypothesen tragen. **Erfahrungsgemaess** ist dies das Gate, das bei
Startup-Flows zuerst feuert (JTBD-Light ist die haeufigste Anti-Pattern).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `interview_protocols` | ja | mindestens drei JTBD-Switch-Interview-Protokolle aus `models/jobs-to-be-done` |
| `job_statements` | ja | aggregierte Job-Statements mit Quellen-Attribution |
| `competitor_clusters` | ja | mindestens drei Wettbewerber-Cluster mit Differenzierungs-Hypothese |
| `value_chain_sketch` | ja bei Tech/Plattform-Flow | Wertkette-Skizze (Wardley wenn vorgesehen) |

## Outputs

| Output | Inhalt |
|---|---|
| Gate-Befund | pro Pflicht-Test PASS/FAIL; bei FAIL ein konkreter Korrektur-Vorschlag |

## Akzeptanzkriterien

- Alle sechs Pflicht-Tests geprueft.
- Jedes FAIL traegt einen konkreten Korrektur-Vorschlag.
- Confirm-vor-Transition erst nach **6×PASS**.

## Pflicht-Tests

### Test 1 — First-Hand-Evidenz-Test

**Frage:** liegt **first-hand** Customer-Evidenz vor (eigene Interviews,
Beobachtungen, transaktionale Daten)?
**FAIL:** Branchen-Studien, Beratungs-Reports oder bestehende Berichte werden
als Customer-Evidenz angefuehrt.
**PASS:** mindestens drei eigene Interview-Protokolle.
**Korrektur:** mindestens drei reale Switch-Interviews durchfuehren, bevor
`outline` betreten wird.

### Test 2 — JTBD-Substanz-Test (Anti-Pattern A2)

**Frage:** ist jeder Job durch ein **Kunden-Zitat** oder eine spezifische
Interview-Quelle belegt, oder ist es eine Berater-Paraphrase?
**FAIL:** Job-Statements im Stil "Kunde will Effizienz steigern", ohne
zitierbare Quelle.
**PASS:** jeder Job traegt mindestens ein Zitat oder eine
Interview-Sektions-Referenz; in Kunden-Sprache formuliert.
**Korrektur:** paraphrasierte Jobs neu aus dem Interview-Protokoll heben, mit
Quellen-Attribution.

### Test 3 — Drei-Dimensionen-Test

**Frage:** wurden funktional, emotional **und** sozial untersucht?
**FAIL:** nur funktionale Jobs erfasst; emotionale und soziale Dimension fehlen.
**PASS:** pro Job alle drei Dimensionen dokumentiert; mindestens eine emotionale
oder soziale Dimension als dominant identifiziert (das ist meist die
kaufentscheidende).
**Korrektur:** Interviews um emotionale und soziale Fragen ergaenzen; ggf.
Forces of Progress (Anxiety, Habit) explizit pruefen.

### Test 4 — Reale-Instanzen-Test

**Frage:** sind die Customer Segments mit **realen Instanzen** beschrieben
(konkrete Personen, Rollen-Instanzen mit Hintergrund), oder mit Personas
(idealisierte Stereotype)?
**FAIL:** "Anna, 35, Marketing-Managerin im KMU, technikaffin" — eine Persona,
nicht reale Instanz.
**PASS:** "Drei interviewte Customer-Instanzen: CFO einer 200-MA-Bauunternehmung
in Solothurn, Geschaeftsfuehrerin einer 50-MA-IT-Firma in Bern, Investor-Backed-
Tech-Gruender in Zuerich" — namentlich nicht noetig, aber konkrete Rollen-
Beschreibungen mit Mandats-Kontext.
**Korrektur:** Personas in reale Instanzen-Beschreibungen rueckueberfuehren.

### Test 5 — Wettbewerber-Cluster-Test

**Frage:** sind mindestens drei Wettbewerber-Cluster mit **Differenzierungs-
Hypothese pro Cluster** dokumentiert?
**FAIL:** Wettbewerber-Liste ohne Cluster-Logik; oder Cluster ohne
Differenzierungs-Hypothese.
**PASS:** drei oder mehr Cluster, pro Cluster Differenzierung des eigenen
Modells.
**Korrektur:** Cluster identifizieren (Konkurrenz mit aehnlichem Wertversprechen,
mit anderem Wertversprechen aber selbem Job, mit selbem Wertversprechen aber
anderem Job — Achsenwahl flexibel); pro Cluster Differenzierung formulieren.

### Test 6 — Wertkette-Pruefung (wo Flow erfordert)

**Frage:** wenn der Flow Wardley- oder Aktivitaets-Diagramm-relevant ist
(Tech-, Plattform-, Konzern-Flow): liegt eine Wertkette-Skizze vor mit
identifizierten Evolutionsstadien?
**FAIL:** keine Wertkette-Skizze trotz Tech-Komponenten im Modell, oder
Komponenten ohne Evolutionsstadium (Genesis/Custom/Product/Commodity).
**PASS:** Wertkette skizziert; Komponenten verortet; Auffaelligkeiten
(Custom-Built, was Commodity sein muesste) markiert.
**Korrektur:** Wardley-Skizze nachbauen; Component-Position konkretisieren.

## Befund-Form

| Test | Status | Befund | Korrektur |
|---|---|---|---|

Bei FAIL: konkreter Korrektur-Vorschlag plus User-Bestaetigung. Erst nach
**6×PASS** gibt das Gate die Phasen-Transition zu `outline` frei.

## Anti-Patterns dieser Referenz

- "Branchen-Report ist Evidenz" durchwinken — Test 1.
- Paraphrasierte Jobs als JTBD-Substanz akzeptieren — Test 2 (Anti-Pattern A2).
- Persona als reale Instanz akzeptieren — Test 4.
- Wettbewerber-Liste als Cluster verkaufen — Test 5.
- Wertkette als "nicht relevant" abtun bei Tech-Mandaten — Test 6.
