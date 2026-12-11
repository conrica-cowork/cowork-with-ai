---
name: third-party-research-schnittstellen
date: 2026-06-05
content_digest: sha256:d48d301a1a8f6b23e7c6998764a915fb7c69f781b29e576f2f561b43418360d6
---

# third-party-research — Schnittstellen

Outgoing edges only. `sara-sales` listet, wen er konsumiert oder anstoesst — nicht, wer ihn aufruft (`spec_skill-dev`).

## Konsumierte Quellen

| Skill | Beziehung |
|---|---|
| `oskar-organiser` | Konventions-Owner von `FAKTEN.md` (Schema, Naming, Skelett) und der Account-/Mandats-Ordnerstruktur. `sara-sales` konsumiert das Schema fuer die Schreibrolle (Eigennamen-Verifikation) und verlangt die `<account>/recherche/personen|firmen|branchen/`-Ordner. |
| `tristan-transcript` | liefert sitzungs-spezifische Profilhypothesen-Vorschlaege als `INTERN-PROFILHYPOTHESEN-<datum>-<kontext>.md`. `sara-sales` merged sie in die akkumulierten Profile. `tristan-transcript` schreibt selbst nicht in `<account>/recherche/personen/`. |

## Nachgelagerte Skills

| Skill | Beziehung |
|---|---|
| (Quality-Review) | Pflicht-QS bei externer Verwendung von Profil-Inhalten (z.B. wenn Profil als Vorbereitung fuer Sales-Mail oder Angebots-Personalisierung verwendet wird) — Teil der laufenden Client-Engagement-QS, kein separates Gate/eigene Skill mehr. Sentiment- und Diskretions-Anteile werden vorher entfernt. |
| Connector (`storage_*`) | Pflichtweg fuer jeden Schreibvorgang in SharePoint/OneDrive: `storage_write` → `storage_confirm` (STOP-Gate). Kein direkter Graph-PUT. |

## Bewusste Nicht-Beziehungen

| Skill | Beziehung |
|---|---|
| `polly-positioning` | Trennung: `polly-positioning` ist Owner der eigenen Substanz (`POSITIONING-<user>.md`, `PROFIL-<user>.md`, `PERSONA-<user>.md`). `sara-sales` pflegt nur Aussen-Substanz (Kunden, Kontakte, Maerkte). |
| `brand-voice-<user>` | Owner von `brand-<user>.yaml`. Nicht von `sara-sales` beruehrt. |

## Schreibrolle in FAKTEN.md

`sara-sales` verifiziert Eigennamen aus der Kundenanfrage gegen die akkumulierten Recherche-Profile unter `<account>/recherche/personen|firmen/`. Setzt Status:

- `verifiziert`, wenn Person/Firma in Recherche-Profil mit eindeutigem Match vorhanden;
- `kollisionsgefahr` bei mehrdeutigen Treffern;
- `neu-vorgeschlagen`, wenn neu und Recherche noch ausstehend.

Schema und Status-Werte siehe `oskar-organiser` (FAKTEN.md — Schema). `oskar-organiser` ist Konventions-Owner; `sara-sales` konsumiert das Schema, dupliziert es nicht. Schreibvorgang laeuft mechanisch ueber die Connector-Storage-Tools (`storage_write` → `storage_confirm`). Narrative Profile bleiben in `<account>/recherche/`, in `FAKTEN.md` nur die strukturierten Kerndaten (Name, Organisation, Status).
