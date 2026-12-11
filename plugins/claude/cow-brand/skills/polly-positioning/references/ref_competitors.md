---
description: Wettbewerber-Mapping für die WOW-Linie des POSITIONING-Contracts — Cluster-Taxonomie
  als Beispiel und die Mapping-Methode, die Test 2 des Outside-In-Gates konsumiert.
lifecycle: o1:new
locale: de-CH
name: ref_competitors
version: 0.1.0
id: 20260924-191443802-B5ZAYWnmNz6Eh
derives_from: []
content_digest: sha256:ec89a51fca11c797bfe20283916b4b3f59d5f88b0bbabcf44f30e5dfa8594fa9
---

# Wettbewerber-Mapping

Damit die WOW-Linie eines `POSITIONING`-Contracts trägt, muss sie sich gegen
**konkrete** Wettbewerber differenzieren — nicht gegen "die anderen" abstrakt.
Diese Knowledge liefert eine **Cluster-Taxonomie** als Beispiel und die
**Mapping-Methode**. Das konkrete Wettbewerber-Profil einer Person ist
tenant-gebunden (Workspace-Daten), nicht hier.

## Cluster-Taxonomie (Beispiel)

Ein Beispiel für eine Art von Praxis, eine Strategieberatung für KI und digitale
Transformation; kein Raster für andere Felder.

| Cluster | Beispiel-Wettbewerber | Eigenes Differenzierungs-Element |
|---|---|---|
| Big-Four-Digital | BCG, KPMG, EY, PwC | (tenant-spezifisch) |
| Solo-KI-Coaches | LinkedIn-Solo-Berater | (tenant-spezifisch) |
| KI-Spezialisten | spezialisierte KI-Häuser | (tenant-spezifisch) |
| Agile-Coaches | klassische Methoden-Berater | (tenant-spezifisch) |
| Top-Tier-Strategy | McKinsey, BCG, Bain | (tenant-spezifisch) |

Das Raster einer Person baut der Skill aus ihrem eigenen Feld: bei wem ihr Käufer
sonst anfragt oder was er stattdessen tut, weil die WOW-Linie nur gegen die
Alternativen trägt, die dieser Käufer tatsächlich vergleicht, und ein fremdes
Raster sie gegen Anbieter prüft, die er nie erwägt.

## Mapping-Methode

- Pro **WOW-Linie** mindestens **drei** Wettbewerber-Cluster benennen.
- Pro Cluster das **eigene Differenzierungs-Element** formulieren — was der Käufer
  hier bekommt, das er bei diesem Cluster *nicht* bekommt.
- Das Differenzierungs-Element ist **Käufer-Wert**, nicht Selbstreferenz (Outside-In).

## Verwendung

- **Test 2** des [Outside-In-Gates](ref_outside-in-gate.md) konsumiert dieses
  Mapping: fehlt es zu einer WOW-Linie, bleibt WOW gescheitert, und die Korrektur
  ist, es nachzutragen (FM-4).
- Der WOW-Render-Schritt zieht das Mapping als Differenzierungs-Quelle.

## Anti-Patterns

- "Einzigartig" / "im Gegensatz zu anderen" — abstrakte Differenzierung ohne benannten Cluster.
- Differenzierung als Selbstreferenz ("wir sind erfahrener") statt als Käufer-Wert.
- Weniger als drei Cluster — die Position bleibt vergleichsblind.
