---
name: third-party-research-output-strukturen
date: 2026-06-05
content_digest: sha256:73e7678bf29edc31e94d8f3f6fc77ead09e0ab684e00a5c5fd64e55a56852bb6
---

# third-party-research — Output-Strukturen

Pflicht-Sektionen pro Owner-File. Detail-Template, methodische Verankerung (Riemann-Thomann, DISC, Russell, SPIN/MEDDIC) und konkrete Pol-/Stil-Beschreibungen siehe Hosted Reference [`ref_methodik`](ref_methodik.md) (Sektion *Methodik — Backbone + Sales-Layer*).

Alle drei Profil-Typen tragen den Header `# INTERN — Nicht fuer externe Weitergabe`. Sensitive Aussagen zusaetzlich mit `[PRIVAT — Diskretion]` markieren.

## Personen-Profil — `<account>/recherche/personen/<vorname-nachname>.md`

1. **YAML-Header**: name, status (`aktiv` / `latent` / `passiv` / `abgekuehlt`), letzter-update, account.
2. **Stammdaten**: Organisation, Rolle, Kontakt, Verifikationsstatus.
3. **Profilhypothesen — Riemann-Thomann** (Backbone, immer): Pole-Skala mit Anteilen, Konfidenz, Belege.
4. **Profilhypothesen — DISC** (Sales-Layer, optional): nur wenn Person in Sales-Sub-Modi auftritt; Stil-Tendenz mit Konfidenz, Belege.
5. **Stresssignale** (beobachtet / nicht beobachtet, Trigger, Beleg).
6. **Beziehungs-Stand**: Vertrauen, Sympathie, Beziehungsphase, Drift.
7. **Sentiment-Verlauf — Russell** (chronologisch, pro Sitzung Quadrant + Wendepunkte + Bezugspunkt).
8. **Verkaufsstand — SPIN/MEDDIC** (optional, nur bei Sales-Sub-Modi-Begegnungen): Buying-Signal-Verlauf, MEDDIC-Rolle der Person (Champion / Economic Buyer / Sceptic etc.).
9. **Anknuepfungspunkte** (fachlich, Hobby, Lebenssituation mit Diskretion).
10. **Latentes Potenzial**: Mandat, Kollaboration, Empfehlung, Tuer-Oeffner.
11. **Netzwerk** (verknuepfte Personen mit Beziehung).
12. **Begegnungs-Log** (Tabelle: Datum, Sub-Modus, Mandat/Anlass, Quelle).
13. **Empfehlungen fuer Umgang** (Stil, Vorbereitung, «nicht tun») — abgeleitet aus RT-Polen + DISC + Russell-Verlauf.
14. **Konflikte** (offene Widersprueche zwischen Sitzungen, inkl. RT-Pol-Wechsel ohne Kontext-Erklaerung).
15. **Diskretion / Sensitivitaet** (Markierungen, was nie erwaehnen).

## Firmen-Profil — `<account>/recherche/firmen/<firma>.md`

1. **YAML-Header**: name, status, letzter-update, account.
2. **Stammdaten**: offizieller Name, Branche, Sitz, Groesse, juristische Form.
3. **Strategie-Hinweise** (aus Gespraechen, Reports, oeffentlichen Quellen).
4. **Strukturen** (Organisationsform, Steuergruppen, Geschaeftsfelder).
5. **Koepfe** (verknuepfte Personen-Profile mit Rolle).
6. **Operative Drucklage** (Restrukturierungen, Quartalsdruck, ERP-Einfuehrungen — laufend nachfuehren).
7. **Mandats-Geschichte** (welche Mandate, welche Phasen, welche Resultate).
8. **Risiken / Reibungspunkte**.
9. **Quellen**.

## Branchen-Profil — `<account>/recherche/branchen/<branche>.md`

1. **YAML-Header**: name, status, letzter-update.
2. **Stammdaten**: Branchen-Name, Definitions-Grenzen.
3. **Marktdynamik** (Trends, Treiber, Disruptoren).
4. **Player-Map** (Hauptakteure, Marktanteile sofern bekannt).
5. **Regulatorisches Umfeld**.
6. **Beobachtete Themen** (was kommt in unseren Mandaten wiederholt vor).
7. **Quellen**.

Branchen-Profile sind weniger formalisiert als Personen-Profile — primaer Notiz-Sammlung. Detailtiefe waechst mit Mandats-Bezug.
