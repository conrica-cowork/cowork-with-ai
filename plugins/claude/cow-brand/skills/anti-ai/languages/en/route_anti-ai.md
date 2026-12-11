---
description: Output filter against AI-typical writing patterns in English — banned vocabulary, structural tells, positive voice, self-check. Filters form, not substance.
author: Ruben Hasid
lifecycle: o1:new
name: cow-anti-ai
title: Anti-AI Writing Filter
locale: en
conrica_dev_id: 20260617-143857323-7L2stHAETgs9z
---

# anti-ai

Output filter against AI-typical writing patterns in English. It filters **form, not substance** — it changes no facts and invents no content. The canonical source for the English rule set is Ruben Hasid's *VOICE DNA* (see `source` in the header).

```yaml
content_type: router
name: anti-ai
skill_type: output
trigger: ["remove AI patterns", "run anti-ai", "check for AI writing style"]
consumes:
  - { name: text, required: true }
  - { name: mode, required: false, default: filter }   # filter → cleaned text · report → findings only
produces: [cleaned-text, report]
```

## Method

1. **Banned-list pass** ([banned list](ref_banned.md "INCLUDE")) — dead AI vocabulary, dead phrases, dead transitions, hype, and the fatal negative-parallelism construction.
2. **Structural-pattern pass** ([structural patterns](ref_patterns.md "INCLUDE")) — puffery, rule of three, false ranges, metronome rhythm, copulative avoidance.
3. **Apply the positive voice** ([positive voice](ref_principles.md "INCLUDE")) — short varied sentences, active voice, concrete specifics, no em dashes, sentence-case headers.
4. **Self-check** ([self-check](ref_self-check.md "INCLUDE")) — apply with judgment; run the litmus test for authentic voice.

ifdef::diagnostics.incl=trace[]
> **Trace:** log each replacement — the pattern, the location, and the reason.
endif::[]

## Acceptance criteria

- No banned-list item survives (`filter`: replaced; `report`: listed with a fix).
- No negative-parallelism construction remains.
- Substance unchanged — no facts invented, altered, or removed.
