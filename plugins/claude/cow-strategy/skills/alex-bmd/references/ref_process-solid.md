---
name: ref_process-solid
conrica_dev_id: 20260622-193214643-1XeQgyLwWU1hm
purpose: BMD process-Referenz 'solid'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:4a034353d747e7eec0fa0b8b0b5913fe3da2a56ea48d39da6fb9dfabae3625b1
---

# solid

Fuenfte Phase des Double Diamonds. **Das Modell hat eine load-bearing Form
erreicht.** Es kann operative Entscheidungen tragen: Budgets, Investitionen,
Vertraege, Hires. Statuswert per `RFC-STATUS-AND-FLOW`: `living` (durch Use
und Reliance, unfrozen) oder `approved` (durch formellen Akt, frozen).

## Phase-Frage

Ist das Modell **dependable** in operativen Entscheidungen?

## Eingangs-Bedingung

- `test-exit`-Scrutiny mit PASS — Aussenwelt-Belege liegen vor.
- Negative Befunde aus `test` sind aufgearbeitet (Pivot durchgefuehrt, oder
  Pivot bewusst abgelehnt).

## Ausgangs-Bedingung

- **Status `living`** oder **`approved`** wird gesetzt — bewusster Akt, nicht
  Automatik.
- **Aggregations-Contract `BUSINESS-MODEL`** (Stage-1b-Form) ist erzeugt und
  buendelt: BMC, VPC pro Segment, JTBD-Job-Statements, Wettbewerber-Mapping,
  Test-Befund-Zusammenfassung.
- **Deliverable** ist gerendert (Stage-2): ein BUSINESS-MODEL-Onepager.
- **Re-Entry-Trigger sind explizit benannt** — was wuerde ein `solid-revisit`
  rechtfertigen? (Markt-Ereignis, Regulierung, Customer-Wanderung). Vermeidet
  Praeferenz-Reopens.

## Status-Logik (per `RFC-STATUS-AND-FLOW`)

- **`living`** — das Modell wird in operativen Entscheidungen verwendet, **und**
  ist bewusst noch im Wandel. Periodische Reviews.
- **`approved`** — das Modell ist formell freigegeben (Vorstandsbeschluss,
  Investorenrunde, Budget-Verabschiedung), **frozen**. Aenderung erfordert
  neuen formellen Akt.
- Beide setzen `flow: solid` voraus (siehe Gate-Logik).

## Vorgehen

1. **Negative Befunde verarbeiten.** Pro Befund aus `test`: Pivot durchgefuehrt
   oder bewusst abgelehnt (mit Begruendung).
2. **Aggregation.** BMC, VPC, JTBD-Substanz, Wettbewerber-Mapping, Test-Befund
   in den `BUSINESS-MODEL`-Aggregations-Contract eintragen.
3. **Status-Wahl.** Mit dem Mandanten klaeren: `living` (laufende Anpassung
   erwartet) oder `approved` (formeller Akt). Default: `living`.
4. **Re-Entry-Trigger benennen.** Konkrete externe Bedingungen, unter denen das
   Modell reopened wird (Marktshift, Regulierung, Customer-Wanderung). Diese
   werden im `solid-revisit`-Gate als Trigger-Quelle geprueft.
5. **Deliverable rendern** (Stage-2). BUSINESS-MODEL-Onepager.
6. **Periodische Review-Frequenz festlegen.** Quartal? Halbjahr? Trigger-basiert?
7. **Scrutiny `solid-revisit`** ist **nicht** ein Forward-Gate — sie wird
   gerufen, wenn jemand das Modell reopened. Sie pruefen, ob der Trigger
   gerechtfertigt ist.

## Anti-Patterns dieser Phase

- **Premature `approved`.** Das Modell wird formell freigegeben, bevor `test`
  mit ausreichend Aussenwelt-Belegen geprueft wurde.
- **Phantom-Solid.** `flow: solid` wird gesetzt, ohne dass `test-exit`
  tatsaechlich passiert wurde — der Gate wurde umgangen.
- **Re-Entry-Trigger fehlt.** Das Modell wird `living` gesetzt, ohne explizite
  Bedingungen, unter denen es revidiert wird. Folge: Praeferenz-Reopens werden
  spaeter nicht erkannt (`anti-patterns.md` A9).
- **Deliverable als Substanz.** Der Onepager wird als das Modell missverstanden;
  Substanz lebt im BUSINESS-MODEL-Contract, der Onepager ist die Visualisierung.
