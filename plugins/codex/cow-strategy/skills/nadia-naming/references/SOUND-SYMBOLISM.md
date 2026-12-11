---
name: naming-sound-symbolism
date: 2026-05-31
content_digest: sha256:c9c9db856600b6d6dd06ed22253df846e8b26eff1ccebd6f6b148d96ac91db87
---

# Sound Symbolism — Klang-Wirkung in Naming

Klang traegt Bedeutung. Dieses Knowledge-File beschreibt **wie** und gleichzeitig **mit welcher Verlaesslichkeit** das LLM Sound-Symbolism im Naming-Skill bewertet.

## Empirische Grundlage

### Sapir 1929 — Vokal-Symbolik

Edward Sapir zeigte, dass Vokale wahrgenommen werden mit Groessen-Konnotation:

- /i/ (wie in *Mini*, *Bit*) → klein, hell, schnell
- /a/ (wie in *Park*, *Karton*) → mittelgross, neutral
- /o/, /u/ (wie in *Bombe*, *Bulldoze*) → gross, dunkel, schwer

Replikation: ueber 50 Studien in verschiedenen Sprachen, Effekt robust aber klein.

### Koehler 1929 — Kiki / Bouba (Maluma / Takete)

Wolfgang Koehler stellte Probanden zwei abstrakte Formen vor — eine spitze (sternfoermig), eine runde (amoebenartig) — und liess sie eine zwei Nonwords zuordnen ("Kiki" und "Bouba"). Mehr als 95 % Prozent (cross-cultural) ordnen Kiki der spitzen Form zu, Bouba der runden.

**Mechanismus:** Plosive (/k/, /t/, /p/) sind artikulatorisch "scharf"; Sonoranten (/m/, /l/, /b/ vor Vokal) sind artikulatorisch "rund". Das Gehoer und das Auge nutzen einen gemeinsamen "Eckigkeit/Rundheit"-Code.

### Ramachandran / Hubbard 2001, Lockwood / Dingemanse 2015

Replikation und Erweiterung. Sound-Symbolism ist empirisch belegt, aber statistisch — die Effekte sind klein, kulturell ueberlagerbar, kontextabhaengig.

## Lexicon-Methodik — die Praxis

David Placeks Firma Lexicon Branding (gegruendet 1982) hat unter anderem **BlackBerry, Swiffer, Pentium, Dasani, Sonos, Subaru, OnStar, Febreze, Impala** entwickelt. Lexicon-Methodik:

1. **Klang-Briefing.** Welcher Affekt soll der Name tragen — schnell, weich, premium, technisch, fluessig, fest?
2. **Phonem-Pool.** Pro Affekt-Cluster ein Pool von Phonemen mit empirisch belegter Konnotation:
   - **Schnell, scharf, technisch:** Plosive (/k/, /p/, /t/, /g/, /d/, /b/), kombiniert mit kurzen Vokalen (/i/, /e/)
   - **Weich, sanft, vertraut:** Sonoranten (/l/, /m/, /n/, /r/), kombiniert mit offenen Vokalen (/a/, /o/)
   - **Fluessig, leicht, sauber:** Frikative (/s/, /f/, /sh/), kombiniert mit langen Vokalen
3. **Linguistic Panel** in 10–14 Sprachen — pruefen, ob der Klang in jeder Zielsprache traegt oder kollidiert.
4. **Sound-Symbolism-Test** mit Probanden — kontrollierte Wahrnehmungs-Studie pro Kandidat (typisch n = 100+).

Klassische Lexicon-Wirkungen:
- **BlackBerry:** Plosive + Beere → die Tasten sind die Beeren-Bestandteile, der Klang ist "knackig".
- **Swiffer:** Frikativ /sw/ + /f/ → klingt nach fliessendem Wischen.
- **Pentium:** Plosive + Latein-Anklang → Geschwindigkeit + Bildung.

## Was das LLM im Naming-Skill leisten kann

**Heuristisch — beratender Hinweis, kein PASS/FAIL.**

| Kann | Konkret |
|---|---|
| **Phonem-Kategorisierung grob** | "Der Name 'Brox' enthaelt 2 Plosive und einen kurzen Vokal — Klang-Charakter: scharf, technisch, schnell." |
| **Affekt-Brief-Abgleich** | "Brief verlangt 'weich, vertraut'. 'Brox' (plosiv-lastig) widerspricht; 'Lumen' (sonorant-lastig) passt." |
| **Sprach-Klang-Hypothese** | "In Japanisch klingt 'Brox' unueblich wegen der Konsonanten-Cluster /br/-/ks/." |

**Kann das LLM nicht zuverlaessig:**

- **Exakte IPA-Transkription** — fehleranfaellig, vor allem bei fremdsprachigen Phonemen.
- **Quantitative Wirkungs-Messung** — keine Skala, keine Zahlen.
- **Reproduzierbarkeit** — gleicher Input zu unterschiedlicher Zeit kann unterschiedliche Bewertung produzieren.
- **Kulturelle Konnotation in Tiefe** — was klingt in Mandarin "premium"? Fragen Sie Lexicon, nicht ein LLM.

## Operationalisierung im Skill

**In der `generation`-Referenz** (Technik "Sound-First"): Phonem-Muster als Generation-Anker — "Generiere 30 Kandidaten mit dominanten Plosiven und kurzen Vokalen fuer den Affekt 'schnell, technisch'." Output ist eine Hypothese, keine garantierte Wirkung.

**In der `validation`-Referenz** (Sub-Schritt "Sound-Symbolism-Heuristik"): Pro Shortlist-Kandidat eine kurze Klang-Charakterisierung mit Abgleich gegen Brief-Tonalitaet. **Kein PASS/FAIL** — die Bewertung geht in den Neumeier-7-Punkt "Likability" als beratender Input ein, nicht als separater Test.

**In der `hard-scrutiny`-Referenz:** **Kein** Sound-Symbolism-Test. Die Pflicht-Tests des Hard-Scrutiny sind beobachtbar (Bumper-Sticker, Mom-Test) oder messbar (Confusion-Risk, Memorability ueber Distinctiveness). Sound-Symbolism ist zu weich fuer ein Pflicht-Pass.

## Out-of-Scope-Empfehlung

Bei Premium-Naming oder global vermarkteten Marken: **Lexicon Branding** oder vergleichbares Panel beauftragen. Der Skill liefert die Klang-Hypothese; das Panel liefert die belegte Wirkung. Das ist nicht Skill-Schwaeche, sondern Disziplin-Grenze — ein LLM kann keine Wahrnehmungs-Studie ersetzen.

## Quellen

- Sapir, Edward: "A Study in Phonetic Symbolism". *Journal of Experimental Psychology*, 1929.
- Koehler, Wolfgang: "Gestalt Psychology". Liveright, 1929.
- Ramachandran, V. S. / Hubbard, E. M.: "Synaesthesia — A Window into Perception, Thought and Language". *Journal of Consciousness Studies*, 2001.
- Lockwood, Gwilym / Dingemanse, Mark: "Iconicity in the Lab — A Review of Behavioral, Developmental, and Neuroimaging Research into Sound-Symbolism". *Frontiers in Psychology*, 2015.
- Lexicon Branding: David Placek, Methodologie-Uebersichten. https://www.lexiconbranding.com/

<!-- Stage-1a-Stub: Die Phonem-Pools (plosiv, sonorant, frikativ) koennen in Stage-1b mit IPA-Beispielen vertieft werden. Jetzt heuristisch-textuell. -->
