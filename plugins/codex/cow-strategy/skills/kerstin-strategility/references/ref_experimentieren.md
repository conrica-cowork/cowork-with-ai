---
name: ref_experimentieren
conrica_dev_id: 20260624-190133951-BeQhgUh5erfNn
purpose: 'Strategility-Referenz Experimentieren: Kontextbestimmung (Cynefin/Stacey),
  hypothesenbasiertes Vorgehen, Annahmen/Risiko-Turm, Hypothesen, Testformate, Entscheidungsverfahren,
  Hypothesen-Test-Canvas.'
locale: de-CH
lifecycle: o1:new
content_digest: sha256:20bc6d12ca88bc800154ab132ee97567e56507b1ab04765993549d34fd6e8028
---

# Experimentieren mit Entscheidungen

Die empirische Kernpraxis: bei Ungewissheit Entscheidungen in kleine, prüfbare
Schritte zerlegen und evidenzbasiert absichern. BoK: `bok_strategility-entscheidungsexperimente`.

> Originalabbildungen: `assets/figures/Abb_008_001.jpg` (Cynefin),
> `assets/figures/Abb_008_002.jpg` (Stacey), `assets/figures/Abb_008_003.jpg`
> (hypothesenbasiertes Vorgehen), `assets/figures/Abb_008_004.jpg` (erweiterter
> Risiko-Turm), `assets/figures/Abb_008_005.jpg` (Experimente priorisieren),
> `assets/figures/Abb_008_006.jpg` (Hypothesen-Test-Canvas).

## Schritt 1 — Entscheidungskontext bestimmen

**Cynefin** (Snowden, `assets/figures/Abb_008_001.jpg`):

- **Kompliziert → analysieren.** Modelle/Gesetzmässigkeiten erklären Ursache-Wirkung;
  mit Fachwissen, Analysen und Abklärungen Informationslücken schliessen. Mehrere
  richtige Lösungen, Expert:innen weitgehend einig. (z. B. Marktpotenzial-Abschätzung,
  Bau/Infrastruktur, Variation bestehender Technik — Big Design Upfront.)
- **Komplex → experimentieren.** Ursache und Wirkung erst im Nachhinein erkennbar,
  Faktorenzahl übersteigt die Analyse. Trial-and-Error, schrittweises Vorgehen. Keine
  eindeutig richtige Lösung, Expert:innen uneinig. (z. B. neue Märkte, neue Produkte.)
- Mischformen sind die Regel — beide Modi sind wertvoll; situativ wählen.

**Stacey** (`assets/figures/Abb_008_002.jpg`): Entscheidungen im Spannungsfeld
**Uneinigkeit × Ungewissheit**. Uneinigkeit bei Gewissheit → politisch/Kompromiss;
Einigkeit bei Ungewissheit → Analyse schafft Fakten, dann rational; **Uneinigkeit +
Ungewissheit → Spielfeld der agilen Strategiearbeit** (in kleinen Schritten Gewissheit
schaffen, Betroffene früh einbeziehen).

## Schritt 2 — Hypothesenbasiert vorgehen

`assets/figures/Abb_008_003.jpg`:

```
Ziel  →  folgenschwerste Annahmen  →  Hypothesen  →  Tests/Experimente
                                                          │
                          Entscheidung  ◄── Erkenntnisse ◄┘   (validiert / falsifiziert)
```

Jede Annahme mit klarem Ergebnis ist ein **Erfolg** — auch eine widerlegte. Fallstricke:
nur Bestätigungen als Erfolg werten; implizite Annahmen unhinterfragt lassen («Solution
looking for a Problem»).

## Schritt 3 — Annahmen treffen (Risiko-Turm)

Annahmen sichtbar machen und priorisieren mit dem **erweiterten Risiko-Turm**
(`assets/figures/Abb_008_004.jpg`, Vorlage `assets/annahmen-risiko-turm-template.md`):
Säulen = Risiko; kippt eine untere Säule, stürzt der Turm darüber. Priorisierung nach
**Schweregrad** (vertikal) und **Auswirkungszeitpunkt** (horizontal).

**Workshop «Annahmen priorisieren»:** einzeln Annahmen auf Zettel sammeln → einzeln nach
Schweregrad ordnen → reihum vertikal aufheften (höchster verbleibender Schweregrad
zuerst, von unten nach oben; umhängen bis Einigkeit, Strittiges ins Backlog) → ähnliche
konsolidieren → horizontal nach Auswirkungszeitpunkt aufreihen. **Zuerst adressieren:**
hoher Schweregrad + früher Zeitpunkt (Feld unten links).

## Schritt 4 — Hypothesen formulieren

Hypothese = Behauptung über den Zusammenhang zweier Faktoren. Schablonen:

- **Wenn … , dann …** — «Wenn wir 100 Interessenten ansprechen, dann gibt es einen Markt.»
- **Je … , desto …** — «Je mehr Anbieter in einen Markt eintreten, desto höher das Potenzial.»

Zu einer Annahme können mehrere Hypothesen gehören. Reihung im Strategility-Board nach
Folgenschwere = Priorisierung (oberste zuerst).

## Schritt 5 — Experimente & Tests durchführen

Kluge Reihenfolge in **drei Risikophasen** (`assets/figures/Abb_008_005.jpg`):

1. **Rasches Feedback vor quantitativen Ergebnissen** — einfache, qualitative Experimente.
2. **Geringe Fehlerkosten vor Genauigkeit** — leistbarer Verlust im Vordergrund.
3. **Belastbare Ergebnisse** — teure, folgenschwere Experimente erst bei genug Gewissheit.

| Format | Charakter |
|---|---|
| **Friends & Family** | 10–20 qualitative Gespräche aus dem Netzwerk; wenige Stunden |
| **Umfrage** | quantitativ, standardisiert; Detailfragen, Suchfeld eingrenzen |
| **A/B-Test** | zwei Varianten, grosse Zielgruppe; quantitativ; Verhalten ≠ Aussage |
| **Fake Door** | nicht existentes Angebot vortäuschen (Landingpage); echtes Interesse messen |
| **Mechanical Turk** | Bestandteil per Umgehungslösung (manuell) bereitstellen; Investition aufschieben |
| **Vorverkauf** | vertragliche Reservierung; Absatz & Preis testen, Produktion finanzieren |
| **Pop-up-Verkauf** | befristetes Angebot auf Leerfläche; Markt/Zielgruppe/Ort testen |
| **Softlaunch** | leise Einführung; Qualität sichern, Skalierung vorbereiten |

## Schritt 6 — Erkenntnisse & Entscheidung

Aus den Resultaten: **weiterfahren** (Annahme bestätigt — riskantere Hypothesen folgen),
**Sackgasse** (Annahme verworfen — Strategie/Stossrichtung/Element/Umsetzung überarbeiten,
ggf. **pivotieren**) oder **abtiefen** (Annahme teilweise bestätigt — Kurskorrektur).

**Entscheidungsverfahren** (von rasch/gering-partizipativ zu langwierig/umfassend):

- **Konsultativer Einzelentscheid** — Enabler entscheidet auf Basis von Transparenz/
  Konsultation; empfohlen bei **Dringlichkeit**.
- **Konsent** — kommt zustande, solange **kein schwerwiegender Einwand** vorliegt
  (Beteiligte tragen mit). Moderiert: Antrag → Verständnisfragen → Einwände →
  Lösungsvorschlag → neuer Antrag.
- **Konsens** — kommt bei **Zustimmung** zustande (Einstimmigkeit/Mehrheit festlegen).

Bei Uneinigkeit festigen Konsens/Konsent den Status quo → bei Dringlichkeit
konsultativer Einzelentscheid. **Affektbilanz** (Storch): in Minuten spontane
Zustimmung/Ablehnung auf zwei Skalen erfassen, Ursache ergründen, dann entscheiden.

## Klammer — Hypothesen-Test-Canvas

`assets/figures/Abb_008_006.jpg`, Vorlage `assets/hypothesen-test-canvas-template.md`:
hält über Sprints und 1–3 Iterationen den Überblick. Enthält Orientierungsgrössen
(Mission/Vision/Stossrichtung), zu prüfende Annahmen (Status), Hypothesen (Status),
Experimente/Tests (Messgrössen, Status), Ergebnisse/Erkenntnisse, weitere Beobachtungen.
Laufend aktualisiert. Verantwortung: Hypothesen-Owner; Anleitung/Moderation:
Strategility-Master.

## Routing — wann diese Referenz

| Trigger | |
|---|---|
| «kompliziert oder komplex?», «Cynefin», «Stacey» | Kontext bestimmen |
| «Annahmen finden/priorisieren», «Risiko-Turm» | Annahmenarbeit |
| «Hypothese formulieren», «Wenn-dann/Je-desto» | Hypothesen |
| «welcher Test?», «A/B / Fake Door / Pop-up …» | Testwahl |
| «wie entscheiden?», «Konsent/Konsens», «pivotieren», «Affektbilanz» | Entscheidung |
| «Hypothesen-Test-Canvas» | Überblick/Steuerung der Exploration |
