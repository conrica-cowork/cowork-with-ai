---
description: Composition-level visual AI tells — how generated documents and decks
  arrange themselves, each with mechanism and the boundary to legitimate layout.
lifecycle: o1:new
name: ref_layout-tells
locale: en
conrica_dev_id: 20260730-102139261-2kKJAjqzhZVPu
content_digest: sha256:c7b8ce47388837680bc3fbeafa7664f703e130da2c8dfbe88fee868415656de5
---

# anti-ai — Layout tells (composition)

Where the element tells concern single objects, these concern the
**arrangement** — the level a reader perceives before reading. Same discipline
as [the element catalogue](ref_visual-tells.md): tell, mechanism, boundary.

- **The three-column card grid, again.** Every topic becomes three cards in a
  row; the next slide, three more. *Mechanism:* the layout equivalent of the
  rule of three — three parallel boxes fake comprehensiveness the way three
  adjectives do in prose. *Boundary:* content that genuinely has three
  parallel members earns the grid **once**. The tell is the grid as reflex:
  four members squeezed to three, two padded to three, and the same grid
  regardless.

- **Metronome slide rhythm.** Ten slides, one layout: title, three bullets,
  picture right. *Mechanism:* each slide is generated against the same local
  pattern with no memory of the deck's shape; nothing varies because nothing
  decides. *Boundary:* judged against the **density curve** a deck should
  have — openings and closings differ from evidence slides by design.
  Repetition of a layout across genuinely parallel content (a per-region
  section, say) is structure, not rhythm-failure.

- **Centred long text.** Multi-line paragraphs centred on slides or in
  documents. *Mechanism:* centring is the default gesture of "this matters";
  applied to running text it defeats reading. *Boundary:* single lines —
  titles, pull quotes, section dividers — centre legitimately. The tell
  begins at the second wrapped line.

- **False symmetry.** Two columns forced to equal height by padding one; the
  content-free counterweight box; the diagram balanced by an ornament.
  *Mechanism:* symmetry is a cheap global objective; content weight is not.
  *Boundary:* symmetry of genuinely equal-weight content is composition. The
  tell is the **filler** that exists only to balance — remove it and nothing
  is lost but the symmetry.

- **One idea, spread thin.** A slide holding a single sentence in a sea of
  arranged white space, followed by five more like it. *Mechanism:*
  generation fills the container it is given; short content gets inflated
  layout instead of a merged slide. *Boundary:* the deliberate breather slide
  in a dense deck is dramaturgy. Six breathers in a row is a deck with
  nothing to say per slide — the finding names the sequence, not one slide.

- **Divider inflation.** A horizontal rule after every paragraph, boxes around
  everything, section breaks between items that belong together.
  *Mechanism:* separators are the model's punctuation for structure it did
  not actually build — the visual twin of meta-commentary ("in this
  section…"). *Boundary:* a divider that marks a real seam (topic change,
  register change) structures; one between sibling paragraphs apologises for
  a missing hierarchy. Test: does removing it merge things that are
  genuinely different? If not, remove it.

- **The off-template layout.** Content areas drawn as free shapes over the
  slide instead of filling the layout's placeholders — footers rebuilt as
  text boxes, titles floating at almost-title position. *Mechanism:*
  generators that cannot bind to a template rebuild its skeleton by eye;
  every rebuild drifts. *Boundary:* none at the mechanism level — this is
  the one entry that is a defect regardless of taste, and the bridge to the
  office-template criteria (`TPL-PPT-004`, `TPL-PPT-008`): where a template
  exists, judge against it mechanically rather than visually.
