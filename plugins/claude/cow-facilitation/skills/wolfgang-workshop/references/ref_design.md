---
name: ref_design
purpose: Design eines Anlasses — Typ- und Playbook-Wahl, Achsen & Mechanismen (Skalierungsachsen,
  relative/Backward-Planung), bevor das Grobkonzept steht.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:d8185cbf8b8bd6ec105947db5230936059992f0a60b55f2816111b5e23429ab2
---


# Design

Übersetzt den geklärten Auftrag in **Designentscheidungen**: welcher **Typ** und welches
**Playbook**, an welcher Position auf den **Achsen**, mit welchen **Mechanismen**. Liefert
das Gerüst, auf dem Grob- und Detailkonzept aufbauen.


## Method

### Routing: Output-Lokus → Typ → Playbook

| Output liegt bei | Setting | Typ | Playbook |
|---|---|---|---|
| Organisation | Führungsgremium | Retraite / Klausur | A–E (Themenrouting) |
| Organisation | Operative Gruppe | Operativer Workshop | F |
| Person | egal | Training | G |

Themenrouting der Retraite: Leitbild → A · Strategie → B · Ausrichtung → C · Führung → D ·
Organisation/Rollen → E (siehe [`ref_playbooks`](ref_playbooks.md)).

### Achsen & Mechanismen

- **Skalierungsachsen** — Teilnehmerzahl, Informationsbedarf, Netto-Zeit, Ernte-Bedarf
  bestimmen Grösse, Input-Dauer, Rundenzahl, Ernte-Aufwand (Detail je Methoden-Playbook).
- **Relative Planung** — wichtigste Ergebnisse zuerst; die Zeit folgt der Priorität, nicht umgekehrt.
- **Backward-Planung** — vom geforderten Ergebnis rückwärts: welche Grundmuster-Sequenz führt dahin?
- **Methoden-Playbook** — bei interaktiven Formaten ein Playbook aus [`ref_playbooks`](ref_playbooks.md) wählen
  (World-Café, Open Space, Fishbowl …), zusammengesetzt aus Basis-Interaktionen ([`ref_interaktionen`](ref_interaktionen.md)).

### Dauer-Heuristiken

< 1 Tag: max. 2 Ergebnisse · 1 Tag: Kernblöcke morgens, aktivierend nachmittags ·
1.5 Tage: Tag 1 Divergenz, Tag 2 Konvergenz · 2+ Tage: Vertiefung + persönlicher Austausch.

## Abgrenzung

- **Blockweise Methodenwahl** → `session-detailkonzept`. **Minutenablauf** → `session-drehbuch`.

## Cross-references

- [`skill_session`](../SKILL.md) · [`ref_playbooks`](ref_playbooks.md) · [`ref_interaktionen`](ref_interaktionen.md)
