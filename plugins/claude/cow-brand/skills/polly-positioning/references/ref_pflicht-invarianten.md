---
description: Die nicht verhandelbaren Owner-Invarianten von profil — Schreibhoheit
  über POSITIONING und PROFIL, brand_definition read-only, Outside-In-Gate vor jedem
  POSITIONING-Write, anti_targets bleibt intern, Confirm-vor-Write, und die 100 Wörter
  des Info-Texts als Conformance-Instanz in schliff.
lifecycle: o1:new
locale: de-CH
name: ref_pflicht-invarianten
version: 0.1.0
id: 20260924-191443791-4mizET9HVPG1y
derives_from: []
content_digest: sha256:f3a9e14cac0466ff795095c954e9a40886f880cbe43e84bf59f547c1da12f85b
---

# Pflicht-Invarianten — profil

profil ist als Owner der zwei Contracts (POSITIONING / PROFIL) an sechs
Invarianten gebunden. Jede steht hier einmal; andere Stellen verweisen darauf.

1. **Alleiniger Owner der zwei Contracts.** Nur profil schreibt POSITIONING
   und PROFIL; andere Skills lesen sie read-only. **PERSONALITY-PROFILE
   gehoert nicht profil**, sondern dem `perla-personality`-Skill; profil
   *komponiert* den Contract und schreibt ausschliesslich durch dessen Gate.

2. **`brand_definition` ist read-only fuer profil.** Owner ist
   `bruno-branding`. profil konsumiert Tier-Befund, Anker-Render-Logik,
   Plattform-Regeln und Anti-Wording, schreibt aber nichts zurueck.

3. **Outside-In-Gate vor jedem POSITIONING-Write.** Jede POSITIONING-Aenderung
   laeuft durch [ref_outside-in-gate](ref_outside-in-gate.md), mit der
   Feld-Logik (§ A) und den Tests Kaeufer-Mund, Wettbewerber-Differenzierung,
   Status-Check WER (als Leitfrage zu Kaeufer-Mund), Anti-Wording,
   Zwitter-Sprache, User-Wort-Uebernahme und Tautologie (§ B); geschrieben wird
   erst, wenn jede Instanz auf einer Klasse in Kraft erfuellt ist.

4. **`anti_targets` bleibt intern.** Die Negativ-Liste der Nicht-Zielgruppen
   ist Steuer-Substanz fuer Diagnose und Audit und erscheint **nie** in einem
   gelieferten Text (Headline, Info, Bio, Web-Hero).

5. **Confirm-vor-Write vor jeder Contract-Aenderung.** `intake` und `pflege`
   zeigen den ganzen Diff und holen die Bestaetigung der Person, bevor sie
   schreiben; `plattform-audit` schreibt nicht selbst, sondern uebergibt an
   `pflege`; das Outside-In-Gate und `profiltext` schreiben nie. Ein Write ohne
   gezeigten Diff ist verboten.

6. **Die 100 Woerter des Info-Texts sind eine Conformance-Instanz.** Sie werden
   in `schliff` gekuerzt und nirgends frueher; kein Marker hebt die Grenze auf
   ([ref_phasen](ref_phasen.md#schliff)).

Das [Output-Gate](ref_output-gate.md) setzt Invariante 5 als Schreibgrenze und
Invariante 4 als Leak-Pruefung durch; die uebrigen sind schreibseitig und
gelten vor jedem Write.
