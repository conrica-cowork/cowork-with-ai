---
name: bmd-framework-canon-bmc
date: 2026-05-31
content_digest: sha256:cd7fd8aa0b7ced2b69e14c41ea3a0765988cd5d3d4f8c69be8b3388826166439
---

# Business Model Canvas (BMC)

**Quelle:** Alexander Osterwalder & Yves Pigneur, *Business Model Generation*
(2010); aufbauend auf Osterwalders Dissertation (2004, Universite de Lausanne).
Vermarktet ueber Strategyzer.

## Was es ist

Eine visuelle 9-Bloecke-Architektur eines Geschaeftsmodells. Linke Haelfte
**Effizienz** (intern: was das Unternehmen tut), rechte Haelfte **Wert**
(extern: was der Kunde bekommt), Mitte das **Wertversprechen** als Bruecke.

## Die neun Bloecke

| Block | Leitfrage | Was reingeht |
|---|---|---|
| **Customer Segments** | Fuer wen schaffen wir Wert? Wer sind unsere wichtigsten Kunden? | Rolle, Branche, Job (nicht Demografie); operational definiert (Wer-Was-Wann-Warum) |
| **Value Propositions** | Welchen Wert liefern wir? Welches Kundenproblem loesen wir? | konkret formuliert, nicht generisch — VPC schliesst die Detail-Luecke |
| **Channels** | Wie erreichen wir den Kunden? Wie liefert er den Wert? | Vertriebs-, Liefer-, Kommunikations-Kanaele |
| **Customer Relationships** | Welche Beziehung erwartet der Kunde? Wie pflegen wir sie? | personal, self-service, community, automated |
| **Revenue Streams** | Wofuer bezahlt der Kunde? Wie? | Pay-per-Use, Subscription, Licensing, Asset Sale |
| **Key Resources** | Welche Schluessel-Ressourcen brauchen wir? | physisch, intellektuell, human, finanziell |
| **Key Activities** | Welche Schluessel-Aktivitaeten verlangt unser Modell? | Produktion, Problem-Solving, Plattform-Betrieb |
| **Key Partners** | Wer sind unsere Schluessel-Partner? Schluessel-Lieferanten? | strategische Allianzen, Buyer-Supplier, Coopetition |
| **Cost Structure** | Welche Kosten dominieren? Welche Ressourcen/Aktivitaeten sind teuer? | cost-driven vs. value-driven; Fix vs. variabel |

Pro Block wird **eine Hypothese** gefuehrt, nicht eine Sammlung an Optionen —
mehrere parallele BMC-Varianten als Vergleich, aber jedes als ein scharfer Satz
an Hypothesen.

## Wann anwenden

- Ein bestehendes Modell sichtbar machen (Inventar, Due Diligence).
- Ein geplantes Modell skizzieren (Outline-Phase).
- Mehrere Varianten vergleichen (Ideation, Pattern-Inspiration).
- Workshop-Standard fuer Strategie-Retraiten.

## Wann nicht

- **Fruehphase ohne Customer-Evidenz** — Lean Canvas ist die passendere
  Variante; BMC zu frueh fuehrt zu Phantasie-Bloecken (siehe `anti-patterns.md`
  "BMC-Folklore").
- **Plattform-Modelle ohne Erweiterung** — der klassische BMC differenziert
  Producer und Consumer nicht; Platform Canvas (Choudary) ist notwendig.
- **Sustainability-Mandate** — die oekonomische Schicht reicht nicht; Triple-Layered
  BMC ergaenzt Environmental und Social.

## Grenzen

- **Statisch.** Bildet Dynamik, Feedback, Lernen nicht ab. Wardley und Activity
  Systems schliessen diese Luecke.
- **Kunden-zentriert, nicht system-zentriert.** Wettbewerb, Regulation,
  Oekologie fehlen.
- **"Value Proposition" als Block zu grobkoernig.** VPC ist Pflicht-Erganzung.
- **Vollstaendigkeitsillusion.** Ein ausgefuellter Canvas ist nicht validiert
  — der `test`-Phase und der `test-exit`-Scrutiny gehoeren in jeden BMC-Lauf.

## Kritische Pruef-Fragen (Canvas-Audit)

1. Welche Hypothese in jedem Block ist die **risikoreichste**? Wurde sie
   getestet?
2. Sind die neun Bloecke **kohaerent** (Activity-System-Logik)? Welche Bloecke
   widersprechen sich?
3. Ist der Kunde im "Customer Segment" **operational** definiert
   (Wer-Was-Wann-Warum)? Oder ist es eine Demografie-Floskel?
4. Verdient das Modell echtes Geld (Revenue > Cost mit plausibler Logik) oder
   ist es eine Wachstumsbehauptung?
5. Sind die "Value Propositions" mit VPC tatsaechlich gegen einen Customer-Job
   geprueft?

## Beziehung zu anderen Frameworks

- **VPC** vertieft den Value-Propositions-Block — Pflicht-Anwendung.
- **JTBD** liefert die kausale Grundlage fuer Customer Segments und Value
  Propositions — ohne JTBD ist der BMC schwach.
- **Lean Canvas** ersetzt vier Bloecke (Key Partners → Problem, Key Activities
  → Solution, Key Resources → Key Metrics, Customer Relationships → Unfair
  Advantage) fuer Fruehphase-Mandate.
- **Activity Systems (Porter)** prueft, ob die Key-Activities-Konfiguration
  einen schwer kopierbaren Fit erzeugt.
- **Wardley** zeigt, welche Key Resources im falschen Evolutionsstadium stecken
  (Custom-Built wo Commodity sinnvoll waere).
- **BMN** liefert Pattern-Inspiration fuer Revenue Streams und Customer
  Relationships.

## Anti-Patterns

- **BMC-Folklore ohne JTBD.** Bloecke werden in Marketing-Sprache gefuellt,
  Customer Segment ist eine Persona ohne Job-Substanz, Value Proposition ist
  eine Buzzword-Triade. Outline-Exit-Scrutiny faengt das.
- **Single-Block-Optimierung.** Revenue-Block wird "verbessert" ohne
  Activity-System-Konsequenzen.
- **Vollstaendigkeitsillusion.** Workshop-Output ohne Validierungsplan; ein
  ausgefuellter Canvas wird mit einem getragenen Modell verwechselt.

## Quellen

- Osterwalder, Pigneur (2010): *Business Model Generation*. Wiley.
- Osterwalder (2004): *The Business Model Ontology*. Dissertation, Universite de Lausanne.
- Strategyzer Canvas-Material: https://www.strategyzer.com/canvas

<!-- Stage-1a-Stub: tiefer methodische Ausarbeitung (Block-Spezial-Heuristiken,
typische Bias-Patterns pro Block) folgt aus realem Pilot-Mandat. -->
