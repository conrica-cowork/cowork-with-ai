---
description: Outgoing edges only. `maria-marketing` listet, wen er konsumiert oder
  anstoesst — nicht, wer ihn aufruft. Damit ist die Kooperations-Sicht zyklusfrei
  (`spec_skill-dev`)
lifecycle: o1:new
name: schnittstellen
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260619-132511352-3sziCykjtULVm
content_digest: sha256:57e5fdc8b78a0b9a2da0f972af6984758720ecfe46e7d9139a3cfca1ff0df18e
---

# content-plan — Schnittstellen

Outgoing edges only. `maria-marketing` listet, wen er konsumiert oder anstoesst — nicht, wer ihn aufruft. Damit ist die Kooperations-Sicht zyklusfrei (`spec_skill-dev`).

## Konsumierte Contracts (read-only)

| Quelle | Konsumtion | Verhalten bei Fehlen |
|---|---|---|
| `profil` | `PROFIL-<user>.md` (CV) und `PERSONA-<user>.md` (Persoenlichkeit) — Substanz, Belege, Speaker-/Author-Bio-Kontext, Match gegen Buyer-Persona | `profil`-Intake vorschlagen |
| `brand-voice-<user>` | `brand-<user>.yaml` — Positionierung, Zielgruppen-Match (Onlyness, target_buyer) und Anti-Liste-Filter | brand-voice-Skill aktivieren |

Read-only-Disziplin: `maria-marketing` schreibt nie in `profil`- oder `brand-voice-<user>`-Owner-Files zurueck.

## Nachgelagerte Skills (outgoing)

| Skill | Beziehung |
|---|---|
| `edith-editorial` | delegiert Render von Abstracts, Pitches, Beitragsentwuerfen und Folge-Posts |
| `recherche-dritte` | optional fuer Veranstalter, Hosts, Redaktionen, Zielgruppen und Marktumfeld |
| `strategie` | optional fuer Strategility-Frameworks und fachliche Tiefenanker |
| `workshop` | nach GO bei Workshop-Anfrage fuer didaktische Konzeption |
| Connector (`storage_*`) | Pflichtweg fuer SharePoint-/OneDrive-Schreibvorgaenge (`storage_write` → `storage_confirm`, STOP-Gate) |

Render-Briefing an `edith-editorial` enthaelt Formatvorgabe, Zielgruppe, Takeaway, Material, Laenge, Deadline — alles, was content-creation fuer einen sauberen Erstwurf braucht.
