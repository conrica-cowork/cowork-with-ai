---
name: ref_locator-principle
conrica_dev_id: 20260623-080354713-9bn9mpWV9F93k
purpose: 'The locator principle — Johnny Decimal generalised: one locator per level,
  but the locator type varies per level so it speaks (sequential / semantic / temporal).'
locale: en
lifecycle: o1:new
content_digest: sha256:0d311d2f331831a57bdf0aab9cfc9fb084489df6168dc45eda450b55cd1d8c21
---

# REFERENCE — filing / the locator principle

Johnny Decimal's real invention is not the decimal number but a **structural
invariant**:

> Every level has **exactly one locator**, and that locator is **exactly one
> image in name and path** — unique within its parent, permanent, and
> deterministically sortable.

Johnny Decimal additionally makes *one* choice: the same **blind sequential
decimal locator** everywhere. The **locator principle** keeps the invariant but
**varies the locator type per level** so it becomes **speaking**. "Same
principle, larger scheme." Johnny Decimal is the special case where the same type
is used at every level.

## The three locator types

| Type | Sorts by | Speaks for | Example |
|---|---|---|---|
| **sequential** (classic JD) | creation order | nothing semantic — a pure address | `.01`, `.02` |
| **semantic** (identity key) | meaning (alphabetical) | *who/what* it is | `example-com` (domain) |
| **temporal** (time key) | chronological | *when/how old* | `26-042` (YYnn), `2026-05-14` (date) |

**Selection rule:** take the locator whose natural sort order and readability fit
the **nature of the level**. Identity → semantic; a time-bounded undertaking →
temporal; a point in time → date; no own identity or time → sequential.

## One path, one locator per segment

```
2          accounts     example-com     26-042        2026-05-14-kickoff
│          │            │               │             │
function   function     identity        time          time
(number)   (number)     (domain)        (YYnn)        (ISO date)
└────────── one level = one locator = one path segment ──────────┘
```

## The price of generalising

Johnny Decimal gets the **level marker for free**: because the type is the same
everywhere, the digit position itself reveals the level. Once the types vary per
level that is lost — level/type must be encoded via **format or sigil**:

- 4-digit `YYnn` = the "case" format (the width separates it from 2-digit zones)
- hyphenated domain = the "account" format
- ISO `YYYY-MM-DD` = the "event" format
- tens digit = the "function level" format

This is not a defect but the deliberate rule: **one defined locator type + one
defined format/sigil per level** (fixed in the dir layer).

## Locators in the wild

- **Personnel number** — sequential, identifies people.
- **Insurance policy number** — sequential/semantic, stable across renaming.
- **Case reference `YY/nnn`** — temporal + sequential.

They all follow the same principle: one stable locator per level of reference.
