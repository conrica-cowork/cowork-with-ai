---
name: ref_anti-patterns
conrica_dev_id: 20260622-064857283-3BzJVjciJLTwi
description: Anti-Patterns des PERSONALITY-PROFILE — die wiederkehrenden Fehler-Muster
  beim Erfassen oder Pflegen, je mit Symptom, Diagnose und PASS-Korrektur.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:1c598aed13baeada32eaaafbe970a70378cc26eeed132d01cee9ad0ab10407eb
---

# personality-profile — anti-patterns

Sechs wiederkehrende Fehler-Muster; jedes wird vom Quality-Gate geprueft.

1. **Aussen-Etiketten als Inner-View** — `identity_core` aus Job-Titeln/Abschluessen. Diagnose: Etiketten beschreiben Rollen, nicht den Kern. Korrektur: was bleibt, wenn alle Titel abgezogen sind? (→ PP-NOT-LABEL-001)
2. **Generische Werte-Listen** — "Integritaet, Wachstum, Spass" ohne Ordnung, Konkretion, Belege. Korrektur: 5-7 Werte, geordnet, konkret, je mit Konflikt-Vorfall. (→ PP-VALUES-001)
3. **Persoenlichkeit aus Wunschdenken** — das Subjekt so beschreiben, wie es sein moechte, nicht wie es ist; reine Stufe-1-Evidenz. Korrektur: pro Feld mind. ein Beleg Stufe 2+; bei Diskrepanz gewinnt das Verhalten. (→ PP-EVIDENCE-001)
4. **Person-Methodik auf Firma uebertragen** — Ich-Aussagen, biografische Episoden, Big-Five 1:1 fuer ein Firmen-Subject. Diagnose: eine Firma ist keine grosse Person, sie hat Kultur. Korrektur: Firmen-Variante pro Feld (organisationale Motivation, kulturelle Pattern, Wir-Aussage, gelebte Werte). (→ PP-SUBJECT-001)
5. **PERSONA-Substanz im PP abgeladen** — Kaeufer-Substanz (Zielkunde, JTBD-Trigger) im PP, oder umgekehrt Innen-Substanz im PERSONA. Diagnose: PERSONA blickt nach aussen, PP nach innen; Vermischung loescht beide Contracts. Korrektur: Trenn-Frage pro Feld, Kaeufer-Substanz nach `modules/persona/`. (→ PP-NOT-PERSONA-001)
6. **anti_self vergessen** — leer, einzeilig oder fehlend. Diagnose: die Negation schaerft die Definition. Korrektur: mind. 3 konkrete, unbequeme Gegen-Identitaeten. (→ PP-ANTI-001)

## Pflege-Hygiene

- **Schatten ausgespielt statt sublimiert** — rohe Schatten (Eitelkeit, Geiz) gehoeren nicht ins PP (Reflexions-Kontext von `vivian-vision`); hier nur, wenn produktiv sublimiert und verhaltenserklaerend.
- **Belege still ueberschrieben** — bei Update Vorgaenger markieren ("Stand YYYY-MM-DD geaendert, Vorgaenger: …"), Verlauf bleibt nachvollziehbar.
- **Polaritaet aufgeloest statt gehalten** — "strukturiert UND spontan" als gleichzeitige Spannung schreiben, nicht in eine Seite aufloesen; sublimierte Spannungen sind oft das tragende Strukturmerkmal.