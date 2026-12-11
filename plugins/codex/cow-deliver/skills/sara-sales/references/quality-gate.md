---
name: third-party-research-quality-gate
date: 2026-06-05
content_digest: sha256:e04e9ec4ef62b7d81a9d41ef55ac018daa37fa08276fdb794486cfc5e64d2647
---

# third-party-research — Quality-Gate

Pflicht-Pruefungen vor Speichern eines Profil-Files. Pro Auslieferung als Checkliste durchgehen — FAIL traegt Korrektur-Vorschlag, kein blosses Verdikt (Input-Challenge gemäß `spec_skill-dev`).

## Pflicht-Tests

- [ ] **INTERN-Header gesetzt.** Profil-File traegt `# INTERN — Nicht fuer externe Weitergabe` als ersten Inhalt nach dem YAML-Header. FAIL → Header ergaenzen, vor Speichern erneut pruefen.
- [ ] **YAML-Header vollstaendig.** `name`, `status` (`aktiv` / `latent` / `passiv` / `abgekuehlt`), `letzter-update` (heutiges Datum), `account`. FAIL → fehlende Felder nachtragen.
- [ ] **Profilhypothesen mit Konfidenz und Beleg.** Jede Hypothese (Riemann-Thomann-Pol, ggf. DISC-Stil, Stresssignal, Beziehungs-Stand) traegt Konfidenz (niedrig/mittel/hoch) und mindestens einen konkreten Beleg (Sitzung + Zeitstempel oder Wortlaut). FAIL → Beleg ergaenzen oder Konfidenz reduzieren.
- [ ] **Begegnungs-Log aktualisiert.** Diese Person, Firma oder Branche hat einen neuen Eintrag im Begegnungs-Log mit Datum, Sub-Modus, Mandat/Anlass und Quelle. FAIL → Eintrag ergaenzen.
- [ ] **Konflikte sichtbar markiert.** Wo neue Hypothese der bestehenden widerspricht: Konflikt-Sektion gefuellt mit «Sitzung A vs. Sitzung B», Konfidenz-Wert «im Konflikt». FAIL → Konflikt-Sektion nachtragen, alte Hypothese nicht ueberschreiben.
- [ ] **FAKTEN-Vorschlaege getrennt von diskreten Beziehungsnotizen.** `FAKTEN.md` enthaelt nur Name, Organisation, Status — keine Sentiment- oder Diskretions-Inhalte. FAIL → diskrete Inhalte aus FAKTEN-Vorschlag entfernen, im Profil belassen.

## Bei externer Verwendung (Sales-Mail, Angebots-Personalisierung)

Zusaetzlich:

- [ ] Client-Engagement-QS durchgefuehrt (kein separates Gate mehr, laufende Praxis).
- [ ] Sentiment- und Diskretions-Anteile aus dem Auszug entfernt.
- [ ] Quellen-Verweis auf `<account>/recherche/personen/<vorname-nachname>.md` mitgegeben.

Erst nach Vollbestehen Confirm-vor-Write via `storage_confirm` (Connector-STOP-Gate).
