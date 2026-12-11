---
description: Plattform-Spezifika für profil — LinkedIn-Bereiche-Inventar für plattform-audit,
  Frequenz-Sollwerte, publizierte Längen und Limiten, technische Render-Regeln für
  schliff, Voice pro Plattform-Typ.
lifecycle: o1:new
locale: de-CH
name: ref_platforms
version: 0.1.0
id: 20260924-191443812-AxgYvin16a4TR
derives_from: []
content_digest: sha256:57011121e8540efe4551c67bec190cc62247df92c026ffef809ed32049910137
---

# Plattform-Spezifika

Pro Plattform: das Bereiche-Inventar (für `plattform-audit`), Frequenz-Sollwerte,
Längen-Konventionen und Render-Regeln (für `schliff` in `profiltext`). Heute ist LinkedIn
ausgearbeitet; weitere Plattformen sind Platzhalter, bis sie real werden.

## LinkedIn

### Bereiche-Inventar (8 Bereiche, Skala 1-10)

| # | Bereich | Funktion | Bewertbar ohne Bild |
|---|---|---|---|
| 1 | Banner | Aufmerksamkeit | nein — Bild nötig |
| 2 | Profilbild | Vertrauen | nein — Bild nötig |
| 3 | Headline | Positionierung in einem Satz | ja |
| 4 | About | Identität, Story | ja |
| 5 | Featured | Beweisführung | ja |
| 6 | Experience | strategischer roter Faden | ja |
| 7 | Empfehlungen | Social Proof | ja |
| 8 | Aktivitäten | Energie, Präsenz | beobachtbar |

Pro Bereich: Note + Befund + Hauptproblem (falls <7) + Verbesserungsvorschlag +
strategischer Impuls.

### Frequenz-Sollwerte

- Posting: 1-2/Woche Substanz-Linie; bei Reichweite-Intention bis 3-5.
- Kommentare: 5-10 substanzielle/Woche auf Multiplikator-Posts.
- Posting-Fenster (CH-Markt): Di-Do, 7-9 Uhr und 17-18 Uhr.

### Längen und Limits

| Element | Soll (kompakt) | Maximum |
|---|---|---|
| Headline | 80-120 Zeichen | 220 |
| About (Info) | die 100-Wörter-Regel des L1 | 2'600 Zeichen |
| Featured-Bildunterschrift | ~120 Zeichen | 200 |
| Post | 1'200-1'800 Zeichen | 3'000 |

### Render-Regeln

Diese Regeln sind Conformance-Instanzen des Kanals und gelten in `schliff`, nicht
beim Sammeln und Auswählen der Substanz ([ref_phasen](ref_phasen.md#schliff)).

- **Kein Markdown** — LinkedIn rendert es nicht.
- Em-Dash (—) als visueller Bullet, falls überhaupt.
- Mobile-Cutoff: About ~210 Zeichen, Headline ~80 Zeichen — die ersten Zeilen entscheiden.
- Anführungszeichen wirken als KI-Signal — sparsam.
- Hashtags max 3, eigene Zeile. Emoji 0-2, nicht zur Strukturierung.
- Werdegang-Verbot im About — nicht wiederholen, was unten in Experience steht.

### Konsistenz-Spiegel (Contracts ↔ LinkedIn)

Steht in [ref_plattform-audit](ref_plattform-audit.md), Schritt 3.

## Web (eigene Firmen-Domain, persönliche Page)

Bereiche: Hero, About, Services/Angebot, Cases/Beweis, Contact/CTA. Render: HTML
statt Markdown; SEO-Keyword in der Hero-Headline; Sub-Headlines für Scanability;
CTA-Button-Text separat (max 3 Worte). Längen: Hero 50-90 Wörter, About 200-400
(kompakt) bis 1'500 (erweitert).

## Weitere Plattformen (Platzhalter)

Substack, Twitter/X, Newsletter, Medium — Bereiche-Inventar und Sollwerte werden
ergänzt, sobald die Plattform real genutzt wird.

## Custom-Plattform

Bei Bedarf an einer neuen Plattform: User nach Bereiche-Inventar,
Frequenz-Erwartung und Längen-Konventionen fragen; mit einer der Strukturoptionen
aus [ref_phasen](ref_phasen.md#inhalt) schreiben; eine Platzhalter-Sektion
vorschlagen.

## Voice pro Plattform-Typ

`viktor-voice` aktiv bei: LinkedIn, Web, Substack/Medium/Newsletter,
Mail-Signature (sparsam). **Nicht** bei Speaker-Bios und Press-Bio — die sind
immer 3. Person, neutral.
