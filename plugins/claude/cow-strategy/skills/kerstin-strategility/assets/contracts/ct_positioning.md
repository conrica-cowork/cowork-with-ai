---
name: ct_positioning
id: fbe9a620-8938-47f8-9105-6a1b224923f0
version: 0.0.0
description: The buyer lens (Käuferlinse) — how a person is positioned for their buyer.
  Owned by the profile skill, consumed read-only by brand-voice, content-creation,
  content-plan.
lifecycle: o1:new
locale: de-CH
content_digest: sha256:b41d95ac1f182f13f7f976ed37ec0c5ed69bfa1765565e3dc9e4867eca184462
---

# Contract: POSITIONING (Käuferlinse)

The buyer lens — how a person is positioned for their buyer. **Owner:** the
`profile` skill (v0.3 `profil`); written only via the skill's intake / pflege
modes. **Consumers (read-only):** `brand-voice` (substance at render time),
`content-creation` (WEN-match, proof), `content-plan` (persona-match).

The contract is distinct from its **binding** (today the workspace file
`POSITIONING-{{USER}}.md`) and its **instance** (one person's data). Changing the
binding (file → DB → MCP resource) leaves the contract unchanged.

## Schema

Seven ordered fields (WER, WEN, WEN-Sprachraum-Klasse, WAS, WIE, WOFÜR, WOW) plus
the Anker-Worte master text and the internal `anti_targets`. Field definitions and
the Pflege-Stand tracking grid are in the `ast_positioning-template` asset.

## Invariants

- **Outside-In gate is mandatory** — every field must read from the buyer's side.
- `anti_targets` is internal — never rendered.
- Brand wording lives in `brand_definition`, not here; only the anchor-word
  master text is owned here (per-touchpoint render logic is brand_definition's).

---backmatter---
spec:
  inputs:
  - name: intake_sources
    type: string-list
    required: true
    description: Quellen für den Aufbau (LinkedIn, CV, Interview-Notizen, bestehende
      Bios).
  outputs:
  - name: wer
    type: string
    required: true
    description: Rolle / Funktion / Identität im Geschäfts-Kontext — Outside-In formuliert.
  - name: wen
    type: string
    required: true
    description: Zielgruppe als Rolle (Verwaltungsrat / CEO / Inhaber), NICHT als
      Marktsegment; plus Buying-Center.
  - name: wen_sprachraum_klasse
    type: enum
    required: true
    values:
    - KMU-Bestand
    - Konzern
    - Startup
    - Custom
    description: Sprachraum-Klasse der Zielgruppe.
  - name: was
    type: string
    required: true
    description: Käufer-Pain als Beobachtung in Käufer-Sprache — keine Hook-Frage.
  - name: wie
    type: string
    required: true
    description: Methode als Wirkung beschrieben — kein Provenance-Vortrag (der gehört
      in PROFIL.B5).
  - name: wofuer
    type: string
    required: true
    description: Outcome-Bild aus Käufer-Sicht.
  - name: wow
    type: string
    required: true
    description: Differenzierung als Käufer-Wert.
  - name: anker_worte
    type: object
    required: true
    description: 2-3 Kondensat-Worte, getrennt nach Plattform-Linie und Bühnen-Linie
      (Master-Text; Render-Logik liegt in brand_definition).
  - name: anti_targets
    type: object
    required: false
    description: INTERN — nicht bediente Auftrags-Typen und Themen. Erscheint NIE
      in einem Render.
  gold_standards:
  - id: GS-1
    description: Jedes Feld besteht das Outside-In-Quality-Gate (Käufer-Sicht statt
      Inside-Out).
  - id: GS-2
    description: anti_targets ist intern und erscheint in keinem Render-Output.
  - id: GS-3
    description: WEN ist eine Rolle, kein Marktsegment; WIE ist Wirkung, keine Provenance.
lint_rules:
- id: LR-1
  rule: Every field is formulated Outside-In (buyer value), not Inside-Out (self-reference
    / provenance). The Outside-In gate is mandatory.
  description: POSITIONING core invariant.
  severity: error
  finding_code: R-POSITIONING-OUTSIDE-IN
- id: LR-2
  rule: anti_targets is internal and MUST NOT appear in any rendered output.
  severity: error
  finding_code: R-POSITIONING-ANTI-TARGETS-INTERNAL
- id: LR-3
  rule: 'Brand wording (tagline, edge metaphors, per-touchpoint anchor render rules,
    anti-wording) does NOT belong here — that is brand_definition (owner: brand-voice-generator).
    Only the anchor-word master text lives here.'
  severity: warning
  finding_code: R-POSITIONING-NO-BRAND-WORDING
---
