---
name: ct_brand-voice
id: d0064bd8-1dac-4dd7-bb13-4aa3c02833e6
version: 0.0.0
description: Per-advisor brand definition (brand-USER.yaml) — positioning, wording
  inventory, anchor words, platform rules, anti-list. Produced by brand-voice-generator,
  consumed by brand-voice and content-creation.
lifecycle: o1:new
locale: de-CH
spec:
  inputs:
  - name: tier
    type: enum
    required: true
    values:
    - tier-anker
    - tier-profil
    - tier-netzwerk
    description: Brand tier — determines required depth of proof stack, wording inventory,
      platform rules, visual identity.
  - name: sprachraum_klasse
    type: enum
    required: true
    values:
    - KMU-Bestand
    - Konzern
    - Startup
    - custom
    description: Sprachraum class for the buyer-mouth test.
  outputs:
  - name: tag
    type: string
    required: true
    description: User tag (social-network identity handle, unique within the platform/organisation).
  - name: positioning
    type: object
    required: true
    description: Onlyness statement, WER/WEN/WAS/WIE/WOFUER/WOW, non_targets — aligned
      with the profile POSITIONING contract.
  - name: proof_anchors
    type: object
    required: false
    description: 'Tier-dependent proof stack: mandate cohorts, metrics, career stations,
      publications, affiliations, speaking.'
  - name: anker_worte
    type: object
    required: true
    description: Plattform-Linie + Bühne-Linie render anchors with render logic.
  - name: voice_fingerprint
    type: object
    required: false
    description: Approximation for 1:1 correspondence (email/chat/DM); source-of-truth
      is the brand-voice-USER SKILL.md voice rules.
  - name: wording_inventory
    type: object
    required: false
    description: Signature phrases, metaphor set, rhetorical moves, tone markers (tier-dependent
      depth).
  - name: plattform_regeln
    type: object
    required: false
    description: Per-platform rules (LinkedIn, web, stage, mail, publication, speaking).
  - name: visual_identity
    type: object
    required: false
    description: 'Tier-anker: own stack; tier-profil/netzwerk: platform standard.'
  - name: anti_wording
    type: object
    required: true
    description: INTERNAL, never rendered — forbidden terms/topics/formats/claims/mandates/anchor-words/AI-traces.
      Union with umbrella brand wins.
  - name: discretion_rules
    type: object
    required: true
    description: Client naming policy, anecdote abstraction level, sector disclosure.
  gold_standards:
  - id: GS-1
    description: Berater-Brand ist nicht Influencer-Brand — Käufer-Asymmetrie, Beweis-Pflicht,
      Diskretion, Knappheit.
  - id: GS-2
    description: Hard-Tests sind binär — Pass-Schwelle wird nicht aufgeweicht.
  - id: GS-3
    description: Sprachraum ist Käufer-Mund-Test, nicht Berater-Mund-Test; anker_worte
      müssen den Käufer-Mund-Test bestehen.
lint_rules:
- id: LR-1
  rule: anti_wording is internal and MUST NOT appear in any rendered output; it is
    unioned with the umbrella brand's anti-list (the more restrictive list wins).
  severity: error
  finding_code: R-BRANDVOICE-ANTI-WORDING-INTERNAL
- id: LR-2
  rule: Hard-tests are binary per (Baustein × Tier); the pass threshold is not lowered
    to let a near-miss pass.
  severity: error
  finding_code: R-BRANDVOICE-HARD-TEST-BINARY
- id: LR-3
  rule: positioning must be cross-consistent with the profile POSITIONING + PROFIL
    + PERSONA contracts (audit mode checks this).
  severity: warning
  finding_code: R-BRANDVOICE-CROSS-CONSISTENCY
policy_defaults:
- field: tier
  rule: Default tier when unspecified is tier-profil (the umbrella precedence_default).
  description: A project could default to a different tier.
content_digest: sha256:0552ff34fc783853ec0d12808ce5b626aef099d33ba10e7c3da837e2c080ddd3
---

# Contract: ct_brand-voice (brand-{{USER}}.yaml)

The per-advisor **brand definition** — the source of truth for positioning,
wording inventory, visual identity, platform rules, and the internal anti-list.
**Owner:** the `brand-voice-generator` skill (`generate` mode authors it,
`audit` mode checks it). **Consumers (read-only):** `brand-voice-{{USER}}` (render
passes), `content-creation` (wording + anti-list).

Distinct from its **binding** (today the workspace file
`skills/brand-voice-{{USER}}/assets/brand-{{USER}}.yaml`) and its **instance**
(one advisor's data). The full field schema is the `brand-TEMPLATE.yaml` it was
migrated from.

## Cross-consistency

`audit` mode checks this contract against the profile contracts — POSITIONING,
PROFIL, PERSONA (`ct_positioning` / `ct_profil` / `ct_persona`, owner: `profile`)
— and against the platform's umbrella brand (`brand-voice-<org>`, anti-wording union).

## Migration note

Tier semantics and the umbrella-brand precedence are preserved.
