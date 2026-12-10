---
name: ref_naming
conrica_dev_id: 20260623-080354713-6HWfLrLY9u2JB
purpose: 'The naming synthesis — the procedure that resolves the design axes into
  one filename string: pick the live axes, prioritise them, resolve iteratively.'
locale: en
lifecycle: o1:new
content_digest: sha256:961b94dc57be82681a9bcdef53e75879a10f1d6c54bdc352ff3773c736e89f81
---

# REFERENCE — filing / the naming synthesis

Naming is **not an axis beside the others but the process that resolves them.** A
name congeals from the **locator (A2)**, the **governance markers/bans (B)**, the
**technically allowed characters (C)** and the **quality criteria (D)** — the
capacity (digit width) comes from the **volume estimate**. That is why the
synthesis comes **last**.

> Synthesis is a procedure, not a table. A dir convention is the **cached
> result** of this procedure for common cases — this process is the *machine*,
> the convention its *cache*.

## The procedure: a) pick → b) prioritise → c) resolve

### a) Pick the live axes
Not every axis makes a demand on every name. Criterion: *does this axis impose a
real requirement here?* The selection depends on the **artifact class**:

| Artifact | Live axes | Dropped |
|---|---|---|
| External deliverable (contract) | B3 law · D branding · A2 locator · C interop | A3 (single file) |
| Internal case inside a cluster | A2 locator/grouping · D brevity | D branding (the folder carries context) |
| Throwaway note | D typing effort | almost everything (no prefix, no law) |

### b) Prioritise — two kinds of priority

| Kind | Axes | Effect |
|---|---|---|
| **Lexicographic (exclusion)** | **C** (forbidden chars, path length, `.` only as extension) · **B** (retention, no process state) | prune first, **absolute** — pass/fail |
| **Skeleton** | **A2 locator** + the desired default grouping | claims position 1, sets the scaffold |
| **Weighted (trade-off)** | **D** (typing effort ↔ branding ↔ readability) | optimise *in the remaining* freedom, context-dependent |

Order (deliberately inverts the axes — hard limits first):
```
1. B/C as exclusion prune the space   →  what is allowed at all?
2. A2 sets the skeleton (lead axis)   →  what does the sorted view group by?
3. D optimises the rest (weighted)    →  short · speaking · branded · scannable
```
The **weights come from the artifact class**: an external deliverable → branding/
law high; an internal case → locator/brevity high, branding off.

### c) Consider per axis & resolve (iteratively)
Per chosen axis: *what does it demand here?* — A2: which locator type? · B3:
retention-relevant → keep the "signed" file state, ban "sent" · D: how often
typed/spoken/recognised? **a→b→c is iterative**: a consideration (c) can reveal an
axis as irrelevant (back to a) or dominant (back to b).

## Worked example — the machine runs

A signed contract inside `…/2604-strategy-offsite/26-order/`:

| Step | Result |
|---|---|
| **a) pick** | A2 (leaf locator = doc type + variant; folder already carries the case) · B3 (10-year record) · B state · C · D. A1/A3 dropped. |
| **b1) B/C prune** | no spaces, lowercase, `.` only as extension, "signed" allowed / "sent" forbidden |
| **b2) A2 skeleton** | grouping *by doc type* wanted → `contract` **up front**; date = lifecycle marker → `_`-variant **at the end** |
| **b3) D weight** | external + account-addressed → account prefix; otherwise short |
| **c) resolve** | **`example-com_contract_20260320_signed.pdf`** |

The name *is* the synthesis: C removed spaces, B kept "signed" (not "sent"), A2
pulled the doc type to the front for cluster grouping, D set the prefix + brevity.

## Element layout (the skeleton as a sort key)

The name is a compound sort key, **major → minor**:
```
[type]_[keyword]_[v##]_[YYYYMMDD]_[variant].[ext]
```
General → specific; variant last; date before variant; version before date.
Multi-word blocks use `-` (kebab) internally, blocks separated by `_` (snake).

## Best practices
- **Check the hard axes (B/C) first**, before optimising anything — a name that
  fails the knock-outs is worthless however pretty.
- **Lead axis = the desired default grouping** (A2 × sorted view).
- **Draw the weights from the artifact class**, not abstractly — deliverable ≠
  case ≠ note.
- **Cache common cases as a dir convention** rather than re-synthesising each time.

## Anti-patterns
- Aesthetics before constraints — name it nicely, then fail on a forbidden
  character or path length.
- Brand markers on throwaway artifacts.
- Process state in the name (`_sent`, `_approved`) — that belongs in the tool/CRM.
- Wrong lead axis — sorts by what is rarely needed.
