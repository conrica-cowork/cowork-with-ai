---
name: edith-editorial
description: Edith Editorial, zuständig für die Redaktion — Single-text renderer —
  entwickelt einzelne Publikations- und Auftrittstexte outside-in (LinkedIn-Post,
  Abstract, Pitch, Gastartikel, Newsletter). Konsumiert profile + brand voice + content-plan
  read-only; pflegt kein Owner-File und produziert keinen Contract.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: RtHEmuhiRYYtHCro8Jdp8V
  content_digest: sha256:74a5e0c9989875ffa3f4ccfa1022866e34ae83ef03847e61da70915e308fee49
---

# Edith Editorial — Redaktion

Erzeugt einzelne Texte für eigene Plattformen und externe Formate. Der Skill
verbindet Format-Briefing, Outside-in-Perspektive, konkrete Substanz und einen
schlanken iterativen Workflow. Das Format ist in der Regel von aussen vorgegeben
— Ausschreibung, Redaktion, Host, Veranstalter, LinkedIn-Kontext oder
Newsletter-Konvention. Deshalb startet der Skill nicht mit Format-Inventar,
sondern mit Match: Wer liest oder hört das, in welchem Kontext, und welches
konkrete Takeaway entsteht? Die operative Substanz liegt in der BoK unter
`references/`; die vier Format- und
Workflow-Cookbooks sind Hosted References (`ref_*`).

## Method

Die deklarierten `steps:` sind der 3-Phasen-Workflow aus
[ref_workflow](references/ref_workflow.md): **vorlauf** (Pflicht-Vorlauf:
Format, Zielgruppe/Kontext, Takeaway matchen) → **draft** (iterativ, Vorschläge
statt Fragen) → **anti-ai-pass** (finaler KI-Pattern-Filter). Zwischen den
Phasen der Kompass-Readout **Ziel · Stand · Nächster Schritt**; formuliere die
drei Achsen direkt im Chat, ohne externe Basis-Referenz.

### Inputs

| Input | Owner | Pflicht / Optional |
|---|---|---|
| Formatvorgabe / Briefing | User, `maria-marketing`, Host, Redaktion, Veranstalter | Pflicht |
| Zielgruppe und Kontext | User, `maria-marketing`, Ausschreibung | Pflicht |
| Material / Stichpunkte / These | User | Pflicht |
| Konkretes Takeaway | User oder Skill-Vorschlag | Pflicht vor finalem Output |
| `POSITIONING-<user>.md`, `PROFIL-<user>.md`, `PERSONA-<user>.md` | `polly-positioning` | optional für Substanz und Zielgruppen-Match |
| `brand-<user>.yaml` | `bruno-branding` | optional, empfohlen für Anti-Liste und Anker |
| `CONTENT_PLAN.md` | `maria-marketing` | optional für Pillar, Persona, Funnel, Deadline |
| `anti-ai` | `anti-ai` | empfohlen als finaler KI-Pattern-Filter |

Verhalten bei Fehlen: vorhandenes Material nutzen, Annahmen markieren, Takeaway
vorschlagen. Detail in [vorgehen](references/vorgehen.md).

### Outputs

| Output | Wo | Was |
|---|---|---|
| Finaler Text | inline oder Datei | Text gemäss Formatvorgabe, ohne sichtbare Arbeits-Tags |
| Varianten / Bausteine | inline | Titel, Hook, Angle, Abstract, Outline, CTA, Fragen |
| Output-Header | inline | Format, Zielgruppe, Takeaway, Länge-Ist/Soll, Quellen, Entscheidungen |

content-creation pflegt kein Owner-File. Plan-Status bleibt bei `maria-marketing`;
Profil-Substanz bleibt bei `polly-positioning`. Output-Konvention in
[format-familien](references/format-familien.md).

### Anti-Patterns

- Formatvorgabe ignorieren, weil die eigene Struktur besser gefällt.
- Generischer Mehrwert: "Impulse geben", "Inspiration bieten", "Denkanstösse liefern".
- Voice so stark aufdrehen, dass Host, Redaktion oder Anlass nicht mehr passen.
- Zu viele Ideen in kurze Eingabefelder pressen.
- Plan- oder Profil-Dateien selbst aktualisieren.

### Gold-Standards

1. **Outside-in zuerst.** Der Text muss zur Veranstaltung, Zielgruppe und Situation passen.
2. **Takeaway konkret.** Kein Text ohne klaren Mehrwert.
3. **Format respektieren.** Wenn wenig Platz ist, weniger sagen, nicht kleiner schreiben.
4. **Voice unterschwellig.** Besonders bei Abstracts und Pitches: erkennbar, aber nicht dominant.
5. **Vorschläge machen.** User entscheidet, was damit geschieht.

### Schnittstellen

Konsumiert read-only `polly-positioning` (POSITIONING/PROFIL/PERSONA),
`bruno-branding` (`brand-<user>.yaml`) und `maria-marketing`
(`CONTENT_PLAN.md`). Delegiert finalen KI-Pattern-Filter an `anti-ai`; optional
`stella-strategy` für Frameworks. content-creation pflegt kein Owner-File und
produziert keinen Contract. Detail in
[schnittstellen](references/schnittstellen.md).

### References

L3-Knowledge (BoK) — on-demand:

| Aspekt | Datei |
|---|---|
| Aktivierung — wann triggern, wann nicht | [aktivierung](references/aktivierung.md) |
| Vorgehen (Modus-Routing, Pflicht-Vorlauf, 3-Phasen-Workflow, Sprache und Stil) | [vorgehen](references/vorgehen.md) |
| Format-Familien und Output-Konvention | [format-familien](references/format-familien.md) |
| Schnittstellen (outgoing) | [schnittstellen](references/schnittstellen.md) |

In-Atom L2-Cookbooks (Hosted References, `ref_*`):

| Reference | Inhalt |
|---|---|
| [ref_workflow](references/ref_workflow.md) | 3-Phasen-Workflow: Vorlauf, Draft, Anti-AI-Pass |
| [ref_format-artikel](references/ref_format-artikel.md) | Artikel-Format: Aufbau, Länge, Anker |
| [ref_format-linkedin](references/ref_format-linkedin.md) | LinkedIn-Format: Post-Typen, Hook, Kernelemente |
| [ref_format-pitch](references/ref_format-pitch.md) | Pitch-Format: Eröffnung, Substanz, CTA |

## CoWork artifact resolution (read profile)

Use this profile only for contract-typed artifacts declared by this skill. Do not run artifact discovery for ordinary inline text or ad hoc files.

### Artifact resolution: bundled hints first

Use this block when the current skill declares contract-typed inputs or outputs
and ships artifact resolver hints, cached locators, or packaged snapshots.

```yaml
content_type: router
name: artifact-hints
skill_type: process
trigger: ["an artifact for a declared contract is needed", "bundled hints are present"]
steps: [load, classify, verify, continue]
```

#### Method

1. Load bundled hint files and packaged snapshots carried by the current skill,
   prompt, app, or area.
2. Classify each bundled item as a locator hint, area hint, preferred instance,
   or packaged artifact snapshot.
3. Never treat a hint as authority. Verify any live candidate before use.
4. Use a packaged snapshot only when the consuming skill explicitly allows it
   and no better live artifact is available.

See [resolution profiles](references/ref_cow-artifact-resolution-profiles.md) and
[bundling rules](references/ref_cow-artifact-bundling.md) for profile and precedence
rules.

### Artifact resolution: discovery

Use this block when hints do not resolve an artifact for a contract or when the
task requires live storage state.

```yaml
content_type: router
name: artifact-discovery
skill_type: process
trigger: ["no verified hint candidate", "discover CoWork artifacts", "find artifact for contract"]
steps: [bound, discover, descend, collect]
```

#### Method

1. Bound discovery by explicit user context, current folder, selected file/URL,
   known workspace, or bundled area hint.
2. Look for CoWork area files at bounded roots.
3. Apply `domain root -> path -> target` recursively until the target context is
   specific enough for the requested contract type.
4. For sparse contract types, read registry entries. For dense contextual
   contract types, test local naming rules inside the resolved target.
5. Pass every candidate to verification before use.

See [tool-independent algorithm](references/ref_cow-artifact-tool-independent-algorithm.md)
and [area model](references/ref_cow-artifact-area-model.md).

### Artifact resolution: verify candidate

Use this block before a candidate file, provider item, sidecar, or packaged
snapshot is consumed as an artifact for a contract.

```yaml
content_type: router
name: artifact-verify
skill_type: process
trigger: ["candidate artifact found", "before using artifact for contract"]
steps: [existence, marker, context, freshness, decision]
```

#### Method

1. Confirm the candidate exists and is readable in the acting user's context.
2. Check artifact metadata: frontmatter, sidecar, provider metadata, or bundled
   snapshot marker.
3. Confirm the artifact declares or otherwise matches the expected contract type.
4. Confirm context keys match the task, such as brand, account, project, or area.
5. If ambiguity remains, ask the user to choose. Do not guess.

See [artifact verification](references/ref_cow-artifact-verification.md).
