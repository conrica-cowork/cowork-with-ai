---
name: ref_modus-audit
conrica_dev_id: 20260715-115050054-9wN7SLAVUDR5p
description: Modus AUDIT prüft vorhandenen Text gegen die voice-charter.md und liefert
  einen nach Verbindlichkeit gruppierten Bericht mit Pass/Fail-Status.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:492f1997d6c8e61abcb6e910b6e84521409f1d64084d07a03b19e287cff535f4
---

# Modus AUDIT

Prüfe vorhandenen Text gegen die Voice-Charter.

## Eingang

- Zieltext (Pflicht).
- voice-charter.md (Pflicht; fehlt sie, harter Abbruch).
- Audit-Tiefe: quick | full (Default: full).

## Ablauf

1. Charter laden — ohne Charter kein Audit (siehe Pflicht-Invarianten).
2. Invarianten-Prüfung — unverhandelbare Regeln zuerst; jeder Verstoss ist ein Blocker.
3. Soll-Regeln-Prüfung — Verstösse werden als Findings notiert.
4. Empfehlungs-Prüfung — nur bei `full`.
5. Sprachraum-Prüfung — de-CH-Konformität (ss statt ß, Idiomatik).
6. Bericht — voice-audit-<datum>.md mit Findings nach Verbindlichkeit, je mit Fundstelle und Fix-Vorschlag.

## Ausgang

- voice-audit-<datum>.md (strukturierter Bericht).
- Exit-Status: pass | fail (fail bei jedem Invarianten-Verstoss).

## Verweise

- [ref_audit-workflow](ref_audit-workflow.md) (detaillierter Workflow), [ref_hard-tests](ref_hard-tests.md).
