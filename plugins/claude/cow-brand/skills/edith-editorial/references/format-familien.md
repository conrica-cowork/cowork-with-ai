---
description: Die Detail-Reference-Cookbooks sind Hosted References des Atoms (`ref_*`)
  und werden on-demand geladen
lifecycle: o1:new
name: format-familien
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260619-132511349-4bEGfHnPw5xJy
content_digest: sha256:483bad0b62da8861c2600ee33027e342d4e4d4617b26e7a5a0f6c6742219c8c0
---

# content-creation — Format-Familien und Output-Konvention

## Format-Familien

| Format-Familie | Typische Outputs | Detail-Reference |
|---|---|---|
| LinkedIn | Quick Take, Haltung, Methode, Entscheidung, Karussell-Caption | [`ref_format-linkedin`](ref_format-linkedin.md) |
| Abstract / Pitch | Konferenz-Abstract, Speaker-Pitch, Podcast-Pitch, Magazin-Pitch | [`ref_format-pitch`](ref_format-pitch.md) |
| Artikel | Gastartikel-Outline, Volltext, externer Newsletter | [`ref_format-artikel`](ref_format-artikel.md) |
| Custom | vom User oder Host vorgegeben | [`ref_workflow`](ref_workflow.md) |

Die Detail-Reference-Cookbooks sind Hosted References des Atoms (`ref_*`) und werden on-demand geladen.

## Output-Konvention

```
Format: <Vorgabe>
Zielgruppe: <konkret>
Kontext: <Veranstaltung / Plattform / Host>
Takeaway: <ein Satz>
Laenge: <Ist / Soll>

<finaler Text>

[ENTSCHEIDUNG: ...] (falls relevant)
[QUELLEN: ...] (falls aus POSITIONING-<user>.md / PROFIL-<user>.md / PERSONA-<user>.md / brand-<user>.yaml / CONTENT_PLAN.md verwendet)
```

Der Output-Header steht über dem finalen Text. Arbeits-Tags (`[ENTSCHEIDUNG:...]`, `[QUELLEN:...]`) sind optional und werden nur gesetzt, wenn relevant. Der finale Text selbst enthält keine Tags.
