---
name: ref_resolution-profiles
description: Resolver profile catalogue for assembling CoWork artifact-resolution
  blocks into consuming skills.
purpose: Select the artifact-resolution profile a skill with contract-typed inputs
  or outputs must bundle.
lifecycle: o1:new
locale: en
version: 0.0.0
id: 20260708-084149945-39oVaSfpwtr4q
content_digest: sha256:aec8eed7f7fa2351b82d21e7fd4c4ad7e525a71f3d295acd3fb03f34cec6eaf8
---

# Artifact-resolution profiles

Skills with contract-typed inputs or outputs assemble a resolver profile from
core blocks. The profile depends on what the skill does with those artifact
instances.

| Profile | Use when | Required blocks |
|---|---|---|
| `verify-only` | The user provides the artifact in chat or as an explicit file. | verify |
| `read` | The skill must find and consume existing artifacts. | hints, discovery, verify |
| `write` | The skill produces persisted artifacts. | verify, write, storage adapter when needed |
| `read-write` | The skill finds existing artifacts and produces persisted artifacts, without runtime-specific storage behavior. | hints, discovery, verify, write |
| `full` | The skill needs every resolver obligation, including tool routing and runtime-specific storage behavior. | hints, discovery, verify, write, tool routing, storage adapter |
| `tool-backed-with-fallback` | A resolver tool is expected but not guaranteed. | tool routing plus read/write blocks |
| `bundled-hints-only` | The prompt ships curated hints or snapshots and does no live discovery unless asked. | hints, verify |
| `storage-specific` | The runtime/provider needs special read/write behavior. | storage adapter plus provider-specific references/assets |

The consuming skill decides how blocks are delivered:

- folded into one prompt for flat prompt runtimes;
- shipped as references/assets for progressive-disclosure runtimes;
- carried as work-folder files for CoWork runtimes.

The profile is a packaging decision, not a semantic fork. Every profile that
uses a candidate artifact still verifies it before use.
