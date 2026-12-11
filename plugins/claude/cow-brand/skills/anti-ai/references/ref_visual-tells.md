---
description: Element-level visual AI tells — single elements whose default form betrays
  generation, each with the mechanism that produces it and the boundary to a legitimate
  design choice.
lifecycle: o1:new
name: ref_visual-tells
locale: en
conrica_dev_id: 20260730-102139211-DjWhNXZnouPvZ
content_digest: sha256:bd96fef5b27492876c66c91a164a35ad49cd3d258866830164168c285218c4b8
---

# anti-ai — Visual tells (elements)

Single-element tells. Each entry carries three parts, and the third is the one
that keeps this catalogue usable: **the tell**, **the mechanism** (why models
produce it — a tell without a mechanism is a prejudice), and **the boundary** —
the condition under which the same element is a legitimate choice and must not
be flagged.

- **The purple-to-blue gradient.** Hero areas, buttons, section headers in the
  same violet-indigo wash. *Mechanism:* the dominant aesthetic of the
   2020s SaaS landing pages the models trained on — it is the visual
  equivalent of "delve". *Boundary:* a brand whose declared palette carries
  these hues owns the gradient; the tell is the gradient **nobody's palette
  asked for**.

- **Icon inflation.** Six icons where three points exist, an icon glued to
  every bullet, icons that repeat what the word beside them says. *Mechanism:*
  icons are cheap tokens of "designed-ness"; adding one per item is the
  path of least resistance to visual rhythm. *Boundary:* an icon that carries
  information (status, category, warning) is content; an icon that decorates a
  word is filler. Count the icons whose removal loses **nothing** — those are
  the finding.

- **Decorative emoji in professional surfaces.** Emoji as section bullets, in
  headers, sprinkled through body copy of documents that carry a letterhead.
  *Mechanism:* chat-trained register bleeding into document register.
  *Boundary:* surfaces whose voice genuinely uses emoji (social copy, internal
  chat) — the tell is register mismatch, not the emoji itself.

- **Rounded cards with drop shadows, everywhere.** Every content group in a
  radius-16 card floating on a shadow. *Mechanism:* component-library
  defaults; the card is the model's atom of layout. *Boundary:* cards that
  separate genuinely parallel, self-contained items earn their chrome; cards
  around a single paragraph, or nested in other cards, are default noise.

- **The unowned accent explosion.** Five accent colours in one document, none
  of them from the template's palette. *Mechanism:* each generation step picks
  a locally pleasing colour with no memory of the last; drift accumulates.
  *Boundary:* judged against the **declared** palette (theme slots *and*
  custom colours — a declared extended palette is a decision). Undeclared
  values are the finding; declared ones never are.

- **Stock-generic imagery.** The isometric illustration of people around an
  oversized dashboard; the handshake photo; abstract 3-D blobs. *Mechanism:*
  the model reaches for the highest-probability image for "business". The
  images are legal and polished, and they say nothing. *Boundary:* imagery
  that shows *this* product, *this* team, *this* data is content — the tell is
  imagery interchangeable across any company in any industry.

- **Chart junk and fake precision.** Gradient-filled 3-D bars, a gauge for a
  single number, dashboards whose numbers exist to fill the dashboard.
  *Mechanism:* charts are generated as *images of data* rather than as data —
  decoration signals "analytics" without carrying it. *Boundary:* every ink
  element that encodes a value stays; every element that only styles one goes.
  A chart whose numbers cannot be sourced is a finding of the first order.

- **Uniform perfection.** Identical padding everywhere, all-equal column
  widths, every image exactly the same size — a smoothness no hand-made
  document has. *Mechanism:* generation applies one rule globally; a human
  designer breaks their own grid where content demands it. *Boundary:* this
  tell is only judgeable **in aggregate** — one consistent spacing value is
  craft; the absence of a single deliberate exception across a whole deck is
  the signature. Flag the document, never a single margin.
