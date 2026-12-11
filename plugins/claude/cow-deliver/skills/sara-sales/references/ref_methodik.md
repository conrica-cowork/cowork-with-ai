---
name: ref_methodik
conrica_dev_id: 20260622-193214632-DupUc1NMCfwXy
purpose: Profil-Recherche-Methodik — Riemann-Thomann-Backbone, DISC-Sales-Layer, Russell-Sentiment,
  SPIN/MEDDIC und die Akkumulations-Regeln fuer Personen-Profile.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:c263460d4a662e574ce2f0342f4919ec56687275ef1a8f671d1a988a98416ec3
---

# REFERENCE-METHODIK — third-party-research

## Zweck dieser Referenz

Methodische Grundlagen (Persoenlichkeits-Modell + Sentiment-Modell + Sales-Sentiment-Add-On), Detail-Templates fuer Personen-, Firmen- und Branchen-Profile, Mergen-Beispiele, Konflikt-Patterns, Pflege-Audit-Kriterien, Diskretions-Regeln.

Diese Reference ist die einzige Quelle fuer die methodische Verankerung. `tristan-transcript` referenziert hier — sowohl fuer Sentiment- als auch fuer Profilhypothesen-Methodik.

---

## Methodik — Backbone + Sales-Layer

Die Skill-Familie nutzt vier zusammenpassende Modelle: einen **Persoenlichkeits-Backbone** (universell), einen optionalen **Sales-Layer** (Sales-Sub-Modi), einen **Sentiment-Backbone** (universell) und einen **Sales-Sentiment-Add-On** (Sales-Sub-Modi).

| Schicht | Modell | Wann | Output-Ort |
|---|---|---|---|
| Persoenlichkeit Backbone | **Riemann-Thomann** | bei jedem Transkript, jeder Sub-Modus | Personen-Profil, alle Sektionen |
| Persoenlichkeit Sales-Layer | **DISC** | nur Sales-Sub-Modi (Discovery, Auftragsklaerung, Angebotspraesentation, Vertragsverhandlung) | Personen-Profil Sales-Sektion |
| Sentiment Backbone | **Russell Circumplex** (Valenz × Arousal) | bei jedem Transkript | Sentiment-Output Sitzung; Sentiment-Verlauf im Personen-Profil |
| Sentiment Sales-Add-On | **SPIN Buying Signals + MEDDIC Buying Readiness** | nur Sales-Sub-Modi | Sentiment-Output Sitzung; Verkaufsstand-Block im Personen-Profil |

Sinus-Milieus sind ausgeschlossen — falsches Werkzeug fuer Personen-Profile, in dieser Methodik nicht verwendet.

---

## Riemann-Thomann (Persoenlichkeits-Backbone)

Beobachtbares Modell aus zwei Achsen:

- **Naehe ↔ Distanz**: braucht die Person Beziehung und Verbundenheit oder Selbststand und Abstand?
- **Dauer ↔ Wechsel**: sucht die Person Stabilitaet und Verlaesslichkeit oder Beweglichkeit und Veraenderung?

Daraus vier Grundausrichtungen (Pole). Jede Person hat eine Mischung — selten reine Pole.

### Pol 1: Naehe-Dauer (Sicherheit, Verbundenheit)

**Bedarf**: Vertrauen, Loyalitaet, Beziehung, Stabilitaet, langfristige Partnerschaft

**Beobachtungs-Indikatoren im Transkript**:
- Sprache: "wir", "gemeinsam", "seit Jahren", "stabil", "verlaesslich"
- Konflikt: vermeidet, sucht Harmonie, betont Beziehung
- Entscheidung: konsensual, mit anderen abstimmen
- Verkaufs-Bezug: Beziehungsverkauf, langfristige Partnerschaft, Vertrauen vor Performance

**Risiko-Signale**: Loyalitaetsdruck, Schuldgefuehle, Schwierigkeit "Nein" zu sagen

### Pol 2: Naehe-Wechsel (Begegnung, Anschluss)

**Bedarf**: Kontakt, Anerkennung, Begegnungs-Vielfalt, soziale Energie, Sichtbarkeit

**Beobachtungs-Indikatoren**:
- Sprache: "ich kenne X", viele Personen-Erwaehnungen, Geschichten, Anekdoten
- Konflikt: vermittelnd, charmant, sucht Sympathie
- Entscheidung: oft impulsiv, oft beziehungsorientiert
- Verkaufs-Bezug: Begeistern, Stories, Beziehungsangebote, soziale Anerkennung

**Risiko-Signale**: Oberflaechlichkeit, Unverbindlichkeit, Drama-Anteil

### Pol 3: Distanz-Dauer (Ordnung, Struktur)

**Bedarf**: Klarheit, Strukturen, Pflichten, Pruefbarkeit, Regeltreue, Sicherheit durch Konzept

**Beobachtungs-Indikatoren**:
- Sprache: "Prozess", "Norm", "Standard", "Konzept", "Pflichtenheft", praezise Daten
- Konflikt: sachlich, ueber Regeln und Strukturen
- Entscheidung: nach Kriterien, dokumentiert, nachvollziehbar
- Verkaufs-Bezug: Fakten, Daten, ROI, schriftlich, klare Konditionen, Risikomanagement

**Risiko-Signale**: Pedanterie, Veraenderungs-Resistenz, Zwanghaftigkeit

### Pol 4: Distanz-Wechsel (Freiheit, Exploration)

**Bedarf**: Optionen, Innovation, Autonomie, Beweglichkeit, intellektuelle Stimulation

**Beobachtungs-Indikatoren**:
- Sprache: "anders denken", "Optionen", "neu", "experimentell", "Ausnahme"
- Konflikt: argumentativ, ueber Inhalte, ungeduldig mit Strukturen
- Entscheidung: schnell, eigenstaendig, oft gegen Regeln
- Verkaufs-Bezug: Optionen, Differenzierung, Innovation, Tempo, Ausnahme-Konditionen

**Risiko-Signale**: Sprunghaftigkeit, Bindungs-Schwaeche, Sich-Distanzieren bei Druck

### Akkumulation: Pole-Skala

Im Personen-Profil werden die Anteile akkumuliert (Schaetzwerte aus Sitzungen):

```
Naehe-Dauer:     30% — Belege: [Sitzung A, Sitzung B]
Naehe-Wechsel:    5% — Belege: [Sitzung C]
Distanz-Dauer:   55% — Belege: [Sitzung A, Sitzung B, Sitzung D, Sitzung E]
Distanz-Wechsel: 10% — Belege: [Sitzung D]
```

Konfidenz steigt mit Anzahl unabhaengiger Belege. Konflikt-Anzeichen: Dominanter Pol verschiebt sich zwischen Sitzungen — Konflikt-Sektion fuellen, nicht harmonisieren.

---

## DISC-Layer (optional, Sales-Sub-Modi)

DISC ergaenzt Riemann-Thomann in Sales-Sub-Modi (Discovery, Auftragsklaerung, Angebotspraesentation, Vertragsverhandlung). DISC ist im Sales etabliert; in Coaching/Mandat/Beziehungspflege bleibt Riemann-Thomann allein, ohne DISC.

DISC ist beobachtungsbasiert ohne Selbsttest **methodisch grenzwertig** — wir nutzen es als pragmatische Sales-Lese-Hilfe, nie als Diagnose.

### Vier Stile

| Stil | Charakter | Beobachtungs-Indikatoren | Sales-Empfehlung |
|---|---|---|---|
| **D — Dominance** | Resultate, Tempo, Kontrolle, Direktheit | "auf den Punkt", "schnell", "Resultat", knappe Saetze, unterbricht | Resultate zeigen, kurz, Optionen geben, nicht ausschmuecken, Tempo halten |
| **I — Influence** | Beziehung, Begeisterung, Sichtbarkeit, Optimismus | viele Stories, Lachen, "wir koennten", Personen-Bezuege, oft im Mittelpunkt | Beziehung aufbauen, Stories, Anerkennung geben, Begeisterungs-Anker |
| **S — Steadiness** | Harmonie, Geduld, Verlaesslichkeit, Konsens | bedaechtig, hoert zu, "lass uns schauen", sucht Sicherheit, kein Tempo | Vertrauen aufbauen, Sicherheit zeigen, schrittweise, kein Druck |
| **C — Compliance** | Detail, Vorsicht, Analyse, Regeln | praezise Daten, "wie genau", "im Standard", schriftlich-orientiert, kritisch | Daten, Fakten, Risikomanagement, schriftlich, Detail-Tiefe |

### Korrespondenz Riemann-Thomann ↔ DISC (typisch, nicht 1:1)

| Riemann-Thomann | DISC-Tendenz |
|---|---|
| Naehe-Dauer | S (Steadiness) |
| Naehe-Wechsel | I (Influence) |
| Distanz-Dauer | C (Compliance) |
| Distanz-Wechsel | D (Dominance) — oder Mix mit C |

Achtung: Personen sind oft Mischformen. Mapping ist Hypothese, nicht Fixierung. Konflikt zwischen RT-Hypothese und DISC-Hypothese: in Konflikt-Sektion eintragen.

### Beispiel: Distanz-Dauer + DISC-C

Person zeigt im Discovery praezise Datenfragen, betont ISO-Norm-Konformitaet, will schriftliche Konzepte. → Riemann-Thomann: Distanz-Dauer dominant. DISC: C dominant. Sales-Empfehlung: Konditionen-Matrix vollstaendig schriftlich, Risiken benennen, ROI mit Zahlen, kein Tempo-Druck.

---

## Russell Circumplex (Sentiment-Backbone)

Sentiment-Modell aus zwei Achsen:

- **Valenz**: negativ ↔ positiv
- **Arousal**: niedrig (entspannt, ruhig) ↔ hoch (aktiviert, angespannt)

Vier Quadranten:

```
                  Arousal hoch
                       |
   Q4 negativ-hoch     |     Q1 positiv-hoch
   veraergert          |     begeistert
   gestresst           |     energetisch
   abwehrend           |     kaufbereit
   <-- Valenz negativ -+- Valenz positiv -->
   Q3 negativ-niedrig  |     Q2 positiv-niedrig
   muede               |     zufrieden
   frustriert          |     entspannt
   abwesend            |     einverstanden
                       |
                  Arousal niedrig
```

### Anwendung im Sentiment-Output

Pro Person und Sitzung: Quadrant + Verlauf + Bezugspunkt + Beleg.

| Person | Sitzungs-Anfang | Wendepunkt | Sitzungs-Ende | Bezugspunkt | Beleg |
|---|---|---|---|---|---|
| X | Q2 (zufrieden) | Q4 (gestresst) bei [12:34] | Q3 (frustriert) | Preis-Anker | [12:34, 23:45] |

### Akkumulation: Sentiment-Verlauf im Personen-Profil

Pro Sitzung ein verdichteter Eintrag:

| Datum | Sub-Modus | Quadrant Hauptphase | Wendepunkte | Bezugspunkt | Quelle |
|---|---|---|---|---|---|
| JJJJ-MM-TT | discovery | Q2 | Q2 → Q1 bei Methode | Methodenanteil | INTERN-SENTIMENT-... |
| JJJJ-MM-TT | vertragsverhandlung | Q4 | Q1 → Q4 bei Tagessatz | Preis | INTERN-SENTIMENT-... |

Konfidenz: Quadrant-Hypothesen brauchen Belege (Wortwahl, Pausen, Wendepunkte mit Zeitstempel).

---

## SPIN Buying Signals (Sales-Sentiment-Add-On)

In Sales-Sub-Modi additiv zu Russell. Erfasst sales-relevante Signale.

### SPIN-Signal-Klassen (nach Rackham)

| Signal-Klasse | Was zeigen | Beleg |
|---|---|---|
| **Bedarf-Signal** | "Wir muessen das anders machen", "uns fehlt X" | Bedarf wird ausgesprochen |
| **Implikations-Signal** | "Sonst verlieren wir Y", "wenn wir nichts machen, dann Z" | Schmerz wird vergroessert |
| **Need-Pay-off-Signal (Buying Signal)** | "Wenn wir das haetten, dann ...", "das wuerde uns helfen, weil ..." | Wert wird erkannt — Person geht emotional ins Kaufen |
| **Resistance-Signal** | "Aber das ist zu teuer", "haben wir schon mal versucht", "geht nicht weil X" | Widerstand, Einwand |
| **Stalling-Signal** | "muss ich mit Y besprechen", "bringen wir mal in Ruhe", "schauen wir mal" | Verzoegerung, Entscheid wird vermieden |

### Output pro Sitzung

| Signal-Klasse | Person | Beleg | Bezugspunkt | Sales-Konsequenz |
|---|---|---|---|---|

### Akkumulation im Personen-Profil

Buying Signals im Personen-Profil chronologisch ueber Sales-Phasen verdichten:

| Datum | Sales-Phase | Dominante Signal-Klasse | Stand Buying-Readiness |
|---|---|---|---|
| | discovery | Bedarf-Signal stark, Implikation schwach | warm, Pain noch nicht voll |
| | angebotspraesentation | Need-Pay-off + Resistance bei Preis | heiss, Preis-Klaerung noetig |
| | vertragsverhandlung | Stalling-Signal | Risiko Abbruch |

---

## MEDDIC Buying Readiness (Sales-Phasen-Add-On)

In Sales-Sub-Modi parallel zu SPIN. Strukturiert die Sales-Bereitschaft des Accounts.

### Sechs Felder

| Feld | Frage | Beleg im Transkript |
|---|---|---|
| **Metric** | Welche KPI/Metrik wird verbessert? | Zahlen, Effekt-Beschreibung |
| **Economic Buyer** | Wer entscheidet wirtschaftlich (Budget-Hoheit)? | Namen, Rollen, Hierarchie |
| **Decision Criteria** | Wonach wird entschieden? | Auswahlkriterien |
| **Decision Process** | Wie wird entschieden? | Beschaffungsprozess, Stages |
| **Identify Pain** | Wie tief der Schmerz? | Sprache der Drucklage, Konsequenz-Beschreibung |
| **Champion** | Wer treibt intern, kaempft fuer uns? | Personen mit positivem Bezug, internen Bewegungen |

### Output pro Sitzung

```markdown
## MEDDIC-Stand

| Feld | Stand | Beleg | Luecke |
|---|---|---|---|
| Metric | klar: ROI 18 Monate | [12:34] | — |
| Economic Buyer | unklar — VR oder GL? | [23:10] | klaeren |
| Decision Criteria | Preis und Methode genannt | [33:00] | Gewichtung unklar |
| Decision Process | Q3 Prio-Entscheid VR | [40:12] | Termine fehlen |
| Identify Pain | mittel — strategisch, nicht akut | [15:00] | tiefer pruefen |
| Champion | Person X — positiv aber nicht aktiv | [20:00] | aktivieren |
```

### Akkumulation im Personen-Profil

Auf Personen-Ebene wird vor allem **Champion-/Economic-Buyer-Rolle** verdichtet (welche Rolle hat diese Person im MEDDIC-Bild?).

---

## Kompatibilitaets-Mapping (Persoenlichkeit ↔ Sentiment)

Wie Persoenlichkeits-Pole typischerweise mit Sentiment-Verlaeufen korrespondieren — als Lese-Hilfe, nicht als Determinismus:

| Riemann-Thomann | Russell-Tendenz unter Druck | DISC-Tendenz | Typische Buying-Signal-Resistance |
|---|---|---|---|
| Naehe-Dauer | Q3 (negativ-niedrig) bei Druck — zieht sich emotional zurueck | S | Stalling: "muss ich mit Team besprechen" |
| Naehe-Wechsel | Q1 (positiv-hoch) bei Anerkennung; Q4 bei Ignorierung | I | Need-Pay-off enthusiastisch, dann Stalling bei Verbindlichkeit |
| Distanz-Dauer | Q3 oder neutral — sachliche Verarbeitung | C | Resistance ueber Detail-Fragen, Schriftform-Forderung |
| Distanz-Wechsel | Q4 (negativ-hoch) bei Verzoegerung oder Detail-Forderung | D oder Mix | Bedarf-Signal stark, Resistance gegen Strukturen |

---

## Akkumulations-Regeln — methodisch

Ueber Sitzungen hinweg verfeinern: Riemann-Thomann-Pole-Skala fortschreiben (Anteile + Belege je Pol), Russell-Sentiment pro Sitzung verdichten (ein Zeilen-Eintrag, kein Voll-Archiv) und SPIN/MEDDIC-Stand chronologisch ueber Sales-Phasen fuehren. Konfidenz steigt nur mit unabhaengigen Belegen; Widersprueche zwischen Sitzungen bleiben sichtbar (Konflikt-Sektion), werden nicht harmonisiert.
