---
name: bmd-anti-patterns
date: 2026-05-31
content_digest: sha256:45a8d5cb0b53c90da6eb82890fa9fafd07ed6bb1faa5cb725644bb6965dd9452
---

# BMD — Anti-Patterns

Wiederkehrende Fehlmuster der BMD-Praxis. Jedes Anti-Pattern ist einem oder
mehreren Scrutiny-Gates zugeordnet: das Gate prueft genau die Manifestation
des Anti-Patterns und liefert die Korrektur. Quelle:
`library/research/business-model-development.md` §5.4 *(lost source — see [#113](https://github.com/tqhaas/conrica-dev/issues/113))* plus Designnote §Scrutiny.

## A1 — Canvas als Selbstzweck

**Symptom.** Workshop-Output ist ein ausgefuellter BMC, aber kein
Validierungsplan, keine Hypothesen-Markierung, kein Testkriterium pro Block.

**Diagnose.** Vollstaendigkeitsillusion: ein ausgefuellter Canvas wird mit
einem getragenen Modell verwechselt.

**Gate.** `outline-exit` — prueft Hypothesen-Explizitheit und Risiko-Markierung
pro Block.

**Korrektur.** Pro Block: was ist Hypothese, was ist Beleg, welcher Test
adressiert die Hypothese. Riskiest Assumption Test (Lean) vor Phasenwechsel.

## A2 — JTBD-Light

**Symptom.** "Jobs" werden in Marketing-Sprache nachtraeglich beschriftet, ohne
Switch-Interview-Substanz. Die Job-Statements sind Berater-Paraphrasen, keine
Kunden-Zitate.

**Diagnose.** Die JTBD-Theorie wird zur Etikette degradiert; die kausale
Mechanik bleibt unverstanden. Folge: VPC und BMC bauen auf Phantasie.

**Gate.** `research-exit` — prueft Kunden-Zitat pro Job, dokumentierte
Switch-Interview-Quelle.

**Korrektur.** Mindestens **drei** Switch-Interviews mit echten Kunden;
Job-Statements mit Quellen-Attribution; alle drei Dimensionen (funktional,
emotional, sozial) untersucht.

## A3 — Pattern-Pick-and-Mix

**Symptom.** Aus dem St. Galler Business Model Navigator werden zwei oder drei
Patterns als attraktiv ausgewaehlt und kombiniert, ohne Kontext-Pruefung
("wir machen Freemium plus Razor-Blade plus Subscription").

**Diagnose.** Pattern-Cargo-Cult — die Patterns werden importiert ohne Pruefung,
ob die zugehoerige Aktivitaets-Logik im konkreten Unternehmen tragbar ist.

**Gate.** `outline-exit` — prueft die Kohaerenz zwischen Pattern-Wahl und
Key-Activities/Key-Resources.

**Korrektur.** Pro Pattern: passt es zum Customer-Job, zu den Faehigkeiten, zur
existierenden Aktivitaets-Konfiguration? Pattern-Adoption ist Modell-Innovation,
nicht Marketing-Wahl.

## A4 — Single-Block-Optimierung

**Symptom.** Ein Block (typisch Revenue-Block oder Channel-Block) wird
"verbessert" ohne Pruefung der Konsequenzen fuer andere Bloecke.

**Diagnose.** BMC wird als 9 unabhaengige Faecher gelesen statt als System.
Activity-System-Logik (Porter 1996) wird ignoriert.

**Gate.** `outline-exit` — prueft Block-Konsistenz (First-, Second-,
Third-Order Fit nach Porter) und Aktivitaets-Linkages.

**Korrektur.** Pro Block-Aenderung: welche anderen Bloecke verschieben sich
zwangslaeufig? Wo entsteht Inkonsistenz?

## A5 — Wertversprechen ohne Wettbewerbsbezug

**Symptom.** VPC alleine. Customer Profile gefuellt, Value Map gefuellt — aber
keine Pruefung, ob das Angebot sich vom Wettbewerb unterscheidet.

**Diagnose.** Der Fit wird isoliert gemessen; die Wettbewerber liefern ebenfalls
einen Fit, oft besser. Folge: ein scheinbar valides Wertversprechen,
substituierbares Modell.

**Gate.** `outline-exit` — prueft Wettbewerbs-Differenzierung (analog
profil's `outside-in-gate` Test 2). Mindestens drei Wettbewerber-Cluster mit
Differenzierung pro Cluster.

**Korrektur.** Strategy Canvas (Blue Ocean) oder Activity Systems (Porter)
ergaenzend einsetzen. Ein Wertversprechen ohne Wettbewerbs-Lage ist eine
isolierte Hypothese.

## A6 — Lean-Canvas-fuer-Konzerne

**Symptom.** Ein Konzern-Geschaeftsfeld wird mit Lean Canvas modelliert. Key
Partners (Compliance, Legal, Konzern-Verflechtung) verschwinden in den ersetzten
Bloecken (Problem, Solution, Metrics, Unfair Advantage).

**Diagnose.** Lean-Vereinfachung verletzt Konzern-Realitaet — die Partner- und
Aktivitaets-Komplexitaet ist methodisch ausgesperrt.

**Gate.** `ideation-exit` / `outline-exit` — prueft Flow-Konsistenz: ein
Konzern-Mandat gehoert in `flow-kmu` oder `flow-konzern`, nicht in
`flow-startup`.

**Korrektur.** Flow-Wahl korrigieren. BMC + Partner-Block explizit; Lean nur
als Hypothese-Generator, nicht als finales Modell.

## A7 — Glatte, austauschbare Value Proposition

**Symptom.** "Smarte Loesungen fuer datengetriebene Entscheidungen", "Innovative
AI-Tools fuer Ihr Business", "Ganzheitliche Transformation". Drei-Substantiv-
oder Drei-Adjektiv-Triaden ohne Substanz.

**Diagnose.** Marketing-Voice statt Wertbeschreibung; austauschbar mit zehn
Wettbewerbern.

**Gate.** `outline-exit` Test 5 (analog profil's Test 6 User-Wort-Filter).

**Korrektur.** Ein konkretes Outcome mit Mess-Anker oder Kunden-Zitat;
Anti-Wording aus dem brand-voice-System konsultieren.

## A8 — Workshop-Konsens statt Aussenwelt

**Symptom.** Validierung wird als interne Bestaetigung gefahren — Team-Workshop,
Aufsichtsrat, internes Sounding. Keine externen Kunden-Interviews, keine echten
Pricing-Tests, keine Partner-Commits.

**Diagnose.** Der `test`-Phase wird umgangen; Outside-In-Pruefung wird durch
Inside-Out-Konsens ersetzt.

**Gate.** `test-exit` — prueft Aussenwelt-Beleg: zahlt jemand? Committen
Partner? Hat der Markt reagiert?

**Korrektur.** Mindestens drei reale Customer-Interaktionen (Kauf, Pre-Order,
verbindliche Absichtserklaerung); ein realer Pricing-Test; mindestens ein
Partner-Commit.

## A9 — Pivot-aus-Praeferenz

**Symptom.** Ein `solid`-Modell wird "neu gedacht" weil ein Vorstand neu im Amt
ist, oder eine Strategie-Beratung neue Ideen liefert — ohne externen Trigger
(Marktshift, Regulation, Kundenwanderung).

**Diagnose.** Re-Entry aus interner Praeferenz, nicht aus externer Notwendigkeit.
Verbrennt das Modell-Kapital ohne Ersatz-Logik.

**Gate.** `solid-revisit` — prueft externen Trigger: was hat sich konkret in
der Aussenwelt geaendert?

**Korrektur.** Externen Trigger konkret benennen (mit Datum, Quelle, Mess-Anker)
oder das aktuelle `solid` behalten. Praeferenz ist kein Reopen-Grund.

## A10 — Provenance-statt-Substanz

**Symptom.** Die Modell-Beschreibung praesentiert Methode und Quellen ("nach
Osterwalder/Pigneur Methode, ergaenzt durch JTBD nach Christensen") als
Substanz-Anker.

**Diagnose.** Der Kunde kauft kein Methoden-Pedigree. Provenance ist
Beweis-Detail, gehoert in Methodologie-Sektionen, nicht in Modell-Outputs.

**Gate.** alle (Querschnitt) — pro Modell-Output prueft das Gate, ob die
Substanz **das Modell** beschreibt oder die **Methode**.

**Korrektur.** Provenance in eine Methodologie-Sektion; das Modell-Output bleibt
auf der Substanz.

## Mapping: Anti-Pattern → Scrutiny-Gate

| Anti-Pattern | Primaer-Gate | Sekundaer |
|---|---|---|
| A1 Canvas als Selbstzweck | `outline-exit` | `test-exit` |
| A2 JTBD-Light | `research-exit` | — |
| A3 Pattern-Pick-and-Mix | `outline-exit` | — |
| A4 Single-Block-Optimierung | `outline-exit` | — |
| A5 Wertversprechen ohne Wettbewerb | `outline-exit` | — |
| A6 Lean-Canvas-fuer-Konzerne | `ideation-exit` | `outline-exit` |
| A7 Glatte Value Proposition | `outline-exit` | — |
| A8 Workshop-Konsens statt Aussenwelt | `test-exit` | — |
| A9 Pivot-aus-Praeferenz | `solid-revisit` | — |
| A10 Provenance-statt-Substanz | alle (Querschnitt) | — |

## Quellen

- `library/research/business-model-development.md` §5.4 *(lost source — see [#113](https://github.com/tqhaas/conrica-dev/issues/113))*.
- `library/research/bmd-skill-design.md` §Scrutiny layer *(lost source — see [#113](https://github.com/tqhaas/conrica-dev/issues/113))*.
- `modules/profil/outside-in-gate/MODULE.md` — Pattern fuer Quality-Gate-Form.
