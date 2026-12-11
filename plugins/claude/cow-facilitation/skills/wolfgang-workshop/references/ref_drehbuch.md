---
name: ref_drehbuch
purpose: Drehbuch — minutengenauer Ablaufplan (Run-of-Show) je Block mit Zeit, Grundmuster,
  Methode, Material, Output und Verantwortlichkeit.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:f7058fc62069a876e50463b804c39193fcb892d8ed145398e140af43fd991bf3
---


# Drehbuch

Verdichtet das Detailkonzept zum **Drehbuch**: der minutengenaue Ablaufplan, mit dem
moderiert wird. Output-Skill — erzeugt das lieferbare Artefakt.


## Method

### Spalten je Zeile

| Zeit | Dauer | Baustein/Block | Grundmuster | Methode | Material | Output | Wer |
|---|---|---|---|---|---|---|---|

### Regeln

- **Zeitsumme = Netto-Zeit + Pausen + Puffer.** Pro Halbtag ~10 % Reserve einplanen.
- **Wechsel-/Rüstzeiten** explizit als eigene Zeilen (nicht „verstecken").
- **Signal beim Wechsel** (Glocke/Ansage) und sichtbare Timebox notieren.
- Bei Methoden-Playbooks (z.B. World-Café) den **Grobablauf der Bausteine** übernehmen und je
  Achsen-Position (Teilnehmerzahl, Netto-Zeit) die Dauer setzen ([`ref_playbooks`](ref_playbooks.md)).

### Ausgabeform

Tabelle (eine Zeile je Block/Baustein) plus eine **Vorbereitungs-/Materialliste** als Anhang.
Template: `assets/ablaufplan-template`.

## Cross-references

- [`skill_session-detailkonzept`](ref_detailkonzept.md) · [`ref_playbooks`](ref_playbooks.md)
