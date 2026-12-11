---
description: Wann triggert vision — Muster, nicht Schluesselwoerter. Anti-Trigger
  (Out-of-Scope) und Abgrenzung zu spezialisierten Skills.
lifecycle: o1:new
name: aktivierung
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260622-063442265-6ACxyFiz9D26k
content_digest: sha256:4a4d147c9f517c684686ede08ab408542e0fc6501b04bf6de156d368ba6bcf69
---

# Aktivierung — vision

Ausloeser sind keine Schluesselwoerter, sondern **Muster**. Vier Trigger-Muster
qualifizieren den Skill:

| Muster | Indikator |
|---|---|
| Stuck-Aussage | "ich bin stuck", "einen Schritt zurueck machen", "mich besinnen" |
| Mehrere Lebensbereiche zugleich | Klarheit gleichzeitig fuer Beruf + Beziehung + Sinn + ... |
| Vision/Strategie traegt nicht mehr | "Vision schaerfen", "Strategie fuer mein Leben" |
| Lebensphasen-Schwelle | "naechste 10 Jahre", "Lebensphasen-Uebergang", "Sinn neu finden" |

## Anti-Trigger (Out-of-Scope)

Ein einzelnes operatives Problem triggert vision **nicht** — dann ein
spezialisierter Skill. Konkrete Out-of-Scope-Bereiche:

| Anliegen | Owner-Skill |
|---|---|
| Bio-/Marken-Texte rendern | `profil` |
| Aufgabenverwaltung, Meilensteine, Projektstatus | `vorhabensteuerung` (geplant) |
| Ablage- oder Plattform-Operationen | `ablage`, Connector-Storage-Tools (`storage_*`) |
| Reines Persoenlichkeits-Interview ohne Reflexions-Anlass | `profil` |

## Befund-Frage am Eingang

Vor Eintritt in Phase 1 explizit pruefen: "Ist das ein einzelnes operatives
Problem, das ein spezialisierter Skill abdeckt — oder ein mehrschichtiger
Reflexions-Anlass?" Bei Zweifel den User fragen, bevor der Phasen-Spine
gestartet wird.
