---
description: Output filter against AI-typical VISUAL patterns in documents and decks — element tells, layout tells, and the judgement layer that separates a tell from a design choice. Language-neutral; judges form, not content.
lifecycle: o1:new
name: cow-anti-ai
title: Anti-AI Visual Filter
locale: en
conrica_dev_id: 20260730-102139155-9cHRLNYfD3G1M
---

# anti-ai — visual route

A document gives itself away visually before anyone reads a word. This route
judges the **graphic** tells — the visual siblings of the banned list: gradient
defaults, icon inflation, uniform card grids, metronome layout rhythm.

It is **language-neutral**. Writing tells differ per language; a purple-to-blue
gradient does not. One route serves every locale, which is why it lives beside
the `languages/` tree rather than inside it.

Like the text route it judges **form, not substance** — it never questions what
a document says, only whether its appearance reads as generated. And it never
touches pixels: the object under judgement is a draft, a spec, a content model,
or a rendered file *described* to it — the output is findings or corrected
instructions, not a repainted artifact.

```yaml
content_type: router
name: anti-ai-visual
skill_type: output
trigger: ["check the deck for AI look", "does this look AI-generated", "remove AI design patterns", "visual anti-ai", "KI-Look prüfen", "sieht das KI-generiert aus"]
steps: [scope, elements, layout, judge, emit]
consumes:
  - { name: artifact, required: true }    # a deck/document draft, spec, or description
  - { name: mode, required: false, default: report }
produces: [report, corrected-instructions]
```

## Method

1. **Scope** — what is being judged: a finished file, a draft, or generation
   instructions. The earlier in that chain, the cheaper every fix.
2. **Element pass** ([visual tells](references/ref_visual-tells.md)) —
   the single-element tells: gradients, icons, shadows, imagery, chart junk.
3. **Layout pass** ([layout tells](references/ref_layout-tells.md)) —
   the composition tells: card grids, slide rhythm, false symmetry, spacing.
4. **Judge** ([tell or choice](references/ref_tell-vs-choice.md)) —
   run every candidate finding through the default-versus-decision test. A
   finding that fails it is dropped, not softened.
5. **Emit** per `mode`: `report` → located findings with the evidence that makes
   each one a tell · `advise` → the corrected generation instructions (never a
   repainted artifact).

## Output mode

`rewording` of design *instructions*: the route rewrites how an artifact should
be produced, or reports why its current form reads as generated. It produces no
image, no file, and no pixel edit.

## Hard rules

1. **The judgement test is mandatory.** No finding ships without naming what
   makes it a tell rather than a preference (see
   [tell or choice](references/ref_tell-vs-choice.md)). A visual catalogue that
   flags legitimate design is worse than none — it gets ignored on the second
   report, taking the true findings with it.
2. **The brand wins.** Where a brand system genuinely calls for an element on
   this list (a gradient in the identity, an icon set in the guide), the
   element is a decision, not a default — no finding. The route asks for the
   brand context before judging, and says so when it had none.
3. **Substance untouched.** Never suggests cutting content to look less
   generated; it corrects form only.

## Anti-patterns

- **Flagging by resemblance.** "Looks like AI output" is not a finding; a
  finding names the default that nobody decided.
- **Aesthetic legislation.** The route enforces no taste — minimalism is not a
  requirement, and ornament is not a crime. Only unowned defaults are.
- **Repainting.** Editing images or files directly instead of correcting the
  instructions that produce them.
