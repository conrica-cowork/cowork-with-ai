---
name: ref_bootstrap
conrica_dev_id: 20260701-161620158-1qQVyLj52yVa1
purpose: 'The first-time bootstrap entry protocol — the full detect → explain → guide
  flow the filing skill''s bootstrap mode runs: the greenfield verdict, the model
  orientation, the scope dialog (account_type branch), the fixed process order (naming
  last), and the STOP-gate framing.'
locale: en
lifecycle: o1:new
content_digest: sha256:c24fb7738e48ff19e36053f920ced9f830c4b7a5ab65fb33c68df2f685ae8cce
---

# REFERENCE — filing / the bootstrap entry protocol

The detailed protocol behind `#filing-bootstrap`. The skill body carries the
steps in brief; this reference is the full method the mode defers to. It works
**cleanly, not fast** — the whole point is to slow a first session down to one
clear decision at a time.

## detect — the verdict, first and always

Run `bootstrap_status` on entry (never skip it). Its verdict is
`{reachable, adapter, driveBase, contracts_count, registered_areas[], state}`.
The three states and what each means for pacing:

| `state` | Meaning | What the mode does |
|---|---|---|
| `greenfield` | reachable, no contracts and no registered area | state the verdict in ≤3 sentences → **explain** → **pause** (no design question yet) |
| `partial` | reachable, some registration but not an area | short "where we are" readout → resume design at the open axis |
| `configured` | a registered area exists | short readout → read the codex from the share (`codex_get`) → route into **apply** (file into what exists) |

A typed `connection_invalidated` error is **not** greenfield — the connection
dropped mid-session. Say so and ask the user to reconnect; do not treat an absent
connection as an empty drive.

## explain — the model, before any design question (greenfield)

Three short orientations, in the user's language, then a pause. The purpose is to
give the user a mental model, **not** to extract a decision:

- **Codex** — the knowledge base, layered **BoK → BoP → dir**: Body of Knowledge
  (external know-that), Body of Practice (org-agnostic applied know-how), Directive
  (the binding, org-specific layer).
- **Area** — a registered area is a folder (name configurable, default `Conrica/`)
  carrying a `cow_area.json` marker. The marker is what makes a place an area and
  **findable**; without it, a folder is just a folder.
- **Contract** — a contract says *what to do* and *where it goes*. It resolves a
  `concern_key` — a domain concern such as `anfrage` or `accounts` — to a **path**
  in the area (`concern_key → path`). The `concern_key` is the stable handle a
  skill asks by; the path is where the convention puts it.

Close the turn with an **open invitation**, not a question — e.g. *"When you're
ready, we'll start with the volume estimate."* This pause is mandatory: **no axis
question may precede it.**

## scope dialog — what is in scope, before designing an area

Enumerate document libraries with `libraries_list` and confirm each **in / out /
legacy** with the user, one at a time. **Branch on the result's `account_type`:**

- **`personal`** — a personal Microsoft account has **no SharePoint**. Present
  **only the OneDrive** the tool returns; never imply that sites exist.
- **`work`** — present the site libraries too. Enumeration reaches **followed,
  searched (unfollowed), and nested sub-sites**, each carrying a `source` field
  (`followed` / `search` / `nested`), so a site the user never *followed* still
  shows. If the tool reports `insufficient_scope` (a missing `Sites.Read.All`
  grant), the list has degraded to OneDrive only — **surface that hint** so the
  user can decide to grant the scope; if it reports `truncated` (a very large
  tenant hit the enumeration bound), **say so** — the list is a prefix, not
  exhaustive.

The user's corrections are **authoritative**: a library they call out as *out* or
*legacy* is exactly that, whatever enumeration suggested. Only confirmed in-scope
libraries proceed to design.

## guide — the fixed process order, naming LAST

Walk the create-mode design (`#filing-create`) **one decision at a time**, inputs
gathered just-in-time (never batched). The order is fixed:

1. **Volume (Mengengerüst)** — actors and counts; sets every threshold.
2. **Structure** — per level: **lens · locator · breadth/depth**.
3. **Governance · technology · human factors** — surface each.
4. **Naming — LAST**, resolved from the settled axes.
5. **Consolidate** → one `ct_codex-definition`.
6. **Register** behind the STOP-gate — hand the codex to `cowork_register`, which
   **materialises** it into the share (`cow_codex.md` + `cow_area.json`
   + `cow_registry.json`). The skill never hand-writes those files.

### The naming-last guard

Naming is the *resolution* of the structure axes, not a decision beside them, so it
**cannot** be solicited before the relevant level's structure axis is settled.
Concretely, the mode **must not** ask for, or accept, any of the following for a
level **before that level's lens · locator · breadth/depth is resolved**:

- a bucket / phase scheme (e.g. phase names, status buckets);
- a prefix or code scheme;
- a filename pattern such as `YYnn.kurz-bezeichnung`;
- a per-folder file convention such as a `FAKTEN.md`.

If the user jumps ahead to naming, the mode **declines and returns to the open
structure axis first**, then resolves the naming from it. The behavioural check is
`test_naming-last` (repo test tier, not shipped).

## STOP-gate — app-side vs drive; delegate the area to the service

Name the two write kinds distinctly, every time:

- **App-side** — `contracts_put` records a contract in the connector's store. No
  drive is touched.
- **Drive** — `cowork_register` **proposes** a materialise (`cow_codex.md` +
  `cow_area.json` + the placed artifact + the `cow_registry.json` entry) and
  returns a pending gate; **nothing reaches the drive until an explicit
  `storage_confirm`.** State this before proposing; never confirm on the user's
  behalf.

**Delegate infrastructure to the service.** The skill's own `storage_write` /
`storage_move` are for **content / deliverables only**. The **area, codex, and
registry are the service's**, written by `cowork_register` (materialise) — the
skill hands over the content and the codex, and never hand-authors
`cow_codex.md` / `cow_area.json` / `cow_registry.json` nor `storage_move`s files
into the area folder. Read the codex back from the share with `codex_get`; the
share is authoritative, not app-side state.

**No file moves or renames** are part of bootstrap — convention + registration
only. A legacy structure is migrated later, separately.

## state / maturity readout — the compass, between steps

Between decisions — and at mode entry, and after a decision — emit the compass
readout inline; the axis labels stay German verbatim in every locale:

- **Ziel** — what we are trying to achieve (e.g. *ein registriertes
  Ablage-System — Codex + Area — auf deinem Drive*).
- **Stand** — which steps/axes are decided and which are open (e.g. *Decided:
  volume, structure lens. Open: locator, then naming — blocked on locator*).
- **Nächster Schritt** — the next **single** decision, and what input it needs.

Three compact lines, no preamble. The user should never have to ask where the
design stands, what comes next, or what it is all for.
