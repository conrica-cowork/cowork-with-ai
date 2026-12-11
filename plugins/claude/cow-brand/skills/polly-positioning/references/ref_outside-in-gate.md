---
name: ref_outside-in-gate
conrica_dev_id: 20260622-065103092-3y2cQtmqjuVyG
description: Outside-In-Gate — Querschnitt-Prüfung des POSITIONING-Contracts pro Feld
  (FAIL/PASS) und sieben Tests, sechs davon als Kriterien-Instanzen mit Korrektur
  bei FAIL, Test 3 als Leitfrage zu Test 1; Confirm-vor-Write erst, wenn jede Instanz
  auf einer Klasse in Kraft erfüllt ist.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:02a05531e4ce8991083276945e87d4b34975979bbebdb5a320e24998cb468102
---

# profile — outside-in-gate

Querschnitt-Referenz. Prüft den `POSITIONING`-Contract: ist jedes Feld
**Outside-In** (Käufer-Sicht) formuliert, und hält jede Instanz in § B?
`intake` und `pflege` rufen es vor jedem `POSITIONING`-Write auf,
`master-diagnose` für den Outside-In-Befund, und `verstehen` in
[`profiltext`](ref_phasen.md#verstehen) nutzt § A als Linse auf die
Positionierungs-Substanz. Liefert einen Befund mit Korrektur-Vorschlag; schreibt
selbst nicht, der Contract wird vom aufrufenden Modus geschrieben. Kernfrage je
Feld: Hört der Käufer, *was er bekommt*, oder *wo der Anbieter herkommt*?

## A — Pro Feld: FAIL / PASS

| Feld | FAIL (Inside-Out) | PASS (Outside-In) |
|---|---|---|
| WER | Selbst-Charakterisierung, Werdegang | Funktion + Käufer-Wert |
| WEN | Marktsegment, Mitarbeiter-Bandbreite, "B2B" | Rolle |
| WAS | Hook-Frage, Verkäufer-Angebot | Beobachtung in Käufer-Sprache |
| WIE | Provenance, Historie, Akademisierung | Wirkung der Methode |
| WOFUER | Beweis-Liste, Erfolgs-Floskel | Outcome-Bild aus Käufer-Sicht |
| WOW | Selbstreferenz, Pricing-Signal | Käufer-Wert mit Wettbewerber-Differenzierung |
| Anker-Worte | Anbieter-Eigenschaft, Selbst-Etikett | Käufer-Wert, im Käufer-Mund natürlich |

## B — Sieben Tests als Instanzen

Jeder Test ausser Test 3 ist eine Kriterien-Instanz mit Klasse, eingeengter Prüffrage,
Korrektur bei FAIL und Transportmarke
([ref_qualitaetschecks](ref_qualitaetschecks.md)). Das Gate ist erfüllt, wenn
jede Instanz auf einer Klasse in Kraft erfüllt ist; eine Instanz auf einer
Klasse, die nicht in Kraft ist, bleibt offen.

1. **Käufer-Mund-Test** (Fit) — sagt der WEN-Käufer das Wort im
   3-Sekunden-Telefon-Test? FAIL bei Insider-Begriffen, Coaching-Floskeln,
   Produktbegriffen. Korrektur: das Wort nennen, das der Käufer selbst benutzt.
2. **Wettbewerber-Differenzierung** (Completeness, bei WOW) — sind je WOW-Linie
   mindestens drei Wettbewerber-Cluster benannt, mit Differenzierung je Cluster
   ([ref_competitors](ref_competitors.md))? Korrektur: die fehlenden Cluster und
   ihre Differenzierung nachtragen; ohne Mapping bleibt WOW gescheitert (FM-4).
3. **Status-Check WER** — keine eigene Instanz, sondern Leitfrage zu Test 1:
   trägt das Selbst-Etikett den Status, den der WEN-Käufer erwartet (ein VR oder
   CEO erwartet Senior-Status)? Ein Etikett darunter ist ein Befund von Test 1.
4. **Anti-Wording** (Conformance) — verstösst ein Vorschlag gegen
   `brand_definition`#anti_wording? Korrektur: den Treffer durch eine Variante
   ersetzen, die die Liste zulässt.
5. **Zwitter-Sprache** (Coherence) — spricht das Feld mit genau einer Identität?
   Korrektur: eine Identität wählen, Ergänzungen nachrangig oder weg; die Wahl
   trifft die Person.
6. **User-Wort-Übernahme-Filter** (Conformance) — ein Begriff der Person wird
   übernommen, wenn er gegen kein Anti-Wording verstösst, im Käufer-Mund besteht
   und nicht tautologisch ist; sonst eine Korrektur-Variante, und die Person
   entscheidet (Vorfall 2026-05-17).
7. **Tautologie-Filter** (Correctness, `PROFIL`.B5) — trägt der Beweis-Anker
   einen konkreten Beleg (Mandat, Werk, Zahl, Datum, Massstab)? "Ich weiss wie"
   ohne Beleg ist gescheitert. Korrektur: den Beleg nennen oder den Anker als
   *Offen* führen (FM-1).

Marke: prüft ein Kritiker in frischem Kontext, `independent`; prüft der Modus
selbst, `self-assessed`; die Bestätigung der Person zu einem Käufer-Wort ist
fit-to-need und zählt als `independent`.

## C — Anti-Patterns: Glatt-Positionen

- **Etiketten-Stapel ohne Beleg** → ein Etikett mit konkretem Beleg-Anker.
- **Anthropomorphisierung** ("auf Augenhöhe") → ohne Anthropomorphisierung formulieren.
- **Buzzword-Triade ohne Substanz** → ein Outcome mit Mess-Anker oder Bild.
- **Zwitter-Sprache** → eine Identität, Ergänzungen nachrangig oder weg.

## D — Befund

Bei einem FAIL in der Feld-Logik oder einer Instanz: der zitierte Befund und ein
konkreter Korrektur-Vorschlag, den die Person bestätigt. Confirm-vor-Write gibt
das Gate erst frei, wenn jede Instanz auf einer Klasse in Kraft erfüllt ist,
weil nur geprüfte Positionierungs-Substanz in den Contract kommt (Invariante 3).
Den Contract ändert der aufrufende Modus, nicht das Gate.
