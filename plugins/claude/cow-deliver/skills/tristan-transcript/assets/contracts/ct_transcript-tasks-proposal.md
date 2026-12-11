---
name: ct_transcript-tasks-proposal
id: 454e0e1e-4d35-4deb-9227-a81b174d722d
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: TASKS-Vorschlag — konkrete Tasks aus dem Gespräch, inline, auf Bestätigung
  wartend (nie direkt in TASKS.md).
spec:
  inputs:
  - name: transcript
    type: string
    required: true
    description: Quell-Transkript.
  - name: theme
    type: enum
    required: true
    description: Steuert die Task-Kategorien.
  outputs:
  - name: tasks
    type: list
    required: true
    description: Task | Zuständig | Termin | Prio | Ref.
  gold_standards:
  - id: GS-1
    description: Vorschlag anzeigen, nicht direkt in TASKS.md schreiben; auf Bestätigung
      warten.
content_digest: sha256:8c2581dfaa8a778b40cf83e3a954e685724b949e44cf5e7cfb1321d059cdd4a2
---

# Contract: ct_transcript-tasks-proposal

TASKS-Vorschlag — konkrete Tasks aus dem Gespräch, inline, auf Bestätigung wartend (nie direkt in TASKS.md). Produced by the transcript-analysis skill (one of its five mandatory per-transcript outputs).
