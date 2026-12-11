---
name: naming-invarianten
date: 2026-05-31
content_digest: sha256:2f187c6dfd262b546ee69a85279fdf0cd7d5c9469d2c49a157acbb4261764765
---

# naming — Pflicht-Invarianten

Die folgenden neun Regeln gelten ueber alle Modi (`brief-only`, `end-to-end`, `audit`) und ueber alle Referenzen hinweg. Verletzung einer Invariante bricht den Skill — die Referenzen sind so geschrieben, dass sie diese Invarianten in ihren Gates pruefen.

1. **Brief vor Generation.** Keine Generation ohne Brief-Quality-Gate-Pflicht-Pass (`briefing`). Wer ohne Brief generiert, generiert gegen einen impliziten Goldstandard, der niemandes Goldstandard ist.
2. **Typen-Vorgabe explizit.** 1–4 der 8 Igor-Typen deklariert; kein ungezielter 8-Typen-Mix. Ohne Typen-Vorgabe wird der Auswahl-Filter beliebig.
3. **Volumen-Norm 300–1500.** Wer mit 20 startet, hat zu frueh selektiert. Re-Generation bei Unterschreitung.
4. **Trademark-Knock-out vor Shortlist.** Research-Quality-Gate-Pflicht-Pass vor Validation; kein Kandidat ohne dokumentierten Status (clear / belegt-andere-Klasse / Konflikt / TODO).
5. **Hard-Scrutiny ist Pflicht.** Vor jeder Final-Empfehlung laufen alle 7 Outside-In-Tests vollstaendig (`hard-scrutiny`).
6. **Trademark-Full-Search bleibt anwaltliche Taetigkeit.** Skill leistet nur den Knock-out; Full-Search-Auftrag an Markenanwaeltin/Markenanwalt ist Output-Hinweis, nicht Skill-Leistung.
7. **Persona-Agnostik.** Skill bringt keine eigene Namens-Aesthetik mit. Substanz kommt aus Brief und konsumierten Contracts.
8. **POSITIONING und PERSONA sind read-only.** Naming schreibt nie in `positioning`- oder `persona`-Instanz-Files zurueck.
9. **Confirm-vor-Write.** Vor jeder persistenten Workspace-Datei (Brief, Candidates, Shortlist, Validation, Recommendation, Audit): User-Bestaetigung mit Diff oder Vorschlag.

Querbezug: Input-Challenge und Quality-Gate-vor-Write gemäß `spec_skill-dev` — naming implementiert das mit drei Gates: Brief-Quality-Gate (12 Tests, `briefing`), Research-Quality-Gate (3 Tests, `research`), Hard-Scrutiny-Gate (7 Tests, `hard-scrutiny`).
