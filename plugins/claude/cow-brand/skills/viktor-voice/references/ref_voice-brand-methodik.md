---
name: ref_voice-brand-methodik
conrica_dev_id: 20260622-070100250-5AAtFmG4ZDECC
description: Die Voice-Brand-Methodik — wie Voice (Klang) und Brand (Wording) auf
  Texte angewandt werden, Render-Sequenz und Cascade anti-ai ⊆ voice.
locale: de-CH
lifecycle: o1:new
derives_from:
- bok_voice-fingerprint
- bok_brand-structure-layers
- bok_personal-brand-definition
derives_from_digest:
  bok_voice-fingerprint: sha256:1f073cace8c290d8dc142ec0d7f10e6eb2a1c126922df53e1ac8ba6b92c14b78
  bok_brand-structure-layers: sha256:8f6026f67b811a87b0deac7d7a65c75bc8cf62060d9968abdcc1477859201255
  bok_personal-brand-definition: sha256:d06ae1a7e04a9cb5b3cf10fe9d87b38142a93a316a74e3eca340bb096281aaec
content_digest: sha256:b21b839fc496c5f3a8406344ff8830b6f9a6c8317b290bd8185e147587a03422
---

# brand-voice — voice-brand-methodik

Die angewandte Form der Methodik: **Voice** ist, wie ein Text klingt, **Brand**
ist, welche Wörter er benutzt. Beides ist Render, nicht Substanz — dieser Skill
formt einen vorhandenen Text, er erfindet keinen Inhalt. Alle Daten, auf die die
Pässe zugreifen, kommen read-only aus dem Contract `ct_brand-voice`; geschrieben
wird dort nichts. Wer die Definition erzeugt oder ändert, ist
`bruno-branding`, nicht dieser Skill.

## Render-Sequenz

Bei Publikationstexten läuft die Sequenz **Voice-Pass → Brand-Pass →
Anti-AI-Lint**, in dieser Reihenfolge und vollständig.

| Pass | Was er verändert | Woraus er liest |
|---|---|---|
| **Voice-Pass** | Stimme, Satzbau, Rhythmus, Register — der Klang | `voice_fingerprint` bei 1:1-Render, sonst die vollen Voice-Regeln der Definition |
| **Brand-Pass** | Wortwahl, Tagline, Anker, Plattform-Form — das Wording | `wording_inventory`, `anker_worte`, `anti_wording`, `plattform_regeln`, `discretion_rules` |
| **Anti-AI-Lint** | entfernt KI-Spuren am fertigen Text | delegiert an `anti-ai` |

Die Reihenfolge ist nicht beliebig. Der Voice-Pass setzt den Klang, der
Brand-Pass setzt darauf die Begriffe, und der Anti-AI-Lint arbeitet am fertigen
Ergebnis — er läuft **zuletzt**, weil er sonst Formulierungen entfernen würde,
die erst die späteren Pässe erzeugen. Ein vorgezogener Lint ist ein Fehler, kein
Vorsprung.

**Wann der volle Pass Pflicht ist:** bei allem mit Brand-Wirkung — LinkedIn-Posts,
About- und Speaker-Bios, Presse-Texte, Web-Hero, Hauptpublikationen. Bei
1:1-Korrespondenz mit niedrigen Stakes genügt die verdichtete Approximation
(`voice_fingerprint`); sie ist ausdrücklich **kein** Vollersatz. Wer unsicher
ist, rendert voll — die Approximation spart Tokens, nicht Verantwortung.

## Cascade `anti-ai ⊆ voice`

Die Anti-AI-Regeln sind eine Teilmenge der Voice-Regeln, nicht eine zweite,
konkurrierende Instanz. Wo die Voice-Definition ein Wort oder Muster **bewusst**
zulässt, das auf der Anti-AI-Liste steht, gewinnt Voice. Die Ausnahme ist
deklariert, nicht improvisiert: sie heisst `voice_opt_out` und steht in der
Definition, nicht im Prompt.

- Kein `voice_opt_out` in der Definition → der Anti-AI-Befund gilt, der Text wird
  geändert.
- `voice_opt_out` vorhanden und einschlägig → das Muster bleibt stehen; im
  Audit-Befund wird der Opt-out genannt, damit die Abweichung sichtbar ist.
- `anti_wording` wird von `voice_opt_out` **nicht** aufgehoben. Die Anti-Liste
  der Brand ist enger als die Anti-AI-Liste und sticht sie.

## Voice-Schichten und Dosis

Die Schicht wird **vom aufrufenden Skill gesetzt**, nicht von `viktor-voice`
geraten. Sie bestimmt die Dosis — wie stark Voice und Brand durchschlagen dürfen.

| Schicht | Typischer Aufrufer | Voice-Dosis | Brand-Pass |
|---|---|---|---|
| `public-voice` | Struktur-Skills für Publikationstexte | voll | vollständig, Anti-AI-Lint Pflicht |
| `profile-bio` | `polly-positioning` für About, Kurzprofil, Speaker-Bio | mittel | Positionierung und Beweis-Anker, wenig Sprachfärbung |
| `concept-voice` | Fach-Skills für Konzepte, Angebote, Fachtexte | niedrig bis mittel | Begriffsdisziplin und Anti-Liste, keine Hooks |
| `correspondence` | Korrespondenz im Create-Modus (Mail, Chat, DM) | niedrig bis minimal | nur Anti-Liste und Diskretion; Subtypen siehe eigene Reference |
| `neutral` | interne Notizen, reine Sachtexte | aus | keiner; es gilt nur die Sprachkonvention |

Fehlt die Angabe, gilt die **niedrigste** Dosis, die den Job erfüllt — nicht die
höchste, die erlaubt wäre.

## Die Regeln des Render-Pass

### Individuelle Stimme bewahren

Die Stimme des Autors ist das Ziel des Renders, nicht sein Material. Angewandte
Form: **niedrigste Voice-Dosis, die den Job erfüllt.** Der Pass ändert so wenig
wie möglich, und was er ändert, begründet er im Audit-Befund. Ein Text, der nach
dem Pass nach dem Skill klingt statt nach dem Autor, ist überrendert — das ist
ein Fehler des Passes, keine Eigenschaft der Voice.

### Tonalität

Die Tonalität ist **kontextabhängig deklariert**, nicht pauschal. Die Definition
führt Voice-Attribute, Ist/Ist-nicht-Dimensionen und Ton-Variationen pro Kontext;
der Pass wählt die Variation, die zur gesetzten Schicht gehört, und hält sie über
den ganzen Text durch. Angewandte Form: **eine Tonalität pro Text**, kein Wechsel
zwischen Absätzen. Gibt es für den Kontext keine Variation, wird die nächst
neutralere genommen, nicht die auffälligere.

### Anti-Wording

`anti_wording` ist **intern und wird nie gerendert** — weder als Wort noch als
Kommentar, dass ein Wort vermieden wurde. Angewandte Form: der Brand-Pass
**ersetzt** einen gelisteten Begriff durch den Begriff aus dem
`wording_inventory`, der dieselbe Sache benennt; er markiert ihn nicht und fragt
nicht nach. Gibt es keinen Ersatz, wird die Aussage umformuliert, bis sie ohne
den Begriff steht. Bei mehreren Anti-Listen (persönliche Brand und Dach-Brand)
gilt die Vereinigung — die strengere Liste gewinnt.

### Tagline-Wahl

Die Tagline ist ein **Pflicht-Baustein der Brand-Definition** und hat Kandidaten,
keine einzige feste Form. Angewandte Form: der Kontext wählt — Kanal, Länge und
Adressat entscheiden, welche Tagline gerendert wird und ob überhaupt eine
gerendert wird. Die Kandidaten liegen im Instanz-Asset
`brand-profile_{{USER}}.yaml` bei den Nutzerdaten, nicht im Skill. Keine passende
Kandidatin → **keine Tagline**, statt eine zu formulieren; eine erfundene Tagline
wäre Substanz, und Substanz erfindet dieser Skill nicht.

### Anker-Render-Logik

Anker-Worte und Messaging-Anker sind die wiedererkennbaren Kernbegriffe der
Brand. Angewandte Form: der Brand-Pass rendert sie **dosiert und an der Stelle,
an der die Aussage sie trägt** — nicht als Schlagwortliste und nicht in jedem
Absatz. Die Anker sind hierarchisch: der Leitbegriff steht einmal, die
untergeordneten stützen ihn. Ein Anker ohne Beweis im Text ist Werbung; dann
bleibt der Anker weg. Die Anker-Texte selbst stammen aus der Definition
(`anker_worte`), ihre Reihenfolge und Häufigkeit entscheidet der Pass.

### Plattform-Regeln — die Grenze

Hier laufen zwei Dinge zusammen, die getrennt bleiben müssen:

- **Die technischen Beschränkungen des Mediums** — Zeichenzahl, Cutoff, erlaubte
  Auszeichnung — gehören dem Skill, der das Artefakt verantwortet. `viktor-voice`
  liest sie, setzt sie aber nicht.
- **Die Plattform-Politik des Nutzers** — was er auf welchem Kanal tut und lässt
  — steht als `plattform_regeln` in der Brand-Definition und ist für den
  Brand-Pass **harte Nebenbedingung**, nicht Empfehlung.

Angewandte Form: bei Konflikt gewinnt die engere Regel. Verlangt die Definition
etwas, das das Medium technisch nicht zulässt, wird **nicht** gerendert, sondern
der Konflikt gemeldet — der Pass löst ihn nicht selbst auf.

## Herkunft

Nach ADR-0013 Option D: die Bodies of Practice führen das Wissen, die Reference
führt die angewandte Form. Von Hand gegen `codex/bok/` geschrieben sind die
Render-Sequenz und die sechs Regeln des Render-Pass:

- `bok_voice-fingerprint` — Dosis-Logik, Kanal-Prüfung 1:1 gegen Publishing, die
  Approximation als Nicht-Vollersatz, Anti-AI-Querbezug.
- `bok_brand-structure-layers` — Schicht 3 (Verbal Identity): Voice-Attribute,
  Voice-Dimensionen, Ton-Variationen, Tagline, Messaging-Anker und
  Messaging-Architektur, Wording-Inventory, Anti-Liste.
- `bok_personal-brand-definition` — die Pflicht-Bausteine der Berater-Brand
  (Tagline mit Edge, Wording-Inventory, Anti-Liste, Plattform-Regeln) und die
  Diskretions-Logik hinter `discretion_rules`.

Nicht aus `codex/bok/` stammen:

- **Die Cascade `anti-ai ⊆ voice` mit `voice_opt_out`** — sie steht in der L1
  dieses Skills und ist hier ausformuliert.
- **Die Tabelle der fünf Voice-Schichten und ihre Dosis-Abstufung**, samt der
  Dosis-Abstufung für Korrespondenz — Vorbild ist der Abschnitt
  *Voice-Schichten* in `brand-voice-generator/references/ref_generation`.
  Eigentümer dieses Materials ist `bruno-branding`.
- **Die drei Korrespondenz-Subtypen `relational` / `transactional` /
  `sensitive`** — vom Owner am 2026-09-22 entschieden (WP-958, Q2 Option b).

Die Felder, aus denen die Pässe lesen, sind im Contract `ct_brand-voice`
deklariert; er ist verbindlich für die Namen, diese Reference für die Anwendung.
