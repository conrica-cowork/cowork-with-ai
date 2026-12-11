---
name: ref_methodology
conrica_dev_id: 20260622-064857284-1sajtywPpFv6s
description: Methodik des PERSONALITY-PROFILE — Innen- vs. Aussen-Sicht, Core-Schema,
  Evidenz-Hierarchie und algorithmische Color-Derivation der personality_colors.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:429dcb1dcfc72f56e5577dae6a4440c6ffd2e2717c95add56a3a43d84488fc64
---

# personality-profile — methodology

Das `PERSONALITY-PROFILE` ist das psychologische Selbst-Profil eines Subjekts (Person ODER Firma). Es blickt **nach innen** — auf Werte, intrinsische Motivation, Wahrnehmungs-Stil, Identitaets-Kern und psychologische Muster.

## Drei Abgrenzungen (Innen vs. Aussen)

- **PROFIL/CV** — aussen, vergangen: belegbare Werdegang-Fakten. Job-Titel sind Aussen-Etiketten, keine Identity-Core-Substanz.
- **POSITIONING** — aussen, jetzt: Kaeufer-Linse (WER/WEN/WAS/WIE/WOFUER/WOW).
- **PERSONA** — aussen, auf den Kaeufer: Job-to-be-done, Trigger, Pain, Fit.
- **PERSONALITY-PROFILE** — innen, auf das Subjekt selbst.

Haeufigste Verwechslung: PP mit PERSONA. PERSONA beschreibt den Kaeufer, PP das Subjekt — die Felder lesen sich nie auf dieselbe Entitaet.

## Core-Felder

`subject_type` → `subject_name` → `identity_core` → `values` (ranged) → `anti_self` → `intrinsic_motivation` → `disg_color` → `psychological_patterns` → `personality_colors` (abgeleitet) → `evidence` (waechst quer mit).

- **Werte** sind nur tragend, wenn ranged (max 5-7), geordnet nach Konflikt-Prioritaet, konkret formuliert und belegt.
- **Intrinsisch vs. extrinsisch** (SDT, Deci & Ryan): PP erfasst die intrinsische Motivation. Trenn-Frage — wuerde das Subjekt die Taetigkeit auch tun, wenn niemand sie sieht und nichts dafuer bezahlt?
- **DISG** ist die operationale Achse (`red`/`yellow`/`green`/`blue`); Big-Five/MBTI sind Hintergrund-Referenzen.

## Evidenz-Hierarchie

Stufe 1 (Selbst-Auskunft, indikativ) → Stufe 2 (+ biografischer Beleg) → Stufe 3 (Verhaltens-Beobachtung Dritter) → Stufe 4 (dokumentiertes Verhalten unter Druck). Mindestens die Haelfte der Felder traegt Stufe 2 oder hoeher; ein reines Stufe-1-Profil ist Wunschdenken.

## Color-Derivation

`personality_colors` (3-5 HEX) wird **algorithmisch** abgeleitet aus `disg_color` (Grundton) + top-2 `values` (Saettigung/Helligkeit) + `intrinsic_motivation` (Akzent-Farbe). Heuristik liefert einen Vorschlag; User-Override moeglich (`user_override: true`, bleibt bis explizit zurueckgesetzt). Konsumiert von `personality-swatch-strip`, `vision-mandala`, `ikigai-four-circles`.
