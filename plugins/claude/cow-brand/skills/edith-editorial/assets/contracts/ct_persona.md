---
name: ct_persona
id: f194f3aa-e5a9-49f9-86d7-d361126cea4c
version: 0.0.0
description: The PERSONA contract — the shape of a persona variant for the profile
  skill. Persona instances (e.g. persona-kmu-berater) are concrete assets implementing
  this shape; downstream skills (brand-voice, content-creation, naming, vision, bmd,
  recherche-dritte) consume the persona shape read-only via this contract.
lifecycle: o1:new
locale: de-CH
content_digest: sha256:13eb11518128c59a09d184db64e565ebcdae2121089e37309d2f93f44757d3df
---

# ct_persona

The PERSONA contract — the *shape* of a persona variant for the `profile` skill. Owned by `profile`, consumed read-only by downstream skills that need to apply persona-specific language and output conventions (`brand-voice`, `content-creation`, `naming`, `vision`, `bmd`, `recherche-dritte`).

## Why this is a contract, not just an asset

In the v0.3 ablage/profil model, "PERSONA" was conceptually the third master contract alongside POSITIONING and PROFIL — but PR #74 (the v0.4 migration of `profil` → `profile`) shipped only POSITIONING and PROFIL as contracts. The persona was carried solely as an asset (`assets/profile/persona-kmu-berater.md`). This contract formalizes the missing shape so downstream skills have something to declare `consumes: [ct_persona@0.0.0]` against — without that, the persona-dependency is implicit and untracked.

## Variants vs shape

- **Shape** (this contract): what every persona variant must contain — definition, sprachraum, goldstandards, acceptance context. The shape evolves slowly; downstream skills depend on shape stability.
- **Variant** (an asset): a concrete persona (kmu-berater, tech-founder-coach, konzern-hr-berater, …). Variants live in `assets/profile/persona-<slug>.md`. Variants evolve freely; downstream skills don't depend on a specific variant — only on the shape.

Only one variant is active per session; the activation is a runtime concern, not a contract concern.

## Provenance

The canonical persona sections are:

1. **Persona-Definition** — role/target (who this persona is for)
2. **Sprachraum-Default** — WEN-Sprachraum-Klasse + lexical preferences
3. **Goldstandard** — at least one reference render per primary surface, with rationale
4. **Akzeptanz-Kontext** — runtime activation contract (which evals validate the persona)

These four sections are encoded as the `outputs` of this contract; lint_rule `LR-1` enforces their presence on every persona asset.

## Why locale is `de-CH`

The persona structure as authored in v0.3 uses German section headers (`Persona-Definition`, `Sprachraum-Default`, etc.) and German lexical examples (`KMU-Bestand`, `Zukunftsfähigkeit` vs `Hoehenflug`). The shape is Swiss-German-native. Future variants for English-speaking markets would either translate the section headers (and bump locale on the contract) or live under a different scope; this contract reflects the v0.3 corporate practice.

---backmatter---
spec:
  inputs:
  - name: persona_slug
    type: string
    required: true
    description: Kebab-case identifier of the persona variant (e.g. 'kmu-berater',
      'tech-founder-coach').
  outputs:
  - name: persona_definition
    type: string
    required: true
    description: Role/target description — who this persona addresses (e.g. 'Verwaltungsräte,
      CEOs und Geschäftsleitungs-Mitglieder in inhaber- oder familiengeführten Schweizer
      Mid-Market-Unternehmen').
  - name: sprachraum_default
    type: object
    required: true
    description: Language register defaults. Carries the WEN-Sprachraum-Klasse plus
      lexical preferences (preferred vocabulary, anti-vocabulary).
    item_shape:
    - name: wen_sprachraum_klasse
      type: string
      required: true
    - name: preferred_vocabulary
      type: string-list
    - name: anti_vocabulary
      type: string-list
  - name: goldstandard_renders
    type: list
    required: true
    description: One or more reference renders per surface (e.g. linkedin-about, intro-call-script).
      Each entry includes a surface label and a concrete sample plus a rationale ('why
      this render is goldstandard').
  - name: akzeptanz_kontext
    type: string
    required: true
    description: Acceptance context — when this persona is active, which sprachraum
      + goldstandard apply, and which evals validate the activation.
  gold_standards:
  - id: GS-1
    description: A persona variant MUST declare a sprachraum (default + per-detail-class)
      so brand-voice and content-creation can apply consistent lexical filtering.
      The kmu-berater persona's `KMU-Bestand` register is the reference example.
  - id: GS-2
    description: Each persona variant ships at least one goldstandard render per primary
      surface it's expected to inhabit (linkedin-about minimum). The render serves
      as the human-verifiable acceptance check, not just as documentation.
  - id: GS-3
    description: Persona variants are concrete ASSETS (e.g. `assets/profile/persona-kmu-berater.md`);
      the PERSONA shape is this CONTRACT. The contract is consumed read-only by downstream
      skills; the variant is loaded per-activation via persona_slug input.
lint_rules:
- id: LR-1
  rule: 'A persona asset MUST include the four canonical sections: Persona-Definition,
    Sprachraum-Default, Goldstandard, Akzeptanz-Kontext (German section names preserved
    for the corporate scope).'
  severity: error
  finding_code: R-PERSONA-MISSING-SECTION
- id: LR-2
  rule: Persona slug MUST be kebab-case and start with a letter.
  severity: error
  finding_code: R-PERSONA-SLUG-SHAPE
- id: LR-3
  rule: At least one goldstandard render MUST include a 'why this is goldstandard'
    rationale paragraph — not just the sample output.
  severity: warning
  finding_code: R-PERSONA-GS-NO-RATIONALE
---
