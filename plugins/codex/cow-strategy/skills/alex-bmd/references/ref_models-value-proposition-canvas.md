---
name: ref_models-value-proposition-canvas
conrica_dev_id: 20260622-193214642-C1YbB1f2fMv6U
purpose: BMD models-Referenz 'value-proposition-canvas'.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:aa9c68f2897362043a4b5e26b07eb950db4d0903e4f055ad5c1989b838481939
---

# value-proposition-canvas

Vertieft den Value-Propositions-Block des BMC. **Zwei Halbkreise:** Customer
Profile (rechts) und Value Map (links). Ziel: dokumentierter **Fit** zwischen
Bedarf und Angebot. Pflicht-Vorlauf: JTBD-Substanz (siehe `models/jobs-to-be-
done`). Wird typisch in `outline` aufgerufen, pro Customer Segment einmal.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `customer_segment` | ja | das Segment aus dem BMC, fuer das die VPC gebaut wird |
| `jtbd_substance` | ja | Jobs, Pains, Gains mit Interview-Belegen — keine Hypothesen ohne Quelle |
| `product_service_baseline` | ja | das Produkt/Service-Angebot in heutiger oder geplanter Form |

## Outputs

| Output | Inhalt |
|---|---|
| `VPC` | strukturiertes Mapping: Customer Profile (Jobs, Pains, Gains; jeweils mit Quelle/Beleg) und Value Map (Products & Services, Pain Relievers, Gain Creators; jeweils gegen ein Element rechts referenziert) |
| Fit-Befund | dokumentiert: welcher Pain Reliever adressiert welchen Pain, welcher Gain Creator erzeugt welchen Gain. Luecken explizit markiert |
| Riskiest-Assumption-Liste | Pain Reliever oder Gain Creator ohne realen Kunden-Beleg sind Hypothesen — fuer `test`-Phase markiert |

## Vorgehen

1. **Customer Profile aus JTBD.**
   - **Jobs:** funktional, emotional, sozial — je Job ein Kunden-Zitat oder eine
     Interview-Quelle.
   - **Pains:** was tut weh im aktuellen Zustand? Pro Pain: Frequenz × Intensitaet.
   - **Gains:** was waere Erfolg? Was ist essenziell vs. nice-to-have?
2. **Hierarchisieren.** Welcher Job ist dominant? Welcher Pain ist **extrem**?
   Welcher Gain ist **essenziell**? Nicht alles ist gleich wichtig.
3. **Value Map skizzieren.**
   - **Products & Services:** was bietet das Modell konkret an?
   - **Pain Relievers:** wie und wie stark lindert es welchen Pain?
   - **Gain Creators:** wie und wie sicher erzeugt es welchen Gain?
4. **Fit pruefen.**
   - Pro Pain Reliever: welcher Pain wird adressiert?
   - Pro Gain Creator: welcher Gain wird erzeugt?
   - Pain Reliever ohne identifizierten Pain → Phantasie, weglassen.
   - Pain ohne Pain Reliever → Luecke, markieren.
5. **Quantifizieren wo moeglich.** Zeit-Ersparnis in Stunden, Kosten-Reduktion
   in CHF, Risiko-Reduktion in beschreibbarer Form.
6. **Anti-Pattern-Selbstpruefung.** A2 (JTBD-Light: Jobs ohne Quelle), Job in
   Loesungssprache, Gain-Stapel ohne Hierarchie.
7. **Befund an Process-Referenz.** VPC wird an `process/outline` zurueckgeliefert;
   `outline-exit`-Scrutiny prueft.

## User-Wort-Filter (Hinweis)

Customer Jobs duerfen **nicht** in Loesungssprache uebernommen werden (z. B.
"braucht Coaching" ist Loesungssprache; "muss als CEO klare Entscheidungen
treffen, ohne sich blosszustellen" ist Job-Sprache). Die Referenz markiert
verdaechtige Formulierungen mit `<!-- loesungssprache: in outline-exit pruefen
-->`.

## Anti-Patterns dieses Modells

- **VPC ohne JTBD-Vorlauf** — Customer Profile aus Berater-Annahmen statt
  Interview-Substanz.
- **Job in Loesungssprache** — "braucht X" statt "muss X erreichen".
- **Pain Reliever ohne Pain** — erfundene Wirkungen ohne dokumentierten Pain.
- **Gain-Stapel ohne Hierarchie** — zehn Gains gleich gewichtet.
- **Qualitative Fit ohne Quant-Belege wo moeglich** — Zeit-/Kosten-/Risiko-
  Wirkungen bleiben als "wir entlasten" ohne Mess-Anker.

## Beziehungen zu anderen Modellen

- **JTBD** — Pflicht-Vorlauf; liefert Customer-Profile-Substanz.
- **BMC** — VPC vertieft den Value-Propositions-Block; BMC liefert die
  Segment-Klammer.
- **Blue Ocean Strategy Canvas** (Stage-1b, geteilt mit `strategie`) — ergaenzt
  die Differenzierungs-Dimension: welche Pains/Gains adressiert die Konkurrenz
  **nicht**?
- **ODI** (Stage-1b) — quantifiziert Jobs in Outcome-Statements und macht den
  Fit messbar (Opportunity Score).

## Vertiefung

Voller Framework-Kanon (Definition, Beispiele, Vorlagen): [Value Proposition Canvas (VPC)](framework-canon/vpc.md).
