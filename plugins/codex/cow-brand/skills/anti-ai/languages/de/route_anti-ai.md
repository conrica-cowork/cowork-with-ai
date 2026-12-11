---
description: Output-Filter gegen KI-typische Schreibmuster im Deutschen — Verbotsliste, Strukturmuster, Positiv-Prinzipien, Self-Check. Filtert Form, nicht Substanz.
lifecycle: o1:new
name: cow-anti-ai
title: Anti-KI-Schreibfilter
locale: de-CH
conrica_dev_id: 20260617-143857306-DCWpHkL4rMw4K
---

# anti-ai

Output-Filter gegen KI-typische Schreibmuster im Deutschen. Filtert **Form, nicht Substanz** — ändert keine Fakten und erfindet keine Inhalte.

```yaml
content_type: router
name: anti-ai
skill_type: output
trigger: ["KI-Pattern entfernen", "anti-ai durchlaufen", "auf KI-Stil prüfen"]
consumes:
  - { name: text, required: true }
  - { name: mode, required: false, default: filter }
produces: [bereinigter-text, befund]
```

## Method

1. **Verbotsliste-Pass** ([Verbotsliste](ref_banned.md "INCLUDE")) — die Liste Eintrag für Eintrag anwenden: `hart` immer ersetzen, `Tendenz` ersetzen, ausser der Grund dagegen lässt sich nennen.
2. **Strukturmuster-Pass** ([Strukturmuster](ref_patterns.md "INCLUDE")) — Satzbaumuster prüfen.
3. **Positiv-Prinzipien anwenden** ([Positiv-Prinzipien](ref_principles.md "INCLUDE")).
4. **Self-Check** ([Self-Check](ref_self-check.md "INCLUDE")).

ifdef::diagnostics.incl=trace[]
> **Trace:** protokolliere pro Ersetzung das Muster, die Fundstelle und die Begründung.
endif::[]
