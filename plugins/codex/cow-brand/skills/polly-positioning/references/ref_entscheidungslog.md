---
description: Das Entscheidungslog des Profiltext-Workflows — vier Listen (Bestätigt
  · Verworfen · Offen · Abweichung), in verstehen eröffnet und in schliff mitgeliefert;
  wie eine lokale Überarbeitung bestätigte Entscheide stehen lässt und wie eine Contract-Abweichung
  an pflege geht.
lifecycle: o1:new
locale: de-CH
name: ref_entscheidungslog
version: 0.1.0
id: 20260924-191443740-7WjfbWrv1o8oA
derives_from: []
content_digest: sha256:14d0d76a78ce358c6d7eb052db0d0befcb9ac7ff8ab4959422e820ce744162b4
---

# profile — Entscheidungslog

Das Log hält fest, was in diesem Lauf entschieden wurde, damit eine spätere
Überarbeitung es nicht stillschweigend zurücknimmt (FM-8, FM-9). Es wird in
`verstehen` eröffnet, wächst mit jedem Schritt und wird in `schliff` mit dem
Profil ausgeliefert. Es ist ein Protokoll, kein zweites Artefakt, und trägt
darum keine eigene Kriterien-Zeile. Dass aktuelle Entscheide älteren Referenzen
und Contracts vorgehen, steht im L1; hier steht, wie sie festgehalten werden.

## The four lists

| Liste | Was darin steht | Je Eintrag |
|---|---|---|
| **Bestätigt** | Aussagen und Formulierungen, die die Person bestätigt hat | der Wortlaut, die Sektion, wo er steht, und wann bestätigt |
| **Verworfen** | Varianten und Elemente, die nicht verwendet werden | die Variante und der Grund |
| **Offen** | Sachfragen, die nur die Person beantworten kann, und jede Instanz, die zweimal gescheitert ist ([ref_kritik](ref_kritik.md#rounds)) | die Frage, oder die Instanz mit beiden Befunden, und was die Antwort ändern würde |
| **Abweichung** | bewusste Abweichungen von älteren Referenzen oder Contracts | wovon abgewichen wird und warum; ändert es Positionierungs-Substanz, der Marker **Contract-Abweichung** |

Die Marker `[ENTSCHEIDUNG: …]` und `[QUELLEN-LÜCKE: …]` im Text verweisen auf
den Eintrag, der sie erklärt.

## Local revisions

Betrifft ein Feedback eine Sektion, bleibt jeder *Bestätigt*-Eintrag der anderen
Sektionen Wort für Wort stehen, weil eine lokale Änderung sonst eine bestätigte
Aussage anderswo überschreibt (FM-9). Einen bestätigten Eintrag ändert nur das
Wort der Person, und die Änderung steht dann als neuer Eintrag im Log.

Zu jeder Rückkopplung hält das Log fest, welcher Schritt wieder betreten und
welche Instanzen neu geprüft wurden ([ref_phasen](ref_phasen.md#rückkopplung)).

## Contract-Abweichung

Ein Entscheid, der ein `POSITIONING`-Feld inhaltlich ändert, ist eine
**Contract-Abweichung**. `profiltext` schreibt keinen Contract; der Eintrag geht
nach der Auslieferung an `pflege`, das ihn durch das
[Outside-In-Gate](ref_outside-in-gate.md) führt und erst nach Bestätigung der
Person schreibt (Invariante 3 und 5,
[ref_pflicht-invarianten](ref_pflicht-invarianten.md)).
