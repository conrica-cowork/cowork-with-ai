---
conrica_dev_id: 20260626-062133522-A1pr1ZtxMtXBe
name: cow-session-erarbeitung
skill_type: process
locale: de-CH
content_digest: sha256:802025d1178e70ed88a842fdc7265d166629e36a816a2ad521bce316955e2810
---

# session · erarbeitung

```yaml
content_type: router
name: session-erarbeitung
skill_type: process
trigger: ["Workshop erarbeiten", "Grobkonzept", "Detailkonzept", "Drehbuch", "Ablaufplan erstellen"]
```

Der **Erarbeitungs-Prozess**: ein Konzept entsteht in **vier Makro-Schritten**. Die Schritte 2–4
sind nicht drei lose Phasen, sondern **ein Plan in drei Granularitäten** (Grobkonzept → Detailkonzept
→ Drehbuch), durchgehend **rückwärts geplant und Fibonacci-geschätzt** ([`ref_taktung-rueckwaerts`](references/ref_taktung-rueckwaerts.md)),
damit das Zeitbudget aufgeht.

## Die vier Schritte

### 1 · Auftragsklärung (STOP-Gate)

Ziele, konkrete Ergebnisse, Erfolgsfaktoren, Rahmenbedingungen, **Output-Lokus**. Unvollständig → STOP,
nicht weiter konzipieren.

- [ref_auftragsklaerung](references/ref_auftragsklaerung.md)

### 2 · Grobkonzept / Planung — *erste Granularität*

Typ-/Playbook-Wahl, Grobablauf mit Energiekurve, über die **Achsen** parametrisiert und **rückwärts
getaktet**.

- [ref_design](references/ref_design.md) — Typ/Playbook-Wahl, Achsen & Mechanismen
- [ref_grobkonzept](references/ref_grobkonzept.md) — Phasen, Energiekurve, Standardtag
- [ref_skalierungsachsen](references/ref_skalierungsachsen.md) — invariantes Skelett + Achsen
- [ref_taktung-rueckwaerts](references/ref_taktung-rueckwaerts.md) — Rückwärtsplanung + dreistufige Verfeinerung + **Fibonacci-Schätzung**

### 3 · Detailkonzept — *zweite Granularität*

Methodenwahl je Block nach der 3-Schichten-Logik (Grundmuster → Format/Playbook → Komplex).

- [ref_detailkonzept](references/ref_detailkonzept.md) — Methodenwahl je Block
- [ref_grundmuster](references/ref_grundmuster.md) · [methoden](references/methoden.md) · [ref_playbooks](references/ref_playbooks.md)

### 4 · Unterlagen — *dritte Granularität + Liefer-Artefakte*

Minutengenauer Ablaufplan (Drehbuch), Anleitungen, Liefer-Vorlagen.

- [ref_drehbuch](references/ref_drehbuch.md) — Drehbuch (minutengenau); Vorlage: [ast_drehbuch](assets/ast_drehbuch.md)
- [ref_anleitungen](references/ref_anleitungen.md) — Host-/Moderations-Leitfäden; Vorlage: [ast_moderations-handbuch](assets/ast_moderations-handbuch.md)
- Liefer-Vorlagen: [ast_checkliste](assets/ast_checkliste.md) (Material/Raum/Nacharbeit) · [ast_drehbuch](assets/ast_drehbuch.md) · [ast_moderations-handbuch](assets/ast_moderations-handbuch.md)

## Typ-spezifische Vertiefung

- **Training/Seminar** → die Lern-Overlay: [ref_bloom-lernziele](references/ref_bloom-lernziele.md) (Lernziel-Verben), [ast_aufgaben](assets/ast_aufgaben.md) (üben), [ast_pruefungskatalog](assets/ast_pruefungskatalog.md) (Lernerfolgs-Check), Transfer-Auftrag.
- **Problemlösungs-/Strategie-Block** → [ref_wirkungsbaum](references/ref_wirkungsbaum.md) (Ursachen–Lösungs–Wirkungsbaum).
- **Impuls/Keynote-Block** → [ref_interventionsdesign](references/ref_interventionsdesign.md) (Aussagen → Bausteine).

## Cross-references

- Zurück zum Haupt-Router: [`wolfgang-workshop`](./prompt_session.md) · Prüfung: [`pruefung`](./prompt_pruefung.md)
