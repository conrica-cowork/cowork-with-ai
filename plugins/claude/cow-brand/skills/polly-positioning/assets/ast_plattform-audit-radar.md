# Visual-Spec — plattform-audit Radar-Chart

Visualisierung der LinkedIn-8-Bereiche-Bewertung im Modus `plattform-audit`. Pilot fuer das Visual-Output-Pattern im profil-Skill.

## Daten

Quelle: `profil-audit-linkedin-<YYYY-MM-DD>.md` (Output des `plattform-audit`-Modus).

Pro Bereich:

- **Bewertungs-Achse** (8 Bereiche): Banner, Profilbild, Headline, About, Featured, Experience, Empfehlungen, Aktivitaeten
- **Note** (Skala 1-10) pro Bereich
- **Soll-Linie** bei 7 (Schwelle "Gut")
- **Farb-Codierung** je Bereich-Wert:
  - 1-4: rot (`#cc3344`)
  - 5-6: gelb (`#e0a020`)
  - 7-8: hellgruen (`#88c060`)
  - 9-10: gruen (`#338855`)

## Chart-Typ

**Radar-Chart** (auch Spider-Chart oder Polar-Chart) mit 8 Achsen.

- Ist-Werte als gefuellte Flaeche (transparent, persona-typisch z. B. dunkelblau bei kmu-berater)
- Soll-Linie als gestrichelter Polygon-Ring bei Wert 7
- Achsen-Labels jeweils an den 8 Eckpunkten mit Bereichs-Name plus Note
- Bei Bereichen ohne textuelle Bewertbarkeit (Banner, Profilbild) Hinweis "visuell" anstelle Note

Bibliothek: Chart.js oder reine SVG. Bei HTML-Artifact: Chart.js, weil interaktiv (Tooltips, Hover).

## Mobile-Konvention

Bei Viewport-Breite <600px: Radar zu **horizontaler Balken-Liste** umformen.

- 8 Balken untereinander, Bereichs-Name links, Note als Balken-Laenge plus Zahl rechts
- Soll-Linie bei 70% Balken-Laenge eingezeichnet
- Gleiche Farb-Logik

## Optionale Sektionen unter dem Chart

- **Befund pro Bereich** (1-2 Saetze, ausklappbar): aus `profil-audit-linkedin-<datum>.md`
- **Top-3-Hebel** als nummerierte Liste
- **Aggregierter Durchschnitt**: x.x/10
- **Quadrant-Position** (kombiniert mit `master-diagnose`-Output, falls vorhanden): Strategie-Achse vs. Energie-Achse als kleinerer Sub-Chart

## Output-Format pro Target

| Target | Output |
|---|---|
| claude-cowork (mit Artifact-Capability) | HTML-Artifact via `mcp__visualize__show_widget`, Chart.js eingebettet, Daten aus `profil-audit-linkedin-<datum>.md` lokal eingelesen |
| copilot-cowork (mit Charts-Modul) | HTML-Artifact, gleicher Code, kompatibel mit Copilot-Renderer |
| claude-project | Plotly-HTML als Project-File, zum Download |
| custom-gpt | Markdown-Tabelle als Fallback (keine Visualisierungs-Capability) |
| gem | Markdown-Tabelle als Fallback |
| anthropic-api | Markdown-Tabelle plus SVG-Snippet im Response |

## Fallback-Text-Form (fuer Targets ohne Visual-Support)

```markdown
## LinkedIn-Bereiche-Bewertung — Bewertung 1-10

| Bereich | Note | Befund |
|---|---|---|
| 1 Banner | n/a (visuell) | Bild erforderlich fuer Beurteilung |
| 2 Profilbild | n/a (visuell) | dito |
| 3 Headline | 7/10 | ... |
| 4 About | 6/10 | ... |
| 5 Featured | 4/10 | ... |
| 6 Experience | 8/10 | ... |
| 7 Empfehlungen | 5/10 | ... |
| 8 Aktivitaeten | 7/10 | ... |

**Aggregiert:** 6.2/10
**Top-3-Hebel:** ...
```

## Stufe-1- und Stufe-2-Verantwortung

| Stufe | Aufgabe |
|---|---|
| Stufe 1 (Family-Build) | Visual-Spec interpretieren, Chart.js-Snippet plus HTML-Artifact-Template fuer cowork-family erzeugen. Fallback-Text als alternative Render-Form bereitstellen. |
| Stufe 2 (Target-Build, claude-cowork) | Artifact-Hosting-Code einbetten, `mcp__visualize__show_widget`-Aufruf vorbereiten. CSS-Variablen fuer Cowork-Theme einsetzen. |

## Visual-Code-Skelett (Pseudo, fuer Cowork-Artifact)

```html
<div class="profil-audit-radar">
  <canvas id="radar"></canvas>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.0/chart.min.js"></script>
  <script>
    const data = {
      labels: ['Banner', 'Profilbild', 'Headline', 'About', 'Featured', 'Experience', 'Empfehlungen', 'Aktivitaeten'],
      datasets: [
        { label: 'Ist', data: [/* aus audit-datei */], fill: true, backgroundColor: 'rgba(50,80,140,0.3)', borderColor: 'rgb(50,80,140)' },
        { label: 'Soll', data: [7,7,7,7,7,7,7,7], fill: false, borderColor: 'rgb(120,120,120)', borderDash: [5,5] }
      ]
    };
    new Chart(document.getElementById('radar'), { type: 'radar', data, options: { scales: { r: { min: 0, max: 10 } } } });
  </script>
</div>
```

Detail-Implementation bei Pilot-Build.

## Pilot-Use-Case

Erstes grafisches Output beim profil-Skill. Bewaehrt sich das Pattern, dieselbe Logik auf:

- `master-diagnose`-Quadrant-Visualisierung
- `linkedin-about`-Render-Vorschau im LinkedIn-Look
- Anker-Inventarisierungs-Heatmap
