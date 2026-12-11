---
name: bmd-meta-model
date: 2026-05-31
content_digest: sha256:96a51babee5dfc45a3ae817c44c7e6705ed691c6f5ce9a2bb3240e20f7b3fb9a
---

# Meta-Modell — Drei Ringe

Das BMD-Methoden-Universum gruppiert sich in **drei Ringe** mit klarer Rolle.
Die Wahl, welches Framework in einem Mandat zum Einsatz kommt, folgt zuerst dem
Ring, dann dem Engagement-Kontext (siehe Flow-Referenzen).

```
                  +---------------------------------+
                  |       RING 3 — DIAGNOSE-LINSEN  |
                  |   RBV / VRIO * Dynamic Cap.     |
                  |   Service-Dominant Logic        |
                  |   Porter Activity Systems       |
                  +-----------------+---------------+
                                    |
                  +-----------------v---------------+
                  |     RING 2 — SPEZIALISIERUNGEN  |
                  |   Lean Canvas (Fruehphase)      |
                  |   Platform Canvas (Multi-Sided) |
                  |   Triple-Layered BMC (Sustain.) |
                  |   Wardley Map (Tech-Evolution)  |
                  |   BMN (55 Pattern)              |
                  |   Blue Ocean Strategy Canvas    |
                  +-----------------+---------------+
                                    |
                  +-----------------v---------------+
                  |         RING 1 — BACKBONE       |
                  |                                 |
                  |   BMC  +  VPC  +  JTBD          |
                  |   (Modell + Wert + Kunde)       |
                  |                                 |
                  +---------------------------------+
```

## Ring 1 — Backbone (immer verfuegbar)

Drei Frameworks, die in **jedem** BMD-Mandat zum Einsatz kommen — unabhaengig
vom Engagement-Kontext. Sie sind in Stage-1a als Models-Referenzen gebaut.

| Framework | Was es leistet | Referenzen |
|---|---|---|
| **Business Model Canvas (BMC)** | 9-Bloecke-Visualisierung der gesamten Wertlogik | `models/business-model-canvas` |
| **Value Proposition Canvas (VPC)** | Fit zwischen Customer Profile und Value Map | `models/value-proposition-canvas` |
| **Jobs-to-be-Done (JTBD)** | Kausales Customer-Insight-Modell als Grundlage von VPC und BMC-Customer-Segments | `models/jobs-to-be-done` |

## Ring 2 — Spezialisierungen (engagement-driven)

Sechs Frameworks, die je nach Engagement-Kontext dazukommen. **In Stage-1a nicht
gebaut** — Stage-1b/2.

| Framework | Wann | Referenzen (Stage-1b) |
|---|---|---|
| **Lean Canvas** | Fruehphase, MVP, hohe Hypothesenlast | `models/lean-canvas` |
| **Platform Business Model Canvas** | Marketplaces, Multi-Sided | `models/platform-business-model` |
| **Triple-Layered BMC** | Sustainability-/ESG-Mandate | `models/triple-layered-bmc` |
| **Wardley Mapping** | Tech-Strategie, Plattform, Cloud | `models/wardley-map` |
| **St. Galler Business Model Navigator (BMN)** | Modell-Innovation via Pattern-Rekombination | `models/business-model-navigator` |
| **Blue Ocean Strategy Canvas** | Re-Definition von Wettbewerbsfaktoren — geteilt mit `strategie` | `models/blue-ocean-canvas` (unter `strategie`) |

## Ring 3 — Diagnose-Linsen (orthogonal)

Vier Frameworks, die **anders** funktionieren: keine Tools, sondern
Diagnose-Linsen. Sie pruefen ein bestehendes Modell auf bestimmte Eigenschaften
und sind nie alleinige Methoden eines Mandats. **In Stage-1a nicht gebaut.**

| Linse | Was sie prueft | Referenzen (Stage-1b) |
|---|---|---|
| **RBV / VRIO (Barney 1991)** | Ressourcen-Tragfaehigkeit eines Modells | `models/rbv-vrio` |
| **Dynamic Capabilities (Teece 1997/2007)** | Anpassungsfaehigkeit eines Modells | `models/dynamic-capabilities` |
| **Service-Dominant Logic (Vargo/Lusch 2004)** | Wert-im-Gebrauch-Sicht statt Goods-Dominant | `models/service-dominant-logic` |
| **Porter Activity Systems (Porter 1996)** | Aktivitaeten-Fit und Differenzierung — geteilt mit `strategie` | `models/porter-activity-system` (unter `strategie`) |

## Methoden-Wahl-Heuristik (fuer Flow-Referenzen)

Wahl-Logik in Kuerze (ausfuehrlich in den fuenf Flow-Referenzen unter `modules/bmd/flow/`):

| Anlass | Ring 1 Pflicht | Ring 2 Hinzu | Ring 3 Pruefung |
|---|---|---|---|
| Startup, Fruehphase | BMC (spaeter), JTBD-Light | Lean Canvas | — |
| KMU, neues Feld | BMC, VPC, JTBD | BMN (Inspiration) | Activity Systems |
| Konzern-Innovation | BMC, VPC, JTBD | BMN, ODI | Activity Systems, RBV, Dyn. Cap. |
| Plattform/Marketplace | BMC, VPC, JTBD (pro Seite) | Platform Canvas, Wardley | — |
| Sustainability-Pivot | BMC, VPC, JTBD | Triple-Layered BMC | — |

## Bewusst **nicht** im Kanon

- AI-Business-Model-Varianten — kein etablierter Standard, hohe Halbwertszeit.
- Web3-/Token-Modelle — als Pattern-Subset im BMN gefuehrt, nicht als eigenes Framework.
- Business Model You — Personal-Branding-Adaption, gehoert in `profil`-Disziplin.
- ODI (Outcome-Driven Innovation, Ulwick) ist **nicht** ein eigener Ring-1-Backbone — Stage-1b kann ein eigenes Modell daraus machen, oder es bleibt als Vertiefung in `models/jobs-to-be-done`.

## Quellen

- `library/research/business-model-development.md` §4 (Meta-Modell) *(lost source — see [#113](https://github.com/tqhaas/conrica-dev/issues/113))*.
- Osterwalder/Pigneur (2010), Maurya (2010), Christensen (2016), Wardley (2018), Gassmann (2014), Kim/Mauborgne (2005), Porter (1996), Barney (1991), Teece (1997), Vargo/Lusch (2004).
