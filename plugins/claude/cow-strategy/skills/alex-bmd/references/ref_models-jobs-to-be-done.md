---
name: ref_models-jobs-to-be-done
conrica_dev_id: 20260622-193214643-789DkedKrYJfA
purpose: BMD models-Referenz 'jobs-to-be-done'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:328a1919e2d372bbb652f2a6bdbd2d8745bef5f7ff963713a192387bacf9d611
---

# jobs-to-be-done

JTBD ist **kein Tool**, sondern eine Theorie: Kunden "mieten" Produkte, um
**Fortschritt** in einer Situation zu erzielen. Diese Referenz operationalisiert
die Theorie ueber die **Switch-Interview-Methode** (Christensen/Moesta) und
liefert die Job-Substanz, die VPC und BMC verlangen. Wird typisch in `research`
aufgerufen; minimaler Einsatz schon in `ideation` (Hypothesen-Generierung).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `interview_population` | ja in `research` | mindestens drei reale potenzielle Kunden, die einen relevanten Switch durchgemacht haben |
| `hypothesis_pool` | ja in `ideation` | Job-Hypothesen aus Ideation-Phase — als zu testend markiert |
| `interview_protocol` | ja | das Switch-Interview-Protokoll-Template aus `library/assets/bmd/jtbd-interview-protocol-template.md` |

## Outputs

| Output | Inhalt |
|---|---|
| `JTBD-INTERVIEW-PROTOCOL` | pro Interview ein strukturiertes Protokoll: First Thought, Passive Looking, Active Looking, Decision, First Use — mit Kunden-Zitaten als Belegen |
| `JOB-STATEMENT` | aggregiert aus den Interviews: pro identifizierter Job ein Statement mit Funktional-, Emotional- und Social-Dimension; Quellen-Attribution |
| `FORCES-MAP` | pro Job: Push (aus Altem), Pull (zum Neuen), Anxiety, Habit — die Kraft-Balance |

## Vorgehen

1. **Interview-Population.** Wer hat den interessierenden Switch real gemacht?
   Drei bis fuenf Kandidaten — bei Konzern-Mandaten mehr.
2. **Protokoll vorbereiten.** Asset `jtbd-interview-protocol-template`
   instanzieren.
3. **Interview fuehren.** 60-90 Minuten. **Konkrete Switch-Situation** (nicht
   generelles "warum kaufen Sie X"). Phasen:
   - First Thought: wann ist der Gedanke aufgetaucht?
   - Passive Looking: was hat den Status quo gestoert?
   - Active Looking: welche Alternativen, warum verworfen?
   - Decision: was hat den Ausschlag gegeben? Welche Anxiety?
   - First Use: erster realer Einsatz — hat es den Fortschritt gebracht?
4. **Transkription oder Protokoll-Notizen.** Kunden-Zitate woertlich erfassen.
5. **Job-Extraktion.** Nach drei bis fuenf Interviews: welche Jobs konvergieren?
   Pro Job: funktionale, emotionale, soziale Dimension.
6. **Forces-Map.** Pro Job die Kraft-Balance dokumentieren.
7. **Selbstpruefung gegen Anti-Pattern A2 (JTBD-Light):** Hat **jeder** Job
   mindestens eine Interview-Quelle? Sind alle drei Dimensionen untersucht?
   Ist der Job in Kunden-Sprache?
8. **Befund an Process-Referenz.** Job-Statements und Forces-Map an `process/research`
   zurueckliefern; `research-exit`-Scrutiny prueft.

## User-Wort-Filter (Hinweis)

User-Job-Hypothesen aus `ideation` werden **niemals** als finale Job-Statements
uebernommen, bevor mindestens drei Switch-Interviews die Substanz liefern. Das
Referenz markiert ungepruefte Hypothesen mit `<!-- jtbd-hypothese:
switch-interview-belegt? -->`.

## Anti-Patterns dieses Modells

- **JTBD-Light** (`anti-patterns.md` A2) — Jobs werden in Marketing-Sprache
  beschriftet, ohne Interview-Substanz.
- **Marketing-Style-Interview** — "was schaetzen Sie an unserem Produkt?"
  statt "erzaehlen Sie mir vom Tag, als Sie es gekauft haben". Bestaetigt nur
  bestehende Hypothese.
- **Nur funktional.** Emotionale und soziale Dimension werden uebersprungen —
  oft genau die kaufentscheidenden.
- **Demografie-statt-Job.** Customer Segment wird demografisch beschrieben
  statt als Job.
- **Cherry-Picked Sample.** Nur freundliche Interviewees; Anxiety- und
  Habit-Forces unterbeleuchtet.

## Beziehungen zu anderen Modellen

- **VPC** — JTBD-Job-Substanz fuellt die Customer-Profile-Seite der VPC.
- **BMC** — Customer Segments werden durch Jobs geschnitten, nicht durch
  Demografie.
- **Lean Canvas** — Problem-Block ist eine JTBD-Pain-Verdichtung.
- **ODI** (Stage-1b) — quantifizierter Schwester-Stack: Outcome-Statements und
  Opportunity Score.
- **Forces of Progress** ist Teil des JTBD-Stacks (Moesta) und wird **innerhalb**
  dieser Referenz gefuehrt, nicht als eigene Referenz.

## Vertiefung

Voller Framework-Kanon (Definition, Beispiele, Vorlagen): [Jobs-to-be-Done (JTBD)](framework-canon/jtbd.md).
