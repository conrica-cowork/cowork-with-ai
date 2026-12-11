---
name: naming-schnittstellen
date: 2026-05-31
content_digest: sha256:adfbef3613f2b780809570c6ae96d38427b14ba7a80d1844a708409e35220e66
---

# naming — Schnittstellen

Outgoing edges only. `nadia-naming` listet, wen er konsumiert oder anstoesst — nicht, wer ihn aufruft. Damit ist die Kooperations-Sicht zyklusfrei (`spec_skill-dev`).

## Konsumierte Contracts (read-only)

| Quelle | Konsumtion | Verhalten bei Fehlen |
|---|---|---|
| `profil` (Skill, via `depends_on_skills`) | `POSITIONING` read-only — Kaeufer-Rolle als WEN, Onlyness, Where-to-Play-Anker fuer das Brief. | Brief-Element manuell nachfragen; nie ins POSITIONING zurueck-schreiben. |
| `persona`-Modul (komponiert) | `PERSONA`-Instanz read-only — Buyer-Archetyp als Substanz fuer das Brief-Element `buyer_persona`. Das Brief verweist auf die `persona`-Instanz (`persona_<user>_<archetype-slug>.md`); die Substanz lebt im `persona`-Modul. | Brief-Element manuell mit Rolle + Sprache + Kauf-Kontext erfassen. |
| `strategie` (optional, Stage-2) | Where-to-Play und How-to-Win als Brief-Fundament. | Brief-Element manuell erfassen. |
| `recherche-dritte` (optional) | Wettbewerbs-Mapping fuer das Brief-Element `category_competitors`. | LLM-Sweep in der `briefing`-Referenz, primaer / sekundaer markieren. |

Read-only-Disziplin: `nadia-naming` schreibt **nie** in `positioning`- oder `persona`-Instanz-Files zurueck (vgl. Pflicht-Invariante 8 in `INVARIANTEN.md`).

## Empfehlungen fuer nachgelagerte Skills (outgoing only)

Nach Final-Wahl — nicht Teil des naming-Workflows, sondern Aktivierungs-Hinweis im Recommendation-Output:

- **`bruno-branding`** — Voice-Anker rund um den Final-Namen entwickeln.
- **`anti-ai`** — Brief-, Shortlist-, Validation-, Recommendation- und Audit-Texte gehen vor Confirm-vor-Write durch den anti-ai-Lint.

Die nachgelagerten Skills werden nicht orchestriert — der Output benennt sie als naechste Schritte und ueberlaesst die Aktivierung dem User oder dem rufenden Agenten.
