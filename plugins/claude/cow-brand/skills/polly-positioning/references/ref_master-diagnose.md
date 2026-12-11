---
name: ref_master-diagnose
conrica_dev_id: 20260622-065103092-8WURvHzfqJsuH
description: Master-Diagnose-Modus — Substanz, Strategie und Sichtbarkeit kanal-agnostisch
  auf der Skala 1-10 diagnostizieren, mit Cross-Contract-Konsistenz und Top-3-Hebeln.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:942aedd87cfc6cee250a193dc78d21af88f9afedb6373740d6f85a67b102df0c
---

# profile — master-diagnose

Diagnostiziert das Profil kanal-agnostisch entlang dreier Achsen — **Substanz**, **Strategie**, **Sichtbarkeit** — und liefert `profil-diagnose-master-{{DATUM}}.md` mit priorisierten Hebeln. Inputs: die drei Contracts (`POSITIONING`, `PROFIL`, `PERSONALITY-PROFILE`) plus optional `brand_definition` (read-only).

## Skala 1-10

1-2 fehlend/schädlich · 3-4 schwach/generisch · 5-6 Standard/austauschbar · 7-8 gut · 9-10 exzellent/differenzierend. Note 5 ist Mittelmass — nicht "ok", sondern "austauschbar".

## 1 — Substanz

Vollständigkeit pro Contract (Pflege-Stand-Marker ⏺ ◐ ◯ ✕). Outside-In-Score `POSITIONING` (1-10 je Feld). Cross-Contract-Konsistenz, sechs Achsen: PROFIL ↔ POSITIONING-Beweis, PERSONALITY-PROFILE ↔ Brand-Charakter, PROFIL ↔ PERSONALITY-PROFILE-Kohärenz, PROFIL.B6 ↔ Brand-Plattform, PERSONALITY-PROFILE-Hobby-Anker ↔ POSITIONING.WEN, PROFIL.B5 ↔ Anker-Worte. DISG-Stimmigkeit (`PERSONALITY-PROFILE.disg_color` ↔ Positionierungs-Sprache). Brand-Qualität nicht selbst bewerten — Hard-Test-Befund von `bruno-branding` referenzieren (read-only-Befund, FAIL-Liste → Delegation an `viktor-voice`).

## 2 — Strategie

5-Intentionen-Match (Reputation / Kunden / Reichweite / Wissen / Netzwerk) — aktuelle vs. strategisch sinnvolle Intention; Anti-Pattern "alle 5 gleichzeitig". 4-Quadranten-Reifegrad (Ahnungslos / Aktionist / Stratege / Erfolgreich) über Strategie- und Energie-Achse. Strategie-Reifegrad 1-10.

## 3 — Sichtbarkeit

Energie-Reifegrad 1-10. 9-Netzwerkgruppen — pro Gruppe stark / vorhanden / Lücke. Content-Mix-Soll (Substanz 30-40%, Haltung 15-25%, Werk 10-20%, Netzwerk 15-25%, Persönlich 5-15%).

## 4 — Abschluss

Quadrant benennen, schonungslose 2-3-Satz-Diagnose. Top-3-Hebel. Empfehlungen 30 / 90 / 365 Tage, getrennt nach profil-Domain, Brand-Domain (Delegation an `viktor-voice`), Sichtbarkeits-Domain. Output-Datei schreiben.

## Anti-Patterns

- "Solides Profil mit Optimierungspotenzial" — Schwäche konkret benennen, Note vergeben.
- Diagnose ohne Schluss — Top-3-Hebel mit 30/90/365-Priorisierung ist Pflicht.
- Brand-Substanz selbst bewerten statt den Hard-Test-Befund zu referenzieren.
