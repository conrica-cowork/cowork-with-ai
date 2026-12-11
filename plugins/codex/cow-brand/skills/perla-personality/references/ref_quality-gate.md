---
name: ref_quality-gate
conrica_dev_id: 20260622-064857284-1xZ9LVszo2iGg
description: Quality-Gate des PERSONALITY-PROFILE — die sechs Pflicht-Tests, die alle
  PASS sein muessen, bevor Confirm-vor-Write freigegeben wird.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:6b26f291d6025bded2c35e3ccec6609efc4fa6b34a0042174d56970ea99f24f6
---

# personality-profile — quality-gate

Sechs Pflicht-Tests. **Alle sechs PASS** vor Confirm-vor-Write; jedes FAIL traegt einen konkreten Korrektur-Vorschlag, kein blosses Verdikt. Das Gate schreibt nicht selbst — der komponierende Skill schreibt den Contract.

## Die sechs Tests

- **PP-EVIDENCE-001 — Beleg-Anker pro Feld.** Traegt jedes Pflicht-Feld mindestens einen Beleg-Anker (Zitat, Verhaltens-Beobachtung, Vorfall; Firma: Praezedenz-Fall oder Kultur-Indikator)? PASS: mind. ein Beleg pro Feld, mind. die Haelfte der Felder auf Evidenz-Stufe 2+.
- **PP-NOT-LABEL-001 — keine Aussen-Etiketten als Identity-Core.** Besteht `identity_core` aus Job-Titeln, Abschluessen, Berufs-Bezeichnungen? FAIL z.B. "Senior-Berater, ETH-Absolvent". Korrektur: durch das ersetzen, was bleibt, wenn alle Titel/Rollen abgezogen sind.
- **PP-VALUES-001 — Werte ranged und konkret.** Sind die Werte geordnet, konkret formuliert und belegt? PASS: 5-7 Werte nach Konflikt-Prioritaet, jeder mit Wording und Vorfall, in dem der Wert gegen Bequemlichkeit verteidigt wurde.
- **PP-ANTI-001 — `anti_self` nicht leer.** Mindestens 3 unbequem-konkrete Gegen-Identitaeten? FAIL: leer, 1-2 Eintraege, generisch ("kein Buzzword-Coach" allein).
- **PP-SUBJECT-001 — `subject_type` deklariert und konsistent.** Ist `subject_type` als `person`/`company` am Kopf deklariert und sind die Feld-Auspraegungen konsistent (Person: Ich-Aussagen, biografisch; Firma: Wir-Aussagen, Praezedenz, Kultur-Reflexe)?
- **PP-NOT-PERSONA-001 — keine Kaeufer-Substanz im PP.** Beschreiben alle Felder das Subjekt selbst — und nicht jemanden, an den es verkauft? FAIL: Zielkunde, JTBD-Trigger, Markt-Pain, Zielgruppen-Demografie. Korrektur: nach `modules/persona/` verschieben.

## Akzeptanz

Confirm-vor-Write erst nach **6×PASS**; bei FAIL Korrektur-Iteration mit User-Bestaetigung. Der Befund-Report listet pro Test PASS/FAIL plus den Korrektur-Vorschlag bei FAIL. Vollstaendige Symptom-/Diagnose-/Korrektur-Liste der zugrunde liegenden Anti-Patterns: [`ref_anti-patterns`](ref_anti-patterns.md).
