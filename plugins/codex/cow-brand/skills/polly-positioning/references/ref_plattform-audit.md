---
name: ref_plattform-audit
conrica_dev_id: 20260622-065103093-1Z1V2AceBCad3
description: Plattform-Audit-Modus — Plattform-Output (z. B. LinkedIn) Bereich für
  Bereich auf Skala 1-10 bewerten und gegen die Profil-Contracts spiegeln.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:d4b10e816758f1670b640324108d21d79bf31a1a211b2127b2c942ba1dafddb2
---

# profile — plattform-audit

Bewertet den aktuellen Plattform-Output (z. B. ein LinkedIn-Profil) Bereich für Bereich und spiegelt ihn gegen die drei profil-Contracts. Eine `master-diagnose` ist empfohlen; fehlt sie, wird sie zuerst vorgeschlagen. Output: `profil-audit-{{PLATTFORM}}-{{DATUM}}.md`. Inputs: `plattform`, `plattform_quellen` (Live-Profil, Datenexport, Posts der letzten 60 Tage), die drei Contracts.

## Vorgehen

1. Plattform identifizieren; Plattform-Quellen einlesen.
2. Bereiche-Inventar abarbeiten (LinkedIn: 8 Bereiche — Banner, Profilbild, Headline, About, Featured, Experience, Empfehlungen, Aktivitäten). Pro Bereich Note (1-10) + Befund + Hauptproblem (falls <7) + Verbesserungsvorschlag + strategischer Impuls.
3. **Konsistenz-Spiegel** — ist die `POSITIONING`-Substanz in Headline + About sichtbar? Tragen die Top-3-Beweise aus `PROFIL`.B5 in Featured/Experience? Stimmt die DISG-Färbung aus `PERSONALITY-PROFILE.disg_color` (read-only über den Owner-Skill) mit dem About-Stil? Ist die Hauptintention im Profil-Signal lesbar?
4. Plattform-Frequenz-Sollwerte abgleichen; Netzwerk-Daten auf die 9-Gruppen mappen.
5. **Bridge zu Aktion** — was neu schreiben (`profiltext`), was in `POSITIONING` schärfen (`pflege`), was im Brand-Wording schärfen (Delegation an `viktor-voice`), was direkt auf der Plattform korrigieren (User-Aktion).
6. Top-3-Hebel, 30/90/365; Output-Datei schreiben.
7. Optional: Radar-Chart der 8-Bereiche-Bewertung gemäss [plattform-audit-radar](../assets/ast_plattform-audit-radar.md) rendern.

## Akzeptanzkriterien

- Bereiche-Skala 1-10, jede Note mit Befund und Verbesserungsvorschlag.
- Konsistenz-Spiegel Contracts ↔ Plattform durchgeführt.
- Jede Empfehlung mit Domain-Zuordnung — profil-Pflege, Profiltext, Brand (Delegation) oder direkte Plattform-Aktion.

## Anti-Patterns

- Bewerten ohne Konsistenz-Spiegel — eine Plattform-Note ohne Contract-Bezug ist Aktionismus.
- Pauschal-Tipps ("posten Sie regelmässiger") statt konkreter, domainsortierter Hebel.
