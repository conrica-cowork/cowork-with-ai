---
name: ast_buehnenfahrplan
description: 'Bühnenfahrplan-Vorlage — der dramaturgische Ablauf eines Vortrags/einer
  Keynote: Aussagen-Kette mit Schlüsselsätzen, Mini-Interaktionen und Timing.'
locale: de-CH
lifecycle: o1:new
conrica_dev_id: 20260626-072437697-2nsKjKGX8TDjX
asset_type: other
content_digest: sha256:f51fb3bfd8b09cf730c05a4592d841fe1ecbc87e62165f937c2cd7d9da56db23
---

# Bühnenfahrplan

## Description

Der minutengenaue dramaturgische Ablauf eines Vortrags/einer Keynote — das Vortrags-Pendant
zum Drehbuch. Je Bühnen-Einheit: die **Aussage** mit ihrem **Schlüsselsatz**, der **Anker/Beleg**,
eine optionale **Mini-Interaktion** und das Timing. Eröffnung und Schluss tragen den Bogen.

## Usage

Aussagen-Kette aus dem Interventionsdesign ([`ref_interventionsdesign`](../references/ref_interventionsdesign.md)) in Reihenfolge eintragen;
je Aussage den Schlüsselsatz (der eine Satz, der hängt) und den Anker. Mini-Interaktionen sparsam
setzen (alle ~5–8 min ein Aktivierungspunkt). Zeiten summieren, gegen das Zeitfenster prüfen.
`{{Platzhalter}}` ersetzen.

## Kopf

- **Titel / Anlass:** {{Titel}} · **Dauer:** {{z.B. 20 min}}
- **Publikum:** {{Grösse · Kreis}}
- **Wirkungsziel (Ergebnistyp):** {{Inspiration/Mobilisierung · Information}}
- **Kernbotschaft (eine Zeile):** {{…}}

## Ablauf

| Zeit | Einheit | Aussage / Inhalt | Schlüsselsatz | Anker / Beleg | Mini-Interaktion |
|---|---|---|---|---|---|
| {{0:00}} | Eröffnung | {{Aufmerksamkeit fangen}} | «{{…}}» | {{Bild/Story}} | {{Frage in den Raum}} |
| {{2:00}} | Aussage 1 (definieren) | {{was}} | «{{…}}» | {{…}} | — |
| {{6:00}} | Aussage 2 (Mechanismus) | {{wie}} | «{{…}}» | {{…}} | {{Handzeichen}} |
| {{10:00}} | Aussage 3 (Begründung) | {{warum lohnt es}} | «{{…}}» | {{…}} | — |
| {{14:00}} | Aussage 4 (Negativbeispiel) | {{was sonst passiert}} | «{{…}}» | {{…}} | {{Nachbar-Austausch 60s}} |
| {{18:00}} | Schluss | {{Mobilisierung / Call}} | «{{…}}» | {{…}} | {{…}} |

## Prüfpunkte vor Freigabe

- [ ] Wirkungsziel klar; jede Aussage zahlt darauf ein
- [ ] Jede Aussage hat den Stresstest bestanden + einen Schlüsselsatz
- [ ] Mind. zwei Mini-Interaktionen (kein reines Frontalreferat)
- [ ] Bogen geschlossen: Eröffnung fängt, Schluss mobilisiert
- [ ] Zeiten summiert, Puffer für Reaktion eingeplant
