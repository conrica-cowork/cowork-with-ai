
# persona-kmu-berater

Persona-Pack fuer `profil`. Keine Capability-Referenz — eine **Kontext-Referenz**: es
liefert den persona-spezifischen Sprachraum und einen synthetischen Referenz-Render, den die funktionalen
Referenzen (`intake`, `master-diagnose`, `profiltext` …) heranziehen, wenn diese Persona
aktiv ist. Andere Personas (z. B. `tech-founder-coach`, `konzern-hr-berater`) sind
eigene Persona-Packs — keine eigenen Builds. Per L2 wird nur die aktive Persona geladen.

## Persona-Definition

**kmu-berater** — Beratungs-Persona fuer Verwaltungsraete, CEOs und
Geschaeftsleitungs-Mitglieder in inhaber- oder familiengefuehrten Schweizer
Mid-Market-Unternehmen.

## Sprachraum-Default

`WEN-Sprachraum-Klasse` = **KMU-Bestand**. Nuechterne, bestandsorientierte
Sprache; keine heroischen oder Startup-Begriffe. "Zukunftsfaehigkeit" statt
"Zukunftskraft"; "Tragfaehigkeit", "Halt", "Souveraenitaet" statt "Hoehenflug",
"Erfolg", "Wachstum". Detail-Klassen: `bruno-branding`.

## Synthetischer Referenz-Render — linkedin-about (Beispiel)

**Synthetisch, ein Beispiel, keine Vorlage.** Der Render nennt keine reale
Person, keine Firma und keine Methoden-Marke. Er zeigt, wie ein Text fuer diese
Persona aussehen kann; er ist nicht der Text, den eine bestimmte Person
schreiben soll.

Headline:

> Beratung fuer Verwaltungsraete und CEOs | Vorlagen, die im Gremium tragen | Tragfaehigkeit. Halt. Verlaesslichkeit.

About (92 Woerter nach der [Zaehlregel](../references/ref_phasen.md#counting-rule), Pain-First):

```
In vielen Verwaltungsraeten liegt die Strategie seit Jahren im selben Ordner, und das Tagesgeschaeft fuellt die Agenda.

Ich arbeite mit Verwaltungsraeten und CEOs inhabergefuehrter Firmen und bereite mit ihnen die zwei, drei Entscheide vor, die fuer die naechsten Jahre zaehlen.

Wir legen offen, auf welchen Annahmen eine Vorlage steht, pruefen die heikelste zuerst im Kleinen und halten fest, wer was bis wann entscheidet. So wird aus einer langen Traktandenliste eine kurze.

Am Ende der Sitzung liegt ein Beschluss auf dem Tisch, den alle mittragen und am Montag noch vertreten.

Tragfaehigkeit. Halt. Verlaesslichkeit.
```

Was dieser Render zeigt, je an der Zeile, die es zeigt:

- (a) **Das Problem als Beobachtung, ohne Hook-Frage** — Absatz 1: "liegt die
  Strategie seit Jahren im selben Ordner, und das Tagesgeschaeft fuellt die
  Agenda." Keine Frage, und keine Verneinung, die eine Gegenbehauptung
  vorbereitet.
- (b) **Der Leser als Rolle, nicht als Marktsegment** — Absatz 2: "mit
  Verwaltungsraeten und CEOs inhabergefuehrter Firmen".
- (c) **Die Methode ueber ihre Wirkung, ohne Herkunft und ohne Marke** —
  Absatz 3: "legen offen, auf welchen Annahmen eine Vorlage steht, pruefen die
  heikelste zuerst im Kleinen und halten fest, wer was bis wann entscheidet."
- (d) **Das Ergebnis als Bild** — Absatz 4: "Am Ende der Sitzung liegt ein
  Beschluss auf dem Tisch, den alle mittragen und am Montag noch vertreten."
- (e) **Anker als Wert fuer den Kaeufer, im KMU-Bestand-Register** — Absatz 5:
  "Tragfaehigkeit. Halt. Verlaesslichkeit." Drei Worte aus dem Sprachraum oben,
  jedes etwas, das der Verwaltungsrat bekommt.
- (f) **Was bewusst fehlt** — kein Werdegang, keine Universitaeten, keine
  Kundenliste, kein Call-to-Action; sie gehoeren in Experience und Featured.

## Akzeptanz-Kontext

Wird diese Persona aktiv, gilt der KMU-Bestand-Sprachraum oben als Referenz; der
Render ist ein Beispiel dafuer, keine Vorlage und kein Massstab fuer einen
bestimmten Text. Kein Test liest dieses Asset: `test_anker_inkonsistenz` traegt
seinen eigenen Input.
