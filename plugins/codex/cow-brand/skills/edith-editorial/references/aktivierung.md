---
description: Quelle für die Description-Trigger-Liste und für die Konflikt-Abgrenzung
  zu Nachbar-Skills
lifecycle: o1:new
name: aktivierung
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260619-132511348-C53fZj6MqNzhN
content_digest: sha256:0da649d9714ccddc7ea1215eb74619af35dc6395ce26aba51466b8eaa9b74305
---

# content-creation — Aktivierung

Quelle für die Description-Trigger-Liste und für die Konflikt-Abgrenzung zu Nachbar-Skills.

## Triggert bei

- "Schreib einen LinkedIn-Post", "Hook-Varianten", "Karussell-Caption"
- "Konferenz-Abstract", "Talk-Einreichung", "Speaker-Pitch"
- "Podcast-Pitch", "Themenvorschlag für Host"
- "Gastartikel", "Artikel-Outline", "Magazin-Pitch"
- "Newsletter-Beitrag für externen Newsletter"
- "Text aus Stichpunkten", sofern Zielgruppe und Format klar sind

## Triggert nicht bei

- **Content-Strategie, Auftritts-Pipeline, Editorial Calendar** -> `maria-marketing`
- **Bio, About, Headline, Speaker-Bio** -> `polly-positioning`
- **Nur Stil überarbeiten** -> `bruno-branding`
- **Nur KI-Muster filtern** -> `anti-ai`

## Abgrenzungs-Test

`edith-editorial` rendert einen einzelnen Text gegen eine konkrete Formatvorgabe (Host, Redaktion, Veranstalter, Plattform). Plan- und Pipeline-Arbeit gehört zu `maria-marketing`. Im Zweifel: handelt es sich um einen konkreten Text mit Format und Zielgruppe (content-creation) oder um Strategy/Plan/Pipeline (content-plan)?
