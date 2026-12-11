---
description: Outgoing edges only. `edith-editorial` listet, wen er konsumiert oder
  anstoesst — nicht, wer ihn aufruft. Damit ist die Kooperations-Sicht zyklusfrei
  (`spec_skill-dev`)
lifecycle: o1:new
name: schnittstellen
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260619-132511350-DL7HHhFL842LQ
content_digest: sha256:5b3941cd8218a1a6b2f9cb895c47e3555aa7d6cb1ac8c5cb13b3b03f934fa8ac
---

# content-creation — Schnittstellen

Outgoing edges only. `edith-editorial` listet, wen er konsumiert oder anstoesst — nicht, wer ihn aufruft. Damit ist die Kooperations-Sicht zyklusfrei (`spec_skill-dev`).

## Konsumierte Contracts (read-only)

| Quelle | Konsumtion | Verhalten bei Fehlen |
|---|---|---|
| `polly-positioning` | `POSITIONING-<user>.md` (Käuferlinse — WEN-Match, WAS, WOFÜR), `PROFIL-<user>.md` (CV-Belege) und `PERSONA-<user>.md` (Persönlichkeits-Anschluss) | weiterarbeiten ohne, Annahmen markieren |
| `bruno-branding` | `brand-<user>.yaml` — Positionierung, Anker-Worte, Edge-Metaphern, Anti-Liste, Plattform-Regeln und Voice-Regeln | weiterarbeiten ohne, Anti-Liste-Filter inaktiv |
| `maria-marketing` | `CONTENT_PLAN.md` oder Render-Briefing für Pillar, Persona, Format, Deadline | Standard-Briefing nutzen |

Read-only-Disziplin: `edith-editorial` schreibt nie in `polly-positioning`-, `bruno-branding`- oder `maria-marketing`-Owner-Files zurück. Plan-Status bleibt bei `maria-marketing`; Profil-Substanz bleibt bei `polly-positioning`.

## Nachgelagerte Skills (outgoing)

| Skill | Beziehung |
|---|---|
| `anti-ai` | finaler KI-Pattern-Filter vor Abgabe |
| `bruno-branding` | Voice-Skill für unterschwellige Stil-Anwendung; bei knappen Formaten zurückhaltend |
| `stella-strategy` | optional für Frameworks und fachliche Konzepte |

`edith-editorial` pflegt kein Owner-File. Substanz und Plan-Status bleiben bei den jeweiligen Owner-Skills.
