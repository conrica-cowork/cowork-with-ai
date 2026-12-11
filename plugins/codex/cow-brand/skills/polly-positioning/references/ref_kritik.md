---
description: 'Wer im Profiltext-Workflow prüft: drei Kritiker in frischem Kontext,
  wo die Prüfung einen äusseren Bezugspunkt hat, zwei deterministische Prüfungen für
  Form, kein Kritiker in der Sprache; versuchen, sonst inline und self-assessed; eine
  Korrekturrunde je gescheiterter Instanz.'
lifecycle: o1:new
locale: de-CH
name: ref_kritik
version: 0.1.0
id: 20260924-191443761-6mbRNt5B9qGmU
derives_from:
- bok_criteria-classes
derives_from_digest:
  bok_criteria-classes: sha256:65911b42e515150e6b8eb8f2e843ba47de6ce5a3d63af83d9514afd5aa50666a
content_digest: sha256:8536f3fad2b650d974131e1c21af154c59abe29f63a27db17b46ab5d83f6f8ad
---

# profile — Kritik

Geprüft wird unabhängig und sichtbar, nicht häufiger. Ein Autor, der seinen
eigenen Text nachprüft, stimmt seinem eigenen Urteil zu statt dem des Lesers
(FM-2), und je öfter derselbe Text ohne äusseres Kriterium überarbeitet wird,
desto kürzer und gleichförmiger wird er, also genau das, was die
100-Wörter-Regel verhindern soll (Vorfall 2026-09-21). Darum gibt dieser Skill
dem Autor keinen Auftrag, sich selbst nachzuprüfen: die Prüfungen machen die
drei Kritiker und die deterministischen Prüfungen unten, und ihre Instanzen
stehen in [ref_qualitaetschecks](ref_qualitaetschecks.md).

## Three critics

Ein Kritiker lohnt sich dort, wo die Prüfung einen äusseren Bezugspunkt hat und
der eigene Kontext des Autors das Problem ist. Es sind drei, und jeder bekommt
ein Kriterium, das er nicht geschrieben hat: die Instanzen seiner Zeile.

| Kritiker | Wann | Sieht | Sieht nicht | Wehrt ab | Instanzen |
|---|---|---|---|---|---|
| **Correctness-Kritiker** | Ende von `verstehen` | die Quellen-Extrakte aus `intake` und das Substanz-Inventar | das Gespräch | FM-1, FM-5 | C1, C2 |
| **Fit-Kritiker** (Fremd-Test) | Ende von `inhalt`; in `schliff` noch einmal am geschliffenen Text, als späte Fit-Prüfung | den Entwurf oder den geschliffenen Text und die Felder Leser, Ort und Entscheidung des Arbeitsauftrags, sonst nichts | das Gespräch, weil ein Kritiker, der es kennt, kein Fremder ist | FM-2 | F1, F2 |
| **Coherence-Kritiker** | `schliff` | alle gelieferten Sektionen, die betroffenen Stellen aus `POSITIONING` und `PROFIL`, die *Bestätigt*-Liste des Logs und, für H1, den Inhaltsentwurf | das Gespräch | FM-9 | H1, H2 |

In `formulierung` gibt es keinen Kritiker, weil jede weitere Sprachschleife den
Text verdichtet und angleicht (Vorfall 2026-09-21); ein Kritiker an jedem
Schrittende wäre dort, wo kein äusserer Bezugspunkt existiert, eine zweite
Meinung derselben Art.

## Deterministic checks

Drei Prüfungen sind Form und brauchen keinen Kritiker. Sie laufen als Code und
sind darum `independent`, gleich ob ein Kritiker erreichbar ist (FM-6):

- **Wortzählung** nach der [Zählregel](ref_phasen.md#counting-rule) (N1);
- **`anti_targets`**: jeder Eintrag aus `POSITIONING`.anti_targets als exakte
  Suche im gelieferten Text (N4, Invariante 4);
- **Daten und Titel**: Jahreszahlen, Zeiträume und Funktionsbezeichnungen über
  alle Sektionen und gegen `PROFIL` gesucht und verglichen (H2, die
  deterministische Hälfte).

Kann der Host keinen Code ausführen, wird nach derselben Regel von Hand gezählt
und gesucht und die Prüfung als `self-assessed` markiert, weil eine geschätzte
Zählung sich nicht als unabhängige ausgeben darf (FM-8).

## Delegation

Die Anweisung ist eine, auf jedem Host dieselbe:

> Übergib diese Prüfung einem frischen Kritiker: einem Kontext, der nur sieht,
> was die Tabelle oben für ihn nennt, mit der Instanz aus
> [ref_qualitaetschecks](ref_qualitaetschecks.md) als Kriterium. Ist ein solcher
> Start nicht verfügbar oder scheitert er, prüfe inline und markiere die Prüfung
> `self-assessed`.

Delegieren lohnt sich an genau den drei Stellen oben, weil dort der eigene
Kontext des Autors das Urteil färbt: die Belege am Ende von `verstehen`, der
fremde Blick am Ende von `inhalt` und in `schliff`, der Querbezug in `schliff`.
An anderen Stellen wird nicht delegiert.

## Rounds

Eine Prüfung endet nicht dann, wenn der Autor zufrieden ist, sondern nach drei
festen Regeln (Vorfall 2026-09-21):

1. Das Kriterium ist die Instanz, wie sie in
   [ref_qualitaetschecks](ref_qualitaetschecks.md) steht, nicht eines, das der
   Kritiker sich selbst gibt.
2. Das Verdikt trägt eine konkrete Korrektur, nie eine Punktzahl.
3. Eine Korrekturrunde je gescheiterter Instanz: prüfen, korrigieren, noch
   einmal prüfen; das sind zwei Runden, und drei sind die Obergrenze, nur für
   eine deterministische Prüfung, deren Korrektur mechanisch ist. Scheitert
   dieselbe Instanz ein zweites Mal, kommt sie als *Offen* ins
   [Entscheidungslog](ref_entscheidungslog.md) und wird der Person vorgelegt,
   statt ein drittes Mal überarbeitet zu werden.

## Report

Ein Kritiker berichtet in derselben Form wie der Autor, damit nur die Marke
zeigt, wer geprüft hat: Prüffrage · Beleg (zitiert) · Verdikt · Korrektur oder
Offen · Marke ([ref_qualitaetschecks](ref_qualitaetschecks.md#report)).

## Critic prompts

Die drei Aufträge, wie sie dem frischen Kontext übergeben werden; nur hier steht
ein Prüfauftrag in der Befehlsform.

```
Correctness-Kritiker
Du bekommst Quellen-Extrakte und ein Substanz-Inventar, sonst nichts.
Prüfe jedes Inventar-Element gegen die Instanzen C1 und C2: Trägt eine Quelle
die Aussage? Steht eine Gründung, Mitgliedschaft oder Funktion als Rolle und
nicht als Wirkung? Steht Positionierungs-Substanz in der PASS-Form?
Berichte je Element: Prüffrage · zitierter Beleg · Verdikt · konkrete Korrektur
oder Offen. Keine Punktzahl.
```

```
Fit-Kritiker (Fremd-Test)
Du kennst die Person nicht und hast das Gespräch nicht gelesen. Du bekommst
einen Text und drei Angaben: wer ihn liest, wo er steht, welche Entscheidung er
stützen soll.
Sag in einem Satz, was dieser Leser bekommt. Nenne das stärkste Argument für
ihn und ob es im ersten Absatz steht. Zitiere jeden Satz, an dem er hängen
bleibt, und sag, was dort für ihn stehen müsste.
Berichte je Instanz F1 und F2: Prüffrage · zitierter Beleg · Verdikt · konkrete
Korrektur oder Offen. Keine Punktzahl.
```

```
Coherence-Kritiker
Du bekommst alle gelieferten Sektionen, die Stellen aus POSITIONING und PROFIL,
die Liste der bestätigten Formulierungen und den Inhaltsentwurf.
H1: Melde für Adressat, Hauptleistung, Nutzen und unterscheidenden Beitrag je
nur: vorhanden · fehlt · Sinn verändert, mit dem Entwurfssatz daneben.
H2: Nenne jede Aussage, die in zwei Sektionen steht oder ins falsche Feld
gehört, jede Abweichung bei Fakten, Daten, Zeiträumen und Titeln, jeden
gemeinsamen Beitrag, der als eigener erscheint, und jede bestätigte
Formulierung, die sich verändert hat.
Berichte je Befund: Prüffrage · zitierter Beleg · Verdikt · konkrete Korrektur
oder Offen. Keine Punktzahl.
```
