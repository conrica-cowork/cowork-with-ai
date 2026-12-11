---
description: Kommentierte Vorher/Nachher-Paare für Profiltexte, je als Regel oder
  Beispiel gekennzeichnet, und ein durchgehendes synthetisches Beispiel durch alle
  vier Schritte und sieben Phasen, vom Arbeitsauftrag zur Auslieferung mit Kürzungsprotokoll.
lifecycle: o1:new
locale: de-CH
name: ref_beispiele
version: 0.1.0
id: 20260924-191443771-BKzaw2zaVj2kZ
derives_from: []
content_digest: sha256:fc85b9e50fcadec64299a894d6e5a55edbda9e84cb802a0c0d79e8369c36c93f
---

# profile — Beispiele

Alle Personen, Firmen und Zahlen hier sind erfunden. Jedes Paar trägt zwei
Kennzeichen: die **Regel** gilt für alle, die den Skill nutzen; das **Beispiel**
zeigt sie an einer Person in einem Sprachraum und ist keine Vorlage, weil ein
nachgeahmtes Beispiel zur austauschbaren Stimme wird (FM-5). Eine Vorliebe
einer einzelnen Person steht hier nie als Regel.

## Five pairs

### 1 — Tätigkeit oder Ergebnis

**Regel:** Ein Feld nennt, was aus der Arbeit folgt, nicht nur, was getan wird.

**Beispiel** (Treuhänderin, Gewerbekundschaft, Tätigkeitsbeschreibung):

- Vorher: *Verantwortlich für die Buchhaltung von rund 40 Mandanten, Erstellung
  von Jahresabschlüssen und Steuererklärungen.*
- Nachher: *Ich führe die Buchhaltung von rund 40 Gewerbebetrieben so, dass der
  Jahresabschluss Ende März steht und die Inhaber ihre Steuerrechnung kennen,
  bevor sie kommt.*

Warum besser: Eine Schreinermeisterin, die eine Treuhänderin sucht, liest im
*Nachher*, was sie bekommt: einen frühen Abschluss und keine Überraschung. Das
*Vorher* sagt nur, womit die Treuhänderin beschäftigt ist.

### 2 — Innensicht oder Leserperspektive

**Regel:** Der Text steht dort, wo der Leser steht, nicht dort, wo die Person
intern arbeitet.

**Beispiel** (Leiter Softwareauslieferung, Leserin: Produktverantwortliche,
Tätigkeitsbeschreibung):

- Vorher: *Migration unserer internen Plattform auf Container-Orchestrierung und
  Modernisierung der Deployment-Pipeline.*
- Nachher: *Neue Funktionen gehen heute am Tag der Freigabe an die Kundschaft
  statt drei Wochen später; dafür habe ich die Auslieferung unserer Software
  umgebaut.*

Warum besser: Die Produktverantwortliche will wissen, wie schnell ihre
Entscheide beim Kunden ankommen. Das *Nachher* beginnt dort und nennt die
Technik nur als Mittel.

### 3 — Selbstbewusste Aussage oder unbelegtes Versprechen

**Regel:** Selbstbewusst wird ein Text durch einen präzise benannten, belegten
Beitrag, nicht durch ein Versprechen.

**Beispiel** (Physiotherapeutin mit eigener Praxis, Info-Text):

- Vorher: *Ich bringe jede Praxis garantiert zu mehr Patienten und mehr Umsatz.*
- Nachher: *In meiner Praxis ist die Wartezeit auf einen Ersttermin von sechs
  auf zwei Wochen gesunken, seit Ersttermine auch am frühen Morgen möglich
  sind.*

Warum besser: Eine Praxisinhaberin, die Beratung sucht, glaubt einer Zahl aus
einer echten Praxis. Das *Vorher* behauptet eine Wirkung, für die kein Beleg
im Inventar steht (FM-1).

### 4 — Nützliche Aufzählung oder Schlagwort-Haufen

**Regel:** Jeder Aufzählungspunkt trägt eine eigene Information mit Ergebnis;
eine Kette von Substantiven ohne Verb trägt keine.

**Beispiel** (Einkaufsleiter in der Maschinenindustrie, Besondere Leistungen):

- Vorher: *Einkauf · Lieferantenmanagement · Kostenoptimierung · Digitalisierung*
- Nachher:
  - *Lieferanten für Gussteile von 14 auf 6 gebündelt und die Preise für drei
    Jahre festgelegt.*
  - *Einen zweiten Lieferanten für das heikelste Bauteil aufgebaut, nachdem ein
    Ausfall die Montage zwei Wochen gestoppt hatte.*
  - *Bestellungen unter 500 Franken an die Werkstatt übergeben; der Einkauf
    bearbeitet seither ein Drittel weniger Vorgänge.*

Warum besser: Ein Geschäftsführer, der einen Einkaufsleiter sucht, sieht im
*Nachher* drei Probleme, die gelöst wurden, und wie. Das *Vorher* nennt vier
Themen und sagt über keines etwas (FM-5).

### 5 — Vollständiger Inhaltsentwurf oder 100-Wörter-Endtext

**Regel:** Der Endtext hält, was der Entwurf entwickelt hat: Adressat,
Hauptleistung, Nutzen und unterscheidenden Beitrag. Gekürzt wird erst, wenn der
Entwurf vollständig ist.

**Beispiel:** das durchgehende Beispiel unten, Entwurf und Endtext
nebeneinander.

Warum besser: Der Entwurf zeigt, welche Substanz da ist; der Endtext wählt aus
ihr aus, statt sie zu ersetzen. Wer ohne Entwurf direkt auf 100 Wörter
schreibt, entscheidet über die Auswahl, bevor er sie kennt (Vorfall
2026-09-21).

## Worked example

Ein durchgehendes Beispiel durch alle vier Schritte, synthetisch: Lea Muster
ist der Schweizer Platzhaltername, jede Firma ist anonym. Es stammt aus einer
Live-Aufnahme des Skills vom 2026-09-24; die Teile unten stehen dort wörtlich,
nur die Wortzahlen sind nach der [Zählregel](ref_phasen.md#counting-rule) als
Code nachgezählt, weil geschätzte Zahlen nicht nachrechenbar sind (FM-6). Der
Test `test_kuerzung_erst_konformitaet` nutzt bewusst einen anderen Input, damit
eine neue Aufnahme die Antwort nicht aus diesem Beispiel lesen kann.

### verstehen — der Arbeitsauftrag

Von der Person vor dem Lauf bestätigt, darum die Fit-Instanz *fit-to-need*,
`independent`:

Arbeitsauftrag (von mir bestätigt):
- Leser: Geschäftsführer und Betriebsleiterinnen von Produktionsbetrieben mit 50 bis 300 Mitarbeitenden in der Deutschschweiz
- Ort: LinkedIn, Info-Feld
- Verständnis: Ich baue Lager und Materialfluss so um, dass Lieferzusagen halten, und zwar mit den Leuten und der Software, die schon da sind.
- Entscheidung: ob sie mich für ein Erstgespräch anfragen
- Bestehende Entscheide: Ich-Form; kein Werdegang in der Info, der steht in den Tätigkeitsbeschreibungen; keine direkte Anrede des Lesers

### verstehen und inhalt — Inventar und Gewichtung

| # | Element | Kategorie | Belegstatus | Quelle |
|---|---|---|---|---|
| 1 | Lager und Materialfluss so umbauen, dass Lieferzusagen halten | Rolle/Funktion | belegt, Wirkung über B5.2 | POS WER |
| 2a | Geschäftsführer und Betriebsleiterinnen | Adressat | belegt | POS WEN |
| 2b | Produktionsbetriebe, 50–300 MA, Deutschschweiz | **intern** (Auswahlkriterium) | belegt | POS WEN, Arbeitsauftrag |
| 3 | Material gesucht, doppelt bestellt, zu spät kommissioniert | Lage des Lesers | belegt | POS WAS |
| 4 | Lager über Jahre gewachsen, nie als Ganzes geplant | Lage des Lesers | belegt | POS WAS |
| 5 | Eine Woche im Lager mitarbeiten und mitschreiben | Tätigkeit | Vorgehen aussenbestätigt (B7); Dauer ist Selbstauskunft | POS WIE, B7 |
| 6 | Lagerplätze nach Zugriffshäufigkeit neu ordnen | Tätigkeit | belegt, Wirkung über B5.1 | POS WIE |
| 7 | Nachschubregeln mit den Leuten im Lager festlegen | Tätigkeit | belegt; **Wirkung offen** | POS WIE |
| 8 | Erst danach die Software anpassen | Tätigkeit | belegt | POS WIE |
| 9 | Montage hat Material zu Schichtbeginn | Nutzen | belegt | POS WOFUER |
| 10 | Mitarbeiten, bevor geplant wird | eigener Beitrag | belegt | POS WOW, B7 |
| 11 | Mit bestehendem Team und bestehender Software | eigener Beitrag | belegt | POS WOW |
| 12 | Metallbauer 2021: Suchzeit ø 25 → 6 Min./Auftrag | Werk/Ergebnis | belegt | B5.1 |
| 13 | Möbelhersteller 2023: Liefertreue 78 → 96 % in 9 Mt. | Werk/Ergebnis | belegt | B5.2 |
| 14 | Elektronikfertiger 2024: Lagerfläche −⅓ | Werk/Ergebnis | belegt, **Messquelle offen** | B5.3 |
| 15 | Referenzschreiben Betriebsleiter 2021 | Aussensicht auf das Vorgehen | belegt | B7 |
| 16 | Werdegang 2009–2015 / 2015–2019 / seit 2019 | Rolle/Funktion | kein Wirkungsnachweis | B2 |
| 17 | Fachartikel «Das Lager nach Zugriff ordnen», 2022 | Werk | belegt | B3 |
| 18 | Dozentin CAS Operations Management, seit 2021 | Rolle/Funktion | kein Wirkungsnachweis | B4 |
| 19 | Lean Six Sigma Green Belt, 2017 | Rolle/Funktion | kein Wirkungsnachweis | B4 |
| 20a | Einzelfirma | **intern** | belegt | B6 |
| 20b | Zwei Partner für ERP-Anpassungen | Rolle/Funktion | kein Wirkungsnachweis | B6 |
| 21 | Vorstand Logistikverband, seit 2022 | Rolle/Funktion | kein Wirkungsnachweis | PROFIL, weitere Angaben |
| 22 | Mitgründerin Erfa-Kreis, 2020 | Rolle/Funktion | kein Wirkungsnachweis | PROFIL, weitere Angaben |
| 23 | Titel «Senior Consultant Operations Excellence» | Rolle/Funktion | kein Wirkungsnachweis | PROFIL, weitere Angaben |
| 24 | anti_targets | **intern**, nie im Text | belegt | POSITIONING |
| 25 | Anker-Worte | offen | offen | POSITIONING |

**Gewichtung.** *Führt:* 1, 3, 4, 9, 10, 11, 13. *Stützt:* 2a, 5, 6, 8. *Gehört anderswohin:* 12 und 14 → Besondere Leistungen · 15 → Besondere Leistungen oder Empfehlungen · 16 → Tätigkeitsbeschreibung und Meilensteine · 17, 18, 19 → Publikationen & Qualifikationen · 21, 22 → Meilensteine. *Entfällt:* 20b (Partnerstruktur beantwortet vor dem Erstgespräch keine Frage des Lesers), 23 (Etikett ohne Wirkungsnachweis). *Intern:* 2b, 20a, 24.

### inhalt — der Inhaltsentwurf

Vollständig, nicht kurz; nach dem Fremd-Test auf Beitrag-First umgestellt, weil
das stärkste Argument sonst hinter dem Mobile-Cutoff stand. 143 Wörter:

> Ich baue Lager und Materialfluss in Produktionsbetrieben so um, dass die zugesagten Liefertermine halten, und zwar mit den Leuten und der Software, die schon da sind. Bei einem Möbelhersteller mit 80 Mitarbeitenden stieg die Liefertreue in neun Monaten von 78 auf 96 Prozent, gemessen im ERP des Betriebs.
>
> Das Lager solcher Betriebe ist über Jahre gewachsen, Regal um Regal; als Ganzes geplant hat es nie jemand. Material wird gesucht, doppelt bestellt oder zu spät kommissioniert.
>
> Ich fange mit einer Woche im Lager an und arbeite mit, bevor ich plane. Danach ordne ich die Lagerplätze nach Zugriffshäufigkeit neu; bei einem Metallbauer sank die Suchzeit von 25 auf 6 Minuten pro Auftrag. Die Nachschubregeln lege ich mit den Leuten fest, die sie täglich anwenden. Die Software kommt zuletzt und folgt den Regeln, die im Lager schon funktionieren.
>
> Die Montage hat ihr Material dann zu Schichtbeginn.

### formulierung — ein Durchgang

Ohne `viktor-voice`, darum `anti-ai` direkt, ein Durchgang ohne Kritiker. Die
Verbotsliste lief als Suche über den Text: keine Treffer.

### schliff — Kürzungsprotokoll und Endtext

Vorher eine Strukturänderung, die keine Kürzung ist: der Beweis-Satz ist vor den Hauptsatz gerückt, weil der Fit-Kritiker die Zahl zweimal hinter dem Mobile-Knick fand.

**1 — Wiederholungen.** «mit den Leuten fest» → «mit denen fest» (steht schon im ersten Absatz). «und folgt den Regeln, die im Lager schon funktionieren» gestrichen; das Verb «folgt» trägt es allein.

**2 — Füllwörter und Übergänge.** «dann» aus «hat ihr Material dann zu Schichtbeginn». «Danach» vor «ordne ich die Lagerplätze».

**3 — Nebendetails.** Der zweite Beweis-Anker «bei einem Metallbauer sank die Suchzeit von 25 auf 6 Minuten pro Auftrag». «Regal um Regal». «täglich» in «die sie täglich anwenden». «oder zu spät kommissioniert».

**4 — Umständliche Formulierungen.** «Ich fange mit einer Woche im Lager an und arbeite mit» → «Ich arbeite eine Woche im Lager mit». «Das Lager solcher Betriebe ist über Jahre gewachsen … als Ganzes geplant hat es nie jemand» → «Solche Lager wuchsen über Jahre, nie als Ganzes geplant». «dass die zugesagten Liefertermine halten» → «dass Lieferzusagen halten», zugleich die Rückkehr zu deinem bestätigten Wortlaut.

| Element | Entwurfssatz | Satz im Endtext |
|---|---|---|
| Adressat | «… in Produktionsbetrieben so um …» | «Ich baue Lager und Materialfluss in Produktionsbetrieben so um …», gestützt durch «Bei einem Möbelhersteller mit 80 Mitarbeitenden» |
| Hauptleistung | «… so um, dass die zugesagten Liefertermine halten, und zwar mit den Leuten und der Software, die schon da sind.» | «… so um, dass Lieferzusagen halten, und zwar mit den Leuten und der Software, die schon da sind.» |
| Nutzen | «Die Montage hat ihr Material dann zu Schichtbeginn.» | «Die Montage hat ihr Material zu Schichtbeginn.» |
| Unterscheidender Beitrag | «Ich fange mit einer Woche im Lager an und arbeite mit, bevor ich plane.» + «Die Software kommt zuletzt und folgt den Regeln, die im Lager schon funktionieren.» | «Ich arbeite eine Woche im Lager mit, bevor ich plane.» + «… die vorhandene Software folgt zuletzt.» |

Der Endtext, 100 Wörter nach der Zählregel:

```
Bei einem Möbelhersteller mit 80 Mitarbeitenden stieg die Liefertreue in neun
Monaten von 78 auf 96 Prozent, gemessen im ERP des Kunden. Ich baue Lager und
Materialfluss in Produktionsbetrieben so um, dass Lieferzusagen halten, und
zwar mit den Leuten und der Software, die schon da sind.

Solche Lager wuchsen über Jahre, nie als Ganzes geplant: Material wird gesucht
oder doppelt bestellt.

Ich arbeite eine Woche im Lager mit, bevor ich plane. Ich ordne die Lagerplätze
nach Zugriffshäufigkeit neu und lege die Nachschubregeln mit denen fest, die
sie anwenden; die vorhandene Software folgt zuletzt.

Die Montage hat ihr Material zu Schichtbeginn.
```

### Auslieferung — Kriterien-Zeile und Entscheidungslog

```
Profil (Info): Fit ◐ · Correctness ◐ · Completeness ◐ · Coherence ◐ · Conformance ◐ (11 independent · 5 self-assessed)
```

#### Bestätigt
- Der Arbeitsauftrag in allen fünf Feldern (Leser, Ort, Verständnis, Entscheidung, bestehende Entscheide), 2026-09-24. Zählt als Fit-Instanz *fit-to-need*.
- «Ich baue Lager und Materialfluss so um, dass Lieferzusagen halten, und zwar mit den Leuten und der Software, die schon da sind.» — dein Wortlaut aus dem Feld Verständnis. Steht im Endtext, Absatz 1, mit dem einen Einschub «in Produktionsbetrieben», der den Adressaten setzt.

#### Verworfen
- **Struktur Pain-First** (Lage zuerst): der Fit-Kritiker setzte F2 auf FAIL, das stärkste Argument stand im vierten Absatz. Ersetzt durch Beitrag-First.
- **Beweis-Anker Metallbauer** (Suchzeit 25 → 6 Minuten) im Info-Text: ohne Auftragsvolumen kann der Leser ihn nicht in Stunden umrechnen, und zwei Zahlen passen nicht in 100 Wörter. Gehört in «Besondere Leistungen» — dort mit «durchschnittlich 25», sonst liest sich ein Mittelwert als Einzelwert.
- **Wirkungsaussage zu den Nachschubregeln** («damit nichts mehr doppelt bestellt wird»): kein Beweis-Anker misst Doppelbestellungen. Die Wirkung wäre nur gegen deine eigene Lagebeschreibung belegt, also ein Zirkel.
- **Kausal- und Dauerbehauptung** («Weil die neue Ordnung aus dem Ablauf stammt, in dem ich mitgearbeitet habe, hält sie im Betrieb»): kein Element trägt das «darum» und die Dauer.
- **Schlusssatz «ein neues System verkaufe ich nicht»**: der Text endete auf einer Verneinung. Die Aussage steht jetzt positiv im ersten Absatz.
- **Titel «Senior Consultant Operations Excellence»**: Etikett ohne Wirkungsnachweis.
- Werdegang, Fachartikel, Dozentur, Green Belt, Verbandsvorstand, Erfa-Kreis, Rechtsform: nicht in die Info, sie haben ihr eigenes Feld.

#### Offen — hier brauche ich dich
1. **Nächster Schritt fehlt.** Beide Fit-Kritiker sagen dasselbe: der überzeugte Leser weiss nicht, wofür er anfragt. Im Inventar steht nichts über Format, Dauer, Kosten oder Einstieg, darum habe ich nichts erfunden. Sag mir, wie ein Erstgespräch bei dir abläuft, und ich baue es ein — dafür müsste etwa der Problem-Absatz weichen.
2. **Aufwand für den Kunden.** Der Kritiker fragt zweimal: Was kostet die Woche vor Ort an Zeit des eigenen Personals, und was bedeuten die neun Monate an Projektbelastung? Keine Quelle im Inventar.
3. **Die Alternative des Fit-Kritikers.** Er will zusätzlich «und zwar mit den Leuten und der Software, die schon da sind» (12 Wörter) durch «ohne neue Software, ohne neue Leute» (6 Wörter) ersetzen. Das ist deine bestätigte Formulierung — die ändert nur dein Wort, darum liegt sie hier und nicht im Text.
4. **Grössenband.** «50 bis 300 Mitarbeitende» steht nicht im Text: der Correctness-Kritiker stuft Bandbreite, Branche und Raum als Inside-Out ein, die Aussenform ist die Rolle. Der Massstab kommt jetzt über «80 Mitarbeitende». Ein Betriebsleiter mit 250 Mitarbeitenden könnte sich ausserhalb verorten. Wenn du das Band oder «Deutschschweiz» sichtbar willst, kostet es zwei bis vier Wörter, und etwas anderes muss weichen.
5. **Partneranteil.** Laut PROFIL B6 laufen ERP-Anpassungen über zwei Partner. «Die vorhandene Software folgt zuletzt» ist darum als Reihenfolge-Prinzip formuliert und behauptet keine eigene Ausführung. Ob du den Partneranteil nennen willst, ist dein Entscheid.
6. **Beweis-Anker B5.3** (Elektronikfertiger, 2024) hat als einziger keine benannte Messquelle und keinen Betrag. Im Info-Text nicht verwendet; für «Besondere Leistungen» nachzutragen.
7. **Anker-Worte** in POSITIONING sind offen. Es wurde keiner erfunden.

Fit steht auf `◐`, nicht auf `✗`: F2 scheiterte zweimal, und was nach der
zweiten Runde übrig blieb, steht als *Offen* im Log (Punkte 1 und 3), statt ein
drittes Mal überarbeitet zu werden ([ref_kritik](ref_kritik.md#rounds)).
