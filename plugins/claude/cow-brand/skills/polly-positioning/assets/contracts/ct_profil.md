---
name: ct_profil
id: b012959e-e775-4b9c-8c03-49ff0b96fa99
version: 0.0.0
description: CV substance (CV-Substanz) — provable career facts in seven ordered sub-sections
  B1–B7. Owned by the profile skill, consumed read-only by brand-voice and content-creation.
lifecycle: o1:new
locale: de-CH
content_digest: sha256:34fb543994748d075b48c3fc2ecca95af64e3e3c6b867edc851157e1926b54c7
---

# Contract: PROFIL (CV-Substanz)

CV substance — provable career facts. **Owner:** the `profile` skill; written
only via the skill. **Consumers (read-only):** `brand-voice` (proof substance at
render), `content-creation` (CV proof).

Distinct from its **binding** (workspace file `PROFIL-{{USER}}.md` today) and its
**instance**. Seven ordered sub-sections B1→B7; full field definitions in the
`ast_profil-template` asset.

## Invariants

- List-based, **voice-free** (marketing voice neutralised at intake).
- B2 chronological in phases with impact; B5 weighted highest-signal-first.
- B7 third-party attributed — each entry carries source + date.

## Naming note

The German contract slug `profil` is kept as the canonical name.

---backmatter---
spec:
  inputs:
  - name: intake_sources
    type: string-list
    required: true
    description: Quellen für CV-Substanz (LinkedIn, bestehender CV, Zeugnisse, Referenzen).
  outputs:
  - name: b1_identitaet
    type: object
    required: true
    description: Name, Pronomen, Jahrgang, Wohnort, Sprachen, Heimatort.
  - name: b2_werdegang
    type: list
    required: true
    description: Berufliche Stationen in Phasen — Funktion, Firma, Kontext, Verantwortung,
      Wirkung. Chronologisch, mit Wirkungsbeschreibung (kein Stichwort-CV).
  - name: b3_werke
    type: object
    required: false
    description: Bücher, Fachartikel, Patente, Forschung / Methode.
  - name: b4_lehre
    type: object
    required: false
    description: Lehrtätigkeit, Vorträge, Kurse, Zertifikate und Zertifizierungen
      (gehaltene Qualifikationen).
  - name: b5_werke_detail_beweis_anker
    type: list
    required: false
    description: Top-Werke mit Wirkung; Communities; Kunden auf Bereichsebene. Gewichtete
      Liste — höchstes Vertrauenssignal zuerst.
  - name: b6_vehikel_plattformen
    type: object
    required: false
    description: Firma, Team-Setup, Mandate-Modell, Plattformen-Karte, Aspiration.
  - name: b7_aussensicht
    type: list
    required: false
    description: Fremd-attribuierte Validierung — Arbeitszeugnisse, Empfehlungen,
      Testimonials, Auszeichnungen. Jeder Eintrag trägt Quelle und Datum.
  gold_standards:
  - id: GS-1
    description: Listen-basiert und voice-frei — kein Erzählstrom, kein Marketing-Ton
      (beim Intake neutralisiert).
  - id: GS-2
    description: B2 chronologisch in Phasen mit Wirkungsbeschreibung; B5 gewichtet
      (höchstes Vertrauenssignal zuerst).
  - id: GS-3
    description: B7 ist fremd-attribuiert — jeder Eintrag trägt Quelle und Datum;
      Testimonial-Wording bleibt Beleg, wird nicht Voice-Substanz.
lint_rules:
- id: LR-1
  rule: Content is list-based and voice-free — no narrative stream, no marketing tone.
    Marketing voice is neutralised at intake.
  severity: error
  finding_code: R-PROFIL-VOICE-FREE
- id: LR-2
  rule: Section order is B1 → B7; B2 is chronological in phases with impact descriptions;
    B5 is weighted highest-signal-first.
  severity: error
  finding_code: R-PROFIL-SECTION-ORDER
- id: LR-3
  rule: B7 entries are third-party attributed — each carries a source and a date.
  severity: warning
  finding_code: R-PROFIL-B7-ATTRIBUTED
---
