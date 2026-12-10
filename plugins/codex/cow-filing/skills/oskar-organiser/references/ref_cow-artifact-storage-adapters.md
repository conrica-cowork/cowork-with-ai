---
name: ref_storage-adapters
description: Storage-specific instructions and fallback behavior for CoWork artifact
  resolution.
purpose: Apply provider-specific storage instructions without changing shared artifact-resolution
  semantics.
lifecycle: o1:new
locale: en
version: 0.0.0
id: 20260708-084445898-3qnGWCqYVmk2J
content_digest: sha256:d804e0c18a0db9eae9d929a2d8c9b18eb0fe0fa8154ad084ce6222ca99cd2502
---

# Storage adapters

Storage adapters are bundled instructions for provider-specific constraints.
They are selected by runtime and storage backend, then applied inside the shared
artifact-resolution protocol.

## Copilot Microsoft 365 / SharePoint

Some Copilot Microsoft 365 SharePoint paths cannot write files directly through
the available host surface. In those cases, use the copy workaround:

1. Create or stage the artifact in the writable session/workspace location.
2. Move or copy it through the host-supported provider path.
3. Prefer provider item identity, such as drive/item locators, over display
   paths when available.
4. Verify the final item exists and matches the expected artifact metadata.
5. Register only after the final item is verified.

This is a storage adapter, not a separate resolver. It is used only when the
selected runtime/storage path requires it.

## Google Drive and other providers

Other providers may need their own storage hints:

- file id or shortcut id locators;
- shared-drive/root-folder boundaries;
- provider-native document export/read rules;
- sidecar placement for files that cannot carry frontmatter;
- copy vs. update behavior when direct writes are restricted.

Bundle these as provider-specific hint files or references. They remain
non-authoritative until the live artifact verifies.

Use the [storage hints template](../assets/ast_cow-storage-hints-template.md)
for provider-specific bundled hints.

## Missing tools or connectors

If no dedicated resolver tool is available and the host also lacks the ordinary
read/list/search/write capability required for the task, tell the user which
capability is missing and that they may need to connect the appropriate tool or
connector. Use runtime-specific names only when the runtime exposes them; do not
invent connector names.
