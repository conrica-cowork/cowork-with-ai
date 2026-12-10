---
name: ref_delegation
conrica_dev_id: 20260702-165252743-3ueV5uj3rBmBY
purpose: The delegate-infrastructure rule in full — content vs service writes, the
  anti-pattern-vs-correct-flow example, and the pre-write checklist. The area, codex,
  and registry are the service's (cowork_register materialises); the skill writes
  content only.
locale: en
lifecycle: o1:new
content_digest: sha256:2e1f4c4d63f65fb3059a3b0ae44bd61118d6030da2b3eb38efb7d2eb0bc6dac6
---

# REFERENCE — filing / delegate infrastructure to the service

The **binding convention lives in the share, written by the connector** — not by
the skill hand-authoring files. Draw the line clearly:

| Kind of write | Tool | Who |
|---|---|---|
| **Content / deliverables** (a mandate document, a report, `FAKTEN.md` bodies) | `storage_write` / `storage_move` | the skill (behind `storage_confirm`) |
| **Codex + contracts + registry** (`cow_codex.md`, `cow_contracts.json`, `cow_registry.json`, placing the registered artifact into the area) | `cowork_register` (materialises) | the **service** |
| **The area marker** (`cow_area.json` — domain root and target grammar) | `cowork_area_set` | the **service** |

`cowork_register` **materialises** the area's contents: given the codex and the
artifact it writes `cow_codex.md` + `cow_contracts.json`, places the artifact into
the area, and merges the `cow_registry.json` entry (locator pointing at the
placed artifact) — all behind one STOP-gate, in order, with rollback on failure.

`cowork_area_set` writes the **marker** `cow_area.json`, which is what makes the
folder an area at all — the resolver refuses a root without it. Write it **last**,
after the contents, so a half-written area is never discoverable as one. An existing
marker is never overwritten without `amend: true`.
So the skill hands the service the *content* and the *codex*, and the service owns
the *area layout*. Read the codex back from the share with `codex_get`; the share
is authoritative, not app-side state.

## Anti-pattern vs the correct flow

```
# ✗ WRONG — the skill hand-authoring infrastructure
storage_write(concern_key: ".", name: "cow_codex.md", content: <codex>)   # hand-writing the codex at the library root
storage_write(concern_key: ".", name: "cow_registry.json", content: …)    # hand-writing the registry
storage_move(… into the area folder …)                                    # moving files into the area by hand

# ✓ RIGHT — delegate the area/codex/registry to the service
cowork_register(
  root: "Conrica",
  contracts: ["<contract>@^1"],
  content: <the artifact bytes>,
  artifact_name: "<file placed into the area>",
  codex: <cow_codex.md body>,     # the human convention
  area: <cow_area.json body>,     # the machine convention (domain root → path → target)
)                                   # → returns a pending gate
storage_confirm(gate_id)           # → the service materialises codex + artifact + registry, in order
```

## Checklist before any area write

① Is this *content* (skill writes it) or the *area/codex/registry* (service
writes it)? ② For the area/codex/registry, am I calling `cowork_register`, not
`storage_write`/`storage_move`? ③ Did I confirm the gate (`storage_confirm`)
rather than confirm on the user's behalf? ④ Am I using the canonical marker
`cow_area.json` (never a hand-invented name)?
