---
name: ct_filing-placement
id: a77d3792-4b51-418f-b343-5228e7728ea4
version: 0.0.0
lifecycle: o1:new
locale: en
description: The placement decision for one entry produced by filing-apply — its classification
  (field/domain/discipline), the name resolved by the codex convention, and the canonical
  target path, or a hard error when the target is undefined. Org-agnostic.
spec:
  inputs:
  - name: entry
    type: object
    required: true
    description: The item to file (its content / metadata), not mutated by placement.
  - name: codex_definition_ref
    type: string
    description: Read-only reference to the ct_codex-definition in force, when one
      exists.
  - name: codex_tree
    type: string
    description: The codex's current directory tree / file listing, assessed when
      no explicit definition is available.
  outputs:
  - name: classification
    type: object
    required: true
    description: Field → Domain → Discipline (≤ 3 named levels; discipline = work:ka-slug),
      with cross-field cases surfaced (primary + secondary).
  - name: resolved_name
    type: string
    required: true
    description: The entry's name under the codex's naming convention.
  - name: target_path
    type: string
    description: The canonical destination folder resolved via the locator scheme.
  - name: error
    type: string
    description: A hard PathMissing / ambiguous-target error when no defined home
      exists — never a guessed folder.
  gold_standards:
  - id: GS-1
    description: Apply never invents a target — an undefined or ambiguous path is
      an error, not a guess.
  - id: GS-2
    description: Placement touches only the entry's domain/discipline and location,
      never its content or identity.
content_digest: sha256:862da84f4734e1b76684e579b13efd4c7749a9aeef1ca7504d42ad9cc69c7a2f
---

# Contract: ct_filing-placement

The **placement decision** for a single entry, produced by the `filing-apply`
mode against a `ct_codex-definition` (or against a directory tree assessed in its
absence). It records *where this entry goes and what it is called* — the
classification, the convention-resolved name, and the target path — or a hard
error when the codex defines no home for it.

## Why a placement is a contract

A placement is itself a **decision that can be recorded and read back**: an index
or audit of *what was filed where*. Modelling it as a contract lets a consumer
(a sync/transport layer, an audit, a later apply pass) read placements without
re-running the classification.

## Hard-fail, never guess

An undefined or ambiguous target is an **error** (`error` set), not an invented
folder. If the right home does not yet exist, that is a `filing-create` change
(extend the definition), surfaced here — not improvised by apply.
