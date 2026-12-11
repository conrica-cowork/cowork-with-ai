---
name: ref_interview
conrica_dev_id: 20260715-115050054-6BB6HfTSooGqR
description: Fragenkatalog für den GENERATE-Modus in drei Blöcken (Marke & Publikum,
  Ton & Register, Konkretes) samt Durchführungsregeln für das Interview.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:1f7b8a1f544dc40aae12de9e6ee72db7f49c139b33af569ed22246defe5e9cf8
---

# Interview — Interview-Mechanik fuer Brand und Voice

Strukturiertes Interview, um Brand (Positionierung, Wording, Visual, Anti-Liste) und Voice (Schreibstil, Kanal-Templates) der Person oder Organisation zu destillieren. Dient dem **generate**-Modus von `bruno-branding`.

Output-Mechanik und Skill-Erzeugung stehen in [ref_generation](ref_generation.md). Hard-Tests, die der erzeugte Brand bestehen muss, in [ref_hard-tests](ref_hard-tests.md). Sprachraum-Klassen in [ref_sprachraum](ref_sprachraum.md).

---

## Vorgehen

### Phase 0: Pre-Interview

1. **User-Tag erfragen** (Pflicht). Social-Network-Identitaets-Handle (LinkedIn-Custom-URL, GitHub) — innerhalb der eigenen Organisation eindeutig. Vorschlag aus LinkedIn falls vorhanden.
2. **Sprachvariante klaeren** (CH/DE/AT).
3. **Sprachraum-Klasse waehlen** — KMU-Bestand / Konzern / Startup / Custom (siehe [ref_sprachraum](ref_sprachraum.md)). Wird gleich beim WEN-Block bestaetigt.
4. **Interview-Modus waehlen:**
   - Voll-Interview (Brand + Voice + Kanal, ~120-180 Min)
   - Express (Brand-Express + Voice-Express + Kanal, ~45 Min)
5. **Vorhandenes Material erfassen** — LinkedIn-Export, CV, alte Bios, Interview-Transkript, PROFIL/PERSONA aus Workspace. Bei reichhaltigem Material wird das Interview zur Hypothesen-Bestaetigung statt zum Voll-Frage-Set.

### Phase 1: Brand-Interview (NEU — Positionierung, Wording, Visual, Anti-Liste)

Sektionsweise. Detail-Fragen siehe **Brand-Interview-Sektionen** unten.

| Sektion | Fokus | Output landet in |
|---|---|---|
| B1 Onlyness-Positionierung | WER/WEN/WAS/WIE/WOFUER/WOW, anti_targets | `POSITIONING-{{USER_TAG}}.md` (Workspace, profil-Owner) |
| B2 Anker-Worte | Plattform-Linie und Buehnen-Linie als Master-Text | `POSITIONING-{{USER_TAG}}.md#Anker-Worte` |
| B3 Tagline und Edge | Tagline-Bibliothek mit Edge, Methoden-Marke optional | `brand-{{USER_TAG}}.yaml#tagline_library`, `#edge_metaphors` |
| B4 Messaging-Anker und Punkt-Stil | Wiederholungs-Saetze, Micro-Writing-Signatur | `brand-{{USER_TAG}}.yaml#messaging_anchors`, `#punkt_stil` |
| B5 Visual-Disziplin | Eigener Visual-Stack, falls vorhanden — sonst Dach-Brand-Standard (falls deklariert) oder als offen markieren. | `brand-{{USER_TAG}}.yaml#visual` (oder Verweis auf die Dach-Brand) |
| B6 Plattform-Regeln | Individuelle Regeln pro Plattform; falls eine Dach-Brand deklariert ist, deren Vorgaben als Basis. | `brand-{{USER_TAG}}.yaml#plattform_regeln` |
| B7 Anti-Liste (split) | anti_targets (strategisch — Auftrags-Typen + Themen) und anti_wording (linguistisch — Vokabular, KI-Spuren, Anti-Anker-Worte) | POSITIONING.anti_targets + brand-yaml.anti_wording |
| B8 Thought Leadership | Eigene Formate (Talks, Buch, Kolumne, Workshop) — optional; falls keine, als offen markieren | `brand-{{USER_TAG}}.yaml#thought_leadership` |

### Phase 2: Voice-Interview (7 Sektionen — Schreibstil)

Detail-Fragen siehe **Voice-Interview-Sektionen** unten.

| # | Sektion | Fokus |
|---|---|---|
| V1 | Beliefs and Contrarian Takes | Welche Ueberzeugungen praegen den Schreibstil? Haltung gegenueber dem eigenen Fachgebiet? |
| V2 | Writing Mechanics | Wie startet, gliedert, schliesst der User Texte? Bevorzugte Satzbau-Muster |
| V3 | Aesthetic Crimes | Was laesst den User sofort weiterscrollen? Welche Formulierungen sind tabu? |
| V4 | Voice and Personality | Humor, Skepsis, Verletzlichkeit, Selbstdarstellung — Persoenlichkeit im Text |
| V5 | Structural Preferences | Absatzlaengen, Listen, Zwischenueberschriften, Hashtag-Strategie |
| V6 | Hard Nos | Themen und Schreibansaetze, die der User nie nutzt |
| V7 | Red Flags | Wie erkennt der User Bullshit? Welche Signale sind Alarmstufe Rot? |

### Phase 3: Kanal-Erfassung (1:1-Kommunikation)

**AskUserQuestion:** Welche Kanal-Templates sollen ins Voice-Profil? — Optionen: Email | Chat (Teams/Slack/WhatsApp) | LinkedIn-Chat | Email + Chat | alle drei

User kann ergaenzen (z.B. WhatsApp separat). **Wichtig:** Publishing-Kanaele (LinkedIn-Post, Web-About) und Render-Targets (LinkedIn-About, Speaker-Bio) sind NICHT Teil dieser Erfassung — sie haben Patterns in den jeweiligen Fach-Skills.

Pro gewaehltem Kanal:

1. **Beispiele anfordern:** "Schick mir 2-3 echte Emails/Chat-Verlaeufe/DMs von dir aus den letzten 4 Wochen."
2. **Wichtigkeits-Frage:** "Was muss der Stil hier koennen? Was waere ein typischer Fehler einer KI in diesem Kanal?"
3. **Ergaenzendes Interview bei Luecken:** Eroeffnungs-Patterns, Schluss-Formeln, Verbindlichkeitsstufen, typische Wendungen.

### Phase 4: Destillation

Siehe [ref_generation](ref_generation.md) (Destillations-Heuristiken, Skill-Vorlagen, Anti-Overfitting-Guidance).

### Phase 5: Hard-Test-Gate

Vor Skill-Erzeugung Pflicht-Pruefung gegen [ref_hard-tests](ref_hard-tests.md). Bei FAIL: Iteration mit User, nicht direkt ausliefern.

### Phase 6: Generierung und Validierung

1. **POSITIONING-`{{USER_TAG}}`.md** schreiben (Workspace, mit User-Bestaetigung; Owner ist `profil`, Generator schreibt aber initial)
2. **brand-`{{USER_TAG}}`.yaml** im neuen Skill-Folder schreiben
3. **SKILL.md** des neuen `brand-voice-{{USER_TAG}}`-Skills schreiben (aus Skelett plus User-Voice)
4. **references/** Boilerplate kopieren (VISUAL/PRESENCE/KONSISTENZ-Templates)
5. **Audit-Trail** `brand-interview-{{USER_TAG}}-{{DATUM}}.md` archivieren
6. **Validierung:** 2-3 echte Schreibproben gegentesten — generiert der Skill den richtigen Stil? Bei Abweichung Regel praezisieren.

---

## Antwort-Struktur (waehrend Interview)

Antworten in strukturiertem Format speichern fuer spaetere Destillation.

```yaml
section: B1                              # B1-B8 fuer Brand, V1-V7 fuer Voice, K-Email/K-Chat/K-LI fuer Kanal
question_id: B1.3
question: "Wofuer stehst du nicht? Welche Auftrags-Typen lehnst du ab?"
answer: "[wortgetreue Antwort des Users]"
signal_words: ["2-5 Begriffe, die der User mehrfach verwendet"]
derived_rule: "[konkrete Brand- oder Voice-Regel, die sich aus der Antwort ableitet]"
target_field: POSITIONING.anti_targets   # Ziel-File und Feld
hard_test_relevance: ANTILIST-001        # falls relevant
```

Bei Kanal-Erfassung zusaetzlich:

```yaml
channel: email
example_count: 3
patterns_observed:
  opening: "..."
  middle: "..."
  closing: "..."
  formality_levels: ["casual", "default", "formal"]
  anti_patterns: ["was nie"]
```

---

## Brand-Interview-Sektionen (Voll-Fragen)

### Sektion B1 — Onlyness-Positionierung (~12 Fragen)

Ziel: WER/WEN/WAS/WIE/WOFUER/WOW fuer POSITIONING und anti_targets.

- B1.1 Wer bist du in einem Satz fuer deinen Kaeufer? (nicht: was war dein Werdegang)
- B1.2 Welche Rolle hat dein Kaeufer? Welche Funktion? (VR-Praesident, CEO, COO, GL-Mitglied, Inhaber, Investor — nicht Marktsegment)
- B1.3 Wofuer stehst du nicht? Welche Auftrags-Typen lehnst du ab? (anti_targets — Aufträge)
- B1.4 Zu welchen Themen schweigst du extern? (anti_targets — Themen)
- B1.5 Was beobachtest du im Markt deiner Kaeufer? Was sehen deine Kaeufer als ihr Problem? (WAS als Beobachtung, nicht Hook-Frage)
- B1.6 Was bewirkt deine Methode? (WIE als Wirkung, nicht Provenance)
- B1.7 Was hat dein Kaeufer nach der Zusammenarbeit? (WOFUER als Outcome-Bild)
- B1.8 Was hat dein Kaeufer von dir, das er anderswo nicht bekommt? (WOW als Kaeufer-Wert)
- B1.9 In welchem Sprachraum spricht dein Kaeufer? (KMU-Bestand / Konzern / Startup / Custom — siehe [ref_sprachraum](ref_sprachraum.md))
- B1.10 Hast du Originalzitate aus dem Kaeufer-Mund? (E-Mails, Transkripte — fuer Sprachraum-Schaerfung)
- B1.11 Wer bezahlt? Wer entscheidet? Wer beeinflusst? (Buying-Center)
- B1.12 Wer kauft NICHT bei dir? (Anti-Zielgruppe)

### Sektion B2 — Anker-Worte (~5 Fragen)

Ziel: Plattform-Linie und Buehnen-Linie als Master-Text fuer POSITIONING.Anker-Worte.

- B2.1 Welche 3 Worte fassen den Kaeufer-Wert auf Plattformen zusammen? (LinkedIn-About, Web-Hero, Mail-Signatur)
- B2.2 Welche 3 Worte fuer Buehne und Vortrag? (anderer Ton — sensorischer, weniger nuechtern)
- B2.3 Gibt es Anker-Worte, die du bereits live einsetzt? (Banner, Headline, About-Schluss — Inventar)
- B2.4 Welche Anker-Worte sind dir zu Selbstreferenz? (Negativ-Test gegen "Erprobt. Bewaehrt. Fundiert."-Typ)
- B2.5 Klingt das Verb im Kaeufer-Mund natuerlich? (Test "entscheiden" vs "priorisieren" etc.)

### Sektion B3 — Tagline und Edge (~8 Fragen)

Ziel: Tagline-Bibliothek mit Edge fuer brand-yaml.tagline_library.

- B3.1 Hast du eine Tagline, die du heute schon verwendest?
- B3.2 Was unterscheidet sie von "Trusted Advisor for Leaders"-Floskeln?
- B3.3 Hast du Edge durch Auslassung (klare Nichtzielgruppe), Pointe, Methoden-Marker oder ungewoehnliche Kaeufer-Linse?
- B3.4 Welche Varianten brauchst du? (Haupt-Tagline, Kurz-Variante, Buehnen-Variante, Edge-Englisch)
- B3.5 Hast du eine Methoden-Marke? (eigener Framework-Name — z.B. "Trust Equation", "Onlyness", "Strategility")
- B3.6 Wenn nein: ist eine Methoden-Marke realistisch in den naechsten 12 Monaten?
- B3.7 Welche Edge-Metaphern verwendest du wiederholt? (Sprachbilder fuer Wiederverwendung)
- B3.8 Welche Tagline-Stile verachtest du? ("Helping leaders unlock potential" — Anti-Liste)

### Sektion B4 — Messaging-Anker und Punkt-Stil (~7 Fragen)

Ziel: brand-yaml.messaging_anchors und brand-yaml.punkt_stil.

- B4.1 Welche Saetze wiederholst du bewusst ueber Posts, Vortraege und Texte? (Messaging-Anker)
- B4.2 Hast du 5-7 Saetze, die deine Haltung verdichten? (Sammlung)
- B4.3 Verwendest du den Punkt als Stilmittel? (Punkt-Stil — Einzelwort plus Punkt)
- B4.4 Wenn ja, in welcher Form? (Einzelwort / Ein-Satz / Absatz mit einem Wort)
- B4.5 Wann setzt du den Punkt — wann wirkt er melodramatisch?
- B4.6 Wie haeufig pro Post / Text bewusst hervorgehoben?
- B4.7 Welche Wendungen wiederholen sich bei dir natuerlich (ohne Bewusstsein)?

### Sektion B5 — Visual-Disziplin (~6 Fragen)

Eigener Visual-Stack, falls vorhanden — sonst Vermerk "Dach-Brand-Standard" (falls eine Dach-Brand deklariert ist) oder als offen markieren.

- B5.1 Hast du einen eigenen Visual-Stack — oder folgst du einem Dach-Brand-Standard (falls eine Dach-Brand deklariert ist)?
- B5.2 Welche Farben? Max 2 plus Schwarz/Weiss/Grau.
- B5.3 Typografie — Headline-Schrift, Body-Schrift?
- B5.4 Portrait-Stil? (Studio-Hochglanz vs. Architektur vs. Natur — bewusst gewaehlt)
- B5.5 Signature-Elemente? (Clarity Dot, Accent-Linie, Minimal-Rahmen)
- B5.6 Slide-Master-Logik? (V1-V5 oder anders)

### Sektion B6 — Plattform-Regeln (~8 Fragen)

Individuelle Regeln pro Plattform. Falls eine Dach-Brand deklariert ist, gelten deren Vorgaben als Basis.

- B6.1 LinkedIn-Post-Frequenz? Welche Post-Typen erlaubt, welche nicht?
- B6.2 LinkedIn-Hashtag-Disziplin? (max-Anzahl, anlass-spezifisch)
- B6.3 Anfuehrungszeichen, Em-Dash, Emojis — Regeln?
- B6.4 Mobile-Cutoff-Bewusstsein? (Headline ~80 Z, About-Hook ~210 Z)
- B6.5 Response-Policy — welche Kommentare beantworten, welche nicht?
- B6.6 Repost-Policy — was repostet du, was nicht?
- B6.7 Web — eigene Domain, Hero-Text-Stil, Visual-Konsistenz?
- B6.8 Vortrag/Buehne — bevorzugte Formate, abgelehnte Formate?

### Sektion B7 — Anti-Liste (gesplittet) (~7 Fragen)

Anti-Liste hat zwei Source-Files: anti_targets (strategisch, POSITIONING) und anti_wording (linguistisch, brand-yaml).

- B7.1 (anti_targets) Welche Auftrags-Typen lehnst du strukturell ab? (≥3)
- B7.2 (anti_targets) Welche Themen sprichst du extern nicht an? (Politik, Glaube, Personenkritik, generische Leadership-Wisdom)
- B7.3 (anti_wording) Welche Buzzwords / Floskeln verwendest du nie? (≥5)
- B7.4 (anti_wording) Welche Anglizismen / Marketing-Klischees lehnst du ab?
- B7.5 (anti_wording) Welche KI-Spuren-Patterns vermeidest du? (Adjektiv-Triplets, Negativ-Parallelismen)
- B7.6 (anti_wording) Welche Anker-Worte verwendest du NIE extern (auch wenn intern verwendet)? (≥2)
- B7.7 (anti_wording) Welche Selbst-Etiketten lehnst du ab? ("Top Voice", "Guru", "Thought Leader", "Disruptor")

### Sektion B8 — Thought Leadership (~5 Fragen)

Optional — eigene Formate staerken die Brand. Falls keine vorhanden, als offen markieren.

- B8.1 Hast du ein eigenes Signature-Format? (Talk-Format, Buch, Kolumne, regelmaessiger Workshop)
- B8.2 Wo und wann hast du es eingesetzt? (proof_of_use)
- B8.3 Welche Cadence? (jaehrlich, quartalsweise, anlassbezogen)
- B8.4 Was unterscheidet dein Format von generischen "Ich halte Vortraege"-Aussagen?
- B8.5 Plant du Erweiterung? (z.B. Buch in Arbeit, neuer Workshop)

---

## Voice-Interview-Sektionen (Voll-Fragen)

### Sektion V1: Beliefs and Contrarian Takes (~10 Fragen)

- V1.1 Was glaubst du ueber dein Fachgebiet, das deine Kollegen anders sehen?
- V1.2 Welche konventionelle Weisheit deiner Branche haeltst du fuer grundfalsch?
- V1.3 Hattest du je Mut, einem Kunden von etwas abzuraten — und wann?
- V1.4 Welches Framework, Modell, Werkzeug verteidigst du, obwohl es polarisiert?
- V1.5 Welche Mantras oder Leitsaetze tauchen bei dir immer wieder auf?
- V1.6 Wie beschreiben andere deinen Stil?
- V1.7 Was unterscheidet dich von typischen Anbietern in deiner Branche?
- V1.8 Was macht den Unterschied zwischen guter und mittelmaessiger Arbeit in deinem Feld?
- V1.9 Was machen die meisten Content-Creator in deinem Bereich falsch?
- V1.10 Gibt es etwas, das du nie oeffentlich schreiben wuerdest — und warum?

### Sektion V2: Writing Mechanics (~15 Fragen)

- V2.1 Wie startest du typischerweise einen Text?
- V2.2 Zeig 3-5 typische Eroeffnungssaetze von dir.
- V2.3 Wie schliesst du Texte ab? Beispiele.
- V2.4 Wie denkst du ueber Absaetze und Zeilenumbrueche?
- V2.5 Welche Satzlaengen bevorzugst du? Wechselst du Rhythmus?
- V2.6 Welche Woerter benutzt du oft? Welche meidest du?
- V2.7 Wie lang sind deine Posts typischerweise?
- V2.8 Schreibst du linear oder mit Korrekturen?
- V2.9 Erster Wurf oder mehrere Ueberarbeitungen?
- V2.10 Was soll eine KI bei deinem Textfeedback tun? Was nicht?
- V2.11 Verhaeltnis zu Satzzeichen — Anfuehrungszeichen, Em-Dash, Bindestrich, Doppelpunkt?
- V2.12 Unterscheidet sich dein Stil zwischen Formaten — LinkedIn, Mail, Bericht?
- V2.13 Wo ist Platz fuer Emotion, wo nur Sachlichkeit?
- V2.14 Wie machst du Uebergaenge zwischen Gedanken — weich oder harte Schnitte?
- V2.15 Wiederholung als Stilmittel — bewusst eingesetzt?

### Sektion V3: Aesthetic Crimes (~8 Fragen)

- V3.1 Was laesst dich sofort weiterscrollen?
- V3.2 Was unterscheidet eine gute Story von Gelabber?
- V3.3 Welche Formulierungen sind dir wie Naegel auf der Wandtafel?
- V3.4 Welche Branchen-Floskeln nerven dich?
- V3.5 Was ist "fauler Content"?
- V3.6 Wie erkennst du KI-generierten Content?
- V3.7 Welche Content-Formate haeltst du fuer faul?
- V3.8 Was unterscheidet guten Content von der Masse?

### Sektion V4: Voice and Personality (~12 Fragen)

- V4.1 Wie setzt du Humor ein?
- V4.2 Woran merkt der Leser, dass du fuer ein Thema brennst?
- V4.3 Wie klingst du bei Skepsis?
- V4.4 Wie gehst du mit Kontroversen um?
- V4.5 Welche Rolle (Berater, Autor, Praktiker, Lehrer) ist am meisten du?
- V4.6 Spontane oder durchgeplante Texte — was ist deine Staerke?
- V4.7 Verletzlichkeit zeigen — Komfortzone oder Stilmittel?
- V4.8 Dein Ton in einem Wort?
- V4.9 Verlierst du je die Balance zwischen hart in der Sache und angemessen im Ton?
- V4.10 Wie sprichst du ueber dich selbst — viel "ich" oder wenig?
- V4.11 Welche Widersprueche in deiner Persoenlichkeit machen deine Stimme aus?
- V4.12 Was soll jemand denken, der drei Posts von dir liest?

### Sektion V5: Structural Preferences (~10 Fragen)

- V5.1 Wie planst du einen laengeren Text?
- V5.2 Zwischenueberschriften ja/nein?
- V5.3 Typische Gliederung eines Posts?
- V5.4 Argumente induktiv (Story zuerst) oder deduktiv (These zuerst)?
- V5.5 Bevorzugte Anzahl in Listen — 3, 5, 7? Niemals 4 oder 6?
- V5.6 Ideale Absatzlaenge?
- V5.7 Wiederholung als Stilmittel — wo, wie?
- V5.8 Trennung Emotion und Struktur?
- V5.9 Hashtag-Strategie?
- V5.10 Bauplan eines idealen Posts?

### Sektion V6: Hard Nos (~7 Fragen)

- V6.1 Themen, ueber die du nie schreibst?
- V6.2 Schreibansaetze, die fuer dich tabu sind?
- V6.3 Wuerdest du eine Position vertreten, die du nicht teilst?
- V6.4 Kritik an anderen namentlich — ja oder nein?
- V6.5 Grenze bei Selbstvermarktung?
- V6.6 Ghostwriter — bereit dazu? Welche Bedingungen?
- V6.7 Hast du je etwas geschrieben und geloescht?

### Sektion V7: Red Flags (~8 Fragen)

- V7.1 Woran erkennst du jemanden ohne Ahnung?
- V7.2 Woran erkennst du einen bluffenden Profi?
- V7.3 Wie schnell entscheidest du, ob etwas deine Zeit wert ist?
- V7.4 Phrasen, die sofort Bullshit-Alarm ausloesen?
- V7.5 Quellenangaben und Studien — wertvoll oder Fassade?
- V7.6 Reagierst du auf fachlich falsche Posts? Wie?
- V7.7 Wie erkennst du echte Expertise?
- V7.8 Was muss in den ersten drei Posts passieren, damit du jemandem folgst?

---

## Kanal-Erfassung (3 Default-Kanaele)

| Kanal | Charakter | Erfassungsschwerpunkt |
|---|---|---|
| **Email** | 1:1, geschaeftlich | Eroeffnung (Anrede, Sachverhalt-Einstieg), Mitte (Gliederung, Saetze), Schluss (Schluss-Formel, Verbindlichkeit) |
| **Chat** (Teams/Slack/WhatsApp) | 1:1 oder 1:wenig, casual | Direktheit, Mundart-Anteil, Nachrichten-Laenge, Schluss-Konvention |
| **LinkedIn-Chat** (DM persoenlich) | 1:1, professionell-persoenlich | Erstkontakt-Bezug, Verbindlichkeit, Sales-Hook-Vermeidung, Schluss |

User kann ergaenzen: WhatsApp separat, Discord, Signal, andere 1:1-Kanaele. Aber: kein LinkedIn-Post, kein Sales-Cold-Outreach, kein Lead-Gen-DM (sind eigene Fach-Skills).

---

## Express-Set (~30 Kernfragen, 45-60 Min)

Fuer User, die schnell einen brand-voice-Skill brauchen. Brand-Express (15) + Voice-Express (15) + Kanal-Erfassung (3 Default-Kanaele).

### Brand-Express (15 Fragen)

{{EXPRESS_BRAND}}
  <q id="BE1" section="B1">Wer bist du in einem Satz fuer deinen Kaeufer?</q>
  <q id="BE2" section="B1">Welche Rolle hat dein Kaeufer? (CEO/VR/COO/Inhaber — nicht Marktsegment)</q>
  <q id="BE3" section="B1">Welche Auftrags-Typen lehnst du ab? (3-5)</q>
  <q id="BE4" section="B1">Welche Themen sprichst du extern nicht an? (3-5)</q>
  <q id="BE5" section="B1">Was beobachtest du im Markt deiner Kaeufer als ihr Problem?</q>
  <q id="BE6" section="B1">Was bewirkt deine Methode? (nicht: wo kommt sie her)</q>
  <q id="BE7" section="B1">In welchem Sprachraum spricht dein Kaeufer? (KMU-Bestand/Konzern/Startup/Custom)</q>
  <q id="BE8" section="B2">Welche 3 Worte fassen den Kaeufer-Wert auf Plattformen zusammen?</q>
  <q id="BE9" section="B2">Welche 3 Worte fuer Buehne und Vortrag?</q>
  <q id="BE10" section="B3">Hast du eine Tagline mit Edge? (eine Hauptlinie plus optional Edge-Englisch)</q>
  <q id="BE11" section="B4">Welche 3-5 Saetze wiederholst du bewusst?</q>
  <q id="BE12" section="B5">Hast du einen eigenen Visual-Stack — oder folgst du einem Dach-Brand-Standard (falls deklariert)?</q>
  <q id="BE13" section="B6">LinkedIn-Disziplin — Frequenz, Hashtags, Anfuehrungszeichen?</q>
  <q id="BE14" section="B7">Welche Buzzwords / Floskeln verwendest du nie?</q>
  <q id="BE15" section="B8">Hast du ein eigenes Signature-Format (Talk, Buch, Kolumne)?</q>
</express-brand>

### Voice-Express (15 Fragen)

{{EXPRESS_VOICE}}
  <q id="VE1" section="V1">Was glaubst du ueber dein Fachgebiet, das deine Branchen-Kollegen fuer falsch halten wuerden?</q>
  <q id="VE2" section="V1">Welche 1-2 Mantras oder Leitsaetze tauchen bei dir immer wieder auf?</q>
  <q id="VE3" section="V2">Wie startest du typischerweise einen Post — mit Hook, Story, Statement, Frage?</q>
  <q id="VE4" section="V2">Zeig drei deiner besten Eroeffnungssaetze (echte Beispiele).</q>
  <q id="VE5" section="V2">Wie schliesst du Posts ab — Frage, Statement, CTA, ohne Schluss?</q>
  <q id="VE6" section="V3">Welche drei Woerter oder Phrasen verwendest du nie, weil sie dich nerven?</q>
  <q id="VE7" section="V3">Was laesst dich sofort weiterscrollen?</q>
  <q id="VE8" section="V4">Wie wuerdest du deinen Schreibstil in einem Satz beschreiben?</q>
  <q id="VE9" section="V4">Wo benutzt du Humor, Ironie, Provokation?</q>
  <q id="VE10" section="V5">Bevorzugte Absatzlaenge — kurz, gemischt, lang?</q>
  <q id="VE11" section="V5">Listen — wann ja, wann nein? Bevorzugte Laengen (3, 5, 7)?</q>
  <q id="VE12" section="V6">Welche Themen oder Ebenen sind fuer dich tabu?</q>
  <q id="VE13" section="V6">Wuerdest du eine Position vertreten, die du nicht teilst?</q>
  <q id="VE14" section="V7">Woran erkennst du KI-generierten Content?</q>
  <q id="VE15" section="V7">Was muss in den ersten drei Posts passieren, damit du jemandem folgst?</q>
</express-voice>

---

## Anti-Patterns im Interview

- **Mehrfach-Bombardement** — eine Frage nach der anderen, nie mehrere gleichzeitig.
- **Vage Antworten unkommentiert lassen** — bei vagen Antworten konkretes Beispiel-Vorschlag, statt abstrakt weitermachen.
- **Hypothesen statt Substanz** — wenn aus Material gut hypothetisierbar, dem User die Hypothese vorlegen statt blind weiter zu fragen.
- **Sprachraum-Test ausschalten** — Anker-Worte und Tagline immer gegen die gewaehlte Sprachraum-Klasse pruefen.
- **Hard-Test-Gate ueberspringen** — vor Skill-Erzeugung gegen [ref_hard-tests](ref_hard-tests.md) pruefen, bei FAIL Iteration statt Auslieferung.
