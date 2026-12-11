---
conrica_dev_id: 20260626-062133522-4oiagLBQUhUXV
name: cow-session-pruefung
skill_type: process
locale: de-CH
content_digest: sha256:2b6b7e689473c626dac966c790cabdd314d0feb1e6330c65fff6e77a5849e800
---

# session · pruefung

```yaml
content_type: router
name: session-pruefung
skill_type: process
trigger: ["Konzept prüfen", "Ablauf reviewen", "Workshop-Qualität prüfen", "fremdes Konzept beurteilen"]
```

Prüft ein Konzept auf **drei Ebenen** — auch für fremde Konzepte. Es ist **dasselbe Achsen-Raster
wie die Erarbeitung, im Review-Modus**: die Kritikalität jedes Prüfpunkts skaliert mit den Achsen
(je grösser, länger oder beschlussorientierter der Anlass, desto höher das Risiko).

## Die drei Prüf-Ebenen

### Schritt — ist jeder Erarbeitungs-Schritt vollständig?

Auftragsklärung vollständig (alle Pflichtfragen, Output-Lokus)? Grobkonzept stimmig (Energiekurve,
Pausen, Typ-Passung)? Detailkonzept methodisch sauber (jeder Block ein klares Grundmuster)?

### Ergebnis — hält das fertige Konzept?

- [ref_review](references/ref_review.md) — typ-spezifische Qualitätskriterien (generisch + Training-Zusatz)
- [ref_antipatterns](references/ref_antipatterns.md) — Antimuster (Symptom + verletztes Kriterium)

### Achsen — sind die Skalierungs-/Design-Achsen kohärent?

- [ref_skalierungsachsen](references/ref_skalierungsachsen.md) — Achsen-Setzung; das Raster trägt von
  der Planung in die Qualitätsprüfung. Die Achsenposition bestimmt die **Kritikalität** der Prüfpunkte.

## Prüf-Punkt-Form & Report

Jeder Prüfpunkt: **Kriterium · Warum · Erfüllt-wenn · Gegenmassnahme · Kritikalität (Hoch/Mittel/Tief)**.
Die Kritikalität skaliert mit den Achsen (Teilnehmerzahl, Verbindlichkeit/Beschluss, Netto-Zeit,
Heterogenität). Ergebnis als [ast_review-report](assets/ast_review-report.md) ausgeben (Status
✅/⚠️/❌/➖ je Ebene).

## Cross-references

- Zurück zum Haupt-Router: [`wolfgang-workshop`](./prompt_session.md) · Erarbeitung: [`erarbeitung`](./prompt_erarbeitung.md)
