---
name: ref_subject-types
conrica_dev_id: 20260622-064857284-3v66QwRtdb1rH
description: Subject-Type-Differenzierung des PERSONALITY-PROFILE — Person- vs. Company-Subject,
  gleiche Felder mit unterschiedlicher Auspraegungs-Logik, plus Edge-Faelle.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:4feecbd38490b2419da72900a69cc85fff8b37eaadeda17ce64e3b6ad8774387
---

# personality-profile — subject-types

Das Pflicht-Feld `subject_type` (`person` | `company`) am Kopf des Profils entscheidet die Auspraegungs-Logik. Die Felder-Liste ist fuer beide identisch, die Substanz pro Feld folgt unterschiedlicher Logik.

## Person vs. Firma

- **`identity_core`** — Person: Ich-Aussage; Firma: Wir-Aussage (Organisations-Selbstbild von innen, nicht aus dem Marketing).
- **`intrinsic_motivation`** — Person: individuell, biografisch belegt; Firma: organisational, belegt durch Entscheidungen gegen den Markt-Strom und kulturelle Praezedenz-Faelle.
- **`psychological_patterns`** — Person: individuelle Reaktions-/Entscheidungs-Muster; Firma: kulturell eingespielte Reflexe (oft Founder-gepraegt, loesen sich mit Groesse vom Founder).
- **`disg_color`** — Person: Verhalten unter Druck; Firma: Kultur-DISG, wie die Organisation im Sales-/Stakeholder-Kontakt im Mittel auftritt.
- **`values`** — Form gleich; bei Firmen die **gelebten** Werte (sichtbar im Konflikt, z.B. Marge vs. Kundenfreundlichkeit), nicht die auf der Webseite behaupteten.
- **`personality_colors`** — beide algorithmisch abgeleitet; Firma: marken-naher Akzent, aber als Persoenlichkeits-Output, nicht als Brand-Definition.

Die **Form** (ranged values, anti_self Pflicht, Stufe-3/4-Evidenz fuer mind. die Haelfte der Felder) gilt fuer beide.

## Edge-Faelle

- **Solo-Founder** — Privatperson und Firma sind verschiedene Subjekte, auch bei 80% Deckung. Bis die Firma ueber den Founder hinaus waechst (zweiter Mitarbeiter, eigener Markenname, eigene Praezedenz-Faelle) reicht ein Person-Profil; das spaetere Firmen-Profil zitiert es als Genese-Quelle. Anti-Pattern: Person-Profil unmarkiert als Firmen-Profil ausgeben.
- **Zwei Generationen** — Pattern aus beiden Praegungen; Firmen-Profil wird kuratiert, bei starker Verschiebung neu mit Generations-Markierung.
- **Multi-Person-Geschaeftsfuehrung** — das Firmen-Profil traegt Schnittmenge und produktive Spannung, nicht den Durchschnitt.

Die Wahl des Subject-Type ist nie automatisch ableitbar — der aufrufende Skill fragt sie ab und schreibt sie an den Kopf des Instanz-Files.
