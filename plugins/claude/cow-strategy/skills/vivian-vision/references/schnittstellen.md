---
description: Schnittstellen vision — PERSONA-Fruehanstoss zu profil, Substanz-Hypothesen
  nach Phase 5 an profil und brand-voice-generator, Aussensicht konsumiert plattform-audit.
lifecycle: o1:new
name: schnittstellen
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260622-063442271-D61ZaBN3uA7C9
content_digest: sha256:cb9145c9ad96782c0ec70226cf3d16d8b38dba0404bd934c871b9aaa9cd0bde4
---

# Schnittstellen — vision

## PERSONA-Fruehanstoss (Phase 0 / fruehe Phasen)

Sobald vision Persoenlichkeits-Material aus Phase 0 (`profil-interview`)
oder den fruehen Phasen verarbeitet, **triggert vision profil's `pflege`-Modus**.
PERSONA wird gemeinsam entwickelt — inklusive C4 Persoenlichkeits-Farbschema,
COLOUR-SCHEME-Shape.

| Rolle | Detail |
|---|---|
| Owner | `profil` (alleiniger PERSONA-Owner) |
| Reader | `vivian-vision` (read-only) |
| Konsum | Farben in Renders (`vision-mandala`, `ikigai-four-circles`) |
| Co-Evolution | bei jeder PERSONA-Reifung prueft `pflege` die Farben mit, bis PERSONA `approved` einfriert |

## Substanz-Uebergabe nach Phase 5

Nach Phase 5 uebergibt vision optionale Substanz-Hypothesen an benachbarte
Skills:

| Ziel | Konsumiert | Form |
|---|---|---|
| `profil` (Modus `pflege`) | Werte-Konsolidierung | Update an `PERSONA` |
| `profil` (Modus `pflege`) | Positionierungs-Hypothese | Update an `POSITIONING` |
| `bruno-branding` | Anti-Wording | beim Uebernehmen voice-neutralisiert (profil-Contracts sind voice-frei) |

## Aussensicht konsumiert `plattform-audit`

Das `querschnitt`-Aussensicht-Werkzeug konsumiert einen `profil`-
`plattform-audit`-Output, falls vorhanden, statt selbst zu diagnostizieren.
So bleibt die Diagnose-Owner-Logik bei `profil`.

## Out-of-Scope (was vision nicht uebernimmt)

| Anliegen | Owner |
|---|---|
| PERSONA schreiben (vision liest nur) | `profil` |
| Voice-Patterns kuratieren | `bruno-branding` |
| Plattform-Audit produzieren | `profil` |
| Aufgaben, Meilensteine | `vorhabensteuerung` (geplant) |
