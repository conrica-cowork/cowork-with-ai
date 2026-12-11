---
name: ref_process-ideation
conrica_dev_id: 20260622-193214644-2V1LtqRAdFzZM
purpose: BMD process-Referenz 'ideation'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:bf3a556cae521772ebb217b5431da26ba18f8ceee9cac7c5630c5511da51e1fb
---

# ideation

Erste Phase des BMD-Double-Diamonds. **Divergent.** Mehrere strukturell
unterschiedliche Geschaeftsmodell-Hypothesen werden generiert; **keine
Konvergenz** in dieser Phase. Die "offensichtliche" Loesung wird explizit
durchgespielt und entweder begruendet beibehalten oder bewusst verworfen.

## Phase-Frage

Welche **strukturell unterschiedlichen** Wertlogiken kommen fuer dieses Mandat
in Frage?

## Eingangs-Bedingung

- Mandat ist verstanden (Kontext, Branche, grobe Anlassbeschreibung).
- Flow ist gewaehlt (`flow-startup` / `flow-kmu` / etc.) — der Flow steuert,
  welche Models-Referenzen hier eingesetzt werden.

## Ausgangs-Bedingung

- Mindestens **drei** strukturell verschiedene Kandidaten — keine Variationen
  desselben Themas.
- Pro Kandidat eine grobe Logik-Skizze (kein voller BMC noch — das ist
  `outline`).
- Scrutiny `ideation-exit` aufgerufen; PASS Pflicht vor Eintritt in `research`.

## Models in dieser Phase

Welche Models hier zum Einsatz kommen, **steuert der gewaehlte Flow**. Typisch
fuer alle Flows:

- **JTBD** — erste Job-Hypothesen, oft noch ohne Switch-Interview-Substanz.
- **BMN** (St. Galler Navigator, Stage-1b) — Pattern-Inspiration fuer
  strukturell verschiedene Logiken.
- **BMC** als grobe Kandidaten-Skizze (nicht als finaler Output).
- **Lean Canvas** bei `flow-startup` — Problem-Solution-Form als Hypothese.

## Vorgehen

1. **Anlass-Klaerung.** Was triggert BMD-Arbeit? (Neugruendung, neues
   Geschaeftsfeld, Pivot, Sustainability-Druck, Plattform-Move.)
2. **Job-Hypothesen.** Erste JTBD-Job-Hypothesen sammeln — **explizit als
   Hypothesen markiert**, nicht als Befund.
3. **Kandidaten-Generierung.** Mindestens drei Kandidaten, die sich strukturell
   unterscheiden:
   - andere Customer Segments
   - andere Revenue Streams
   - andere Key Resources / Activities
   - andere Channels
   Variationen desselben Themas (z. B. Pricing-Variante) zaehlen **nicht** als
   eigener Kandidat.
4. **Offensichtlichen Kandidat durchspielen.** Der naheliegende Kandidat wird
   bewusst formuliert und gepruft — entweder begruendet beibehalten oder
   begruendet verworfen.
5. **Pattern-Inspiration** (optional, je Flow). Aus dem St. Galler Navigator
   ein bis zwei Patterns als Hypothesen-Treiber einbringen.
6. **Scrutiny `ideation-exit`.** Aufrufen; Befund anzeigen.

## Anti-Patterns dieser Phase

- **Konvergenz zu frueh.** Die "offensichtliche" Loesung wird als die einzige
  gefuehrt; die Divergenz-Verpflichtung wird umgangen.
- **Variations-Konvergenz.** Drei "Kandidaten" sind nur Pricing- oder
  Kanal-Variationen desselben Modells — strukturell identisch.
- **Pattern-Cargo-Cult.** Patterns aus dem BMN werden uebernommen ohne
  Kontext-Pruefung (siehe `anti-patterns.md` A3).
- **BMC zu frueh ausgefuellt.** Ein voller BMC wird gebaut, bevor die
  Hypothesen-Divergenz besteht — Vollstaendigkeitsillusion.
