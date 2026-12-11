---
name: ref_area-model
description: CoWork area model for recursive domain-root/path/target resolution.
purpose: Explain the recursive CoWork area model used to locate contract-typed artifacts
  through domain-root/path/target traversal.
lifecycle: o1:new
locale: en
version: 0.0.0
id: 20260708-084149945-1gzBwGztyGKUV
content_digest: sha256:8ac83998ca6cdeb6920fa11c3e41dce930a2494f3ab7521a1da0a330f2091619
---

# CoWork area model

CoWork artifact resolution navigates recursively:

```text
domain root -> path -> target
```

- **Domain root**: the storage or address boundary where rules start, such as a
  SharePoint site drive root, OneDrive root, app space, or project folder.
- **Path**: deterministic navigation from that root using known context values.
- **Target**: the meaningful object reached, such as account, project, brand
  folder, event folder, or artifact location.

Any target may carry its own CoWork area files and become the next domain root.
Rules inherit downward unless a lower area overrides them.

## Sparse vs. dense

Sparse artifacts, such as brand voices, are few and named. They fit concrete
registry entries.

Dense contextual artifacts, such as many project-local `anfrage.md` files, are
found by first resolving the target context and then applying local naming rules.
They should not all be duplicated into one global registry.
