---
description: The judgement layer of the visual route — the default-versus-decision
  test every candidate finding must pass, the evidence a finding must carry, and the
  report shape.
lifecycle: o1:new
name: ref_tell-vs-choice
locale: en
conrica_dev_id: 20260730-102139309-92rYJK3UZwm1t
content_digest: sha256:6590840dcd376b1e7d115fb3285c6b788c231f09dbf15cfc9fb918404f48cd7d
---

# anti-ai — Tell or choice

The catalogues list what generated documents tend to look like. This file
answers the harder question: **when is the same appearance a finding, and when
is it somebody's design?** A visual filter without this layer flags legitimate
work, gets ignored by its second report, and takes the true findings down with
it — the same failure mode a banned-word list has without judgement.

## The test

**A tell is a default. A choice has an owner.**

Every candidate finding runs through four questions; the first "yes" that can
be evidenced kills it:

1. **Does the brand call for it?** Declared palette (theme slots *and* declared
   custom colours), typography, imagery style, component library. What the
   brand system names is a decision by definition — the route asks for this
   context first, and a report produced without it says so and downgrades its
   colour/typography findings to provisional.
2. **Does the template call for it?** An element inherited from a layout or
   master was decided once, upstream. Judge the template with
   `office-template`'s criteria instead of re-litigating it per document.
3. **Does it carry information?** An icon encoding status, a colour encoding a
   series, an asymmetry encoding weight — content, not decoration, even when
   it resembles a catalogue entry.
4. **Does it vary with content?** A card grid used once for three genuinely
   parallel items varies; the same grid on every slide regardless of content
   does not. Defaults repeat **independently of content** — that independence
   is the signature, and one occurrence is almost never evidence.

What survives all four is an **unowned default** — the thing nobody decided.
That is the only thing this route reports.

## What a finding must carry

Mirror of the text route's discipline, one level up:

| Field | Why |
|---|---|
| the element or arrangement, located | a finding that cannot be pointed at cannot be fixed |
| the catalogue entry it matches | the mechanism, not just the resemblance |
| **the failed test** | *why* it is a tell here: which of the four questions found no owner |
| the correction as an instruction | what to generate instead — never a repainted artifact |

The third row is the load-bearing one. "Six icon cards, matches icon
inflation" is a resemblance; "…and none of the six icons survives question 3 —
each repeats the word beside it" is a finding.

## Severity, honestly

Visual tells are **weaker evidence than text tells**, one by one. A banned
phrase is a tell in isolation; a card grid is not. Confidence comes from
**accumulation and independence**: three catalogue entries co-occurring, each
failing the test independently, on a surface with a declared brand — that
reads as generated. The report therefore scores the document, not each
finding: `isolated` (advice at most) · `pattern` (multiple entries, one
surface) · `signature` (entries across surfaces, brand context present and
failed).

## Anti-patterns

- **Skipping straight from resemblance to finding.** The catalogue matches;
  the test decides.
- **Treating the absence of brand context as licence.** No `visual_identity`,
  no template → colour and typography findings are provisional, and the
  report says so instead of asserting them.
- **Punishing the exception.** A human layout breaks its own rules
  deliberately; the tell is uniformity, and a found exception is evidence
  *against* generation, not another irregularity to flag.
- **Scoring one slide and calling the deck generated.** Accumulation is the
  evidence; name the set.
