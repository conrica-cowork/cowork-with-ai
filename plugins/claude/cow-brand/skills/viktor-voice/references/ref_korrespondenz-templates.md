---
name: ref_korrespondenz-templates
conrica_dev_id: 20260622-070100249-BJbnWJQ4ZervG
description: Korrespondenz im Create-Modus — die drei Subtypen relational / transactional
  / sensitive, ihre Voice-Dosis und was ausdrücklich nicht hineingehört.
locale: de-CH
lifecycle: o1:new
derives_from:
- bok_voice-fingerprint
derives_from_digest:
  bok_voice-fingerprint: sha256:1f073cace8c290d8dc142ec0d7f10e6eb2a1c126922df53e1ac8ba6b92c14b78
content_digest: sha256:6cbecc19cd50fe0f3f8271bb903dea1d440a33dcc0d1d38c351408c2e7ea14a6
---

# brand-voice — korrespondenz-templates

Korrespondenz ist die einzige eigene Struktur dieses Skills: Mail, Chat, DM,
Sales-Notiz — 1:1 an eine benannte Person, nicht an ein Publikum. Diese Reference
sagt, **mit welcher Dosis** gerendert wird und **was nicht hineingehört.**

**Die Muster selbst stehen nicht hier.** Eröffnungen, Gliederungen, Schlussformeln
und Verbindlichkeitsstufen sind pro Person verschieden; sie entstehen im Interview
von `bruno-branding` und liegen in der Brand-Definition
(`ct_brand-voice`) — Stilmerkmale und Verbote im `voice_fingerprint`, Begriffe im
`wording_inventory`, Verbotenes in `anti_wording`, Diskretionsgrenzen in
`discretion_rules`. Generische Vorlagen wären erfundene Brand-Methodik. Gibt es
für eine Person keine Definition, wird **neutral** gerendert und das gesagt —
nicht nach Gefühl personalisiert.

## Kanal-Prüfung zuerst

Vor jedem Korrespondenz-Render eine Frage: **Ist das wirklich 1:1?**

- **Ja** — Mail, Chat, LinkedIn-DM, Sales-Notiz, Discovery-Mitschrift. Es genügt
  die verdichtete Approximation der Stimme (`voice_fingerprint`): fünf positive
  Stilmerkmale, fünf Verbote, mehr nicht. Das ist gewollt knapp.
- **Nein** — sobald der Text veröffentlicht wird oder Brand-Wirkung hat (Post,
  Bio, Presse, Web, Publikation), ist es keine Korrespondenz mehr. Dann gilt der
  **volle Voice-Pass** plus Anti-AI-Lint, nicht diese Reference.

Die Approximation ist eine Annäherung, **kein Vollersatz**. Sie spart Aufwand,
nicht Sorgfalt.

## Die drei Subtypen

Den Subtyp setzt der aufrufende Kontext, nicht der Skill. Er entscheidet die
Dosis.

| Subtyp | Wann | Voice-Dosis | Was der Brand-Pass tut |
|---|---|---|---|
| `relational` | normale 1:1-Kommunikation: Rückfrage, Abstimmung, Dank, Kontaktpflege | niedrig | Stilmerkmale dürfen erkennbar sein; Anti-Liste und Diskretion gelten |
| `transactional` | Rechnung, Termin, Versand, Reminder, Admin | minimal | keine Anker, keine Metaphern, keine Positionierung, keine Pointierung — nur klar, vollständig, höflich |
| `sensitive` | Absage, Kritik, Konflikt, Eskalation, schlechte Nachricht | kontrolliert | Klarheit vor Stil: die Aussage steht zuerst und unmissverständlich, keine Pointierung, keine Abfederung durch Signature-Formulierungen |

Zwei Regeln über alle drei:

1. **Im Zweifel die niedrigere Dosis.** Eine unterrenderte Mail ist unauffällig;
   eine überrenderte klingt nach Marketing an eine Person, die eine Antwort
   erwartet hat.
2. **Verbote gelten in allen Subtypen.** Die fünf Hard-Nos und `anti_wording`
   werden nie durch eine niedrige Dosis ausser Kraft gesetzt — sie sind der Teil,
   der auch bei minimalem Stil vollständig greift.

## Ausdrücklich nicht in der Korrespondenz

Diese Regeln gehören zum Publishing-Render und haben in 1:1-Korrespondenz nichts
zu suchen. Sie sind nicht vergessen, sie sind ausgeschlossen:

- Calm-Bold-Anker und bewusste Punkt-Stil-Hervorhebung
- Hashtag-Disziplin
- Mobile-Cutoff-Grenzen
- Emoji-Regeln des Kanals
- Anker-Worte-Triade als Schluss-Render

Ebenfalls nicht hier: **Struktur von Publikationstexten** (dafür rufen die
Struktur-Skills den Tone-Pass auf) und **Substanz** — was in der Mail inhaltlich
steht, entscheidet der Fach-Skill oder der Mensch, nicht dieser Pass.

## Anti-Marker

Woran man merkt, dass der Korrespondenz-Render falsch läuft:

- **Zu ausführlich.** Die Approximation wächst zur vollen Voice-Beschreibung und
  verliert ihren Zweck.
- **Zu dünn.** Drei Stilmerkmale, zwei Verbote — damit ist keine Stimme definiert,
  und der Output ist generisch.
- **Scope-Verletzung.** Publishing-Regeln sind in die Korrespondenz gerutscht (ein
  Hashtag in einer Mail, eine Triade als Grussformel).
- **Drift.** Die Voice-Definition wurde geändert, die Approximation nicht — dann
  existiert die Stimme in zwei Versionen. Quelle der Wahrheit sind die
  Voice-Kernregeln der Definition; die Approximation ist gespiegeltes Inventar
  und wird nachgezogen.
- **Fremde Stimme kopiert.** Ein `voice_fingerprint` einer anderen Person ist
  keine Abkürzung, sondern ein falscher Absender.

## Herkunft

Von Hand gegen `codex/bok/` geschrieben, nach ADR-0013 Option D.
`bok_voice-fingerprint` führt den Gegenstand dieser Reference vollständig:
Scope 1:1-Korrespondenz, die 5+5-Disziplin, den expliziten Out-of-Scope, die
Kanal-Prüfung, den Synchronisations-Check und die Anti-Marker. Die drei Subtypen
`relational` / `transactional` / `sensitive` sind vom Owner am 2026-09-22 als
Gliederung dieser Reference entschieden (WP-958, Q2 Option b); ihre konkreten
Muster bleiben Sache der personenbezogenen Brand-Definition und werden hier
bewusst nicht vorweggenommen.
