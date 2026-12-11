---
name: ref_playbooks
purpose: Event-Playbooks (Anlass-Typen A–G, mit Rückgrat-Sequenz, Qualitätskriterien
  und typischen Fehlern) und Methoden-Playbooks (World-Café, Open Space …), die die
  7 Grundmuster zu festen Formaten sequenzieren.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:01596607ef35c39695aa1f580b5ce247045db2730cdb8b47289e017eb0045fb1
---

# Playbooks (L2)

Zwei Arten von Playbooks, beide auf der **L2-Schicht** über den 7 Grundmustern
([`ref_grundmuster`](ref_grundmuster.md)); konkrete Formate (L2) und Komplex-Methoden (L3) in `methoden`:

- **Event-Playbooks** — der *Anlass-Typ* (Leitbild-Retraite … Training). Wählt das Routing.
- **Methoden-Playbooks** — die *Interaktionsform* (World-Café, Open Space …). Strukturiert
  einen Phasenabschnitt; setzt sich aus **Basis-Interaktionen** ([`ref_interaktionen`](ref_interaktionen.md)) zusammen
  und ist über Anlässe hinweg wiederverwendbar.

Sequenzen sind in Grundmustern ausgedrückt; feine Schritt-Namen (Generieren, Strukturieren,
Bewerten …) sind Achsenpositionen der 7 (siehe [`ref_grundmuster`](ref_grundmuster.md) / `methoden`).

## Event-Playbooks (Anlass-Typen) — Überblick

| Playbook | Typ | Output-Lokus / Setting | Rückgrat (Grundmuster-Sequenz) |
|---|---|---|---|
| **A — Leitbild-Retraite** | Mission, Vision, Werte | Organisation / Führungsgremium | Aufnehmen → Generieren → Strukturieren → Vereinbaren |
| **B — Strategie-Retraite** | Gesamt-/Fachstrategie (Fachinput aus `strategy`) | Organisation / Führungsgremium | IST → Verstehen → SOLL → GAP → Bewerten → Entscheiden |
| **C — Ausrichtungs-Retraite** | Prioritäten, Jahresfokus | Organisation / Führungsgremium | Aufnehmen → Bewerten → Entscheiden → Vereinbaren |
| **D — Führungs-Retraite** | Führungsverständnis, Zusammenarbeit | Organisation / Führungsgremium | Reflektieren → Aufnehmen → Vereinbaren |
| **E — Organisations-Retraite** | Struktur, Rollen, AKV/RACI | Organisation / Führungsgremium | Verstehen → Strukturieren → Entscheiden → Vereinbaren |
| **F — Operativer Workshop** | Prozess-, Problem-, Roadmap-, Team-Workshop | Organisation / operative Gruppe | je nach Ziel (oft Strukturierter Problemlösungsablauf) |
| **G — Training** | Kompetenz-/Verhaltensänderung bei Personen | Person | ARIVA / Sandwich / Kolb |

Routing (Output-Lokus → Typ → Playbook) steuert der `session`-Router. Darunter die Playbooks
im Detail (Ziel · typischer Ablauf · Qualitätskriterien · typische Fehler).

### Playbook A — Leitbild-Retraite

**Ziel**: Mission, Vision und/oder Werte erarbeiten

**Typischer Ablauf (1.5–2 Tage)**:

1. Ankommen + Spielregeln + Kontext setzen («Warum Leitbild? Was haben wir?»)
2. Informieren: Auftraggeber-Statement zur Ausgangslage (max. 20 min)
3. Aufnehmen — IST-Identitaet: «Wer sind wir heute?» (Einzelreflexion → Kleingruppen → Plenum)
4. Generieren — Werte-Exploration: gestalterische Methode (Malen, Collagen, Lego-Prinzip)
5. Generieren — SOLL-Identitaet: «Wer wollen wir sein?» (Golden Circle)
6. Strukturieren — Mission-Entwurf: 1-2-4-All, Kernaussagen verdichten
7. Generieren — Vision-Entwurf: Mini-Zukunftswerkstatt (L3)
8. Bewerten + Entscheiden — Werte-Priorisierung: dot-Voting oder Konsent
9. Vereinbaren — Formulierungen festhalten, SMART-Tasks fuer Feinschliff
10. Reflektieren + Abschliessen — AHA-Harvesting + Mini-Retro + Checkout

**Qualitaetskriterien**: Pass: Formulierte Mission + Vision + 3–5 priorisierte Werte als Draft. Fail: Nur «wir haben diskutiert» ohne greifbare Entwuerfe.
**Typische Fehler**: Zu abstrakt bleiben | Werte als Wunschliste statt gelebte Prinzipien | Keine Einzelreflexion vor Gruppendiskussion.

### Playbook B — Strategie-Retraite

**Ziel**: Gesamtstrategie oder Fachstrategie erarbeiten (Produkt, Marketing, etc.)
**Pflicht-Schnittstelle**: `strategy`-Skill aktivieren — liefert Frameworks pro Tagesblock

**Typischer Ablauf (1.5–2 Tage)**:

1. Ankommen + Spielregeln + Strategischen Rahmen setzen
2. Informieren: CEO/CFO-Briefing zu Marktlage und strategischen Vorgaben (max. 20 min)
3. Aufnehmen — IST-Analyse: Fakten, Markt, Trends, Staerken/Schwaechen (Verortungsraster + Einzelreflexion)
4. Verstehen — Problem/Herausforderung benennen: 5-Why → Kernproblem
5. Generieren — SOLL-Zustand: «Wo wollen wir in 3–5 Jahren stehen?» (Mini-Zukunftswerkstatt L3 oder Golden Circle)
6. Strukturieren — GAP-Analyse: IST↔SOLL Delta → Handlungsfelder clustern
7. Bewerten — Hebel priorisieren: Priority Poker, WSJF oder Wirkung-x-Machbarkeit-Matrix
8. Generieren + Vereinbaren — Massnahmen ableiten: 1-2-4-All → SMART-Tasks
9. Bewerten — Risiko-Check: Risiko-Jenga → Hauptrisiken benennen, Mitigationen skizzieren
10. Vereinbaren + Reflektieren + Abschliessen — Ergebnissicherung + AHA + Mini-Retro + Checkout

**Komplex-Methode als Rueckgrat**: Strukturierter Problemloesungsablauf (L3) — IST → Verstehen → SOLL → GAP → Hebel → Massnahmen.
**Qualitaetskriterien**: Pass: Priorisierte Handlungsfelder + SMART-Massnahmen + Risiken benannt. Fail: «Wir sollten mal…» ohne Priorisierung und Verantwortlichkeiten.
**Typische Fehler**: IST-Analyse ueberspringen | Zu viele Handlungsfelder (max. 5–7) | Keine Priorisierung | Strategie-Inhalte selbst erfinden statt `strategy`-Skill nutzen.

### Playbook C — Ausrichtungs-Retraite

**Ziel**: Gemeinsame Ausrichtung finden, Prioritaeten setzen

**Typischer Ablauf (1 Tag)**:

1. Ankommen + Spielregeln + Kontext: «Warum brauchen wir Ausrichtung?»
2. Aufnehmen — Standortbestimmung: Verortungsraster oder Matrix (z.B. Freud/Leid – Prozess/Kultur)
3. Aufnehmen — Themen-Sammlung: alle Baustellen erfassen
4. Bewerten — Prioritaeten-Screening: T-Shirt-Sizing → grobe Sortierung
5. Verstehen — Top-3-Themen vertiefen: Kleingruppen mit verkuerztem Problemloesungsablauf
6. Entscheiden — Konsent oder dot-Voting
7. Vereinbaren — SMART-Tasks + Verantwortlichkeiten zuweisen
8. Reflektieren + Abschliessen — AHA-Harvesting + Mini-Retro + Checkout

**Qualitaetskriterien**: Pass: Klare Top-3 Prioritaeten mit Verantwortlichen und naechsten Schritten. Fail: Lange Themenliste ohne Fokus.
**Typische Fehler**: Alles gleich wichtig → keine echte Priorisierung | 15%-Solution vergessen.

### Playbook D — Fuehrungs-Retraite

**Ziel**: Fuehrungsverstaendnis entwickeln oder schaerfen

**Typischer Ablauf (1–1.5 Tage)**:

1. Ankommen + Spielregeln + persoenliche Einstiegsfrage: «Was bedeutet Fuehrung fuer mich?»
2. Aufnehmen — IST-Fuehrungskultur: Einzelreflexion → Kleingruppe → Verortungsraster
3. Verstehen — Spannungsfelder: Matrix (z.B. Kontrolle↔Vertrauen, Stabilitaet↔Agilitaet)
4. Generieren — SOLL-Fuehrungsverstaendnis: gestalterische Methode → «So wollen wir fuehren»
5. Strukturieren — Leitsaetze formulieren: 1-2-4-All
6. Entscheiden — Konsent
7. Vereinbaren — Umsetzung: «Was aendere ich ab Montag?» → 15%-Solution → SMART-Tasks
8. Reflektieren + Abschliessen — AHA + Mini-Retro + Checkout

**Optional bei Vertrauensaufbau**: HSR (Heard, Seen, Respected) als Vertiefungsblock.
**Qualitaetskriterien**: Pass: 3–5 Fuehrungsleitsaetze + persoenliche Commitments. Fail: Nur Diskussion ueber «gute Fuehrung» ohne konkrete Leitsaetze.
**Typische Fehler**: Zu theoretisch | Keine persoenlichen Commitments | Kein «ab Montag»-Bezug.

### Playbook E — Organisations-Retraite

**Ziel**: Aufbau, Ablauf, AKV, RACI oder Rollen klaeren

**Typischer Ablauf (1–2 Tage)**:

1. Ankommen + Spielregeln + Kontext: «Was funktioniert, was nicht?»
2. Aufnehmen — IST-Analyse: Aktuelle Struktur, Schmerzpunkte
3. Verstehen — 5-Why pro Schmerzpunkt: Ursachen identifizieren
4. Generieren — Wertschoepfungslogik klaeren: «Welche Ergebnisse muessen wir liefern?»
5. Strukturieren — SOLL-Struktur entwerfen: Varianten erarbeiten (Kleingruppen)
6. Bewerten — Vergleich: Wirkung-x-Machbarkeit oder Pro/Contra
7. Entscheiden — Konsent
8. Vereinbaren — AKV/RACI-Zuordnung: Rollen und Verantwortlichkeiten definieren, Matrix befuellen
9. Vereinbaren — SMART-Tasks + Migrationsplan skizzieren
10. Reflektieren + Abschliessen — AHA + Mini-Retro + Checkout

**Vorbereitungsauftrag (vor Termin)**: AKV/RACI-Vorarbeit durch HR/Org-Verantwortliche — nicht ad-hoc waehrend Retraite definieren.
**Qualitaetskriterien**: Pass: Entschiedene Struktur + AKV/RACI-Matrix + Umsetzungsschritte. Fail: «Wir schauen uns Varianten an» ohne Entscheid.
**Typische Fehler**: Organigramm zeichnen ohne Wertschoepfungslogik | RACI ohne klaren Scope | AKV/RACI ad-hoc statt vorbereitet.

### Playbook F — Operativer Workshop

**Ziel**: Konkretes Arbeitsergebnis fuer operative Gruppe (kein Fuehrungsgremium-Setting)
**Beispiele**: Prozess-Workshop, Retrospektive, Onboarding-Workshop, Problem-Workshop, Team-Aufstellung, Roadmap-Workshop

**Typischer Ablauf (0.5–1 Tag)**:

1. Ankommen + Spielregeln + Auftrag explizit machen
2. Informieren (optional): Briefing durch Auftraggeber oder Fachverantwortlichen (max. 20 min)
3. Aufnehmen — IST: Was haben wir? Was wissen wir? Wo stehen wir?
4. Verstehen — Problem oder Aufgabe analysieren
5. Generieren — Optionen / Loesungen / Ideen
6. Strukturieren — Cluster, Synthese
7. Bewerten — Pruefung gegen Kriterien
8. Entscheiden — Auswahl
9. Vereinbaren — SMART-Tasks + Verantwortlichkeiten
10. Reflektieren + Abschliessen — Mini-Retro + Checkout

**Anpassung an Dauer**: 0.5 Tag → max. 2 Ergebnisse, Schritte 3–5 oder 6–9 fokussieren; 1 Tag → vollstaendiger Ablauf mit Pausen.
**Qualitaetskriterien**: Pass: Konkretes Ergebnis (Prozess-Map / Massnahmenliste / Entscheid / Roadmap) + SMART-Tasks. Fail: «Wir haben uns ausgetauscht» ohne greifbares Ergebnis.
**Typische Fehler**: Auftrag nicht klar genug → kein klarer Output | Methodenvielfalt erzwingen bei Halbtag | Informieren-Block zu lang.

### Playbook G — Training

**Ziel**: Kompetenz-/Verhaltensaenderung bei Teilnehmenden — Output-Lokus liegt bei Person
**Pflicht-Gates vor Konzeption**: Bloom-Lernziel pro Sequenz mit beobachtbarem Verb · Antwort auf «Was tun TN nach dem Training konkret anders?» (beobachtbar, messbar).

**Typischer Ablauf (1–3 Tage je nach Komplexitaet)**:

1. Ankommen — Lernziel-Transparenz: TN kennen Bloom-Lernziel, koennen es in eigenen Worten wiederholen
2. Aufnehmen — Vorerfahrung aktivieren: «Wann habt ihr X schon erlebt? Was ging schief, was klappte?»
3. Informieren — Modell, Konzept oder Vorgehen darbieten (max. 20 min, dann Sandwich-Verarbeitung)
4. Verstehen — Verarbeitung (Lehrgespraech, Fallarbeit) — Modell wird gruppenintern angeeignet
5. Anwenden — Üben in geschuetztem Setting: Demonstration, dann Live-Üben oder Rollenspiel mit Feedback
6. Anwenden — Vertiefung mit komplexeren Faellen: 4-Stufen-Methode (L3) oder Simulation
7. Reflektieren — Kolb-Reflexion oder W/SW/NW: Erfahrung → Konzept → naechste Erprobung
8. Reflektieren — Lernerfolgs-Check: Self-Assessment, Peer-Review oder Quiz gegen das Bloom-Lernziel
9. Vereinbaren — Transfer-Auftrag: Action Plan, Lerntagebuch, Buddy-Pairing, Follow-up-Termin
10. Abschliessen — AHA-Harvesting + Brief an mich selbst (verzoegerter Trigger) + Checkout

**Komplex-Methoden als Rueckgrat**: Sandwich-Prinzip (L3) ueber den Tag, ARIVA (L3) pro Sequenz, Kolb-Lernzyklus (L3) bei Verhaltens-Training.
**Qualitaetskriterien**: Pass: Bloom-Lernziel + Anwenden ≥ 30 % der Zeit + Lernerfolgs-Check + Transfer-Auftrag. Fail: «Vortrag mit Übungs-Anhang» — Informieren-Anteil zu hoch, Anwenden zu kurz.
**Typische Fehler**: Vage Lernziele statt Bloom-Verb | Informieren-Block > 20 min ohne Sandwich | Kein Lernerfolgs-Check | Kein Transfer-Auftrag (Wirkung verpufft am Montag) | Reines Wissens-Training ohne Anwenden (Bloom 1–2 statt 3+) | 4-Stufen-Methode bei komplexem Verhalten (zu mechanistisch).

## Methoden-Playbooks

### World-Café

**Was es ist:** Teilnehmende sitzen in kleinen Gruppen an Thementischen; nach fester Zeit
**wechseln** die Gäste den Tisch (Rotation). Ideen wandern von Tisch zu Tisch und werden
weitergesponnen; am Schluss werden die Ergebnisse ins Plenum getragen. Setzt sich zusammen
aus den Basis-Interaktionen **Tischgespräch (mit/ohne Host)**, **Rotation**, **Plenum-Input**,
**Check-in** und **Ernte** ([`ref_interaktionen`](ref_interaktionen.md)).

**Eignung:** Gruppe ab ~16 Personen, komplexes Thema, viele Perspektiven nötig. Unter 16
Personen eher 1-2-4-All oder ein moderiertes Gespräch in U-Form.

**Skalierungsachsen** — vier Hebel; pro Hebel die passende Variation wählen (siehe [`ref_skalierungsachsen`](ref_skalierungsachsen.md)):

| Achse | skaliert | wenig → viel |
|---|---|---|
| **1 Anzahl Teilnehmende** | Empfang, Zahl der Tische, Wechselzeiten (5–7 Gäste/Tisch) | 15 → 300 |
| **2 Informationsbedarf** | Dauer des Plenum-Inputs | kurzer Impuls → mehrere Blöcke |
| **3 Verfügbare Netto-Zeit** | Anzahl Tischrunden | 1 Std./2 Runden → 3 Std./3 Runden |
| **4 Bedarf an Ernte** | Aufwand von Ernte & Fazit | gemeinsame Sicht → Einigkeit → Beschluss |

Dazu die **Art der Fragestellung** (qualitativ): *resultatorientiert* (Lösungen für ein
Problem) vs. *resultat-offen* (echtes World-Café — die Frage ist Teil des Prozesses).

**Grobablauf (Bausteine, Reihenfolge fix, Dauer variiert):**

1. **Empfang & Ankommen** — Stehkaffee, lockeres Eintreffen, Atmosphäre.
2. **Plenum-Einstieg** — Begrüssung, Input, Spielregeln, Check-in, Themen & Tische vorstellen.
3. **Tischrunden mit Rotation** — das Herzstück; je Runde Begrüssung (~5′) · Austausch (15–30′) · Abschluss (~3′); dazwischen Wechsel (5–15′ nach Teilnehmerzahl).
4. **Plenums-Ernte** — Kernbotschaften der Tische, mündlich, verdichtet (Tiefe nach Achse 4).
5. **Fazit & Abschluss** — Einordnung durch die Auftraggeberseite, nächste Schritte.
6. **Networking** (optional) — offener Schluss / Apéro.

**Querschnitt-Elemente** (in jeder Variante): Check-in · sichtbare Spielregeln · Timebox mit
Signal · Parkplatz · Ernte & klarer Abschluss.

### Weitere Methoden-Playbooks (Kurzform)

| Playbook | Basis-Interaktionen / Sequenz | Eignung |
|---|---|---|
| **Open Space** | Themen-Marktplatz → Sessions in Selbstorganisation → Gallery Walk + Massnahmen | Gruppe > 20, emergente Themen, ½–2 Tage |
| **Mini-Design-Thinking** | Verstehen → Definieren → Ideen → Prototyp → Test (Double Diamond) | Innovation, Problemlösung |
| **Fishbowl** | Innen-/Aussenkreis, freier Stuhl | kontroverses Thema, Beobachter-Lernen |
| **Barcamp / Lean Coffee** | *(geplant)* selbstorganisierte Agenda + timeboxed Diskussion | offene, partizipative Formate |

## Mischformen

Reale Mandate sind oft Mischformen — z.B. Strategie-Retraite mit Führungs-Trainings-Block
(B + G-Sequenz), Onboarding-Workshop mit Wissensvermittlung (F + Informieren-Sequenz mit
Sandwich), Leitbild-Retraite mit Werte-Training (A + abgeleitetes G als Folge-Mandat).

Vorgehen: (1) dominanten Typ identifizieren (primärer Output-Lokus?); (2) Hauptplaybook
wählen; (3) Trainings-Sequenz separat als Block einbauen — mit eigenem Bloom-Lernziel und
Lernerfolgs-Check; (4) Qualitätsprüfung: Hauptkriterien + Trainings-Kriterien für den
Trainings-Anteil.

## Cross-references

- [`ref_grundmuster`](./ref_grundmuster.md) — die 7 Grundmuster, die diese Playbooks sequenzieren.
- [`ref_interaktionen`](./ref_interaktionen.md) — die wiederverwendbaren Basis-Interaktionen.
- [`methoden`](./methoden.md) — die L2-Formate und L3-Komplex-Methoden.
- [`ref_skalierungsachsen`](./ref_skalierungsachsen.md) — die Achsen-Methode hinter den Playbook-Varianten.
