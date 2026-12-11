---
name: ref_artifact-verification
description: Candidate verification rules for live and bundled CoWork artifacts whose
  type is defined by contracts.
purpose: Define candidate checks before live or bundled CoWork artifacts are used
  as contract-typed inputs or outputs.
lifecycle: o1:new
locale: en
version: 0.0.0
id: 20260708-084149945-3aK4YHiz7ay3K
content_digest: sha256:a066a51e1e690aa37afb964da6b2ff0ff73224035cc2cec849984b1cef5c3e4f
---

# Artifact verification

A candidate becomes a usable contract-typed artifact only after verification.

## Checks

1. **Access**: the acting user can read the candidate through the current host or
   provider.
2. **Identity**: metadata identifies the artifact or declares a stable sidecar
   target.
3. **Contract type**: metadata or content matches the expected contract reference.
4. **Context**: task context matches artifact context, such as brand, account,
   project, folder, locale, or area.
5. **Freshness**: bundled snapshots and hint-derived locators declare enough
   source/freshness information for the task.
6. **Ambiguity**: multiple valid candidates are presented to the user; the skill
   does not guess.

## Metadata surfaces

- Markdown/YAML/text artifacts should carry frontmatter.
- Binary or provider-native artifacts should use sidecar metadata.
- Bundled snapshots should declare source and freshness.
- Hints should be marked non-authoritative.

Verification is mandatory for registry, path, search, hint, tool-returned, and
snapshot candidates.
