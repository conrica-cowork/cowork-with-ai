---
name: ref_generation
conrica_dev_id: 20260715-115050053-6LeubSXZZVSfs
description: Synthese-Heuristiken für GENERATE — wie Interview-Antworten zu Brand-
  und Voice-Regeln werden, wie die Charter aufgebaut ist und welche Qualitätssicherung
  gilt.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:664d7cd8b1728fe80801703304bed56d79d9b46237dbacdbdbfff0735a3a11da
---

# Generation — Skill-Generierung aus Interview-Antworten

Aus Interview-Antworten ([ref_interview](ref_interview.md)) einen vollstaendigen `brand-voice-{{USER_TAG}}`-Skill plus POSITIONING-`{{USER_TAG}}`.md im Workspace erzeugen.

Pflicht-Gate vor Erzeugung: alle Pflicht-Hard-Tests (siehe [ref_hard-tests](ref_hard-tests.md)) bestehen.

---

## Output-Struktur

Am Ende des Generate-Modus:

```
Workspace (profil-Owner):
└── POSITIONING-{{USER_TAG}}.md          # Kaeuferlinse + anti_targets

Repo (brand-voice-{{USER_TAG}}-Owner):
└── skills/brand-voice-{{USER_TAG}}/
    ├── SKILL.md                       # Voice-Regeln + Brand-Render-Logik
    ├── assets/
    │   └── brand-{{USER_TAG}}.yaml      # Wording-Inventar + Plattform-Regeln + Visual + Anti-Wording
    └── references/
        ├── VISUAL.md                  # Boilerplate aus Generator-Asset
        ├── PRESENCE.md                # Boilerplate
        └── KONSISTENZ.md              # Boilerplate

Workspace (Audit-Trail):
└── brand-interview-{{USER_TAG}}-<YYYY-MM-DD>.md
```

PROFIL-`{{USER_TAG}}`.md und PERSONA-`{{USER_TAG}}`.md werden durch `profil` (intake-Modus) erzeugt — nicht vom Generator. Falls noch nicht vorhanden, Generator schlaegt vor, profil parallel zu triggern.

---

## Mapping Interview-Antwort → Ziel-File

| Brand-Sektion | Felder | Ziel |
|---|---|---|
| B1 Onlyness-Positionierung | WER, WEN (plus Sprachraum-Klasse), WAS, WIE, WOFUER, WOW, anti_targets | `POSITIONING-{{USER_TAG}}.md` |
| B2 Anker-Worte | Plattform-Linie Text, Buehnen-Linie Text | `POSITIONING-{{USER_TAG}}.md#Anker-Worte` |
| B3 Tagline und Edge | tagline_library mit Varianten, edge_metaphors, method_brand (optional) | `brand-{{USER_TAG}}.yaml` |
| B4 Messaging-Anker und Punkt-Stil | messaging_anchors, punkt_stil | `brand-{{USER_TAG}}.yaml` |
| Voice-Fingerprint (derived) | voice_fingerprint (Verdichtung der Voice-Sektionen V1-V7 auf 5 Stilmerkmale + 5 Verbote, NUR Korrespondenz-Schicht, ohne LinkedIn-Post-Regeln) | `brand-{{USER_TAG}}.yaml#voice_fingerprint` |
| B5 Visual-Disziplin | visual_identity (eigener Visual-Stack, falls vorhanden — sonst Dach-Brand-Standard, falls deklariert, oder als offen markiert) | `brand-{{USER_TAG}}.yaml#visual` |
| B6 Plattform-Regeln | linkedin, web, vortrag_buehne, mail | `brand-{{USER_TAG}}.yaml#plattform_regeln` |
| B7 Anti-Liste — anti_targets | Auftrags-Typen, Themen | `POSITIONING-{{USER_TAG}}.md#anti_targets` |
| B7 Anti-Liste — anti_wording | vokabular_verboten, ki_spuren_sprache, anker_worte_nicht_extern | `brand-{{USER_TAG}}.yaml#anti_wording` |
| B8 Thought Leadership | formats mit cadence und proof_of_use | `brand-{{USER_TAG}}.yaml#thought_leadership` |
| V1-V7 Voice-Sektionen | Stimme, Satzbau, Verboten, Erlaubt, Struktur-Vorlieben, Hard-Nos | `brand-voice-{{USER_TAG}}/SKILL.md` (Voice-Kernregeln) plus `references/VOICE-PROFILE.md` (vollstaendig) |
| Kanal-Erfassung | Email, Chat, LinkedIn-Chat Templates plus Korrespondenz-Subtypen relational / transactional / sensitive | `brand-voice-{{USER_TAG}}/SKILL.md` (Kanal-Templates-Sektion) plus `references/VOICE-PROFILE.md` (Beispiele) |

---

## SKILL.md Skelett (fuer `brand-voice-{{USER_TAG}}`)

````markdown
---
name: brand-voice-{{USER_TAG}}
description: 'Texte und Brand-Touchpoints in [NAME]s Voice und Brand verfassen oder ueberarbeiten. Verwende bei LinkedIn-Posts, Mails, Chat, About-Bios, Speaker-Bios, Tagline-Auswahl, Messaging-Anker, Plattform-Constraints, Brand-Wording-Pruefung. Voice-Regeln und Kanal-Templates fuer Email/Chat/LinkedIn-Chat im SKILL.md. Brand-Wording-Daten (Tagline-Bibliothek, Edge-Metaphern, Plattform-Regeln, Visual, Anti-Wording) in assets/brand-[USER].yaml. Positioning-Substanz in POSITIONING-[USER].md im Workspace (Owner profil) — wird read-only konsumiert.'
locale: de-CH        # de-CH | de-DE | de-AT | en-GB | en-US je nach Sprachraum
version: 0.0.0
conrica_dev_id: <YYYYMMDD-HHMMSSnnn-base58>
---

# brand-voice-{{USER_TAG}}

[1-2 Saetze ueber den User-Stil aus Voice-Sektion 4 plus 1 Satz aus B1 ueber den Brand-Charakter]

```yaml
content_type: router
name: brand-voice-{{USER_TAG}}
skill_type: output
trigger: ["Text in meiner Voice verfassen", "Post ueberarbeiten", "Brand-Wording pruefen", "Tagline-Auswahl"]
```

---

## Inputs / Outputs / Schnittstellen
[Tabellen aus Boilerplate, mit Substanz-Quellen POSITIONING + PROFIL + PERSONA]

---

## Voice-Schichten

Aufrufende Skills steuern die Schicht von aussen. brand-voice-{{USER_TAG}} ist Voice-Provider, nicht Artefakt-Orchestrator.

| Schicht | Verwendet von | Dosis | Inhalt |
|---|---|---:|---|
| `public-voice` | `edith-editorial` fuer LinkedIn, Newsletter, Essays, Thought Leadership | hoch | volle Voice-Kernregeln plus Brand-Render-Logik |
| `profile-bio` | `profil` fuer About, Speaker-Bio, Kurzprofil | mittel | Sprecherwissen, Glaubwuerdigkeit, Positionierung; wenig Sprachfaerbung |
| `concept-voice` | Fachskills fuer Konzepte, Angebote, Fachtexte | niedrig-mittel | Denkstruktur, Begriffsdisziplin, Klarheit; keine Hooks |
| `correspondence` | Korrespondenz-Skills fuer Email, Chat, DM | niedrig bis minimal | relational / transactional / sensitive als Subtypen |
| `neutral` | interne Notizen, reine Sachtexte | aus | keine Voice, nur Sprachkonvention |

**Stimme** — [3-5 Punkte aus Voice-Sektion 4; bei `public-voice` voll, bei anderen Schichten dosiert]
**Satzbau** — [3-5 Punkte aus Voice-Sektion 2; bei `correspondence.transactional` stark reduzieren]
**Verboten** — [Hard Nos aus V6 + Aesthetic Crimes aus V3; immer aktiv]
**Erlaubt / Signature** — [Signature-Elemente aus V2 + V5; nur wenn Schicht es erlaubt]

---

## Brand-Render-Logik

Daten in `assets/brand-{{USER_TAG}}.yaml`. Beim Render:
- Tagline-Wahl: Kontext bestimmt die Tagline (siehe brand-yaml#tagline_library.verwendung)
- Anker-Worte: Master-Text in `POSITIONING-{{USER_TAG}}.md#Anker-Worte`, Render-Logik in brand-yaml#anker_worte.verwendung
- Edge-Metaphern und Messaging-Anker situativ
- Punkt-Stil als Calm-Bold-Anker
- Plattform-Regeln als Hard Constraints
- Anti-Wording-Filter beim Render-Pass

---

## Render-Sequenz (bei Publikationstexten)

1. Voice-Pass (Stimme, Satzbau, Verbote, Erlaubt)
2. Brand-Pass (Tagline-Wahl, Anker, Metapher, Punkt-Stil, Plattform-Regeln, Anti-Wording)
3. Anti-AI-Pass (`anti-ai`-Skill als finaler Filter)

---

## Kanal-Templates (correspondence)

Kanal-Templates gelten nur innerhalb der Voice-Schicht `correspondence`. Der Subtyp wird vom aufrufenden Skill gesetzt:

- `relational` — normale 1:1-Kommunikation mit niedriger Voice-Dosis.
- `transactional` — Rechnung, Termin, Versand, Reminder, Admin; minimaler Stil, keine Brand-Anker, keine Metaphern, keine Positionierung, keine Pointierung.
- `sensitive` — Absage, Kritik, Konflikt, Eskalation; kontrolliert, klar, nicht pointiert.

### Email
**Eroeffnung:** [Pattern aus B+K-Interview]
**Mitte:** [Gliederungs-Patterns]
**Schluss:** [Schluss-Formeln, Verbindlichkeitsstufen]
**Anti-Pattern:** [was nie]

### Chat
[analog]

### LinkedIn-Chat
[analog]

---

## View-Modus, Feedback-Modus, Gold-Standards, Anti-Patterns
[aus Boilerplate, an User angepasst]

## Referenzen
| Datei | Inhalt |
|---|---|
| `assets/brand-{{USER_TAG}}.yaml` | Brand-Wording-Daten |
| `references/VOICE-PROFILE.md` | Vollstaendiges Voice-Profil aus Interview |
| `references/VISUAL.md` | Visuelle Identitaet (Boilerplate, User-spezifisch zu pflegen) |
| `references/PRESENCE.md` | Personal Auftritt (Boilerplate) |
| `references/KONSISTENZ.md` | Konsistenz-Spiegel und Pflege-Logik |
| `POSITIONING-{{USER_TAG}}.md` (Workspace) | Substanz: Kaeuferlinse, Anker-Master, anti_targets |
| `PROFIL-{{USER_TAG}}.md` (Workspace) | Substanz: CV (B1-B6) |
| `PERSONA-{{USER_TAG}}.md` (Workspace) | Substanz: Persoenlichkeit (C1-C3) |
````

---

## Destillations-Heuristiken

{{HEURISTICS}}
  <heuristic name="hard-rules">
    Aussagen mit «nie», «niemals», «auf keinen Fall», «hasse», «Tabu» → Hard Rule. Im Skill als «Verboten» listen (Voice) oder in anti_wording/anti_targets (Brand).
  </heuristic>
  <heuristic name="strong-tendency">
    Aussagen wie «meistens», «in der Regel», «mein Stil ist» → Strong Tendency. Im SKILL.md als Kern-Regel mit Frequenzhinweis (70-80%).
  </heuristic>
  <heuristic name="light-preference">
    Aussagen wie «manchmal», «mag ich», «kann sein» → Light Preference. In references/VOICE-PROFILE.md erwaehnen, im SKILL.md weglassen.
  </heuristic>
  <heuristic name="signal-words">
    Woerter, die der User in mehreren Antworten verwendet → Signal-Vokabular. In brand-yaml#wording_inventory.signature_phrases listen (sofern strukturiertes Inventar gewuenscht).
  </heuristic>
  <heuristic name="contradictions">
    Wenn Antworten sich widersprechen → nicht aufloesen, sondern als Ambivalenz dokumentieren. Widersprueche machen Stimme aus. Kann auch Polaritaeten in PERSONA.C1 spiegeln.
  </heuristic>
  <heuristic name="examples-trump-rules">
    Konkrete Beispiele aus den Antworten sind wertvoller als abstrakte Regeln. In references/VOICE-PROFILE.md aufnehmen, im SKILL.md referenzieren.
  </heuristic>
  <heuristic name="brand-vs-voice-trennung">
    Antworten zu WAS/WIE/WOFUER, Tagline, Anker, Plattform-Regeln → brand-yaml oder POSITIONING. Antworten zu Stimme, Satzbau, Mechanik → SKILL.md Voice-Kernregeln. Klare Sortierung im Destillations-Schritt, nicht im Skill mischen.
  </heuristic>
  <heuristic name="sprachraum-validierung">
    Anker-Worte und Tagline werden direkt gegen die gewaehlte Sprachraum-Klasse ([ref_sprachraum](ref_sprachraum.md)) gepruft. Bei FAIL: Korrektur-Vorschlag aus Whitelist.
  </heuristic>
</heuristics>

---

## Anti-Overfitting-Guidance (in jeden generierten Skill aufnehmen)

{{ANTI_OVERFITTING}}
  <principle name="spirit-over-letter">
    brand-voice-Skill ist ein Geschmacks-Profil, kein Mechanik-Checklisten. Lieber 3 Tendenzen natuerlich anwenden als 10 erzwingen.
  </principle>
  <principle name="frequency-bands">
    Klassifikation der Regeln in Hard Rule (nie verletzen) | Strong Tendency (70-80%) | Light Preference (nice to have).
  </principle>
  <principle name="context-adapts">
    Voice ist plattform-sensitiv. LinkedIn (laut), Mail (ruhig), Bericht (sachlich), Speaker-Bio (3rd Person, neutraler). Nicht ueberall maximal eingestellt.
  </principle>
  <principle name="correspondence-unifies-transactional">
    Transactional/Admin ist kein eigener Modus, sondern Subtyp von correspondence. Bei Rechnung, Termin, Versand, Reminder und Admin gilt minimale Voice-Dosis: keine Brand-Anker, keine Metaphern, keine Positionierung, keine Pointierung.
  </principle>
  <principle name="natural-variation">
    Echte Schreiber sind nicht perfekt konsistent. Variation zulassen, nicht jede Regel in jedem Text.
  </principle>
  <principle name="litmus-test">
    Vor finalem Output fragen: "Klingt das wie etwas, das {{VORNAME}} tatsaechlich schreiben wuerde — oder wie eine KI, die {{VORNAME}} imitiert?"
  </principle>
  <principle name="brand-vs-voice-disziplin">
    Brand-Regeln (Wording, Visual, Plattform) und Voice-Regeln (Stil) bleiben getrennt. Tagline-Bibliothek gehoert nicht in Voice-Kernregeln, Stimme-Regeln gehoeren nicht in brand-yaml.
  </principle>
</anti-overfitting>

---

## Gold-Standards

1. **Aus Beispielen ableiten.** Interview-Aussagen reichen nicht; echte Textbeispiele (Mails, Chats, alte Bios) sind staerker.
2. **Regeln konkret machen.** Jede Voice-Regel braucht beobachtbare Marker. Jede Brand-Regel braucht falsifizierbare Pruefung (siehe Hard-Tests).
3. **Kanalgrenzen halten.** 1:1-Kommunikation gehoert in Voice; Publishing-Patterns gehoeren in Fach-Skills (content-creation, profil).
4. **Keine Karikatur.** brand-voice verstaerkt Wiedererkennbarkeit, aber ueberdreht den Stil nicht.
5. **Sprachraum-Pflicht.** Anker und Tagline immer gegen die gewaehlte Klasse pruefen — Kaeufer-Mund-Test, nicht nur Hat-/Bekommt-Test.
6. **Hard-Test-Gate vor Auslieferung.** Bei FAIL: Iteration. Bei PASS: ausliefern mit Audit-Trail.

---

## Anti-Patterns

- **Allgemeine Adjektive als Voice-Profil ausgeben** ("klar, authentisch, professionell"). Generischer Bullshit, nicht User-spezifisch.
- **Nur Verbotslisten erzeugen, aber keine positiven Muster.** Brand-voice braucht Erlaubt-Liste plus Verbot-Liste.
- **LinkedIn-Post-Hooks oder About-Strukturen in den brand-voice-Skill schreiben.** Publishing-Patterns gehoeren in content-creation, brand-voice ist Voice plus Brand-Render-Logik.
- **Beispiele paraphrasieren und dabei die Eigenheiten verlieren.** Originalzitate aus dem Interview wenn moeglich woertlich uebernehmen.
- **Brand und Voice mischen.** SKILL.md hat Voice-Regeln und Brand-Render-Anweisungen; brand-yaml hat Brand-Daten. Klare Trennung Daten vs Instruktionen.
- **Sprachraum-Check ueberspringen.** Tagline und Anker MUESSEN gegen die Klasse gepruft werden.
- **Generate-Output ohne Hard-Test-Lauf ausliefern.** Bei FAIL ist das Produkt unter Goldstandard und sollte nicht published werden.

---

## Beispiel-Aufruf

User: «Ich brauche einen brand-voice-Skill fuer mich.»

Skill-Antwort:

> Lass uns deinen brand-voice-Skill aufbauen. Fuenf Pre-Fragen:
>
> 1. **User-Tag** — Social-Network-Handle (LinkedIn-Custom-URL oder GitHub), z.B. `mmuster`. Wird zum Skill-Namen `brand-voice-{{TAG}}`.
> 2. **Sprachvariante** — Schweizer Hochdeutsch (CH), Deutschland (DE) oder Oesterreich (AT)?
> 3. **Sprachraum-Klasse** — KMU-Bestand (Schweizer Mid-Market), Konzern (DACH-Gross), Startup (VC-Umfeld), Custom?
> 4. **Interview-Modus** — Voll (~120-180 Min, alle Sektionen) oder Express (~45 Min, 30 Kernfragen)?
> 5. **Material** — hast du LinkedIn-Export, CV, alte Bios, Interview-Transkript, PROFIL/PERSONA im Workspace? Bei reichhaltigem Material wird das Interview zur Hypothesen-Bestaetigung.
>
> Dann starten wir mit Brand-Sektion B1: Onlyness-Positionierung — wer du bist, wen du bedienst, wofuer.
