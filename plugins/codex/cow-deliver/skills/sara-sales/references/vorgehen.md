---
name: third-party-research-vorgehen
date: 2026-06-05
content_digest: sha256:fece2ce46254ccea668894b319772843daf142b605a2a2df9e6d69b289fe524c
---

# third-party-research — Vorgehen

Default-Sequenz fuer Hypothesen-Integration, Modus-Routing, Mergen-Regeln und Pflege-Audit. Profil-Strukturen siehe `references/output-strukturen.md`. Quality-Gate vor Auslieferung siehe `references/quality-gate.md`.

## Default-Sequenz — Hypothesen-Integration

1. Account-Kontext bestimmen (E-Mail-Domain). Falls fehlt: nachfragen.
2. Profilhypothesen-Vorschlag (`INTERN-PROFILHYPOTHESEN-<datum>-<kontext>.md`) oder direktes Material lesen.
3. **Personen identifizieren**: pro genannte Person Pruefung gegen `FAKTEN.md` und gegen bestehende `<account>/recherche/personen/<vorname-nachname>.md`.
4. **Pro Person**:
   - Wenn Profil existiert: lesen, Hypothesen mergen (Regeln unten), Begegnungs-Log ergaenzen.
   - Wenn nicht: neues Profil anlegen mit Stamm-Template (Pflicht-Sektionen aus `output-strukturen.md`).
5. **Konflikte markieren**: wo neue Hypothese der bestehenden widerspricht — beide stehen lassen, Konflikt-Sektion fuellen.
6. **Begegnungs-Log fortschreiben**: Datum, Sub-Modus, Mandat/Anlass, Quelle (Sitzungs-File).
7. **Diskretions-Markierungen erhalten**: `[PRIVAT — Diskretion]` darf nie verloren gehen.
8. **Merge-Bericht** erstellen (inline oder als File): was integriert, was verworfen, was als Konflikt.
9. **Status setzen**: Profil-Status im YAML-Header (`aktiv` / `latent` / `passiv` / `abgekuehlt`).
10. **Ablage**: ueber die Connector-Storage-Tools (`storage_write` → `storage_confirm`) in SharePoint schreiben.
11. **QS durchfuehren** (Teil der laufenden Client-Engagement-QS, kein separates Gate), falls Profil fuer externe Verwendung (Sales-Mail, Angebots-Personalisierung) eingesetzt werden soll.

## Routing — Modus bestimmen

| User-Anfrage | Modus |
|---|---|
| Hypothesen aus Sitzung X mergen | **Hypothesen-Integration** (Default-Sequenz) |
| Profil von Person X anzeigen | **Anzeige** (lesen, formatiert ausgeben) |
| Profil aktualisieren mit [User-Material] | **Direkt-Update** (Material direkt mergen) |
| Vor naechstem Gespraech vorbereiten | **Briefing** (Profil + Verlauf + Empfehlung lesen) |
| Veraltete Profile finden | **Pflege-Audit** |
| Firma X nachfuehren / Branche Y notieren | **Firmen-/Branchen-Update** (analog Personen) |

## Mergen-Regeln

| Situation | Regel |
|---|---|
| Neue Hypothese, kein Konflikt mit Bestand | aufnehmen; Beleg ergaenzen |
| Neue Hypothese mit hoeherer Konfidenz, gleiche Auspraegung | bestehende Konfidenz erhoehen, Belege ergaenzen |
| Neue Hypothese mit gleicher Konfidenz, gleiche Auspraegung | Belege ergaenzen, Konfidenz unveraendert |
| Neue Hypothese widerspricht bestehender (gleiches Beobachtungsfeld, andere Auspraegung) | beide eintragen, **Konflikt-Sektion** fuellen mit «Sitzung A vs. Sitzung B»; Konfidenz-Wert «im Konflikt» |
| Neue Hypothese mit niedrigerer Konfidenz, schwaecherem Beleg | nicht uebernehmen, aber im Begegnungs-Log vermerken |
| Person taucht in neuer Rolle/Organisation auf | Stammdaten ergaenzen, Rollen-Verlauf in Begegnungs-Log |

**Nie**:

- Hypothesen automatisch loeschen, weil neuer Beleg fehlt.
- Konfidenz reduzieren, ohne dass ein Konflikt entstanden ist.
- Diskretions-Markierungen entfernen.
- `<vorname-nachname>.md` ohne User-OK loeschen.

## Pflege-Audit

Wenn Modus *Pflege-Audit*:

- Alle Profile mit `letzter-update` aelter als 6 Monate auflisten.
- Status-Inkonsistenzen markieren (z.B. `aktiv`, aber > 12 Monate keine Begegnung).
- Hypothesen mit niedriger Konfidenz, ohne Update seit > 12 Monaten — Vorschlag zur Loeschung (User entscheidet).
- Konflikte ohne Aufloesung > 6 Monate — Vorschlag zur Klaerung.

Methodische Verankerung der Mergen-Logik (Riemann-Thomann-Pole, Russell-Sentiment-Verdichtung, SPIN/MEDDIC-Akkumulation) siehe Hosted Reference [`ref_methodik`](ref_methodik.md) (Abschnitt *Akkumulations-Regeln — methodisch*).
