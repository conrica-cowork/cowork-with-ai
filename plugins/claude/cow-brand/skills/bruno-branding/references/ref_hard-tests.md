---
name: ref_hard-tests
conrica_dev_id: 20260715-115050054-9NcShNwSGoJGk
description: Maschinell prüfbare Audit-Checks (HT-1 bis HT-5) für ß-Detektion, Adjektiv-Dichte,
  Floskeln, Satzlänge und Anrede-Konsistenz.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:4f1704d5f8801c73bb817a390e52e8659e996aa58fcce3e5afd33b1461d112a1
---

# Hard-Tests — Pflicht-Prüfkriterien pro Baustein

Jede Brand muss die Pflicht-Hard-Tests bestehen. Die Tests sind binär — Pass oder Fail. Kein "fast" und kein "irgendwann".

**Substanz-Quellen pro Test:**
- POSITIONING-Tests (Hard-Tests POSITIONING-*) prüfen `POSITIONING-{{USER_TAG}}.md` (Workspace, Owner profil) — Pflege durch profil-Skill, formale Tests hier
- PROOF-Tests prüfen `proof_anchors` (heute noch in brand-yaml; siehe Open Item: vermutlich Migration zu PROFIL.B5 oder eigenes Feld)
- TAGLINE-, WORDING-, ANTILIST-, VISUAL-, PLATFORM-, THOUGHT-Tests prüfen `brand-{{USER_TAG}}.yaml` (Skill, Owner brand-voice-`{{USER_TAG}}`)

**Verwendung:**
- **brand-voice-generator audit-Modus:** prüft bestehende Substanz-Files gegen die Pflicht-Tests, listet Fail-Tests als Entwicklungs-Backlog
- **brand-voice-generator generate-Modus:** prüft Output vor Skill-Erzeugung
- **profil-Skill master-diagnose:** konsultiert die POSITIONING-Hard-Tests für den Befund-Spiegel

**Test-Naming:** `{{BAUSTEIN}}-{{NR}}`, z.B. `POSITIONING-001`. Severity: alle Pflicht-Tests sind **FAIL** (Brand nicht im Goldstandard); Empfehlungen sind **WARN** (Brand-improvable).

## Check-Methoden (Glossar)

| Methode | Was wird geprüft | Wie |
|---|---|---|
| `schema` | Feld vorhanden, korrekter Typ | YAML-Parser + Schema-Check |
| `length` | Wort- oder Zeichen-Zähler | String-Operationen |
| `count` | Anzahl Listen-Einträge | `len()` |
| `regex` | bestimmte Muster vorhanden oder verboten | Pattern-Match |
| `llm-judge` | semantische Eigenschaft (Edge, named buyer, distinkter Approach) | LLM-Reviewer mit Rubrik |
| `human` | Urteil, das LLM nicht zuverlässig fällt (Visual-Disziplin-Bewertung, Bühnenformat-Authentizität) | menschlicher Review |

---

## 1. Positionierung (Onlyness)

### POSITIONING-001 — Onlyness-Statement, scharf
**Pflicht.**
**Source-File:** `POSITIONING-{{USER_TAG}}.md` (Owner profil)
**Check:** length + llm-judge + regex
**Pass:**
- POSITIONING enthält ein verdichtetes Onlyness-Statement (entweder als eigener Abschnitt oder klar erkennbar aus WER+WEN+WIE+WOW)
- Verdichtetes Onlyness ≤ 30 Wörter
- Drei Spezifika-Tests (alle Pflicht, llm-judge):
  - (a) konkretes Ergebnis aus WOFÜR (verb + named outcome, keine vage "Wertsteigerung")
  - (b) konkrete Zielgruppe aus WEN (named buyer-rolle + branche/typ, keine generische "Leader")
  - (c) distinkter Approach aus WIE (named method/anker, kein "expertise")
- Keine Anti-Marker (regex): "Trusted Advisor", "Thought Leader", "ganzheitlich", "leidenschaftlich", drei aufeinanderfolgende Adjektive

**Fail:** Onlyness nicht verdichtbar, ≥30 Wörter, ein Spezifika-Test nicht bestanden, Anti-Marker im Text

---

## 2. Proof Stack

### PROOF-001 — 5–15 verifizierbare Beweis-Anker
**Pflicht.**
**Check:** schema + count + llm-judge + human
**Pass:**
- `proof_anchors` enthält Sub-Listen (mandate_cohorts, metrics, career_stations, publications, affiliations, speaking)
- Summe der Anker über alle Sub-Listen: ≥ 5 und ≤ 15
- Jeder Anker hat (Pflichtfelder): Datum oder Zeitraum, Quantität oder Quellverweis, verifizierbare Beschreibung
- Stichprobe von 3 Ankern: extern verifizierbar (Publikation findbar, Lehrposition listbar, etc.)

**Fail:** < 5 oder > 15 Anker, Anker ohne Datum/Quantität/Quelle, nicht verifizierbar bei Stichprobe

---

## 3. Tagline mit Edge

### TAGLINE-001 — Tagline mit Edge
**Pflicht.**
**Check:** schema + length + llm-judge + regex
**Pass:**
- `tagline.primary` vorhanden, 1 Satz
- ≤ 12 Wörter (Plattform-Lesbarkeit)
- llm-judge: Edge erkennbar — Pointe ODER Polarisierung ODER Methoden-Marker ODER ungewöhnliche Käufer-Linse
- Keine Anti-Marker (regex): drei aufeinanderfolgende Adjektive, "for Leaders", "Trusted Advisor", "Unlocking", "Empowering", Selbst-Etikett ("Top Voice", "Guru", "Ninja", "Award-winning")

**Fail:** Feld fehlt, > 12 Wörter, keine Edge erkennbar, Anti-Marker

---

## 4. Wording-Inventory

### WORDING-001 — Wording-Inventar
**Pflicht.**
**Check:** schema + count
**Pass:**
- `wording_inventory.signature_phrases` ≥ 20 und ≤ 50
- `wording_inventory.metaphor_set` ≥ 5
- `wording_inventory.rhetorical_moves` ≥ 3
- `wording_inventory.tone_markers` mit `register`, `formality_level`, `humor_allowed` gefüllt

**Fail:** signature_phrases unter 20 oder über 50, fehlende Sub-Felder

---

## 5. Anti-Liste

Anti-Liste hat zwei Source-Files (siehe Architektur-Trennung):
- **anti_targets** (strategisch — Aufträge, Themen) in `POSITIONING-{{USER_TAG}}.md#anti_targets` (Owner profil)
- **anti_wording** (linguistisch — Vokabular, KI-Spuren, Anti-Anker-Worte) in `brand-{{USER_TAG}}.yaml#anti_wording` (Owner brand-voice-`{{USER_TAG}}`)

### ANTILIST-001 — Vollständige Anti-Liste
**Pflicht.**
**Source-Files:** POSITIONING + brand-yaml
**Check:** schema + count
**Pass:**
- `POSITIONING-{{USER_TAG}}.md#anti_targets` (Aufträge nicht annehmen) ≥ 3 Einträge
- `POSITIONING-{{USER_TAG}}.md#anti_targets` (Themen nicht öffentlich) ≥ 3 Einträge
- `brand-{{USER_TAG}}.yaml#anti_wording.vokabular_verboten_oeffentlich` (Buzzwords, Floskeln) gesamt ≥ 5 Einträge
- `brand-{{USER_TAG}}.yaml#anti_wording.ki_spuren_sprache` ≥ 3 Einträge
- `brand-{{USER_TAG}}.yaml#anti_wording.anker_worte_nicht_extern` ≥ 2 Einträge (Selbst-Etikett-Triaden)

**Fail:** ein Feld fehlt oder unter Minimum

---

## 6. Visual-Disziplin

### VISUAL-001 — Visual-Disziplin deklariert
**Pflicht.**
**Check:** schema + human
**Pass** (eine der zwei Varianten):
- **Eigener Visual-Stack:**
  - `umbrella_brand.overrides.visual: true` (nur relevant, falls eine Dach-Brand deklariert ist)
  - `visual_identity.color_palette` mit ≤ 2 Farben plus Schwarz/Weiss/Grau
  - `visual_identity.typography.headline` und `.body` definiert
  - `visual_identity.slide_template_rules` mit ≥ 3 Regeln
  - `visual_identity.portrait_style` beschrieben
  - `visual_identity.photography_style` beschrieben
  - human-Test: Visual-Konsistenz auf den Plattformen erkennbar (Banner, Profilbild, Slides, Web)
- **Dach-Brand-Standard deklariert (falls Dach-Brand):**
  - `umbrella_brand.overrides.visual: false` (entweder `false` oder Feld fehlt — Default Dach-Brand)
  - Keine eigenen `visual_identity.*`-Felder gesetzt, die den Dach-Brand-Standard überschreiben würden

**Warn:** weder eigener Visual-Stack noch Dach-Brand — Visual ist explizit als offen markiert
**Fail:** eigener Stack unvollständig (fehlende Sub-Felder, Visual-Drift im human-Test); oder eigene Farben/Typo gesetzt, obwohl Dach-Brand-Standard deklariert ist

---

## 7. Plattform-Regeln

### PLATFORM-001 — Plattform-Regeln deklariert
**Pflicht.**
**Check:** schema + count
**Pass** (eine der zwei Varianten):
- **Individuelle Plattform-Regeln:**
  - `platform_rules` enthält Sub-Sektionen für mindestens 2 Plattformen (z.B. `linkedin`, `web`, `speaking`, `publication`)
  - Jede Sub-Sektion enthält: `post_frequency` ODER `format_rules`, `response_policy` ODER `cadence`
- **Dach-Brand-Vorgabe deklariert (falls Dach-Brand):**
  - `platform_rules.follow_umbrella: true`
  - Keine individuellen `platform_rules.linkedin.post_frequency` etc. gesetzt (Widerspruch zur Vorgabe)

**Fail:** < 2 Plattformen ohne deklarierte Dach-Brand-Vorgabe, oder Regeln zu generisch (weder eigen noch Vorgabe)

---

## 8. Thought Leadership

### THOUGHT-001 — Eigene Formate, optional — wenn, dann sauber
**Optional (WARN).**
**Check:** schema + count + human (wenn Feld vorhanden)
**Pass:**
- Feld fehlt (echte Option — als offen markiert) ODER
- `thought_leadership.formats` enthält ≥ 1 dokumentiertes Format (z.B. Signature-Talk, Buch, Kolumne, regelmässiger Workshop)
- Jedes Format hat: `name`, `cadence`, `proof_of_use` (wo und wann gehalten/publiziert)
- human-Test: das Format ist wiedererkennbar und nicht generisches "ich halte Vorträge"

**Fail:** Feld vorhanden mit unzureichendem Format (kein `proof_of_use`, generisch)

---

## Sammeltest — Goldstandard-Vollständigkeit

Ein `brand-{{USER}}.yaml` besteht den **Goldstandard-Check**, wenn alle Pflicht-Tests (FAIL-Severity) bestehen: POSITIONING-001, PROOF-001, TAGLINE-001, WORDING-001, ANTILIST-001, VISUAL-001, PLATFORM-001. THOUGHT-001 ist Optional/WARN.

**Dach-Brand-Compliance** gilt ZUSÄTZLICH, falls eine Dach-Brand deklariert ist (`brand-<dach>.yaml#rahmen`) — z.B. deren `anti_liste_global` darf nie unterboten werden, `kaeufer_linse_pflicht` muss eingehalten werden. Diese Tests definiert der jeweilige Dach-Brand-Skill.

## Anti-Patterns bei der Test-Anwendung

- **Test-Inflation**: zusätzliche Pflicht-Tests erfinden, die kein Baustein deckt. Das Pflicht-Set ist definiert und bleibt schlank.
- **Test-Erweichung**: Pass-Schwelle senken, weil die Brand "doch fast" besteht. Hard-Tests sind binär — wer 4 Beweis-Anker hat statt 5, ist nicht im Goldstandard. Baustein nachschärfen, nicht Schwelle senken.
- **Llm-judge-Drift**: LLM-Reviewer ohne Rubrik werden mit der Zeit immer wohlwollender. Rubrik in der Test-Definition fixieren, regelmässig manuell stichproben.
- **Test ohne Audit**: Generator produziert Output, prüft aber nicht gegen Hard-Tests. → Output bleibt unter Goldstandard. Hard-Tests müssen Bestandteil des Generator-Acceptance-Gates sein.
