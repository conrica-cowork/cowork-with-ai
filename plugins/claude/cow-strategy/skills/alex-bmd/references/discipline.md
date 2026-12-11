---
name: bmd-discipline
date: 2026-05-31
content_digest: sha256:8b326292b4a558b937a6cfa7d57cf68c78456097de9df6acf9fc2fa7ef94bcce
---

# BMD — Disziplin

Business Model Development (BMD) ist die Disziplin, die das **Geschaeftsmodell**
als eigenstaendigen Untersuchungs- und Gestaltungsgegenstand behandelt. Ein
Geschaeftsmodell beschreibt die **Logik**, mit der eine Organisation Wert
**schafft, liefert und erfasst** (Osterwalder/Pigneur 2010). BMD ist weder
Strategie noch Operations, sondern das Bindeglied: Es macht explizit, wie
strategische Entscheidungen sich in eine funktionierende Wertarchitektur
uebersetzen.

## Drei Eigenschaften eines Geschaeftsmodells (Zott/Amit/Massa 2011)

- **System.** Das Modell ist kein Bauteil-Stapel, sondern eine zusammenhaengende
  Konfiguration. Aenderung eines Bausteins verschiebt andere.
- **Boundary-spanning.** Lieferanten, Kunden, Partner gehoeren ins Modell, nicht
  nur der Anbieter.
- **Activity-centric.** Was tatsaechlich **getan** wird, nicht was behauptet wird.

## Abgrenzung zur Strategie

| Dimension | Strategie | BMD |
|---|---|---|
| Leitfrage | "Wie gewinnen wir gegen wen?" | "Wie funktioniert unsere Wertlogik?" |
| Bezugspunkt | Wettbewerb, Markt, Position | Kunde, Wert, Aktivitaeten, Partner |
| Zeithorizont | mehrjaehrig, Richtung | mittel — testbar, iterierbar |
| Output | Positionierung, Stossrichtungen | Modell-Architektur, Hypothesen, Validierungen |
| Anlass | Marktshift, Reorganisation | Neugruendung, neues Geschaeftsfeld, Plattform-Pivot |

Schnittstelle: Porters **Activity Systems** (HBR 1996) — Strategie als
kohaerentes Aktivitaetssystem ist exakt der Punkt, an dem Strategie und BMD
ineinandergreifen.

## Was BMD **nicht** ist

- **Kein Businessplan.** Der Businessplan ist ein Genehmigungsdokument, das
  Geschaeftsmodell ist seine Architektur-Schicht.
- **Kein Marketing-Plan.** Marketing operationalisiert die Value Proposition,
  baut sie aber nicht.
- **Keine Produktstrategie.** Produkte sind ein Vehikel der Wertlogik, nicht ihr
  Aequivalent.
- **Keine Finanzplanung.** Revenue/Cost-Struktur sind Bestandteile, aber der
  Plan ist nachgelagert.
- **Kein Innovation-Theatre.** BMD ohne Validierung bleibt Hypothese.

## BMD als Prozess — der Double Diamond

BMD-Arbeit laeuft als benannter Flow `ideation → research → outline → test → solid`
(siehe `RFC-STATUS-AND-FLOW`). Fuenf Phasen, jede mit eigener Verantwortung:

- **ideation** — divergent. Viele Hypothesen, Kandidaten, keine Konvergenz.
- **research** — eine Hypothese hart bearbeitet. Customer- und Markt-Evidenz.
- **outline** — eine BMC-Form, eine Revenue-Logik, eine Kostenstruktur. Intern
  vollstaendig, extern ungetestet.
- **test** — Aussenwelt: Kunden zahlen, Partner committen, Markt reagiert.
- **solid** — load-bearing. Das Modell traegt operationale Entscheidungen.

Jede Phasen-Transition wird durch einen **Quality-Gate (Scrutiny)** geprueft.
Skipping einer Scrutiny ist kein prozeduraler Verstoss — es ist ein Build-Fehler
(`SKILL-GOLDSTANDARD.md` §11 Pflicht-Regel 4).

## Aggregations-Contract `BUSINESS-MODEL` (Stage-1b)

Der Endzustand der BMD-Arbeit ist ein **Aggregations-Contract** `BUSINESS-MODEL`,
der die Outputs der eingesetzten Modelle (BMC, VPC, JTBD; pro Flow weitere)
unter einer Mandats-Klammer (Status, Flow-Stage) buendelt. Die Schema-Definition
des Aggregats ist Stage-1b-Arbeit.

<!-- Stage-1a-Stub: Die genaue Felder-Struktur des BUSINESS-MODEL-Contracts wird
in Stage-1b im skills/bmd/SKILL.md gecuttet. -->

## Quellen

- Osterwalder, Pigneur (2010): *Business Model Generation*.
- Zott, Amit, Massa (2011): *The Business Model: Recent Developments and Future Research*. Journal of Management 37(4).
- Porter (1996): *What is Strategy?* HBR Nov-Dec 1996.
- `library/research/business-model-development.md` §1 *(lost source — see [#113](https://github.com/tqhaas/conrica-dev/issues/113))*.
