---
name: ref_bundling
description: Bundling rules for CoWork artifact-resolution hints, snapshots, and core
  router blocks.
purpose: Define how resolver hints, packaged snapshots, and core artifact-resolution
  blocks are bundled with consuming skills.
lifecycle: o1:new
locale: en
version: 0.0.0
id: 20260708-084149945-1qsyp9QiUBpEj
content_digest: sha256:b6140f2aa7ee036dbecc1df6bc30a1f2f42ed8f1ea3c82abbd4974276020fd1d
---

# Bundling rules

Every skill with contract-typed inputs or outputs must be self-sufficient: it
either has a dedicated resolver tool or it carries enough core blocks to run the
tool-independent resolution protocol.

That does not mean every skill bundles the full resolver. It bundles a profile.

## Precedence

1. Explicit user-provided artifact or URL.
2. Verified live artifact resolved from the active area.
3. Bundled hint locator that verifies against live storage.
4. Packaged artifact snapshot, only when the consuming profile permits it.

## Rules

- Hints are accelerators, not authority.
- Packaged snapshots are fallback or review artifacts, not silent replacements
  for live user-owned storage.
- The consuming skill must disclose when it uses a packaged snapshot.
- A profile that writes artifacts must bundle placement, metadata, and register
  rules.
- A profile that writes through constrained provider surfaces must bundle the
  relevant storage adapter instructions, such as the Copilot Microsoft 365
  SharePoint copy workaround.
- A profile that reads only pasted content may bundle verification without
  discovery.

Core blocks may be folded into a flat prompt, kept as references/assets, or
carried as CoWork files depending on runtime.

Template assets:

- [cow hints template](../assets/ast_cow-hints-template.md)
- [artifact sidecar template](../assets/ast_cow-artifact-sidecar-template.md)
- [storage hints template](../assets/ast_cow-storage-hints-template.md)
