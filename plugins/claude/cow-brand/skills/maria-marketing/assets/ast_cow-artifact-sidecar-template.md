---
name: ast_cow-artifact-sidecar-template
description: Example sidecar metadata template for contract-typed CoWork artifacts
  that cannot carry frontmatter.
locale: en
lifecycle: o1:new
conrica_dev_id: 20260708-091200000-2X8jhRbE5sSjV
asset_type: structured-data
content_digest: sha256:ebdaa601a4a949005daa2b1270c250ca3ae1b079ad812c7bcf2ba137dbdc4cbb
---

# CoWork Artifact Sidecar Template

A sidecar is a standalone JSON file — `<path>.cow.json`, JSON not YAML (the same
Copilot serverless download restriction as the area machine files):

```json
{
  "schema": "conrica.cowork.artifact-sidecar/v1",
  "target": "Angebot.docx",
  "contracts": ["ct_angebot"],
  "artifact_role": "output",
  "role": "canonical",
  "context": { "account": "acme-ch", "project_slug": "2599.beispiel-audit" }
}
```

Example shape only. Use sidecars for artifacts that cannot carry frontmatter,
such as Office files, provider-native documents, and binary assets.
