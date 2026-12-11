---
description: Die Kriterien-Instanzen des Artefakts Profil, je Klasse Fit · Correctness
  · Completeness · Coherence · Conformance — mit eingeengter Prüffrage, Quelle, Korrektur
  bei FAIL und Transportmarke; die Reihenfolge, in der die Klassen in Kraft treten,
  und die Regeln des Berichts.
lifecycle: o1:new
locale: de-CH
name: ref_qualitaetschecks
version: 0.1.0
id: 20260924-191443751-1awmGP41vv6Ff
derives_from:
- bok_criteria-classes
derives_from_digest:
  bok_criteria-classes: sha256:65911b42e515150e6b8eb8f2e843ba47de6ce5a3d63af83d9514afd5aa50666a
content_digest: sha256:027a3dffbfdea7d4840dbe955627af8d07e57a56a15218552dc8fdf9b1cb462b
---

# profile — Qualitätschecks

Die fünf Klassen sind für das ganze Korpus fest und nie pro Skill
(bok_criteria-classes, bop_skill-criteria). Was hier steht, sind die
**Instanzen** dieses Skills für das Artefakt `Profil`: eine Untergrenze, keine
Pflichtliste. Ein Gate ist erfüllt, wenn jede Instanz auf einer Klasse in Kraft
erfüllt ist; eine Summe bestandener Prüfungen ersetzt keine Korrektur (FM-8).

## Order

```
Fit  →  Correctness · Completeness  →  Coherence  →  Conformance
```

Die Klassen treten in dieser Reihenfolge in Kraft, weil eine Prüfung auf einer
tieferen Klasse verschwendet ist, während eine höhere Klasse den Text noch
ändern kann. Eine Prüfung auf einer Klasse, die nicht in Kraft ist, wird als
**offen** berichtet, nie als bestanden (FM-3, FM-8). Eine Stelle auf der Leiter
wird als die Menge der Klassen in Kraft genannt, nie mit einem Namen für den
Zustand des Dokuments.

| Nach | Klassen in Kraft | Was die Kriterien-Zeile sagen darf |
|---|---|---|
| `verstehen`, Arbeitsauftrag vereinbart | {Fit} | je Element: dient es diesem Leser und dieser Entscheidung, oder fällt es weg; nichts über Wortlaut, Länge oder Form |
| `verstehen`, Inventar vollständig | {Fit, Correctness, Completeness} | jede Aussage hat ein belegtes Element oder einen Marker; jedes geforderte Element ist da oder als offen gelistet |
| `inhalt`, Entwurf vollständig | {Fit, Correctness, Completeness} | unverändert; Fit wird am geänderten Text neu gefragt, das ist eine späte Fit-Prüfung, keine neue Klasse |
| `formulierung` | + {Coherence} | die Sektionen werden gegeneinander und gegen den Entwurf gelesen |
| `schliff` | + {Conformance} | die ganze Leiter; Wortzählung, Kanal-Limiten und Lint sind in Kraft, ein Scheitern blockiert |

Fit bleibt auch in `schliff` in Kraft: ein später Fremd-Test ist eine Fit-Prüfung,
spät gelaufen, weil sich der Text seit dem frühen geändert hat. Correctness hat
zwei Stufen: die Aussagen-Stufe (gibt es einen Beleg?) tritt mit dem Inhalt in
Kraft, die Ziffern-Stufe (stimmt die Zahl?) wird zuletzt geklärt, weil sich
Ziffern mit jeder Bearbeitung ändern.

**Keine Pflichtliste je Sektion.** Welche Instanzen gelten, bestimmen Zweck und
Form der Sektion, die vorliegt, nie das, was Sektionen dieses Namens
üblicherweise enthalten, weil eine Pflichtliste einen legitim kurzen Text
scheitern lässt und die Kriterien-Zeile falsch macht (FM-8). Eine Headline
allein durchläuft die Leiter ohne die Instanzen, die nur ein Info-Text braucht.

## The five Prüffragen

Jede Instanz übernimmt die Prüffrage ihrer Klasse und engt sie ein; sie erfindet
keine eigene. Die Prüffragen, wörtlich aus bok_criteria-classes:

| Klasse | Bezugspunkt | Prüffrage |
|---|---|---|
| **Fit** | the reader's need and the brief | does this do, for this reader, what it is for — right reader, right problem, right scope, right register? |
| **Correctness** | the world | is every checkable statement true and grounded — facts, figures, calculations, dates, names, prices, citations? |
| **Completeness** | the required set | is everything the purpose and the form require present, and nothing the purpose does not need? |
| **Coherence** | itself *and its siblings* | does it agree with itself and with the artefacts it belongs to — no contradiction, one terminology, one voice, figures that add up across sections, consistent with the master or the previous document? |
| **Conformance** | a rulebook | does it obey the rules of its language, channel and house — grammar, spelling, punctuation, locale, format, template, limits, style guide, brand voice? |

Eine Instanz gehört zu der Klasse, gegen deren Bezugspunkt sie scheitert, nie zu
der, deren Werkzeug sie findet (bok_criteria-classes, *The three boundary
rules*).

## Instances

| # | Klasse | Instanz (eingeengte Prüffrage) | Quelle | Korrektur bei FAIL | Marke |
|---|---|---|---|---|---|
| F1 | **Fit** | *Fremd-Test* (Q1): tut die Sektion für den Leser des Arbeitsauftrags, am genannten Ort, wofür sie da ist, und kann dieser Leser in einem Satz sagen, was er bekommt? Bezugspunkt ist das Bedürfnis des Lesers, darum Fit | *elicited* — der Arbeitsauftrag | den Satz zitieren, an dem der Leser hängen bleibt, und sagen, was dort für ihn stehen muss | Fit-Kritiker → `independent`; die Bestätigung des Arbeitsauftrags durch die Person → `independent` (fit-to-need); inline → `self-assessed` |
| F2 | **Fit** | *Stärkstes Argument zuerst* (Q5): steht das für diesen Leser stärkste Argument im ersten Absatz, und kann die Prüfung es benennen? Bezugspunkt ist der Leser, darum Fit | *elicited* — der Arbeitsauftrag | das stärkste Argument benennen und an den Anfang setzen | wie F1, derselbe Durchgang |
| C1 | **Correctness** | *Belegt oder austauschbar* (Q3): ist jede Aussage durch ein Inventar-Element mit Status *belegt* und benannter Quelle getragen, und steht eine Gründung, Mitgliedschaft oder Funktion als Rolle und nicht als Wirkung? Bezugspunkt ist die Welt, darum Correctness | *given* — die Quellen-Extrakte aus `intake`, die `PROFIL`-Instanz | die Aussage streichen, als Rolle schreiben oder den Beleg nennen; fehlt er, als *Offen* ins Log | Correctness-Kritiker → `independent`; inline → `self-assessed` |
| C2 | **Correctness** | *Positionierungs-Substanz*: steht jede Aussage, die aus einem `POSITIONING`-Feld kommt, in der Form der PASS-Spalte von [ref_outside-in-gate](ref_outside-in-gate.md) § A und nicht in der FAIL-Form? | *given* — die `POSITIONING`-Instanz | das Feld und die FAIL-Form nennen und die PASS-Form aus dem Contract einsetzen | Correctness-Kritiker → `independent` |
| K1 | **Completeness** | *Feld-Job, fehlende Hälfte* (Q4): ist jedes Element mit *führt* oder *stützt* in der Sektion vorhanden, und nichts darin, was ihr Feld-Job nicht braucht? Bezugspunkt ist der geforderte Satz, darum Completeness | *elicited* — der Feld-Job aus `inhalt` | das fehlende Element nennen und einsetzen; Überzähliges streichen oder dem richtigen Feld zuweisen | Autor mit beiden Listen nebeneinander → `self-assessed`; Vorhandensein per Skript → `independent` |
| K2 | **Completeness** | *Leistung oder Titel* (Q2): trägt die Sektion eine konkrete Leistung und nicht nur einen Titel? Der Feld-Job verlangt eine Leistung; ein Titel allein ist das fehlende Element, darum Completeness | *elicited* — der Feld-Job | die Leistung aus dem Inventar einsetzen, die der Titel nur behauptet | Autor → `self-assessed` |
| K3 | **Completeness** | *Positionierungs-Elemente*: fehlt ein Element, das der Feld-Job aus `POSITIONING` verlangt (bei der Info: WEN, WAS, WOFUER), gemessen an [ref_outside-in-gate](ref_outside-in-gate.md) § A? | *given* — die `POSITIONING`-Instanz | das fehlende Feld nennen und aus dem Contract ergänzen | Autor → `self-assessed`; Kritiker → `independent` |
| H1 | **Coherence** | *Vier Elemente*: stehen Adressat, Hauptleistung, Nutzen und unterscheidender Beitrag aus dem Inhaltsentwurf im geschliffenen Text, je auf einen Entwurfssatz zurückführbar? Bezugspunkt ist das vorige Dokument, darum Coherence | *given* — der Inhaltsentwurf | das fehlende oder im Sinn veränderte Element nennen und mit dem Entwurfssatz wiederherstellen; geht das bei 100 Wörtern nicht, entscheidet die Person, und es steht als *Offen* im Log | Coherence-Kritiker, berichtet nur *vorhanden · fehlt · Sinn verändert* → `independent` |
| H2 | **Coherence** | *Feld-Job, falsche Zeile* (Q4) und *Querbezug*: steht eine Aussage in zwei Sektionen oder in der falschen; stimmen Fakten, Daten, Zeiträume und Titel über die Sektionen und mit `POSITIONING` / `PROFIL`; sind gemeinsame Beiträge als gemeinsame benannt; ist jede *Bestätigt*-Formulierung unverändert? | *given* — die Geschwister-Sektionen, die Contract-Instanzen, das Entscheidungslog | die abweichende Stelle nennen und die Formulierung einsetzen, die mit Master und Log übereinstimmt; die Zeile ins richtige Feld verschieben | Coherence-Kritiker → `independent`; Daten- und Titel-Suche → `independent` |
| N1 | **Conformance** | *Info-Länge*: hat der Info-Text höchstens 100 Wörter nach der Zählregel ([ref_phasen](ref_phasen.md#counting-rule))? Die Grenze setzt der Kanal, darum Conformance (Grenzregel *Length*) | *given* — die 100-Wörter-Regel des L1 | nach der Kürzungsreihenfolge weiter kürzen und die vier Elemente halten; ein `[ENTSCHEIDUNG]`-Marker hebt die Grenze nicht auf (FM-8) | Code → `independent` |
| N2 | **Conformance** | *Kanal*: liegt die Sektion in LinkedIns publizierten Limiten, ohne Markdown, und steht die Kernaussage vor dem Mobile-Cutoff? | *given* — [ref_platforms](ref_platforms.md) | die Zeichen kürzen, das Markdown entfernen, die Kernaussage nach vorn | Code → `independent` |
| N3 | **Conformance** | *Sprachregeln*: hält der Text die `hart`-Einträge der `anti-ai`-Verbotsliste und das Anti-Wording der `brand_definition` ein, und folgt er dem Stil der Person? | *given* — `anti-ai` (`languages/de/`), `brand_definition` über `viktor-voice` | die Fundstelle mit dem Ersatz aus der Liste | Listen-Suche → `independent`; die Stil-Hälfte braucht einen lesenden Kritiker und bleibt ohne ihn offen |
| N4 | **Conformance** | *Interne Felder*: kommt ein Eintrag aus `POSITIONING`.anti_targets im gelieferten Text vor? | *given* — die `POSITIONING`-Instanz (Invariante 4) | den Treffer streichen | Code → `independent` |

Ein Befund über die **Prüfung** statt über das Artefakt (eine übersprungene
Prüfung, eine eingeführte Toleranz, ein leeres Blatt als Erfolg gelesen) ist
keine sechste Klasse. Er lebt in der Transportmarke und in der Regel unten, dass
ein Verdikt ohne Korrektur selbst ein FAIL ist (bok_criteria-classes, *The
boundary of the set*).

## Report

Jede berichtete Prüfung hat dieselbe Form, gleich ob ein Kritiker oder der
Autor sie gemacht hat, weil nur so sichtbar bleibt, wer geprüft hat (FM-2):
**Prüffrage · Beleg (zitiert) · Verdikt · Korrektur oder Offen · Marke.**

- *"Bestanden"* ohne zitierten Beleg ist selbst ein FAIL der Prüfung, und jedes
  FAIL nennt, was konkret zu ändern ist, weil ein Verdikt ohne Korrektur kein
  Ergebnis ist (FM-8).
- Ist eine Instanz auf einer Klasse in Kraft gescheitert und nicht korrigiert,
  wird nicht ausgeliefert (FM-8). Eine Instanz, die nach der zweiten Runde als
  *Offen* ins Log geht ([ref_kritik](ref_kritik.md#rounds)), zeigt `◐`, nicht
  `✗`: sie wartet auf die Person, nicht auf eine weitere Korrektur.
- `independent` heisst: ein deterministisches Skript, oder ein Kritiker in
  frischem Kontext mit einem Kriterium, das er nicht geschrieben hat, oder, bei
  einer Fit-Instanz, die Bestätigung der Person, weil sie nicht die Autorin ist.
  `self-assessed` heisst: der Autor über sich selbst.
- Dass Prüfungen self-assessed sind, wird der Person einmal gesagt, und nicht in
  jeder Runde wiederholt, mit dem Grund, der zutrifft, weil ein falscher Grund
  der Person etwas Falsches über die Prüfung sagt (FM-8). Es gibt zwei Gründe,
  und je Prüfung trifft genau einer zu:
  - die Instanz ist dem Autor zugeordnet (so K1 und K2 in der Tabelle oben):
    *«Diese Prüfungen macht der Autor selbst, weil kein Kritiker für sie
    vorgesehen ist. Sie lesen sich nicht als bestanden.»*
  - ein Kritiker war vorgesehen, aber kein frischer Kontext war erreichbar oder
    der Start scheiterte: *«Diese Prüfungen sind self-assessed: ein frischer
    Kritiker war nicht erreichbar, darum hat der Autor sie selbst gemacht. Sie
    lesen sich nicht als bestanden.»*

  Ist ein Kritiker gelaufen, trägt seine Prüfung `independent`, und der zweite
  Satz fällt weg. Eine self-assessed Prüfung liest sich nie als bestanden
  (FM-3).
- Ein leeres Blatt ist kein Erfolg: keine gefundenen Mängel heisst, die Methode
  anzusehen, nicht den Text freizugeben (FM-3).
