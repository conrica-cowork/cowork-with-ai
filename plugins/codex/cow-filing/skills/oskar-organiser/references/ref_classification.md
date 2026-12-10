---
name: ref_classification
conrica_dev_id: 20260623-080354713-DkPpfHbNWu9Gg
purpose: How a codex is layered (BoK → BoP → dir) and classified (UDC Field → Domain
  → Discipline, ≤3 levels, discipline = <work>:<ka-slug>).
locale: en
lifecycle: o1:new
content_digest: sha256:06b6c3d10b3f6b6d3d32f1819e7fd96c9f2a1aabbab50712def17670424abd61
---

# REFERENCE — filing / codex layering & classification

A **codex** is a knowledge base laid out in three layers and classified on a
UDC-style scheme. This reference covers both: what the layers are, and how an
entry is classified into one.

## The three knowledge layers

| Layer | Holds | Know- | Authority |
|---|---|---|---|
| **BoK** — Body of Knowledge | citeable summaries of external works (books, standards, papers), UDC-classified | know-**that** | descriptive |
| **BoP** — Body of Practice | org-agnostic applied know-how, **grounded in** the BoK | know-**how** | descriptive |
| **dir** — Directive | the **binding** requirements + a specific organisation's own conventions | binding rule | binding |

- A **BoP** entry grounds its practice in one or more **BoK** entries (the
  bop→bok edge: every practice tradition grounds know-how in know-that).
- The *binding* form of "an artifact must follow this practice" is always a
  **dir** requirement — never the descriptive BoP/BoK. Keep org-specific numbers,
  folder names and rules in the dir layer; BoK and BoP stay generic.

## The classification scheme — Field → Domain → Discipline

A codex's BoK is classified on **at most three named levels** — a fourth is
forbidden.

| Level | What it is | Carrier | Notation |
|---|---|---|---|
| **Field** | entry point — a UDC **main class** | the directory root | UDC main number (e.g. `004` Computing) |
| **Domain** | the subject-matter unit — **the BoK lives here** | the entry's `domain:` | a UDC class, open-decimal (e.g. `004.4` software) |
| **Discipline** | domain + method — **the BoP lives here** | the entry's `discipline:` | `<work>:<ka-slug>` — a Knowledge Area of the domain's adopted BoK work |

- **`domain`** is a UDC class (`^[0-9]{1,3}(\.[0-9]+)*$`). The dot is a
  readability separator, **not** a fourth hierarchy level.
- **`discipline`** is **not** a UDC sub-number — it is a Knowledge Area of the
  domain's adopted BoK work, formatted `<work>:<ka-slug>`.

## Adopting a domain's discipline vocabulary

A domain names one adopted BoK work; its Knowledge Areas become the discipline
vocabulary. Examples from a software/business corpus:

| Domain (UDC) | Subject | Adopted work | Discipline vocabulary |
|---|---|---|---|
| `004.4` | software engineering | **SWEBOK** | `swebok:<ka>` (e.g. `design`, `construction`, `operations`, `security`, `quality`) |
| `005` | management / business analysis | **BABOK** | `babok:<ka>` (e.g. `strategy-analysis`, `solution-evaluation`) |
| `025.4` | knowledge organisation | (no single adopted work) | provisional / unset |

New domains are added by naming the UDC class + its adopted work; the discipline
vocabulary then follows that work's Knowledge Areas.

## Rules (the floor an apply pass obeys)

1. **≤ 3 named levels.** Field → Domain → Discipline. Never a fourth.
2. **`domain` is a UDC class** — valid notation; a registered domain, or a
   newly-justified one.
3. **`discipline` matches `<work>:<ka-slug>`** with the KA drawn from the
   domain's adopted work.
4. **Domain ↔ Discipline correspondence** — the BoK sits at the Domain; the
   disciplines a Domain enumerates are the BoP leaves.
5. **Cross-field entries are surfaced, never silently chosen.** An entry spanning
   two Fields records a **primary** domain + discipline and a noted secondary;
   the choice is flagged for a human, not auto-resolved.
6. **Classification touches only `domain` / `discipline`** — never the entry's
   content or identity.
