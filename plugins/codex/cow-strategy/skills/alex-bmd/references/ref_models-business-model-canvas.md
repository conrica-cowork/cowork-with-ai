---
name: ref_models-business-model-canvas
conrica_dev_id: 20260622-193214643-CK5661HKAh5py
purpose: BMD models-Referenz 'business-model-canvas'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:a3d7f271f7a7984c5bde25094055f64fd18b6b3491f167a28bc214c15faf2b02
---

# business-model-canvas

Backbone-Modell der BMD-Arbeit. Visualisiert die gesamte Wertlogik in **neun
Bloecken**: Customer Segments, Value Propositions, Channels, Customer
Relationships, Revenue Streams, Key Resources, Key Activities, Key Partners,
Cost Structure. Wird im Typ-Process von Process-Phase `outline` aufgerufen;
in `flow-startup` ist Lean Canvas die Fruehphase-Form, BMC kommt spaeter (siehe
`flow/startup/MODULE.md`).

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `customer_evidence` | ja | JTBD-Substanz aus `research`-Phase — Customer Jobs, Pains, Gains mit Interview-Belegen |
| `competitor_mapping` | ja | mindestens drei Wettbewerber-Cluster mit Differenzierungs-Hypothese |
| `cost_baseline` | ja | grobe Investment- und Operating-Cost-Hypothese fuer die Aktivitaeten |
| `flow_context` | ja | der gewaehlte Flow (steuert Modell-Kombinationen, z. B. ob VPC und Platform Canvas dazukommen) |

## Outputs

| Output | Inhalt |
|---|---|
| `BMC` | strukturierter Output mit allen 9 Bloecken; pro Block: scharfe Hypothese + Risiko-Markierung (welche Annahme ist riskantest?) + Belege wo vorhanden |
| Riskiest-Assumption-Liste | aus den Block-Risiko-Markierungen abgeleitet — Input fuer `test`-Phase |
| BMC-Folklore-Selbstpruefung | pro Block: Marketing-Voice-Check (siehe `anti-patterns.md` A1, A7) |

## Vorgehen

1. **Customer Segments zuerst.** Auf Basis JTBD-Substanz, nicht Demografie.
   Pro Segment: Rolle, Situation, dominanter Job.
2. **Value Propositions.** Pro Segment ein scharfer Satz — was bekommt dieser
   Kunde, das er anderswo nicht bekommt? Verweis auf VPC (`models/value-
   proposition-canvas`).
3. **Channels & Customer Relationships.** Wie erreichen wir den Kunden, wie
   pflegen wir die Beziehung? Anschluss an die Channels in Wardley-Sicht
   (Stage-1b).
4. **Revenue Streams.** Numerate. Pricing-Modell, Mengen-Hypothese, Margen-
   Hypothese. **Keine "wir verdienen mit X" als Endform.**
5. **Key Activities, Key Resources, Key Partners.** Was muessen wir tun, was
   muessen wir haben, mit wem? Pro Partner: kommit-faehig oder spekulativ?
6. **Cost Structure.** Traceable zu Activities und Resources. Fix vs. variabel.
7. **Block-Kohaerenz-Pruefung.** Pro Block-Aenderung: welche anderen Bloecke
   verschieben sich? Activity-System-Logik (Porter, Stage-1b).
8. **Risiko-Markierung.** Pro Block: welche Annahme ist die riskanteste?
   (Riskiest-Assumption-Liste).
9. **Anti-Pattern-Selbstpruefung.** A1 (Folklore), A4 (Single-Block-
   Optimierung), A7 (Glatte Value Proposition) — pro Block prufen.
10. **Befund an Process-Referenz.** Das BMC wird an `process/outline` zurueck-
    geliefert; `outline-exit`-Scrutiny prueft danach.

## User-Wort-Filter (Hinweis)

User-Begriffe in BMC-Inputs (z. B. Customer-Segment-Beschreibung) werden **nicht
1:1** uebernommen. Pro Begriff wird im `outline-exit`-Gate gegen Anti-Pattern A7
(Glatte Value Proposition, Buzzword-Triade) und Anti-Pattern A1 (BMC-Folklore)
geprueft. Die Referenz markiert verdaechtige User-Worte mit `<!-- user-wort:
gefiltert in outline-exit -->`.

## Anti-Patterns dieses Modells

- **BMC-Folklore ohne JTBD** (`anti-patterns.md` A1) — Bloecke gefuellt aus
  Marketing-Voice, kein JTBD-Beleg.
- **Single-Block-Optimierung** (A4) — ein Block wird verschoben ohne
  Konsequenz-Pruefung.
- **Phantom-Revenue, Phantom-Partner** — Behauptungen ohne Pricing-Modell
  oder Partner-Verhandlung.
- **Vollstaendigkeitsillusion** — ausgefuellt = validiert (es ist nicht).
- **Provenance-Anker** (A10) — "nach Osterwalder/Pigneur" als Substanz-Anker.

## Beziehungen zu anderen Modellen

- **VPC** vertieft den Value-Propositions-Block — bei `outline` Pflicht.
- **JTBD** liefert die Customer-Segment- und Value-Proposition-Substanz —
  Pflicht-Vorlauf.
- **Lean Canvas** (Stage-1b) ist die Fruehphase-Variante; ersetzt vier Bloecke.
- **Activity Systems (Porter, Stage-1b)** — Kohaerenz-Check fuer Key Activities.
- **BMN (Stage-1b)** — Pattern-Inspiration fuer Revenue Streams und Customer
  Relationships.
- **Wardley (Stage-1b)** — Component-Position fuer Key Resources.

## Vertiefung

Voller Framework-Kanon (Definition, Beispiele, Vorlagen): [Business Model Canvas (BMC)](framework-canon/bmc.md).
