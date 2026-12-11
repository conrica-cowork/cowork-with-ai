---
name: ref_audit-workflow
conrica_dev_id: 20260715-115050053-88j2Ats9ye6yp
description: Detaillierter AUDIT-Workflow von der Charter-Vorbedingung über harte
  und weiche Prüfungen bis zu Berichtsformat und Eskalation bei Fail.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:fc0a8c90bb6ba66184c844906af9b19835383e04834348b370ba589d67e49379
---

# Audit-Workflow im Detail

Audit-Modus des `bruno-branding`-Skills. Pflicht-Lektuere wenn audit gewaehlt wurde.

**Audit-Scope:** Bestehende `brand-[user-tag].yaml` gegen die Hard-Tests und die Sprachraum-Klasse pruefen, optional gegen Live-Plattform-Signale spiegeln, Entwicklungs-Backlog produzieren.

**Audit ist deskriptiv.** Befund und Backlog. Korrektur am `brand-[user-tag].yaml` geschieht durch User-Edit oder eine erneute generate-Iteration — nicht im Audit-Output.

---

## Audit-Inputs

### Pflicht
- **User-Tag** — z.B. `mmuster`
- **Bestehende Brand-Wording** — `skills/brand-voice-[user-tag]/assets/brand-[user-tag].yaml`
- **POSITIONING-[user-tag].md** im Workspace — Käuferlinse (Owner profil); POSITIONING-Hard-Tests prüfen diesen File

### Optional
- **LinkedIn-Daten** — Live-URL, Profil-PDF, Datenexport-ZIP fuer den Live-Spiegel
- **PROFIL-[user-tag].md** und **PERSONA-[user-tag].md** — fuer Cross-Konsistenz-Pruefung
- **Dach-Brand-Skill** (`brand-voice-<dach>`) — falls eine Dach-Brand deklariert ist, fuer den Dach-Brand-Compliance-Check

---

## Audit-Workflow (7 Schritte)

### Schritt 1 — Input-Inventar

- User-Tag bestaetigen
- Pfad zu `brand-[user-tag].yaml` validieren
- LinkedIn-Daten und PROFIL/PERSONA-Existenz pruefen
- Dach-Brand-Deklaration pruefen (`brand-[user-tag].yaml#umbrella_brand`, falls vorhanden)

### Schritt 2 — Hard-Tests pro Baustein

Aus [ref_hard-tests](ref_hard-tests.md), alle Pflicht-Tests laufen lassen:

- **Schema-Check** — Feld vorhanden, korrekter Typ
- **Length-Check** — Wort- oder Zeichen-Zaehler
- **Count-Check** — Anzahl Listen-Eintraege
- **Regex-Check** — Anti-Marker-Listen (Buzzwords, Floskeln, Selbst-Etiketten)
- **LLM-Judge** — semantische Eigenschaft (Edge in Tagline, named buyer, distinkter Approach)
- **Human-Flag** — Tests die menschlichen Review brauchen (Visual-Disziplin-Beurteilung, Bühnenformat-Authentizität)

Pro Test: PASS / FAIL / WARN. Bei FAIL: konkrete Fehlerursache (fehlendes Feld, zu generisch, Anti-Marker im Text).

### Schritt 3 — Sprachraum-Check

Aus [ref_sprachraum](ref_sprachraum.md). Drei Tests pro Anker-Wort, pro Tagline-Eintrag, pro Messaging-Anker:

1. **Verb-Test** — passt das implizite Verb in die Verb-Liste der Klasse?
2. **Substantiv-Test** — Whitelist oder Blacklist?
3. **Metaphern-Test** — OK- oder Nicht-Metapher?

FAIL bei zwei oder drei Verstoessen pro Anker-Wort. FAIL bei einem oder mehr FAIL-Worten pro Triade.

Sprachraum-Klasse aus `brand-[user-tag].yaml#sprachraum.klasse` lesen, oder aus Positioning-WEN heuristisch ableiten (KMU-Indikatoren: "inhaber-/familiengefuehrt", "Mid-Market", "VR"; Konzern-Indikatoren: "Konzern", "5'000 MA", "Governance"; Startup-Indikatoren: "Founder", "VC", "Scaleup").

### Schritt 4 — Cross-Konsistenz mit PROFIL/PERSONA

Wenn PROFIL-[user-tag].md und PERSONA-[user-tag].md verfuegbar:

| Achse | Frage | FAIL-Indikator |
|---|---|---|
| **PROFIL.B5 ↔ brand.proof_anchors** | Sind die Brand-Proof-Anker durch CV-Beweise gedeckt? | brand-yaml listet "10 CEO-Mandate", PROFIL.B5 zeigt 3 |
| **PERSONA.C1 ↔ brand.positioning + tagline** | DISG-Stimmigkeit? | brand-Stimme widerspricht dokumentierter PERSONA-Direktheit |
| **PROFIL.B6 ↔ brand.platform_rules** | Plattform-Kongruenz? | brand-yaml definiert LinkedIn-Newsletter-Regeln, PROFIL.B6 zeigt keine Newsletter-Strategie |
| **PERSONA.C3 ↔ brand.positioning.wen** | Hobby-Anker passen zur Zielgruppe? | PERSONA-Trailrunning als Anker fuer Startup-Zielgruppe — Mismatch |

Pro Achse PASS / FAIL plus Befund.

### Schritt 5 — Live-Spiegel (LinkedIn-Daten erforderlich)

Bei verfuegbaren LinkedIn-Daten:

#### 5a — LinkedIn-Signal-Extraktion

| Signal | Quelle | Brand-Master-Vergleich |
|---|---|---|
| Banner-Slogan | Profil-PDF, visuell extrahiert via `pdfimages` (Banner-Bild ca. 1400x349 px) | gegen `brand-[user-tag].yaml#anker_worte.plattform_linie` |
| Headline-Anker-Triade | Headline-Text (Schluss-Segment) | gegen `brand-[user-tag].yaml#anker_worte.plattform_linie` |
| About-Tagline und About-Schluss-Triade | About-Text (Anfang und Schluss) | gegen `brand-[user-tag].yaml#tagline_library` und `#anker_worte` |
| Position-Beschreibung-Schluss | Hauptposition-Text (Schluss) | gegen `brand-[user-tag].yaml#anker_worte` |
| Featured-Bildunterschriften | Featured-Section | gegen `brand-[user-tag].yaml#tagline_library` |
| Visual-Marker (Profilbild, Banner) | Profil-PDF, visuelle Bewertung | gegen `brand-[user-tag].yaml#visual_identity` |

Pflicht-Vorlauf bei LinkedIn-Export: visuelle Bildanalyse Pflicht-Schritt — mit `pdfimages` Banner-Bild extrahieren, Slogan textlich erfassen.

#### 5b — Gap Live vs. Master

Divergierende Anker-Triaden zwischen Live-Plattform und Brand-Master (`brand-[user-tag].yaml#anker_worte`) als FAIL-Befund mit Empfehlung getrennt nach Domain:

- **User-Plattform-Aktion** — Live-Triaden auf Master anpassen (LinkedIn-Edit)
- **brand-voice-[user-tag]-Pflege** — Master ggf. neu bewerten (z.B. wenn Live-Variante objektiv staerker), Master-Update via brand-voice-[user-tag]/assets/brand-[user-tag].yaml editieren
- **profil-Render** — nach Brand-Pflege neue Bio-Render produzieren

### Schritt 6 — Dach-Brand-Compliance (falls eine Dach-Brand deklariert ist)

Wenn eine Dach-Brand deklariert und live ist (`brand-[user-tag].yaml#umbrella_brand.status = active`):

- `brand-<dach>.yaml#rahmen.anti_liste_global` gegen brand-[user-tag].yaml-Wording pruefen — globale Verbots-Liste darf nicht unterboten werden (Anti-Wording-Union)
- `brand-<dach>.yaml#rahmen.kaeufer_linse_pflicht` — Positioning muss Outside-In sein, nicht Anbieter-Selbstbeschreibung
- `brand-<dach>.yaml#rahmen.polaritaeten_toleranz` — Polaritaeten in PERSONA.C1 muessen vom Rahmen toleriert werden (typischerweise true)

Bei FAIL: Dach-Brand-Compliance ist nicht-verhandelbarer Pflicht-Test, sobald eine Dach-Brand deklariert ist.

### Schritt 7 — Backlog-Produktion

Aus allen FAIL-Befunden Entwicklungs-Backlog mit Priorisierung:

#### Priorisierungs-Logik

| Priorisierung | Kriterium |
|---|---|
| **30 Tage** | Pflicht-Test-FAILs, die mit moderatem Editier-Aufwand behebbar sind (onlyness_statement formulieren, Tagline-Vorschlag, Anti-Liste-Verfeinerung) |
| **90 Tage** | Pflicht-Test-FAILs, die Substanz-Aufbau brauchen (Proof-Stack strukturieren, Wording-Inventory aufbauen, Thought-Leadership-Format definieren) |
| **365 Tage** | Langfristige Ausbau-Bausteine (z.B. eigener Visual-Stack, eigenes Bühnenformat) |
| **dauerhaft** | Quartals-Review der Brand-Konsistenz |

#### Bridge zu Aktion

Pro Backlog-Item klar machen, wer aktioniert:

- **User-Aktion direkt** — Plattform-Edits (LinkedIn-Korrekturen), Buchungs-Entscheidungen
- **brand-voice-[user-tag]-Pflege** — brand-[user-tag].yaml editieren mit FAIL-Liste
- **profil-Render** — nach Brand-Pflege neue Bio-Render-Iteration
- **content-plan** — Plattform-Aktivitaet planen (Frequenz, Pillars)

---

## Audit-Output-Konvention

Output-File: `brand-audit-[user-tag]-[YYYY-MM-DD].md` im Workspace.

Struktur:

```markdown
# Brand-Audit — [User-Tag], [YYYY-MM-DD]

## Inputs
- User-Tag: [tag]
- Brand-File: skills/brand-voice-[tag]/assets/brand-[tag].yaml
- LinkedIn-Daten: ja/nein
- PROFIL/PERSONA verfuegbar: ja/nein
- Dach-Brand deklariert: ja/nein

## Hard-Test-Resultate
Pflicht-Tests (siehe [ref_hard-tests](ref_hard-tests.md)):
- POSITIONING-001: PASS / FAIL — Befund
- PROOF-001: ...
- TAGLINE-001: ...
- WORDING-001: ...
- ANTILIST-001: ...
- VISUAL-001: ...
- PLATFORM-001: ...

Optional-Tests (WARN):
- THOUGHT-001: ...

## Sprachraum-Check
Klasse: [KMU-Bestand / Konzern / Startup / Custom]
Anker-Worte plattform_linie: PASS / FAIL
Anker-Worte buehne_linie: PASS / FAIL
Tagline-Library: pro Eintrag PASS / FAIL
Messaging-Anchors: aggregiert PASS / FAIL

## Cross-Konsistenz (PROFIL+PERSONA, falls verfuegbar)
- PROFIL.B5 ↔ brand.proof_anchors: PASS / FAIL
- PERSONA.C1 ↔ brand.positioning+tagline (DISG): PASS / FAIL
- PROFIL.B6 ↔ brand.platform_rules: PASS / FAIL
- PERSONA.C3 ↔ brand.positioning.wen: PASS / FAIL

## Live-Spiegel (falls LinkedIn-Daten)
- Banner-Anker vs. Master: PASS / FAIL
- Headline-Anker vs. Master: PASS / FAIL
- About-Tagline vs. Library: PASS / FAIL
- Position-Schluss vs. Master: PASS / FAIL
- Visual-Marker vs. brand.visual_identity: PASS / FAIL / human-Bewertung

## Dach-Brand-Compliance (falls Dach-Brand deklariert)
- anti_liste_global: PASS / FAIL
- kaeufer_linse_pflicht: PASS / FAIL
- polaritaeten_toleranz: PASS

## Entwicklungs-Backlog
### 30 Tage
1. [Item mit FAIL-Test-Verweis und Aktion-Domain]
2. ...

### 90 Tage
3. ...

### 365 Tage
4. ...

## Bridge zu Aktion (Domain-Trennung)
- User-Plattform-Aktion: [Liste]
- brand-voice-[tag]-Pflege: [Liste]
- profil-Render: [Liste]
- content-plan: [Liste]
```

---

## Anti-Patterns im Audit

- **Audit als Korrektur** — Audit soll Befund und Backlog liefern, nicht selbst Brand-yaml editieren. Korrektur ist Folge-Aktion.
- **Nettigkeits-Bewertung** — "Fast bestanden" gibt es bei Hard-Tests nicht. PASS oder FAIL.
- **Domain-Verstoss** — Brand-Pflege ist brand-voice-[user-tag]-Domain, profil ist CV/PERSONA-Domain, content-plan ist Plattform-Aktivitaet-Domain. Audit liefert getrennte Bridge-Listen pro Domain.
- **Audit ohne LinkedIn-Vorlauf** — Wenn LinkedIn-Daten verfuegbar sind aber nicht ausgewertet werden, bleibt die Live-vs-Master-Diskrepanz verborgen. Pflicht: Bildanalyse via `pdfimages` und Inventarisierung aller Anker-Orte.
- **Cross-Konsistenz uebergehen** — PROFIL+PERSONA verfuegbar aber nicht gespiegelt produziert isolierte Brand-Bewertung.
