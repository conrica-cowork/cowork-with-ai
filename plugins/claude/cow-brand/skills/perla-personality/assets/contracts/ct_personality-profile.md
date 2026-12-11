---
name: ct_personality-profile
id: 8ecdb2f0-499b-41a8-ab90-11a9f9e08273
version: 0.0.0
description: The psychological self-profile of a subject (person OR company) — inner
  view (values, intrinsic motivation, identity core), written through a six-test gate
  by multiple composing skills.
lifecycle: o1:new
locale: de-CH
spec:
  inputs:
  - name: subject_type
    type: enum
    required: true
    values:
    - person
    - company
    description: Person or company — set by the calling skill; selects the differentiation
      logic.
  - name: self_disclosure
    type: string-list
    required: true
    description: At least one self-description source (interview, written, or via
      skill pflege).
  - name: third_party_observations
    type: string-list
    required: false
    description: Behavioural observations by others — strongly weighted for Stufe-3
      evidence.
  outputs:
  - name: subject_type
    type: enum
    required: true
    values:
    - person
    - company
    description: Declared at the head of the profile.
  - name: subject_name
    type: string
    required: true
    description: 'Person: given name; company: company slug.'
  - name: identity_core
    type: string
    required: true
    description: Self-definition in the subject's own words — what it IS, not what
      it does/has. No outer labels.
  - name: values
    type: list
    required: true
    description: 5-7 core values, ranked by conflict priority, concrete, each evidenced
      by an incident.
  - name: anti_self
    type: list
    required: true
    description: Counter-identity — mandatory, ≥3 concrete entries.
  - name: intrinsic_motivation
    type: string
    required: true
    description: What drives the subject from within (not extrinsically rewarded).
  - name: disg_color
    type: object
    required: true
    description: DISG primary + secondary from {red(D), yellow(I), green(S), blue(G)}.
      Operational axis for voice/brand tonality.
  - name: psychological_patterns
    type: list
    required: true
    description: Recurring reaction/decision patterns (person) or cultural reflexes
      (company).
  - name: personality_colors
    type: list
    required: false
    description: 3-5 HEX palette, algorithmically derived from disg_color + values
      + intrinsic_motivation; user_override allowed. Consumed by personality-swatch-strip,
      vision-mandala, ikigai-four-circles.
  - name: evidence
    type: object
    required: true
    description: Evidence at levels 1-4; at least half of all fields at level 2+.
  gold_standards:
  - id: GS-1
    description: Inner view only — describes the subject itself, never the buyer (that
      is PERSONA) or the CV (that is PROFIL).
  - id: GS-2
    description: subject_type declared and field expression consistent with person-
      vs company-logic (subject-types).
  - id: GS-3
    description: Confirm-before-write only after all six mandatory tests PASS; every
      FAIL carries a concrete correction, not a bare verdict.
lint_rules:
- id: LR-1
  rule: PP-EVIDENCE-001 — every mandatory field carries at least one evidence anchor;
    at least half of all fields at evidence level 2+.
  severity: error
  finding_code: R-PP-EVIDENCE
- id: LR-2
  rule: PP-NOT-LABEL-001 — identity_core (and inner fields) must not consist of outer
    labels (job title, degree, role). Those belong in PROFIL/POSITIONING.
  severity: error
  finding_code: R-PP-NOT-LABEL
- id: LR-3
  rule: PP-VALUES-001 — values are ranked, concrete, and evidenced; 5-7 entries.
  severity: error
  finding_code: R-PP-VALUES
- id: LR-4
  rule: PP-ANTI-001 — anti_self carries ≥3 concrete counter-identities; not empty,
    not generic.
  severity: error
  finding_code: R-PP-ANTI
- id: LR-5
  rule: PP-SUBJECT-001 — subject_type is person|company and field expression is consistent
    with that type.
  severity: error
  finding_code: R-PP-SUBJECT
- id: LR-6
  rule: PP-NOT-PERSONA-001 — no buyer substance in the PERSONALITY-PROFILE; that belongs
    in PERSONA (the buyer archetype).
  severity: error
  finding_code: R-PP-NOT-PERSONA
policy_defaults:
- field: personality_colors
  rule: Derive the 3-5 HEX palette algorithmically from disg_color + values + intrinsic_motivation
    (methodology §Color-Derivation); a project may require manual curation instead
    via user_override.
  description: PERSONA/render consumers read these colors; derivation is the framework
    default, not a hard rule.
content_digest: sha256:779d387a194ba2fe28769690a28e1043e57c5e9596f4b0b80f1dd922e1774d7e
---

# Contract: PERSONALITY-PROFILE (psychologisches Selbst-Profil)

The psychological **self-profile** of a subject — its inner view (values,
intrinsic motivation, perception style, identity core, recurring psychological
patterns). The subject is a **person** or a **company**; the fields are the same,
`subject_type` selects the expression logic (`subject-types`).

## Owner-Module pattern

In v0.3 this was an **Owner-Module**: a single module that holds the schema +
quality gate, *written through by multiple composing skills* — `profile`,
`vision`, and (for company subjects) `brand-voice-generator`. In v0.4 the schema
and gate are this **contract**; the substance (methodology, subject-types, the
six-test gate, anti-patterns) is the `personality-profile` **atom**. Composing
skills declare `consumes: ct_personality-profile@0.0.0`. There is exactly one
instance per subject (`personality-profile_{{SUBJECT}}.md`), written through the
gate — no skill writes the contract directly.

## Three disambiguations

- **PROFIL** (CV) — outer, past: provable career facts.
- **POSITIONING** — outer, now: the buyer lens.
- **PERSONA** — outer, on the buyer: job-to-be-done, trigger, pain.
- **PERSONALITY-PROFILE** — **inner, on the subject itself**: values, motivation,
  identity. The most common confusion is with PERSONA; the fields never read on
  the same entity (PP-NOT-PERSONA-001).

## Quality gate

Six mandatory tests (PP-EVIDENCE / PP-NOT-LABEL / PP-VALUES / PP-ANTI /
PP-SUBJECT / PP-NOT-PERSONA), captured above as `lint_rules`. All six must PASS
before confirm-before-write; each FAIL carries a concrete correction.

## Migration note

The 10-field core schema and six-test gate are this contract's `spec` +
`lint_rules`; the methodology / subject-types / anti-patterns knowledge lives in
the `personality-profile` atom's BoK + references. The
`personality-swatch-strip` render unit is out of scope (render-unit migration is
a separate concern).
