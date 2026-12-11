---
name: third-party-research-anti-patterns
date: 2026-06-05
content_digest: sha256:5285188608d67f4df36218eec854096ecd555ee0f441cf7b32381b56ae104136
---

# third-party-research — Anti-Patterns

Dokumentierte Muster, die Profil-Qualitaet brechen. Ihre Vermeidung wird im Quality-Gate geprueft (`references/quality-gate.md`).

- **Hypothesen ueberschreiben statt mergen.** Macht Verlauf unsichtbar. Stattdessen: alte Hypothese stehen lassen, neue ergaenzen, Begegnungs-Log fortschreiben.
- **Konflikte stillschweigend aufloesen.** Sichtbarkeit ist wichtiger als Glaette. Stattdessen: Konflikt-Sektion fuellen mit «Sitzung A vs. Sitzung B», Konfidenz-Wert «im Konflikt».
- **Diskretions-Inhalte in Sentiment-Verlauf oder FAKTEN-Vorschlag schleppen.** Diskretion bleibt im Profil. FAKTEN.md fuehrt nur strukturelle Kerndaten (Name, Organisation, Status).
- **Profil der eigenen Person/Firma pflegen.** Das ist `polly-positioning`. `sara-sales` pflegt nur externe Personen, Firmen, Branchen.
- **Direkt in Mandatsordner schreiben.** Personen-/Firmen-/Branchen-Profile gehoeren auf Account-Stufe (`<account>/recherche/`), nicht in einzelne Mandatsordner. Mandats-spezifische Recherche gehoert in `<mandat>/recherche/`.
- **Sitzungs-Sentiment akkumulieren ohne Verdichtung.** Profil ist nicht das Archiv aller Sentiment-Files; es ist die *verdichtete* Historie pro Sitzung (Quadrant + Wendepunkte + Bezugspunkt).
- **Konfidenz erhoehen ohne neuen Beleg.** Wiederholung allein erhoeht keine Konfidenz; nur unabhaengige Belege tun das.
- **Persoenlichkeitsmodelle ungefragt annehmen.** MBTI / Enneagram / DISC ausserhalb von Sales-Sub-Modi nur, wenn der Klient sie selbst genannt hat. Sinus-Milieus sind grundsaetzlich ausgeschlossen.
- **Anti-Patterns mit Sales-Manipulation verwechseln.** Profil ist Beziehungs-Werkzeug, kein Verkaufs-Trick. Empfehlungen fuer Umgang sind Einladungen, keine Hebel.
