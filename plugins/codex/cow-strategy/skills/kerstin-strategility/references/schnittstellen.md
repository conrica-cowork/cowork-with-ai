---
name: strategility-schnittstellen
date: 2026-06-24
source: Strategility-Skill-Design — Abgrenzung im strategy-Cluster
content_digest: sha256:6bd86dd32a6058d9165961ebde8c442f1d697b9d3c971aefaf62bf73594b2381
---

# strategility — Schnittstellen

`kerstin-strategility` ist Wissens-/Prozesslieferant und schreibt keinen formalisierten Contract.
Die wichtigste Kante ist die **Koexistenz mit `stella-strategy`**: keine Duplikate.

## → strategy (Frameworks & Tools, read-only Wissen)

`kerstin-strategility` führt den **agilen Prozess**; die fachlichen Framework-Substanzen liegen
in `stella-strategy` und werden von dort gezogen, nicht hier dupliziert:

- **SWOT, SWOT³, Umfeldanalyse (PESTEL, 5 Forces, Stakeholder), Storytelling-Canvas,
  Stossrichtungsevaluation, Wirkungsindikatoren-Tiefe, Jenga-/Risiko-Turm** →
  `strategy/references/ref_strategility.md`
- **Strategie-Pyramide, Slot-/Variante-/Wahl-Logik** → `strategy/references/ref_pyramide.md`
- **Generischer Drei-Phasen-Prozess** → `strategy/references/ref_prozess.md`
- **Framework-Tiefe (Diamant, Play to Win, TOWS, BCG …)** → `strategy/references/ref_frameworks.md`

Faustregel: Fragt der User nach *einem Werkzeug* (SWOT, Pyramide, Stossrichtungs-
Bewertung) → `stella-strategy`. Fragt er nach *dem agilen Vorgehen* (Flow, Iteration, Rollen,
Experimentieren) → `kerstin-strategility`.

## → bmd

Geschäftsmodell-Substanz (BMC, VPC, JTBD). Strategievarianten mit Geschäftsmodell-Bezug
können an `alex-bmd` übergeben werden.

## → workshop

Didaktische Konzeption der Strategility-Ereignisse (Kick-off, Review & Planning,
Big-Room-Planning) als Workshop: Ablauf, Methoden, Lernziele → `workshop`.

## → profile (read-only, optional)

Käufer-/Positionierungs-Anker (POSITIONING, PROFIL) für die Storytelling-Arbeit, falls
vorhanden; fehlen sie, wird ohne Ankerung gearbeitet.

## BoK-Quellen

`bok_strategility-flow` · `bok_strategility-rollenmodell` ·
`bok_strategility-entscheidungsexperimente` (codex/bok/658-business-management/).
