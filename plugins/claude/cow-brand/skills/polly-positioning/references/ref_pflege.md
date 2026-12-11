---
name: ref_pflege
conrica_dev_id: 20260622-065103092-4V9ZUnhc5Ha9S
description: Pflege-Modus — eine Contract-Sektion gezielt aktualisieren, mit Outside-In-Gate
  bei POSITIONING, User-Wort-Filter und Confirm-vor-Write mit ganzem Diff.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:a5eeac301ea85712f0de21fa078696a12c6868b1ec8d12fec68a05902459779e
---

# profile — pflege

Gezielte Aktualisierung einer Sektion in einem der profil-Contracts (`POSITIONING`, `PROFIL`; `PERSONALITY-PROFILE` read-only über den Owner-Skill). Inputs: `contract` + `sektion` (welcher Contract, welche Sektion) und `aenderung` (neuer Stand aus User-Input, neuer Quelle oder einer **Contract-Abweichung** aus dem [Entscheidungslog](ref_entscheidungslog.md) von `profiltext`).

## Vorgehen

1. Contract und Sektion identifizieren.
2. Aktuellen Stand zeigen.
3. Bei User-Worten: den User-Wort-Übernahme-Filter (Test 6, [ref_outside-in-gate](ref_outside-in-gate.md)) anwenden — kein Wort 1:1 übernehmen (Vorfall 2026-05-17).
4. Änderungs-Vorschlag durchsprechen.
5. Ist `POSITIONING` betroffen, prüft das Outside-In-Gate die Änderung; bei einem FAIL folgt die Korrektur mit der Person, und geschrieben wird erst, wenn jede Instanz auf einer Klasse in Kraft erfüllt ist (Invariante 3).
6. Cross-Contract-Konsistenz prüfen, falls die Änderung übergreifend wirkt (FM-9).
7. Confirm-vor-Write: ganzer Diff, Begründung, Bestätigung der Person, dann schreiben (Invariante 5, [ref_output-gate](ref_output-gate.md)). Zusammengehörige Änderungen, die in einem Diff gezeigt werden, dürfen zusammen bestätigt werden.

## Akzeptanzkriterien

- Der Diff, den die Person bestätigt hat, ist genau der Diff, der geschrieben wird.
- Brand-Wording-Anfragen (Tagline, Edge-Metaphern, Anti-Wording) gehen an `viktor-voice`, weil `brand_definition` dem `bruno-branding` gehört (Invariante 2).
- `vivian-vision`-Substanz-Hypothesen fliessen erst nach Bestätigung der Person in die Contracts ein (typisch `POSITIONING`).

## Anti-Patterns

- Ein Write ohne gezeigten Diff.
- Brand-Wording-Sektionen hier pflegen statt zu delegieren.
- Eine POSITIONING-Änderung ohne Outside-In-Gate schreiben.
