---
name: naming-output-konventionen
date: 2026-05-31
content_digest: sha256:958e819bb2206ed6ca15e12ac8b012482966cf0dcde40224ffb14ed9877ea443
---

# naming — Output-Konventionen

Alle Workspace-Files folgen einem einheitlichen Datums-Pattern und werden im selektierten Arbeitsordner abgelegt. Sechs Datei-Typen ueber die drei Modi:

| Datei | Modus | Inhalt |
|---|---|---|
| `naming-brief-[entity-slug]-[YYYY-MM-DD].md` | brief-only, end-to-end | 12-Element-Brief, Brief-Quality-Gate-Pass-Vermerk |
| `naming-candidates-[entity-slug]-[YYYY-MM-DD].md` | end-to-end | 300–1500 Kandidaten, je mit Typ-Tag und Technik-Tag |
| `naming-shortlist-[entity-slug]-[YYYY-MM-DD].md` | end-to-end | 10–20 Kandidaten mit Trademark-Status, Domain-Status, Sprach-Notiz |
| `naming-validation-[entity-slug]-[YYYY-MM-DD].md` | end-to-end | 3–5 Kandidaten mit Neumeier-7-Score und SMILE/SCRATCH-Matrix |
| `naming-recommendation-[entity-slug]-[YYYY-MM-DD].md` | end-to-end | 1–2 Finalisten mit Hard-Scrutiny-Bericht, Empfehlung, Aktivierungs-Hinweise |
| `naming-audit-[name]-[YYYY-MM-DD].md` | audit | Hard-Scrutiny-Bericht fuer bestehenden Kandidaten, Empfehlung BEHALTEN/ANPASSEN/NEU-NAMING, Action-Liste bei FAIL |

## Konventionen

- **`entity-slug`** ist lowercase kebab-case der Entitaet (z. B. `acme-consulting`, `kompass-app`).
- **Datum** im ISO-Format `YYYY-MM-DD` (z. B. `2026-05-25`).
- **Audit-Datei** verwendet den Namen statt entity-slug, da der zu pruefende Name selbst die Identitaet ist.
- **Templates** liegen in `library/assets/naming/` (`brief-template.md`, `shortlist-template.md`, `validation-matrix.md`, `hard-scrutiny-report-template.md`) und werden von Stage-2 als L3-Assets ausgeliefert.

## Confirm-vor-Write

Jede dieser Dateien wird erst nach User-Bestaetigung (Diff oder Vorschlag) geschrieben — siehe Pflicht-Invariante 9 in `INVARIANTEN.md`.
