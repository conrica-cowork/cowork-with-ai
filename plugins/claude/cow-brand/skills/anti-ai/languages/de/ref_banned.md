---
description: Verbotsliste — die KI-typischen Wörter, Floskeln und Konstruktionen im
  Deutschen, je mit Ersatz und Stärkemarke.
lifecycle: o1:new
name: ref_banned
locale: de-CH
conrica_dev_id: 20260617-143857292-8g5vfLvCkeFRG
content_digest: sha256:78fe23988c5043ed824c24a4c3f31832c6e4210132c1abc46c75873c9367ea2a
---

# anti-ai — Banned list

Dies ist eine Liste, keine Kategorienübersicht: **103 Einträge** — 95 lexikalische (Wörter und feste Floskeln) und 8 Konstruktionen —, jeder mit Ersatz und Stärkemarke, aufgenommen nach der **Aufnahmeregel** unter *Admission*. **34 sind `hart`, 69 sind `Tendenz`.** Grundlage ist beobachteter deutschsprachiger Modell-Output, gelesen gegen die Geschäftssprache, die in der Schweiz tatsächlich geschrieben wird — keine externe Wortliste, kein Bezugsdokument im Repository.

**Stärke.** `hart` — nie zulässig, keine Abwägung. `Tendenz` — eine Voreinstellung, die zu schlagen ist: sie darf stehen bleiben, wo sich der Grund nennen lässt.

## Admission

Die Aufnahmeregel. Ein Eintrag kommt nur auf die Liste, wenn **alle vier** Bedingungen zutreffen. Wer die Liste erweitert, wendet denselben Test an.

1. **Überproduktion, nicht Abneigung.** Der Eintrag ist einer, zu dem ein Modell beim Schreiben auf Deutsch häufiger greift, als eine schreibende Person es täte. Ein Wort, das bloss unbeliebt, zu formell oder nicht markenkonform ist, ist Sache von `brand-voice` — nicht dieser Liste.
2. **Ein Ersatz, der nichts verliert.** Er steht in der Spalte *Ersatz*, als Wort oder als Anweisung zu streichen. Gibt es keinen, war der Eintrag im Text nötig: dann gehört er nicht auf die Liste.
3. **Eine genannte Grenze.** Die Bedingung, unter der dasselbe Wort legitim ist und nicht gemeldet wird — Fachbegriff im eigenen Gebiet, Eigenname, oder schlicht das richtige Wort. Umstrittene Einträge führen sie in der Spalte *Grenze*. Für die ganze Liste gilt: Zitate, Eigennamen und Produktnamen sind fremder Wortlaut und werden nicht erfasst.
4. **Im Deutschen belegt, nicht übersetzt.** Ein Eintrag steht hier, weil er im Deutschen für ein Schweizer Publikum auffällt — nicht, weil er ein englisches Tell abbildet. Die englische Liste ist eine eigene Datei mit eigenen Einträgen.

## Dead vocabulary

| Wort | Ersatz | Stärke | Grenze — kein Befund, wenn |
|---|---|---|---|
| nahtlos | reibungslos; oder das Verhalten nennen | `Tendenz` | wörtlich gemeint, wo eine Naht fehlt |
| robust | stabil; oder sagen, was es aushält | `Tendenz` | Fachbegriff in Statistik und Konstruktion |
| ganzheitlich | aufzählen, was abgedeckt ist | `Tendenz` | Fachname, z. B. ganzheitliche Medizin |
| umfassend | den Umfang beziffern | `Tendenz` | — |
| vielfältig | die Arten aufzählen | `Tendenz` | — |
| zahlreich | die Zahl nennen | `Tendenz` | — |
| innovativ | sagen, was neu ist | `Tendenz` | Eigenname, z. B. Innovationspark |
| wegweisend | streichen; den Fakt nennen | `Tendenz` | — |
| zukunftsweisend | streichen | `Tendenz` | — |
| transformativ | die Veränderung nennen | `Tendenz` | — |
| disruptiv | die Marktwirkung nennen | `Tendenz` | — |
| beispiellos | die Zahl nennen | `Tendenz` | — |
| unverzichtbar | sagen, was ohne es ausfällt | `Tendenz` | — |
| unerlässlich | nötig | `Tendenz` | — |
| essenziell | nötig; zentral | `Tendenz` | — |
| entscheidend | sagen, was es entscheidet | `Tendenz` | — |
| massgeblich | hauptsächlich; oder den Anteil nennen | `Tendenz` | Amtssprache, z. B. massgebendes Recht |
| nachhaltig | dauerhaft; oder die Wirkungsdauer nennen | `Tendenz` | ökologische Nachhaltigkeit als Fachbegriff (ESG, Reporting) |
| proaktiv | von uns aus; vorher | `Tendenz` | — |
| agil | schnell; anpassungsfähig | `Tendenz` | agile Methoden (Scrum, SAFe) als Fachbegriff |
| dynamisch | streichen | `Tendenz` | Fachbegriff, z. B. dynamische Preise |
| zielführend | sagen, wohin es führt | `Tendenz` | — |
| Mehrwert | den Nutzen beziffern | `Tendenz` | — |
| Synergien | sagen, was zusammenwirkt | `Tendenz` | — |
| Potenzial | sagen, was möglich wird | `Tendenz` | Physik und Elektrotechnik |
| Herausforderung | Problem; Hürde; oder das Problem nennen | `Tendenz` | wo wirklich eine Aufgabe und kein Problem gemeint ist |
| Ökosystem | Umfeld; die Beteiligten nennen | `Tendenz` | Biologie |
| Landschaft (bildlich) | Markt; Branche | `Tendenz` | Geografie |
| Reise (bildlich) | Ablauf; Projekt | `Tendenz` | eine echte Reise |
| Säule, Baustein (bildlich) | Teil; Bereich | `Tendenz` | Bauwesen |
| beleuchten | zeigen; prüfen | `Tendenz` | Licht im Wortsinn |
| navigieren | bewältigen; oder die Handlung nennen | `Tendenz` | Schifffahrt, Luftfahrt, Software-Navigation |
| optimieren | sagen, was besser wird und um wie viel | `Tendenz` | mathematische Optimierung als Fachbegriff |
| skalieren | wachsen; oder die Last nennen | `Tendenz` | technische Skalierung |
| intuitiv | beschreiben, was ohne Erklärung geht | `Tendenz` | — |
| benutzerfreundlich | das Merkmal nennen (drei Klicks statt zehn) | `Tendenz` | — |
| leistungsstark | die Leistung beziffern | `Tendenz` | — |
| hochmodern, modernste | Baujahr oder Version nennen | `Tendenz` | — |
| signifikant | die Zahl nennen | `Tendenz` | statistische Signifikanz als Fachbegriff |

## Filler phrases

| Floskel | Ersatz | Stärke | Grenze — kein Befund, wenn |
|---|---|---|---|
| *Es ist wichtig zu beachten, dass* | streichen; die Aussage steht danach | `hart` | — |
| *Es sei darauf hingewiesen, dass* | streichen | `hart` | — |
| *Es gilt zu beachten, dass* | streichen | `hart` | — |
| *Zusammenfassend lässt sich sagen* | streichen; mit der Zusammenfassung beginnen | `hart` | — |
| *Abschliessend lässt sich festhalten* | streichen | `hart` | — |
| *In diesem Beitrag zeigen wir* | mit dem Inhalt beginnen | `hart` | — |
| *In der heutigen schnelllebigen Welt* | streichen | `hart` | — |
| *In der heutigen Zeit* | streichen | `hart` | — |
| *Im digitalen Zeitalter* | streichen | `hart` | — |
| *Nie war es wichtiger* | streichen | `hart` | — |
| *Tauchen wir ein*, *Lassen Sie uns eintauchen* | mit der Sache beginnen | `hart` | — |
| *Werfen wir einen Blick auf* | den Gegenstand als Titel setzen | `hart` | — |
| *Wie wir alle wissen* | streichen | `hart` | — |
| *Seien wir ehrlich* | streichen | `hart` | — |
| *Eines ist klar* | streichen | `hart` | — |
| *Fakt ist* | den Fakt nennen | `hart` | — |
| *Die Wahrheit ist* | streichen | `hart` | — |
| *Die Antwort ist einfach* | antworten | `hart` | — |
| *Gerne*, *Natürlich*, *Selbstverständlich* als alleinstehender Einstieg | streichen; Chat-Register | `hart` | — |
| *Hier ist*, *Hier sind* als Einstieg | mit dem Inhalt beginnen | `hart` | — |
| *Ich hoffe, das hilft* | streichen | `hart` | — |
| *der Schlüssel zum Erfolg* | den Faktor nennen | `hart` | — |
| *Mehr denn je* | streichen | `Tendenz` | — |
| *Darüber hinaus* | Ausserdem; oder den Satz direkt anschliessen | `Tendenz` | — |
| *Des Weiteren* | streichen | `Tendenz` | — |
| *Ferner*, *Überdies* | streichen | `Tendenz` | — |
| *Letztendlich*, *Letztlich* | streichen; die Aussage direkt | `Tendenz` | — |
| *Im Wesentlichen* | streichen | `Tendenz` | — |
| *In gewisser Weise* | streichen | `Tendenz` | — |
| *Nicht zuletzt* | streichen | `Tendenz` | — |
| *Kurz gesagt* | streichen; der Satz danach ist die Aussage | `Tendenz` | — |
| *Mit anderen Worten* | einmal richtig sagen statt zweimal | `Tendenz` | wo eine Fachaussage bewusst übersetzt wird |
| *Auf den Punkt gebracht* | streichen | `Tendenz` | — |
| *Es liegt auf der Hand, dass* | streichen | `Tendenz` | — |
| *Herausforderungen meistern* | Problem und Lösung nennen | `Tendenz` | — |
| *den Weg ebnen für* | ermöglicht; führt zu | `Tendenz` | — |
| *das volle Potenzial ausschöpfen* | sagen, was möglich wird | `Tendenz` | — |
| *Dreh- und Angelpunkt* | Kern; Hauptgrund | `Tendenz` | — |
| *Deep Dive*, *in die Tiefe gehen* | im Detail | `Tendenz` | — |
| *Transparenz schaffen* | sagen, was sichtbar wird | `Tendenz` | — |
| *Gerne unterstützen wir Sie* | den nächsten Schritt nennen (was, bis wann, durch wen); sonst streichen | `Tendenz` | Korrespondenz, in der die Unterstützung ein benanntes Angebot ist |

## Hype

| Wort, Floskel | Ersatz | Stärke | Grenze — kein Befund, wenn |
|---|---|---|---|
| *Und das Beste daran* | streichen | `hart` | — |
| *Bleiben Sie dran* | streichen | `hart` | — |
| *Lassen Sie das kurz sacken* | streichen | `hart` | — |
| *Das verändert alles* | die Veränderung nennen | `hart` | — |
| bahnbrechend | sagen, was es kann | `Tendenz` | — |
| revolutionär | den Unterschied zum Vorgänger nennen | `Tendenz` | eine historische Revolution |
| Gamechanger | die Wirkung beziffern | `Tendenz` | — |
| einzigartig | sagen, was sonst niemand hat | `Tendenz` | belegte Alleinstellung, Quelle im Satz |
| weltweit führend | Rang und Quelle nennen | `Tendenz` | Rang und Quelle stehen im Satz |
| erstklassig | streichen | `Tendenz` | — |
| hervorragend | den Messwert nennen | `Tendenz` | — |
| beeindruckend | die Zahl nennen | `Tendenz` | — |
| bemerkenswert | streichen | `Tendenz` | — |
| boosten, Booster | erhöht um X | `Tendenz` | — |
| *massgeschneiderte Lösungen*, *passgenaue Lösungen* | sagen, was angepasst wird und woran | `Tendenz` | das Adjektiv im Wortsinn: Massanfertigung, Passung in der Fertigung |

## Negative parallelism (fatal)

Das verlässlichste KI-Signal: eine Rahmung verneinen, dann die korrigierte behaupten. Die Verneinung trägt keine Information — der Fix ist immer, sie zu streichen und direkt zu sagen, was es ist. Alle acht Formen sind `hart`.

| Konstruktion | Fix | Stärke |
|---|---|---|
| *Nicht X, sondern Y.* | die Verneinung streichen; nur Y sagen | `hart` |
| *Es ist nicht X. Es ist Y.* | mit Y beginnen | `hart` |
| *Es geht nicht um X, es geht um Y.* | mit Y beginnen | `hart` |
| *Das ist kein X. Das ist Y.* | Y behaupten, X weglassen | `hart` |
| *Das Problem ist nicht X. Das Problem ist Y.* | das Problem einmal nennen | `hart` |
| *Das ist nicht nur X. Das ist Y.* | Y nennen und belegen | `hart` |
| *Während X naheliegend scheint, ist es in Wahrheit Y.* | Y behaupten; der Scheineinwand trägt nichts | `hart` |
| *X? Nein. Y.* | Y als Aussage schreiben | `hart` |
