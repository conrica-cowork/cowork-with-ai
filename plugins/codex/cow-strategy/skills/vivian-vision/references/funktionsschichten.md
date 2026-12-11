---
description: Die sechs Funktionsschichten der Vision-Dokumente — warum sie bewusst
  voneinander abweichen dürfen.
lifecycle: o1:new
name: funktionsschichten
locale: de-CH
version: 0.0.0
conrica_dev_id: 20260622-063442267-3ewTBVdT99bYg
content_digest: sha256:cc1c6d5902b8e3ba96c2df73ee6a88c1d93c59e04a972778c5c56797582320b5
---

# Funktionsschichten-Architektur

Der Vision-Prozess führt mehrere parallele Dokumente. Jedes hat eine andere
Funktion, Zeitachse und Sprach-Register. Werden sie verwechselt, entstehen falsche
Konsistenz-Vorwürfe ("PROFIL und VISION widersprechen sich"). Sie widersprechen
sich nicht — sie haben verschiedene Zwecke.

## Sechs Schichten

| Dokument | Zeitachse | Funktion | Sprache |
|---|---|---|---|
| Profil-Cluster (`POSITIONING`/`PROFIL`-Contracts, `brand_definition`) plus `PERSONALITY-PROFILE` (eigener Skill, siehe unten) | Jetzt | Aussen-Substanz, Master für Render-Targets | knapp, definitorisch, listen-basiert |
| `INNENSICHT.md` | Jetzt + Längsschnitt | Innen-Tiefe (für mich) — Ängste, Reife, rohe Schatten | reflektiv, prozessorientiert |
| `RUECKBLICK.md` | Vergangenheit | Erinnerungs-Substanz — Stationen, Werke, Brüche | erzählend, chronologisch |
| `VISION_MANDALA.md` | Morgen (12-Monats-Hypothese, 10-Jahres-Horizont) | Vorwärts-Steuerung | direktiv, planungsorientiert |
| `AUSSENSICHT.md` | Jetzt | Markt-/Person-Spiegel | analytisch, datengestützt |
| `BLINDE_FLECKEN.md` | Jetzt | Kritik-Spiegel | selbstkritisch |

## Kern-Erkenntnisse

- **Profil-Cluster und VISION dürfen unterschiedliche Aussagen machen.** Der
  Profil-Cluster bildet "Jetzt + Aussen" ab, VISION "Morgen + Vorwärts".
- **INNENSICHT geht tiefer als der Profil-Cluster, nicht abgespeckter.** Der
  Profil-Cluster hat Antriebe sublimiert; INNENSICHT hat dieselben Antriebe roh.
- **Render-Werkzeuge lesen nur den Profil-Cluster und PERSONALITY-PROFILE** —
  nicht INNENSICHT, nicht VISION. Sonst mischen sie Zeitachsen.
- **AUSSENSICHT ist Spiegel, kein Selbstbild** — fremde Wahrnehmung, nicht Aspiration.

## PERSONALITY-PROFILE — eigener Owner, gemeinsam komponiert

PERSONALITY-PROFILE (das Persönlichkeits-Profil — Stärken, Werte, Polaritäten,
Schatten, Persönlichkeits-Farben) gehört nicht mehr in den Profil-Cluster von
`profil`. Es wird vom `perla-personality`-Skill gehalten und von vision sowie
profil gemeinsam komponiert (Cross-Skill-Writer-Pattern per
RFC-MODULE-AS-CONTRACT-OWNER): beide Skills schreiben durch dasselbe
Owner-Skill-Gate — vision aus den frühen Phasen (Rückblick, Innensicht,
Mega-Schnittmenge), profil aus `intake`/`pflege`. Funktional steht
PERSONALITY-PROFILE auf der "Jetzt + Aussen"-Schicht (wie POSITIONING und
PROFIL), bleibt aber topic-unabhängig — weder profil noch vision "besitzt" es.

## Konsistenz-Regeln

| Was | Regel |
|---|---|
| Faktisches (Daten, Werke, Stationen, Namen) | konsistent zwischen allen Dokumenten — Fehler korrigieren |
| Funktionsschicht-spezifisches (Zeitebene, Tonlage, Sublimierungs-Grad) | darf bewusst abweichen — keine Korrektur |
| Werte-Aussagen | im Kern konsistent; Ausdrucksform variiert pro Schicht |
| Vehikel-/Geschäfts-Aussagen | Profil-Cluster = Jetzt-Modell, VISION = Aspiration; die Differenz ist Erwartung |

## Diagnose-Frage vor jeder Konsistenz-Bewertung

1. Welche Funktionsschicht?
2. Welche Zeitachse — Vergangenheit / Jetzt / Morgen?
3. Welcher Sublimierungs-Grad — roh / professionalisiert / für Aussen sublimiert?

Kommt eine Diskrepanz aus Schicht-Differenz → keine Korrektur. Ist sie faktisch
(Daten, Werke, Namen) → korrigieren.
