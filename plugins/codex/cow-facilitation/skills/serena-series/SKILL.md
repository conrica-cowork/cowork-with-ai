---
name: serena-series
description: Serena Serie (Serena Series), die Helferin für Veranstaltungsreihen —
  Konzeption von Programmen (mehrteilige Veranstaltungen über mehrere Themen/Anlässe)
  — Lehrgänge (Reihe) und Konferenzen/grosse Klausuren/Tagungen (Sammlung). Orchestriert
  die Anlass-Skills; Konzept, keine Durchführung.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 2fU57upANY7yrsyGbrgQBG
  content_digest: sha256:afd12cb4d047e1bfffbbd7ac761a08bc586aa26d783b1bb172d67abead0b59b3
---

# Serena Serie — Veranstaltungsreihen

Konzipiert **Programme** — die **Programm-Ebene** über dem einzelnen Anlass: mehrteilige
Veranstaltungen, die **mehrere eigenständige Anlässe orchestrieren** (jeder mit eigenem Bogen).
Ein Programm-Baustein *ist* ein Anlass, darum **ruft `serena-series` die Anlass-Skills auf**
(`wolfgang-workshop` für Workshops/Trainings, `kira-keynote` für Talks, `meret-meeting` für Entscheid-Sessions).
Geschwister-Skill der Familie; zieht Grundmuster, Achsen und (für Reihe) die Lern-Overlay
cross-scope aus `wolfgang-workshop`. **Konzept-Orchestrierung, nicht Durchführung.**

**Wann hierher?** Die Auftragsklärung (`wolfgang-workshop`/`ref_auftragsklaerung`) routet auf diese Ebene,
wenn **mehrere distinkte Themen** je eigenen Auftrag/Bogen brauchen (Breite kippt die Ebene; Tiefe
allein nicht). Ein monothematischer Anlass — auch mehrtägig — bleibt bei `wolfgang-workshop`.

**Out-of-Scope:** Durchführung, der einzelne Anlass (→ `wolfgang-workshop`/`kira-keynote`/`meret-meeting`),
Fach-Inhalte (`stella-strategy`), Foliengestaltung.

## Method

### Zwei Topologie-Profile

| Profil | Topologie | deckt ab | obendrauf zu den Anlässen |
|---|---|---|---|
| **Reihe** | Anlässe sequenziell über Zeit | Lehrgang / Weiterbildung (Modul-Serie) | Lern-Trajektorie · Transfer zwischen Modulen (70-20-10) · Lernerfolg/Zertifizierung |
| **Sammlung** | Anlässe parallel + sequenziell über Tracks | Konferenz · Kongress · **grosse Klausur/Tagung** | Programm-Bogen · Kuratierung · Logistik-at-scale · Track-übergreifende Doku |

### Invarianten

1. **Programm-Wirkungsziel zuerst** — was soll über *alle* Anlässe hinweg entstehen?
2. **Themen → Anlässe schneiden** — jedes distinkte Thema wird ein Sub-Anlass mit eigener (kurzer) Auftragsklärung und passendem Typ.
3. **Programm-Bogen** — Einstieg·Hauptteil·Ausstieg eine Ebene höher: **Kick-off/Keynote → die orchestrierten Anlässe → Synthese/Abschluss/Zertifizierung**.
4. **Übergänge gestalten** — zwischen den Anlässen: Reihe = Transfer/Übung/Spacing; Sammlung = Pausen/Networking/parallele Slots.
5. **Durchführung jedes Anlasses** wird an die Anlass-Skill delegiert (nicht hier dupliziert).

### Vorgehen

1. **Programm-Auftragsklärung** — Wirkungsziel, Zielgruppe, Themen-Liste, Dauer/Rhythmus, Ort/Setting, Budget. Achsen-at-scale: [ref_skalierungsachsen](references/ref_skalierungsachsen.md).
2. **Profil wählen** — Reihe (Zeitachse, Kompetenzaufbau) vs. Sammlung (Tracks, Austausch/Kuratierung).
3. **Themen → Sub-Anlässe** — je Thema Typ bestimmen und an die Anlass-Skill geben: `wolfgang-workshop` (Workshop/Training/Seminar), `kira-keynote` (Talk/Keynote), `meret-meeting` (Entscheid). Grundmuster als gemeinsame Sprache: [ref_grundmuster](references/ref_grundmuster.md).
4. **Programm-Bogen takten** — Kick-off → Anlässe (+ Übergänge) → Abschluss; Zeitbudget über die Anlässe summieren.
5. **Profil-Zusatz:**
   - *Reihe:* Lern-Overlay über die Module — [ref_bloom-lernziele](references/ref_bloom-lernziele.md); Transfer-Aufträge zwischen Modulen; Lernerfolgs-Check/Zertifizierung über das Programm.
   - *Sammlung:* Kuratierung der Tracks, Call-for-Sessions, Logistik-at-scale, Track-übergreifende Ernte/Doku.
6. **Programmplan ausgeben** — Vorlage [ast_programmplan](assets/ast_programmplan.md).

### STOP-Regeln

Nur ein Thema → kein Programm, an `wolfgang-workshop` zurück · Programm-Wirkungsziel unklar → nicht schneiden ·
Sub-Anlass ohne eigenen Auftrag → ist ein Block, kein Anlass (Schnitt prüfen).

### Schnittstellen

Anlass-Skills: `wolfgang-workshop` · `kira-keynote` · `meret-meeting` (Durchführung je Anlass). `stella-strategy`
(Fach-Substanz), `oskar-organiser` + Connector-Storage-Tools (Programm-Ablage).

## Cross-references

- Anlass-Skills: `wolfgang-workshop` · `kira-keynote` · `meret-meeting`
- Wissen: [`ref_grundmuster`](references/ref_grundmuster.md) · [`ref_skalierungsachsen`](references/ref_skalierungsachsen.md) · [`ref_bloom-lernziele`](references/ref_bloom-lernziele.md)
- Vorlage: [`ast_programmplan`](assets/ast_programmplan.md) · Modell: RFC-SESSION-ARCHITECTURE-V1 §5.1/§5.2
