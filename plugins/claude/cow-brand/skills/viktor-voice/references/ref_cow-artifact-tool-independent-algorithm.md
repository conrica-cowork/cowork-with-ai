---
name: ref_tool-independent-algorithm
description: Shared tool-independent algorithm for resolving Conrica CoWork artifact
  instances.
purpose: Run the shared artifact-resolution algorithm with or without a dedicated
  resolver tool.
lifecycle: o1:new
locale: en
version: 0.0.0
id: 20260708-084149945-11nnFMNucEHTw
content_digest: sha256:4b0d10b8383d6ab4bb7b0fdd27f876d0f7694af96fe84a5d81abcd3264ee6699
---

# Tool-independent artifact-resolution algorithm

The algorithm is the same whether a dedicated resolver tool is present or the
skill runs over ordinary file/search capabilities.

1. Determine task context from explicit user input, current file/folder,
   selected URL, prior session state, and bundled hints.
2. Select the resolver profile required by the consuming skill.
3. Load bundled hints and packaged snapshots.
4. Prefer a dedicated CoWork resolver tool if available.
5. Bound discovery to explicit or hinted roots.
6. Discover CoWork areas and read area contract rules.
7. Resolve `domain root -> path -> target` recursively until target context is
   specific enough.
8. For sparse artifacts, inspect registry entries and repair stale locators if
   needed.
9. For dense contextual artifacts, apply local naming rules inside the resolved
   target.
10. Verify every candidate against the artifact codex before use.
11. If several candidates remain, ask the user to choose.
12. If no live candidate exists, use a packaged snapshot only when the profile
   permits it.

Search is only a candidate/evidence source. It is not the resolver.
