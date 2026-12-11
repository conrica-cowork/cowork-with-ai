---
name: viktor-voice
description: Viktor Voice, zuständig für Voice — Der Tone-Skill — Voice und Brand
  auf Texte anwenden, prüfen, ausgeben. Render-only, multi-brand, Sequenz Voice →
  Brand → Anti-AI.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 9QuLmDVfduHZdLoBXGiuo4
  content_digest: sha256:2c41a6fdd5acf6c6c38a60ae122148dfa9a144d565fc26b7cfcdd74d6d48c2df
---

# Viktor Voice — Voice

Der **Tone-Skill**: wendet Voice (wie ein Text klingt) und Brand (sein Wording)
auf Schreib- und Prüfarbeit an. **Multi-Brand** — Voice- und Brand-Definition
sind Daten, die pro Aktivierung geladen werden, kein pro Person eingebackener
Skill. Render-only: erfindet keine Substanz, formt nur.

**Out-of-Scope:** Struktur von Publikationstexten (eigene Struktur-Skills rufen
`viktor-voice` für den Tone-Pass auf); Substanz/Inhalt (Fach-Skills, `polly-positioning`);
Brand/Voice erzeugen (`bruno-branding`); Ablage, Benennung und
Ordnungs-Konventionen (`oskar-organiser`) — `viktor-voice` ist render-only und legt nichts
ab.

## Method

### Modi

- **Apply** — Voice und Brand auf einen gegebenen Text anwenden (der Tone-Pass,
  den Struktur-Skills delegieren).
- **Create** — Korrespondenz schreiben (Mail, Chat, DM) — die einzige eigene
  Struktur in diesem Skill.
- **Audit** — Text/Profil gegen Voice/Brand/Anti-AI prüfen; Befund, keine Änderung.
- **Export** — Voice/Brand-Definition als Übersicht/Fingerprint ausgeben.

Ablauf (die deklarierten `steps:`): **modus** klären → **definition** (Voice/Brand
aus `ct_brand-voice` laden) → **pass** (der Pass des Modus: Apply-Render,
Create-Entwurf, Audit-Befund, Export-Übersicht) → **anti-ai-lint** (Pflicht bei
Publikationstexten). Im interaktiven Create-Modus zwischen den Schritten der
Kompass-Readout **Ziel · Stand · Nächster Schritt**; formuliere die drei Achsen
direkt im Chat, ohne externe Basis-Referenz.

### Render-Sequenz & Cascade

Bei Publikationstexten **Voice-Pass → Brand-Pass → Anti-AI-Lint** (Anti-AI bleibt
letzter Pass). Cascade `anti-ai ⊆ voice`: wo die Voice-Definition ein
Anti-AI-gelistetes Wort bewusst zulässt, gewinnt Voice (`voice_opt_out`).

### Gold-Standards (Kurzform)

1. Voice und Brand sind Render, nicht Substanz — kein Inhalt erfinden.
2. Daten getrennt von Instruktionen — Inventar in der tenant-Definition.
3. Niedrigste Voice-Dosis, die den Job erfüllt.
4. Anti-AI immer (obligatorischer letzter Pass bei Publikationstexten).
5. Struktur delegiert — `viktor-voice` liefert den Tone.

### Contracts & Schnittstellen

`viktor-voice` **produces** nichts (Render-only). Es **consumes** read-only den
Contract **`ct_brand-voice`** (`79f5cb55-…`, Owner `bruno-branding`, #58)
— Voice- und Brand-Definition. Den finalen Lint delegiert es an `anti-ai`;
read-only konsultiert wird es von `polly-positioning`, `edith-editorial`, `maria-marketing`.

> **Quellen-Realität:** Die v0.3-Beschreibung nennt zwei konsumierte Definitionen
> (`brand_definition` + `voice_definition`). In v0.4 hat `bruno-branding`
> (#58) beide in **einem** Contract `ct_brand-voice` zusammengeführt — es gibt
> keinen separaten `voice_definition`-Contract; daher der eine reale Verweis.

Das per-User-Instanz-Asset `brand-profile_{{USER}}.yaml` (Farben, Taglines) lebt
bei den Nutzerdaten, nicht im Skill.

### References

| Aspekt | Reference |
|---|---|
| Voice-Brand-Methodik (Render-Sequenz, Cascade) | [ref_voice-brand-methodik](references/ref_voice-brand-methodik.md) |
| Korrespondenz-Templates (Create-Modus) | [ref_korrespondenz-templates](references/ref_korrespondenz-templates.md) |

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
