---
description: Die sieben Phasen des Profiltext-Auftrags als Arbeit in den vier Schritten
  verstehen · inhalt · formulierung · schliff — Arbeitsauftrag, Substanz-Inventar,
  Feld-Jobs, Strukturoptionen, ein Sprachdurchgang, Zählregel, Kürzungsprotokoll,
  Gesamtkonsistenz und die eine Rückkopplung.
lifecycle: o1:new
locale: de-CH
name: ref_phasen
version: 0.1.0
id: 20260924-191443730-CJR65uVb77MEx
derives_from: []
content_digest: sha256:7a5ca3a8b7e70ef832d746d39c0c3f587e633a4bd7f64313ee3852731fa4c316
---

# profile — Phasen in den vier Schritten

Die vier Schritte sind der Weg der Person durch `profiltext`; die sieben Phasen
des Auftrags sind die Arbeit darin. Keine Phase hat eine eigene
Abschluss-Checkliste: geprüft wird gegen die Kriterien-Instanzen der Klassen,
die gerade in Kraft sind ([ref_qualitaetschecks](ref_qualitaetschecks.md)), und
wer prüft, steht in [ref_kritik](ref_kritik.md).

| Schritt | Phasen darin | Was die Person am Ende hat |
|---|---|---|
| `verstehen` | 1 Auftrag und Leser klären · 2 Substanz sammeln und unterscheiden | Arbeitsauftrag und Substanz-Inventar |
| `inhalt` | 3 Auswählen und gewichten · 4 Inhalt und Struktur ausarbeiten | Feld-Job und Inhaltsentwurf je Sektion |
| `formulierung` | 5 Sprache schärfen | dieselbe Substanz in ihrer Sprache |
| `schliff` | 6 Auf Ziellänge verdichten · 7 Gesamtkonsistenz und Ausgabe | Info-Text ≤ 100 Wörter mit Kürzungsprotokoll, stimmige Sektionen, eine Auslieferung |

Was ein Schritt hervorbringt, sieht die Person: Arbeitsauftrag und Inventar
nach `verstehen`, Feld-Jobs und Inhaltsentwurf nach `inhalt`. Hat die Person
verlangt, ohne Zwischenhalt bis zur Auslieferung zu arbeiten, stehen sie in der
Auslieferung, weil eine Kürzung, deren Ausgangstext die Person nie gesehen hat,
eine unsichtbare Prüfung ist (FM-8).

## verstehen

### Phase 1 — Auftrag und Leser klären

Der **Arbeitsauftrag** hält fünf Dinge fest: **Leser** (als Rolle, nicht als
Marktsegment), **Ort** (welches Feld, welche Plattform), **Verständnis** (was
der Leser danach weiss), **Entscheidung** (welche Entscheidung der Text stützt)
und **bestehende Entscheide** (aus dem Entscheidungslog und den Contracts). Er
wird zuerst aus dem gefüllt, was schon da ist: Anfrage, `POSITIONING`,
`PROFIL`, Extrakte. Gefragt wird nur, was dann noch fehlt und für den Text
wesentlich ist (Vorfall 2026-09-21).

Zwei Quellen fliessen hier ein. Der Tier-Befund aus `brand_definition` legt
fest, wie tief ein Text gehen darf. Für einen anlassbezogenen Text kann ein
Zielgruppen-Anschluss aus `PERSONALITY-PROFILE` dazukommen (gelesen über den
`perla-personality`-Skill, der ihn besitzt): eine Facette, nicht alle, weil
mehrere Facetten den Text von der Leistung auf die Person lenken (FM-5), und im
Entscheidungslog vermerkt, welche, damit die Wahl sichtbar bleibt (FM-8).

Hat die Person den Arbeitsauftrag nicht schon selbst bestätigt, legt der Skill
ihn als Vorschlag vor und beginnt `inhalt` erst nach ihrem Ja, weil nur sie
bestätigen kann, dass er ihr Bedürfnis trifft; ein Auftrag, dem nur der Autor
zugestimmt hat, ist Konsens mit sich selbst (FM-2). Das gilt auch, wenn die
Person ohne Zwischenhalt bis zur Auslieferung arbeiten lassen will. Das ist die
erste inhaltliche Arbeit von `verstehen`, keine Routing-Frage. Ihr Ja ist die
Fit-Instanz *fit-to-need*; sie zählt als `independent`, weil die Person nicht
die Autorin des Texts ist. Das [Entscheidungslog](ref_entscheidungslog.md) wird
hier eröffnet.

### Phase 2 — Substanz sammeln und unterscheiden

Das **Substanz-Inventar** ist eine Liste mit einer Zeile je Element, keine
Prosa, weil Prosa an dieser Stelle Marketing-Ton an die Stelle von Substanz
setzt (FM-5). Jedes Element trägt:

- **Kategorie** — Rolle/Funktion · Tätigkeit · eigener Beitrag · Werk/Ergebnis ·
  Nutzen für den Leser;
- **Belegstatus** — *belegt* (mit Quelle: Extrakt, `PROFIL`-Sektion, Datum) ·
  *Hypothese* · *kein Wirkungsnachweis*;
- **Quelle** — das Dokument, aus dem es stammt.

Eine Gründung, eine Mitgliedschaft oder eine Funktion ist eine *Rolle/Funktion*
mit dem Status *kein Wirkungsnachweis*, wenn kein belegtes Element die
Wirkung trägt, weil ein Titel sonst als Ergebnis gelesen wird (FM-1). Das ist
die Verallgemeinerung des Tautologie-Filters im
[Outside-In-Gate](ref_outside-in-gate.md). Für Positionierungs-Substanz ist die
Feld-Tabelle dort (§ A) die Linse.

In dieser Phase entsteht kein publikationsreifer Text und keine Kürzung, weil
ein früh gekürzter Text die Auswahl vorwegnimmt (Vorfall 2026-09-21). Am Ende
von `verstehen` prüft der Correctness-Kritiker ([ref_kritik](ref_kritik.md)).

## inhalt

### Phase 3 — Auswählen und gewichten

Jedes Element des Inventars bekommt eine von vier Rollen, damit kein naheliegendes
Element stillschweigend fehlt (FM-4): **führt** · **stützt** · **gehört
anderswohin** (mit dem Feld, wohin) · **entfällt** (mit Grund, der als
*Verworfen* ins Log geht). Jede angefragte Sektion hat ihren **Feld-Job**, und
eine Aussage steht in genau einer Sektion, weil dieselbe Aussage in zwei
Feldern Widersprüche zwischen ihnen verdeckt (FM-9):

| Sektion | Feld-Job |
|---|---|
| Headline | wer, für wen, was; in der Suche und im Kopf der Seite lesbar |
| Info | für wen, was konkret, was der Leser davon hat, was die Person unterscheidet; keine Werdegang-Liste (keine Daten, keine Stationsfolge) |
| Tätigkeitsbeschreibung | was in dieser Rolle getan wurde, mit eigenem Beitrag und Ergebnis |
| Besondere Leistungen | belegte Ergebnisse, jedes mit seinem Beleg |
| Meilensteine | datierte Stationen und Gründungen, als Fakten |
| Publikationen & Qualifikationen | Werke und Nachweise, mit Quelle |

Der Werdegang gehört in Tätigkeitsbeschreibung und Meilensteine, nicht in die
Info, weil er sonst zweimal steht (FM-9).

### Phase 4 — Inhalt und Struktur ausarbeiten

Der **Inhaltsentwurf** je Sektion ist vollständig, weil erst ein vollständiger
Entwurf zeigt, was die Kürzung später halten muss (Vorfall 2026-09-21): jedes Element mit *führt*
oder *stützt* steht darin; das Anliegen des Lesers kommt früh; der eigene
Beitrag ist sichtbar; der Text ist ohne das Gespräch verständlich; jeder Absatz
und jeder Aufzählungspunkt trägt eine eigene Information. Der Info-Entwurf darf
länger als 100 Wörter sein, und in diesem Schritt wird nicht gezählt, weil
Conformance noch nicht in Kraft ist (Vorfall 2026-09-21).

Die Struktur wird je Sektion und Person gewählt, nicht aus einer einzigen
Vorlage für alle Tätigkeiten, weil die Vorlage selbst die austauschbare Stimme
ist (FM-5). Zwei Optionen, die Wahl steht im Log:

- **Pain-First** — die Lage des Lesers als Beobachtung, nicht als Frage → wem
  die Person womit wozu hilft → die Methode über ihre Wirkung → das Ergebnis als
  Bild → die Anker-Worte als Wert für den Käufer.
- **Beitrag-First** — der eigene Beitrag → sein Ergebnis → für wen es zählt → wie
  es entsteht.

Am Ende von `inhalt` prüft der Fit-Kritiker, der Fremd-Test
([ref_kritik](ref_kritik.md)). Ändert seine Korrektur den Entwurf, sieht die
Person den korrigierten Entwurf ganz, weil er der Bezugstext ist, auf den
`schliff` die vier Elemente zurückführt (FM-8).

## formulierung

### Phase 5 — Sprache schärfen

Ein Durchgang, ohne Kritiker und ohne zweiten Durchgang, weil wiederholtes
Überarbeiten der Sprache zu Verdichtung und Gleichförmigkeit führt, also genau
zu dem, was die 100-Wörter-Regel verhindern soll (Vorfall 2026-09-21). Der
Durchgang hat einen Zweig: ist `viktor-voice` aktiv und erlaubt das Ziel Voice,
läuft dessen Apply (Skill `viktor-voice`, Abschnitt *Render-Sequenz & Cascade*),
das selbst mit dem `anti-ai`-Lint endet; sonst läuft `anti-ai` direkt. Speaker- und
Press-Bio stehen in der dritten Person und bekommen keinen Voice-Pass
([ref_platforms](ref_platforms.md)).

Die Sprachregeln gehören den Skills, die sie pflegen; dieser Skill nennt sie
nur, mit Skill und Abschnitt, weil eine Regel an zwei Orten auseinanderdriftet
(Invariante: Regel-Hoheit von `anti-ai` und `viktor-voice`). Die beiden Skills
liegen nicht in diesem Paket; darum steht hier ihr Name und die Überschrift,
kein Link:

- `anti-ai`, *Positive principles* — konkrete Aussagen (*Konkret*), aktive
  Verben (*Aktiv statt passiv*), wechselnde Satzlänge;
- `anti-ai`, *Structural patterns* — *Metronom-Rhythmus* und *Dreierregel* für
  die Form von Aufzählungen;
- `anti-ai`, *Banned list*, Abschnitt *Negative parallelism (fatal)* — gegen
  künstliche Kontraste;
- `viktor-voice`, *Gold-Standards (Kurzform)* — die niedrigste Voice-Dosis, die
  den Job erfüllt, und `anti-ai`, *Self-check* — ob der Text nach der Person
  klingt.

Eigene Regeln dieses Skills, je mit Grund:

- Keine pauschale Wirkungsbehauptung ohne belegtes Element im Inventar (FM-1).
- Selbstbewusst wird ein Text durch den präzise benannten eigenen Beitrag, nicht
  durch Adjektive (FM-5).
- Kein Satz wird hier gekürzt, nur weil er lang ist; was wegfällt, entscheidet
  `schliff` (Vorfall 2026-09-21).
- `anti-ai` bestimmt die **Form**; was gekürzt wird, bestimmt die Reihenfolge in
  `schliff` (Invariante: Regel-Hoheit von `anti-ai`).

## schliff

### Counting rule

Ein Wort ist eine maximale Folge von Nicht-Leerzeichen, die mindestens einen
Buchstaben oder eine Ziffer enthält. Ein Bindestrich-Kompositum zählt als eins;
alleinstehende Satzzeichen, Aufzählungszeichen und Gedankenstriche zählen nicht;
eine Zahl zählt als eins; Zeilenumbrüche sind Leerraum. Gezählt wird als Code,
nie geschätzt, weil geschätzte Zahlen nicht nachrechenbar sind (FM-6):

```
python3 -c "import re,sys;t=sys.stdin.read();print(len([w for w in t.split() if re.search(r'[^\W_]',w)]))"
```

Die Regel gilt für jede Zählung im Skill und in seinen Fixtures. Die
Längen-Grenze des Info-Texts steht im L1, nur dort.

### Phase 6 — Auf Ziellänge verdichten

Erst hier ist Conformance in Kraft, und erst hier wird gezählt: `schliff`
beginnt mit dem Kompass-Readout, dessen Kriterien-Zeile Conformance nicht mehr
mit `—` zeigt, und vorher steht keine Wortzahl, weder zum Info-Text noch zum
Entwurf, weil eine Zählung vor diesem Punkt die Länge wieder vor die Substanz
stellt (Vorfall 2026-09-21). Hat die Person einen Lauf ohne Zwischenhalt
verlangt, steht in der Auslieferung darum die Kriterien-Zeile vor dem Info-Text
und seiner Zählung.
Das **Kürzungsprotokoll** hält die vier Kürzungsschritte in dieser Reihenfolge
fest, je mit dem, was entfernt wurde, weil eine unsichtbare Kürzung eine
übersprungene Prüfung ist (FM-8):

1. Wiederholungen;
2. Füllwörter und Übergänge;
3. Nebendetails;
4. umständliche Formulierungen.

Ein Schritt ohne Kürzung wird als solcher vermerkt, nicht übersprungen. Am Ende
steht die Zahl nach der Zählregel. Über 100 Wörtern ist der Info-Text nicht
lieferbar, auch nicht mit einem `[ENTSCHEIDUNG]`-Marker (FM-8).

Vier Elemente aus dem Inhaltsentwurf bleiben stehen, je mit dem zitierten Satz
des Entwurfs, aus dem es stammt, und dem Satz des Endtexts, der es trägt: **Adressat** · **Hauptleistung** · **Nutzen** ·
**unterscheidender Beitrag**. Das ist eine Coherence-Instanz, nicht eine
Completeness-Instanz, weil der Bezugspunkt das vorige Dokument ist
(bok_criteria-classes, Grenzregel *Length*). Lässt sich eines davon bei 100
Wörtern nicht halten, wird nicht still gekürzt, sondern die Person entscheidet,
und der Konflikt steht als *Offen* im Log (FM-8).

Keine Verdichtung zur **Schlagwortkette**: drei oder mehr Substantive oder
Nominalgruppen in Folge ohne Verb dazwischen, weil die Kette das Merkmal ist,
an dem austauschbare Texte erkennbar sind (FM-5). Für die Form gilt die
*Dreierregel* von `anti-ai` (Abschnitt *Structural patterns*); eine
Anker-Triade der Person ist davon über `voice_opt_out` ausgenommen, und das
entscheidet `viktor-voice` (Abschnitt *Render-Sequenz & Cascade*), nicht dieser
Skill.

Die Schlusslektüre auf Rhythmus und Verständlichkeit ist der Fremd-Test, spät
gelaufen: derselbe Fit-Kritiker liest den geschliffenen Text frisch
([ref_kritik](ref_kritik.md)), und sein Ergebnis steht im Protokoll. **Die
eingehaltene Länge ist kein Beleg für Qualität** (FM-3).

Für LinkedIn gelten hier auch die technischen Regeln des Kanals — kein Markdown,
Mobile-Cutoff, sparsame Anführungszeichen ([ref_platforms](ref_platforms.md)).
Die Längen der übrigen Ziele:

| Ziel | Länge | Person |
|---|---|---|
| linkedin-headline | 80–120 Zeichen | 1. |
| linkedin-about (Info) | die Grenze aus dem L1 | 1. |
| web-hero | 50–90 Wörter | 1. |
| speaker-bio-short · medium · long | ~60 · ~120 · ~250 Wörter | 3. |
| press-bio | ~100 Wörter | 3. |
| mail-signature | 6–8 Zeilen | — |

### Phase 7 — Gesamtkonsistenz und Ausgabe

Alle gelieferten Sektionen werden gegeneinander und gegen `POSITIONING` und
`PROFIL` gelesen, weil Widersprüche zwischen Feldern sonst erst beim Leser
auffallen (FM-9): Fakten, Zeiträume und Titel stimmen überein; gemeinsame
Beiträge sind als gemeinsame benannt; jede *Bestätigt*-Formulierung ist
unverändert. Das prüft der Coherence-Kritiker ([ref_kritik](ref_kritik.md)),
die Daten- und Titel-Suche läuft deterministisch. Interne Prüfungen werden der
Person nicht als Reihe von Freigaben vorgelegt, weil Freigaben ohne
Entscheidungsgehalt die Arbeit aufhalten (Vorfall 2026-09-21).

Ausgeliefert wird einmal, im Gespräch und nie nur in einer Datei, weil eine
Prüfung, die die Person nicht sieht, eine übergangene ist (FM-8): die
Kriterien-Zeile, alle Sektionen, das Inventar, das Kürzungsprotokoll, das
[Entscheidungslog](ref_entscheidungslog.md) mit allen vier Listen und der
Prüfbericht als Tabelle mit einer Zeile je Prüfung in der Form von
[ref_qualitaetschecks](ref_qualitaetschecks.md#report), gleich ob ein Kritiker
oder der Autor geprüft hat, weil nur die Marke zeigen darf, wer geprüft hat
(FM-2); dazu der Inhaltsentwurf, wenn die Person ihn noch nicht gesehen hat.
Ausgeliefert wird nur, wenn keine Klasse `✗` zeigt: eine gescheiterte Instanz
ist korrigiert, oder sie ist nach der zweiten Runde als *Offen* im Log und zeigt
`◐`, weil eine übergangene Prüfung sonst unsichtbar bliebe (FM-8).

## Rückkopplung

Feedback geht zu dem Schritt zurück, dem der Fehler gehört: eine falsche
Tatsache nach `verstehen`, eine falsche Gewichtung oder ein falsches Feld nach
`inhalt`, ein Formulierungsproblem nach `formulierung`. Danach laufen nur die
späteren Instanzen neu, die die Änderung berührt, und das Log hält fest, welcher
Schritt wieder betreten und welche Instanzen neu geprüft wurden. Das ist die
einzige Schleife des Skills, weil das wiederholte Überarbeiten desselben Texts
ohne äusseres Kriterium ihn verschlechtert (Vorfall 2026-09-21).

Ändert ein Entscheid Positionierungs-Substanz, ist er im Log eine
**Contract-Abweichung** und geht nach der Auslieferung an `pflege`, das den
Contract erst nach Confirm schreibt; `profiltext` schreibt keinen Contract
(Invariante 3 und 5, [ref_pflicht-invarianten](ref_pflicht-invarianten.md)).
