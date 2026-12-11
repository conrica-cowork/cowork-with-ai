---
description: 'Die zwei Contracts in profil-Owner-Verantwortung — POSITIONING und PROFIL:
  Zweck, Schema, Consumers, Invarianten; dazu der durch den personality-profile-Skill
  komponierte PERSONALITY-PROFILE-Contract.'
lifecycle: o1:new
locale: de-CH
name: ref_contracts
version: 0.1.0
id: 20260924-191443781-D3dGTeXCerwKr
derives_from: []
content_digest: sha256:6d269529545f28112d687d96f25c4ae33d4d8e3548041adc16db8d0dcb704f3e
---

# Die profil-Contracts

`profil` ist **Owner** von zwei Contracts: POSITIONING und PROFIL (CV). Ein
Contract ist ein erstklassiges Objekt — ein benanntes Schema mit einem Owner und
deklarierten Consumers. Er ist getrennt von seinem **Binding** (wo er physisch
liegt) und seiner **Instanz** (die Daten einer Person). Heute ist jeder Contract
an eine Workspace-Datei `{{CONTRACT}}-{{USER}}.md` gebunden — diese Datei ist
Binding plus Instanz, **nicht der Contract**. Wechselt das Binding (Datei →
Datenbank → MCP-Resource), bleibt der Contract unverändert.

**Persönlichkeits-Profil-Contract:** Owner ist das `perla-personality`-Atom;
Schema, Gate und Methodologie leben dort (BoK + `references/`). `profil` komponiert
das `perla-personality`-Atom — Schreiben und Lesen läuft durch dessen Gate.
`profil` ist nicht Owner.

**Owner-Regel.** Wer welchen Contract schreiben darf, steht einmal, in
Invariante 1 und 2 von [ref_pflicht-invarianten](ref_pflicht-invarianten.md).

---

## Contract: POSITIONING

**Zweck.** Die Käuferlinse — wie die Person für ihren Käufer positioniert ist.

**Owner.** `profil`. **Consumers.** `viktor-voice` (Substanz beim Render),
`edith-editorial` (WEN-Match, Belege), `maria-marketing` (Persona-Match).

**Schema.** Sieben Felder plus `anti_targets`, Pflicht-Reihenfolge:

| Feld | Definition |
|---|---|
| WER | Rolle / Funktion / Identität im Geschäfts-Kontext |
| WEN | Zielgruppe als **Rolle** (nicht Marktsegment) |
| WEN-Sprachraum-Klasse | KMU-Bestand / Konzern / Startup / Custom |
| WAS | Käufer-Pain als Beobachtung (nicht Frage-Hook) |
| WIE | Methode als **Wirkung** beschrieben (nicht Provenance) |
| WOFUER | Outcome-Bild aus Käufer-Sicht |
| WOW | Differenzierung als Käufer-Wert |
| Anker-Worte | 2-3 Kondensat-Worte, getrennt nach Plattform-Linie und Bühnen-Linie |
| anti_targets | INTERN — nicht bediente Auftrags-Typen und Themen |

**Invarianten.**

- Jedes Feld ist Outside-In statt Inside-Out formuliert; die FAIL/PASS-Tabelle
  und die Gate-Logik stehen in [ref_outside-in-gate](ref_outside-in-gate.md)
  (Invariante 3).
- `anti_targets` ist intern (Invariante 4, [ref_pflicht-invarianten](ref_pflicht-invarianten.md)).
- Brand-Wording (Tagline, Edge-Metaphern, Plattform-Regeln, Anti-Wording) gehört
  **nicht** in diesen Contract — das ist `brand_definition` (Owner:
  `bruno-branding`). Der Anker-Worte-**Master-Text** liegt hier; die
  **Render-Logik** pro Touchpoint liegt in `brand_definition`.

**Binding heute.** Workspace-Datei `POSITIONING-{{USER}}.md`.

---

## Contract: PROFIL

**Zweck.** CV-Substanz — belegbare Werdegang-Fakten.

**Owner.** `profil`. **Consumers.** `viktor-voice` (Beleg-Substanz beim Render),
`edith-editorial` (CV-Belege).

**Schema.** Sieben Sub-Sektionen, Pflicht-Reihenfolge B1 → B7:

| Sektion | Inhalt |
|---|---|
| B1 Identität | Name, Pronomen, Jahrgang, Wohnort, Sprachen, Heimatort |
| B2 Werdegang | berufliche Stationen in Phasen — Funktion, Firma, Kontext, Verantwortung, Wirkung |
| B3 Werke | Bücher, Fachartikel, Patente, Forschung / Methode |
| B4 Lehre | Lehrtätigkeit, Vorträge, Kurse, Zertifikate und Zertifizierungen (gehaltene Qualifikationen) |
| B5 Werke-Detail & Beweis-Anker | Top-Werke mit Wirkung; Communities; Kunden auf Bereichsebene |
| B6 Vehikel & Plattformen | Firma, Team-Setup, Mandate-Modell, Plattformen-Karte, Aspiration |
| B7 Aussensicht | Validierung durch Dritte — Arbeitszeugnisse, Empfehlungen/Referenzen, Testimonials, Auszeichnungen. Was andere über die Person sagen und ihr zuerkennen. |

**Invarianten.**

- Listen-basiert, **voice-frei** — kein Erzählstrom, kein Marketing-Ton.
  Marketing-Voice wird beim Intake neutralisiert.
- B2 chronologisch in Phasen mit Wirkungsbeschreibung — nicht jeder
  Zertifikats-Eintrag einzeln.
- B5 ist gewichtete Liste — höchstes Vertrauenssignal zuerst.
- B7 ist fremd-attribuiert — jeder Eintrag trägt Quelle und Datum. Testimonial-
  Wording bleibt Beleg, wird nicht zu Voice-Substanz.

**Binding heute.** Workspace-Datei `PROFIL-{{USER}}.md`.

---

## Contract: PERSONALITY-PROFILE (extern, komponiert)

**Owner.** Das `perla-personality`-Atom. Nicht
profil. Schema, Gate, Methodologie und Anti-Patterns leben im Owner-Atom
(BoK + `references/`).

**Komposition durch profil.** `profil` komponiert den `perla-personality`-Skill.
Sowohl `intake` als auch `pflege` schreiben durch das Gate des Owner-Skills —
nie direkt in die Instanz-Datei. `master-diagnose`, `profiltext` und
`plattform-audit` lesen die Instanz read-only über die Consumer-Schnittstelle
des Owner-Skills.

**Co-Owner-Skills.** `vivian-vision` und (perspektivisch) `bruno-branding`
komponieren denselben Owner-Skill. Sämtliche Schreibvorgänge laufen durch
dasselbe Gate, daher gibt es genau eine Instanz pro Subject (`personality-profile_{{SUBJECT}}.md`).

**Substanz-Querverweis.** Substanz, Schema-Felder (inkl. DISG-/Farbschema-Anschluss
für den DISG-Farbton) und Anti-Patterns: Methodologie des
`perla-personality`-Atoms (BoK + `references/`).

---

## Cross-Contract-Konsistenz

Die zwei profil-eigenen Contracts (POSITIONING, PROFIL) plus die extern
komponierten Contracts PERSONALITY-PROFILE (Owner: `perla-personality`-Skill)
und `brand_definition` (Owner: `bruno-branding`, read-only aus
profil-Sicht) müssen zueinander konsistent sein — tragen die CV-Fakten das
Positionierungs-Versprechen, passen die Persönlichkeits-Polaritäten zur
Brand-Differenzierung, decken die Beweise die Anker-Worte. Die
Konsistenz-Achsen prüft der `master-diagnose`-Modus; Detail in
[ref_master-diagnose](ref_master-diagnose.md). Für PERSONALITY-PROFILE-spezifische Konsistenz-Achsen siehe
zusätzlich die Methodologie des `perla-personality`-Atoms (BoK + `references/`).
