---
name: ct_proposal-konzept
id: 05f60b85-f91d-4cbd-bf7a-0ea447d1bc06
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: ANGEBOT-KONZEPT.md — Leitidee, Programmarchitektur, Ablauf, Methoden,
  Materialien (owned by proposal-creation; abhaengig von ANFRAGE + Fach-Skill).
spec:
  inputs:
  - name: anfrage_ref
    type: string
    required: true
    description: Read-only ANGEBOT-ANFRAGE.md (mindestens als Entwurf) — Ziele und
      Ergebnisse.
  - name: fach_skill_output
    type: string
    description: Playbook / Methodenwahl / Energiekurve aus einem Fach-Skill (z.B.
      workshop, strategy). Service-Input, kein Contract-Edge.
  outputs:
  - name: leitidee
    type: string
    required: true
    description: Konzeptname oder Metapher, Kerngedanke in 2-3 Saetzen.
  - name: programmarchitektur
    type: string
    required: true
    description: Gesamtstruktur — welche Teile, welche Reihenfolge, wer verantwortlich.
  - name: ablauf
    type: string
    required: true
    description: Detaillierter Zeitplan mit Bloecken, Methoden, Outputs, Materialien.
  - name: methoden
    type: list
    description: Eingesetzte Formate, kurz, mit Eignung fuer den Kontext.
  - name: materialien
    type: string
    description: Benoetigte Materialien und Vorbereitung der Teilnehmenden.
  gold_standards:
  - id: GS-1
    description: KONZEPT nicht beginnen, solange ANFRAGE nicht mindestens als Entwurf
      vorliegt — Reihenfolge ist verbindlich.
  - id: GS-2
    description: Ablauf muss zu Zielen und Ergebnissen aus ANFRAGE passen; bei Fach-Skill
      dessen Playbook und Methoden-Auswahllogik verwenden.
content_digest: sha256:b0e6bc0202d58dc4b716b976936270b0f3391e0fa48b00bd6cb7fcea34026b26
---

# Contract: ct_proposal-konzept

Produced by the proposal-creation skill (Owner-File `ANGEBOT-KONZEPT.md`). Zweites
Dokument der Reihenfolge ANFRAGE → KONZEPT → VORGEHEN → KOMMERZIELL; abhaengig von
`ANGEBOT-ANFRAGE.md` und dem aktivierten Fach-Skill.
