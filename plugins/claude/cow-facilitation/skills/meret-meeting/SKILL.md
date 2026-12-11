---
name: meret-meeting
description: Meret Meeting, die Meeting-Helferin — Konzeption von Besprechungen (Entscheidungs-
  und Working-Sessions) — Agenda, Entscheidungsfindung und Decision-Log in einem kurzen
  Bogen. Geschwister-Skill von wolfgang-workshop; Konzept, keine Durchführung.
license: CC-BY-4.0 OR AGPL-3.0-or-later
metadata:
  author: Thomas Haas <chat@conrica.com>
  locale: de-CH
  id: 12RzjLDrgFoV9upupjacPf
  content_digest: sha256:97277112f0d2f540b829f3302b4186f697fab48b5029e5236a4992905ad94859
---

# Meret Meeting — Besprechungen

Konzipiert **Besprechungen** als **Entscheidungs- oder Working-Session** — ein **kurzer Bogen**
(Minuten bis Stunden) mit hoher **Verbindlichkeit** (Beschluss). Eine Besprechung ist **keine
»kurze Workshop«**, sondern eine eigene Zweck-Familie; diese Skill deckt die **entscheidungs-/
arbeitsorientierte** Variante ab. Geschwister-Skill von `wolfgang-workshop` in derselben Familie; zieht
Grundmuster und Achsen cross-scope. **Konzept-Orchestrierung, nicht Durchführung.**

**Out-of-Scope:** **Status-/Stand-up-/Info-Meetings** (reine Koordination — eigene Gattung, hier
nicht abgedeckt), moderierte Workshops/Retraiten/Trainings (→ `wolfgang-workshop`), Vorträge (→ `kira-keynote`).

## Method

### Invarianten

1. **Zweck & erwartetes Ergebnis zuerst** — was muss am Ende entschieden / erarbeitet sein?
2. **Eine dominante Entscheidung/Arbeit** je Besprechung — kein »meeting stew« (Status + Entscheid + Ideation gemischt).
3. **Verbindlichkeit klären** — Stimmungsbild ↔ Empfehlung ↔ Beschluss; wer entscheidet (Konsent, Mehrheit, Leitung)?
4. **Kurzer Bogen** — Eröffnung (Zweck/Agenda) → Bearbeitung (Aufnehmen → Verarbeiten → Entscheiden) → Schluss (Beschlüsse + Action-Items).
5. **Jeder Beschluss** ist im Decision-Log mit Owner und Termin festgehalten.

### Vorgehen

1. **Zweck/Agenda klären** — Traktanden mit je erwartetem Ergebnistyp (Info / Diskussion / Entscheid). Pre-Reads statt Vortrag im Termin.
2. **Bearbeitung takten** — kurze Bausteine: Aufnehmen (IST) → Verarbeiten (Optionen/Abwägung) → Entscheiden. Grundmuster + Formate: [ref_grundmuster](references/ref_grundmuster.md).
3. **Entscheiden** — passende Form wählen (Konsent, dot-Voting, Fist-of-Five; Leitungsentscheid mit Beratung). Kaner-Konvergenz: Divergenz → Groan Zone → Konvergenz, nicht überspringen.
4. **Skalieren** — über die Achsen (Teilnehmerzahl, Netto-Zeit, Verbindlichkeit): [ref_skalierungsachsen](references/ref_skalierungsachsen.md).
5. **Protokoll ausgeben** — [ast_protokoll](assets/ast_protokoll.md): Beschlüsse (Decision-Log) + Action-Items (wer/was/bis wann) + Parkplatz.

### STOP-Regeln

Zweck/erwartetes Ergebnis unklar → nicht ansetzen · Entscheidungsweg unklar (wer entscheidet wie?)
→ vorher klären · mehrere Zwecke in einem Termin → trennen (anti meeting-stew).

### Schnittstellen

`wolfgang-workshop` (Familie — gemeinsame Bibliothek, Grundmuster/Achsen), `stella-strategy` (Fach-Substanz von
Entscheidungsvorlagen, optional), `oskar-organiser` + Connector-Storage-Tools (Protokoll-Ablage).

## Cross-references

- Grundmuster: [`ref_grundmuster`](references/ref_grundmuster.md) · Achsen: [`ref_skalierungsachsen`](references/ref_skalierungsachsen.md)
- Vorlage: [`ast_protokoll`](assets/ast_protokoll.md)
- Familie: `wolfgang-workshop` (moderierte Anlässe), `kira-keynote` (Vorträge) — RFC-SESSION-ARCHITECTURE-V1.
