---
name: ast_cow-storage-hints-template
description: Example provider/runtime storage hints template for CoWork artifact resolution.
locale: en
lifecycle: o1:new
conrica_dev_id: 20260708-091200000-3Jp9TZXg4BxQe
asset_type: structured-data
content_digest: sha256:4366d9990fddae1961f08023ddd3854d22b6106a649580ffd718e8b901b451e0
---

# CoWork Storage Hints Template

```yaml
schema: conrica.cowork.storage-hints/v1
kind: storage-hints
authority: non-authoritative
runtime: ""
provider: ""
capabilities:
  read: unknown
  list: unknown
  search: unknown
  write: unknown
instructions: []
locators: []
```

Example shape only. Storage hints accelerate provider-specific resolution and
write flows, but live verification remains mandatory.
