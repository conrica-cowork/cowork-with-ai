---
name: anti-ai
description: Multilingual output filter against AI-typical patterns — writing (per-language
  rule sets) and visual (language-neutral route for documents and decks). Filters
  form, not substance.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Ruben Hasid
  locale: en
  id: CsE68aae4uXaDZfbViGK4G
  content_digest: sha256:3da558d843ca2420ba648b982f4dffb800782eb6d6df9ef92ec4b35c90c08111
---

# anti-ai

Multilingual output filter against AI-typical writing patterns. The **router is English**; it works across languages. It filters **form, not substance** — it changes no facts and invents no content.

## Method

1. **Detect** the input text's language.
2. **Load** the matching reference layer under `languages/<lang>/` (see below).
3. Run that layer's passes: banned-list → structural-pattern → positive-voice → self-check.
4. Emit per `mode` (`filter` → cleaned text · `report` → findings). Substance unchanged.

## Languages

Apply the reference layer for the detected language. If the language is not built in, fall back to `en` and note it.

- **English** → [`languages/en/`](languages/en/route_anti-ai.md) — banned list, structural patterns, positive voice, self-check.
- **German** → [`languages/de/`](languages/de/route_anti-ai.md) — banned list, structural patterns, positive principles, self-check.

## Visual

Writing is not the only surface with tells — a document gives itself away
visually before anyone reads a word. The **visual route** judges the graphic
ones: gradient defaults, icon inflation, uniform card grids, metronome layout
rhythm. It is language-neutral (a purple-to-blue gradient is the same tell in
every locale), so it sits beside the language layers, not inside them:
[visual route](route_anti-ai-visual.md).

Route there when the object under judgement is a document's or deck's
**appearance** — a draft, a spec, or generation instructions — rather than its
prose. Both routes share the same law: form, not substance, and no finding
without the evidence that makes it a tell rather than a preference.
