---
name: ref_review
purpose: Review — Qualitätsprüfung eines bestehenden Konzepts gegen typ-spezifische
  Kriterien (Workshop/Retraite und Training), mit Überarbeitungs-Regel.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:500d4097d14a71107d80d07b94615ecd64614ac9a0f8a924d2af74c606ce7b10
---


# Review

Prüft ein **bestehendes Konzept** vor der Auslieferung gegen typ-spezifische Kriterien.
Schlussphase des Konzeptionsprozesses; auch für die Prüfung fremder Konzepte einsetzbar.


## Method

### Kriterien Workshop / Retraite

Ergebnisorientierung · Methodenvielfalt · Energiekurve · Zeitreserve · Ausgewogenheit ·
Materialvollständigkeit · SMART-Tasks.

### Zusatzkriterien Training

Bloom-Lernziel vorhanden · Anwendungsanteil ≥ 30 % · Lernerfolgs-Check · Transfer-Auftrag.

### Regel

Bei **zwei oder mehr** nicht erfüllten Kriterien: **überarbeiten** (kein „grün" geben).

### Befund-Form

Je Kriterium: `OK | LÜCKE` + kurzer Befund + konkreter Verbesserungsvorschlag. Bei `LÜCKE`
das benannte **Antimuster** ([`ref_antipatterns`](ref_antipatterns.md)) nennen — das Gegenmuster liefert den
Vorschlag. Abschluss: Gesamturteil (auslieferbar / überarbeiten) mit Begründung.

### Wissensbasis

- [ref_antipatterns](ref_antipatterns.md)

## Cross-references

- [`skill_session`](../SKILL.md) · [`ref_grundmuster`](ref_grundmuster.md) · [`ref_antipatterns`](ref_antipatterns.md)
