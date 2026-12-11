---
name: ref_audit
conrica_dev_id: 20260622-193214635-2JqYa4XXFPJWq
purpose: Auditiert einen bestehenden Namens-Kandidaten oder eine Marke; ruft hard-scrutiny
  intern mit Mini-Brief auf.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:a065c6e780c71683eddc884e287a072965320fd7caffa51b50322ee704cc83d2
---

# audit

Audit-Mode-Einstieg. Nimmt einen bestehenden Namens-Kandidaten (oder eine existierende Marke vor Rebranding) entgegen, erfasst ein **Mini-Brief** (Kurz-Kontext), und ruft `hard-scrutiny` direkt fuer den einen Kandidaten auf. Kein eigenes Quality-Gate — nutzt das Gate von `hard-scrutiny`.

**Abgrenzung zu `briefing`:** Audit verlangt **keinen vollstaendigen 12-Element-Brief**. Der Mini-Brief erfasst nur die Hard-Scrutiny-Pflicht-Kontexte: Kaeufer, Kategorie, Sprachraeume, Zielmaerkte.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `candidate_name` | ja | Der bestehende Namens-Kandidat oder die existierende Marke |
| `audit_context` | ja | Mini-Brief: Kaeufer-Persona (Rolle + Sprache), Kategorie, Sprachraeume, Zielmaerkte |
| `audit_reason` | optional | Anlass des Audits (Rebranding-Vorschlag, Expansion-Check, Verkaufs-Vorbereitung, ...) |

## Outputs

| Output | Inhalt |
|---|---|
| `naming-audit-[name]-[YYYY-MM-DD].md` | Hard-Scrutiny-Bericht fuer den Kandidaten mit 7 Test-Ergebnissen, Empfehlung, Action-Liste bei FAIL |

## Akzeptanzkriterien

- Mini-Brief vollstaendig erfasst (4 Pflicht-Felder).
- `hard-scrutiny`-Referenz mit dem Kandidat + Mini-Brief aufgerufen.
- Audit-Bericht enthaelt: Kandidaten-Kennung, Mini-Brief-Zusammenfassung, alle 7 Hard-Scrutiny-Test-Ergebnisse, Empfehlung (BEHALTEN / ANPASSEN / NEU-NAMING), Action-Liste bei FAIL.
- Bei `BEHALTEN`: Aktivierungs-Hinweise (Trademark-Full-Search-Stand, Domain-Stand, ...).
- Bei `ANPASSEN`: konkrete Anpassungs-Vorschlaege (Phonem-Variation, Sub-Element-Streichung, ...).
- Bei `NEU-NAMING`: Hinweis auf `end-to-end`-Modus des Skills.

## Vorgehen

### A — Mini-Brief erfassen

Vier Pflicht-Felder via AskUserQuestion:

1. **Kaeufer-Persona:** Rolle + Sprache + Kauf-Kontext (z. B. "Verwaltungsraete im DACH-Mittelstand, DE primaer, EN im internationalen Pitch")
2. **Kategorie:** in welcher Kategorie spielt die Marke / der Kandidat? (z. B. "Strategie-Beratung")
3. **Sprachraeume:** in welchen Sprachen lebt der Name? (z. B. "DE / EN")
4. **Zielmaerkte:** in welchen Maerkten ist der Name aktiv oder soll aktiv werden? (z. B. "Schweiz / DACH / EU-Englisch")

Optional: Audit-Reason (Rebranding-Vorschlag / Expansion-Check / Verkaufs-Vorbereitung / Pflicht-Periodik).

### B — `hard-scrutiny` aufrufen

Mit `candidate_name` und Mini-Brief als Input. Alle 7 Pflicht-Tests laufen (siehe `hard-scrutiny/MODULE.md`).

### C — Bericht konsolidieren

Bericht-Struktur (siehe `library/assets/naming/hard-scrutiny-report-template.md`, adaptiert fuer Single-Kandidat):

- Kandidaten-Kennung
- Mini-Brief-Zusammenfassung
- 7-Test-Ergebnisse mit PASS/FAIL/WATCH und Begruendung
- Empfehlung: BEHALTEN / ANPASSEN / NEU-NAMING
- Action-Liste

### D — Empfehlungs-Logik

- **BEHALTEN** wenn 7×PASS oder maximal 1 WATCH mit dokumentierter Akzeptanz-Begruendung.
- **ANPASSEN** wenn 1–2 FAIL mit erkennbarem Anpassungs-Pfad (z. B. Sub-Element-Streichung loest Bumper-Sticker-FAIL).
- **NEU-NAMING** wenn ≥ 3 FAIL oder strukturelles Problem (z. B. Confusion-Risk + 5-Year-Future beide FAIL).

### E — Confirm-vor-Write

Audit-Datei nach User-Bestaetigung schreiben.

## Anti-Patterns dieser Referenz

- Mini-Brief abkuerzen ("ist doch nur ein Audit, kein Naming"). Hard-Scrutiny braucht Mini-Brief-Kontext.
- BEHALTEN-Empfehlung trotz FAIL — Default-zur-Sicherheit.
- NEU-NAMING ohne Anpassungs-Pruefung — Anti-Pattern "Naming-Pass ohne Iteration", einfache Anpassung pruefen, bevor Neu-Naming empfohlen wird.
- Mini-Brief mit voller 12-Element-Erfassung ueberladen — Audit ist Kurz-Lauf, nicht End-to-End-Naming.
