---
name: transcript-analysis-pflicht-outputs
date: 2026-05-31
content_digest: sha256:8a4e9a5508e40d68e5d13b193e0d7175333c035d8b05a1800ae5891f4241c92f
---

# transkript-analyse — Pflicht-Outputs

Fuenf Pflicht-Outputs gelten fuer jedes Transkript, unabhaengig vom Thema.

## 1. Fachliche Destillation (extern)

Struktur:

- **Kontext & Rahmen** — Art des Gespraechs, Datum, Dauer, anwesende Personen mit Rolle, Anlass.
- **Kerninhalte** — was wurde inhaltlich besprochen, nach Themen geordnet.
- **Explizite Aussagen** — konkrete Zahlen, Termine, Entscheide, Vereinbarungen.
- **Offene Punkte & Klaerungsbedarf** — was blieb ungeklaert.
- **Konkrete naechste Schritte** — wer, was, wann.

Bei Beziehungspflege ist der externe Anteil meist sehr knapp oder entfaellt — Coffee-Notizen sind selten teilbar. Dann: minimaler Eintrag mit Datum, Person, Anlass und einem Satz "Beziehung gepflegt"; Substanz im internen Profil-Output.

## 2. Sentiment-Analyse (intern)

Querschnittsanalyse fuer **jedes** Transkript. Bezieht sich auf die *aktuelle* Stimmung/Position der Personen *zu den Themen dieses Gespraechs*.

**Methodik**: **Russell Circumplex** (Valenz x Arousal, vier Quadranten) als universeller Backbone. In Sales-Sub-Modi additiv: **SPIN Buying Signals** + **MEDDIC Buying Readiness**. Detail siehe `skills/recherche-dritte/references/REFERENCE.md` Sektionen *Russell Circumplex*, *SPIN Buying Signals*, *MEDDIC Buying Readiness*.

Pflicht-Inhalt:

- **Quadrant-Mapping je Person** — Hauptphase + Wendepunkte mit Zeitstempel + Bezugspunkt.
- **Tonalitaetsverlauf** — Quadranten-Wanderung ueber die Sitzung.
- **Implizite Erwartungen** — was schwingt mit, wird nicht direkt gesagt.
- **Spannungsfelder** — Themen mit Reibung, Ausweichverhalten.
- **Chemistry** — Passung, geteilte Sprache, Distanz.
- **Rote Flaggen** — Widersprueche, Entscheidungsohnmacht, Zurueckhaltung.
- **Handlungsempfehlungen** — was bei Folgekontakt beachten.

In Sales-Sub-Modi zusaetzlich:

- **SPIN-Signal-Klassen** je Person (Bedarf / Implikation / Need-Pay-off / Resistance / Stalling) mit Beleg, Bezugspunkt, Sales-Konsequenz.
- **MEDDIC-Stand** der Sitzung (Metric, Economic Buyer, Decision Criteria, Decision Process, Identify Pain, Champion) — was klar, was Luecke.

Jede Aussage mit Zeitstempel belegt. Keine Zitate erfinden.

## 3. Profilhypothesen je Person (intern)

Querschnittsanalyse fuer **jedes** Transkript. Bezieht sich auf die *ueberzeitliche* Arbeits- und Verhaltensweise der Personen — unabhaengig vom konkreten Thema.

**Methodik**: **Riemann-Thomann** (Backbone, immer) — Pole Naehe-Dauer / Naehe-Wechsel / Distanz-Dauer / Distanz-Wechsel. **DISC** (Sales-Layer, nur Sales-Sub-Modi) — Stile D / I / S / C. Detail siehe `skills/recherche-dritte/references/REFERENCE.md` Sektionen *Riemann-Thomann (Persoenlichkeits-Backbone)* und *DISC-Layer*.

**Pflicht-Inhalt — Riemann-Thomann (immer):**

| Person | Pol-Hypothese | Beleg | Konfidenz |
|---|---|---|---|
| [Name] | [Pol(e) mit geschaetztem Anteil — z.B. Distanz-Dauer dominant, Distanz-Wechsel ergaenzend] | [12:34, Zitat-Auszug] | niedrig/mittel/hoch |

**Optional — DISC (nur Sales-Sub-Modi):**

| Person | Stil-Tendenz | Beleg | Konfidenz |
|---|---|---|---|
| [Name] | [Hauptstil + ggf. zweite Tendenz, z.B. C dominant, leichter D-Anteil] | [12:34] | niedrig/mittel/hoch |

**Stresssignale (immer):**

| Person | Signal | Trigger | Beleg |
|---|---|---|---|
| [Name] | [Rueckzug / Detail-Forderung / Tempo-Forderung / Dominanz-Anstieg / Beziehungs-Anker] | [Was loeste aus] | [12:34] |

**Empfehlung fuer Umgang** je Person — abgeleitet aus RT-Polen + ggf. DISC + Russell-Verlauf.

Hypothesen, **nie** Diagnosen. Mit Beleg und Konfidenz. Methode nicht vermischen — RT-Pole und DISC-Stile bleiben getrennte Tabellen.

**Uebergabe an `recherche-dritte`:** Pro Person ein Vorschlag-Block fuer `{{ACCOUNT}}/recherche/personen/{{VORNAME_NACHNAME}}.md` — mit RT-Pol-Hypothesen, ggf. DISC-Tendenz, Belegen aus diesem Gespraech, Konfidenz. Akkumulation und Mergen ueber Mandate hinweg ist Owner-Aufgabe von recherche-dritte.

## 4. FAKTEN-Vorschlag

Nach Auswertung alle erwaehnten Entitaeten und Termine extrahieren und als Ergaenzungsvorschlag fuer `FAKTEN.md` ausgeben. Schreibweg siehe `schnittstellen.md` (Abschnitt *Schreibrolle in FAKTEN.md*).

Schema, Kategorien und Status-Werte sind in `ablage/references/REFERENCE.md` dokumentiert (Abschnitt *FAKTEN.md — Schema*). Konventions-Owner: `ablage`.

Vorschlag dem User anzeigen, Bestaetigung abwarten — neue Eintraege initial mit Status `neu-vorgeschlagen`, bei Unsicherheit `unklar`.

## 5. TASKS-Vorschlag

Konkrete Tasks fuer Mandat oder Beziehungspflege vorschlagen.

Kategorien (Auswahl je Thema/Sub-Modus):

- **Vereinbarte Aufgaben** — direkt aus Gespraech (alle Themen).
- **Klaerungsbedarfe** — offene Punkte vor naechstem Termin (alle Themen).
- **Verifikationsaufgaben** — unklare Namen, Orte, Produkte, Daten (alle Themen).
- **Angebotsarbeiten** — was vor Angebot vorzubereiten ist (Sales).
- **Vertragsklaerungen** — Anwalts-/Compliance-Klaerungen (Sales — Vertragsverhandlung).
- **Mandatssteuerung** — Scope, Risiko, Vorbereitung, Nachbereitung (Mandat).
- **Beziehungs-Follow-ups** — wann/wie/mit welchem Aufhaenger naechster Kontakt (Beziehungspflege).

Format:

```
- [ ] [Task] | @[Zustaendig] | [Termin] | Prio: [Hoch/Mittel/Tief] | Ref: [Quelle]
```

Vorschlag anzeigen, **nicht** direkt in `TASKS.md` schreiben. Auf Bestaetigung warten.
