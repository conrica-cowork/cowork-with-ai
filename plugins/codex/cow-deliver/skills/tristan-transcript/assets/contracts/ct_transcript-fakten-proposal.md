---
name: ct_transcript-fakten-proposal
id: 88f2db29-a79f-4ff9-b250-9981f065e19e
version: 0.0.0
lifecycle: o1:new
locale: de-CH
description: FAKTEN-Vorschlag — extrahierte Eigennamen und Termine als Ergänzungsvorschlag
  für FAKTEN.md (filing ist Schema-Owner).
spec:
  inputs:
  - name: transcript
    type: string
    required: true
    description: Quell-Transkript.
  outputs:
  - name: eigennamen
    type: list
    required: true
    description: Personen/Firmen/Orte, Status neu-vorgeschlagen|unklar|kollisionsgefahr.
  - name: termine
    type: list
    description: Workshop-/Meilenstein-Termine.
  gold_standards:
  - id: GS-1
    description: Neue Einträge initial Status neu-vorgeschlagen; auf Bestätigung warten.
content_digest: sha256:29faaa3093f576026b81f2745c27cab102e95d158192c0389672cfc5b4f30e18
---

# Contract: ct_transcript-fakten-proposal

FAKTEN-Vorschlag — extrahierte Eigennamen und Termine als Ergänzungsvorschlag für FAKTEN.md (filing ist Schema-Owner). Produced by the transcript-analysis skill (one of its five mandatory per-transcript outputs).
