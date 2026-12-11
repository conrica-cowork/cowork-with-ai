---
name: ref_sprachraum
conrica_dev_id: 20260715-115050054-9nWyK3NHQepSZ
description: Sprachraum-Regeln für Schweizer Hochdeutsch (de-CH) — Orthografie ss
  statt ß, Helvetismen, Zahlen- und Datumsformate sowie Grenzen zum Dialekt.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:33ab958f86b3968fbb1387490d3df70124c7a1751aad3d931acc1510abfe2c8b
---

# Sprachraum — WEN-Sprachraum-Klassen fuer Kaeufer-Mund-Test

Sprachraum-Klassen bestimmen, ob Anker-Worte, Tagline und Messaging-Anker im **Kaeufer-Mund natuerlich** sind — nicht nur im Mund der eigenen Marke. Drei Default-Klassen plus Custom. Klasse-Wahl ist Startpunkt, nicht Endpunkt — User schaerft persona-spezifisch in `brand-[user-tag].yaml#wording_inventory` oder einem dedizierten `sprachraum`-Feld.

**Verwendung:**
- **audit-Modus** — Anker-Worte, Tagline und Messaging-Anker gegen die deklarierte Klasse pruefen (Verb-Test, Substantiv-Whitelist/Blacklist, Metaphern-Test)
- **generate-Modus** — beim Anker-Vorschlag direkt gegen die gewaehlte Klasse validieren

---

## Klasse 1 — KMU-Bestand (Schweizer Mid-Market, inhaber-/familiengefuehrt)

Typische Kaeufer: Verwaltungsraete, CEOs, GL-Mitglieder in inhaber- oder familiengefuehrten Schweizer Mid-Market-Unternehmen. Tonalitaet — nuechtern, Bestand-orientiert, Understatement.

- **Verben** (im Kaeufer-Mund natuerlich): entscheiden, abwaegen, halten, pruefen, tragen, ordnen, sichern, klaeren
- **Substantive-Whitelist:** Klarheit, Entscheidung, Tragfaehigkeit, Souveraenitaet, Bestand, Halt, Boden, Zukunftsfaehigkeit, Verlaesslichkeit, Substanz
- **Substantive-Blacklist:** Prioritaet (Anbieter-Sprache), Zukunftskraft (heroisch), Hoehenflug, Sprung, Wachstum (im Wachstumsstory-Sinn), Disruption, Pivot, Skalierung
- **Metaphern OK:** Pfad, Schritt, Boden, Halt, Spur, Anker, Pfeiler
- **Metaphern NICHT:** Hoehenflug, Aufbruch, Reise, Rakete, Quantensprung
- **Beispiel-Anker-Triade:** "Klarheit. Entscheidung. Zukunftsfaehigkeit."

---

## Klasse 2 — Konzern (Schweizer/DACH-Grossunternehmen mit GL/VR-Strukturen)

Typische Kaeufer: VR-Praesidenten, CEOs, COOs, Bereichs-Leiter in Konzernen ueber 5'000 MA. Tonalitaet — strukturiert, governance-orientiert, Steuerungs-Sprache.

- **Verben** (im Kaeufer-Mund natuerlich): steuern, ausrichten, priorisieren, abstimmen, umsetzen, verankern, skalieren, Governance ausueben
- **Substantive-Whitelist:** Steuerung, Wirksamkeit, Ausrichtung, Verankerung, Umsetzung, Priorisierung, Governance, Skalierung
- **Substantive-Blacklist:** Halt (zu KMU-nah), Bestand (zu defensiv), Souveraenitaet (mehrdeutig), Disruption (Buzz-Begriff)
- **Metaphern OK:** Architektur, Steuerung, Achse, Hebel, Plattform
- **Metaphern NICHT:** Pfad (zu intim), Anker (zu KMU), Sprung (zu Startup)
- **Beispiel-Anker-Triade:** "Klarheit. Steuerung. Wirksamkeit."

---

## Klasse 3 — Startup (Founder, VC-Umfeld, Tech-Scaleup)

Typische Kaeufer: Founder, Founding-Members, VC-Partner, Scaleup-Geschaeftsleitungen. Tonalitaet — energetisch, Tempo-orientiert, Aufbruchs-Sprache.

- **Verben** (im Kaeufer-Mund natuerlich): wagen, springen, bauen, skalieren, ausprobieren, lernen, iterieren, pivotieren
- **Substantive-Whitelist:** Mut, Sichtbarkeit, Wirkung, Tempo, Sprung, Aufbruch, Iteration, Skalierung
- **Substantive-Blacklist:** Bestand (zu defensiv), Tragfaehigkeit (zu langsam), Halt (zu eng)
- **Metaphern OK:** Sprung, Rakete, Aufbruch, Welle, Beschleunigung
- **Metaphern NICHT:** Halt, Anker, Boden, Bestand
- **Beispiel-Anker-Triade:** "Mut. Sichtbarkeit. Wirkung."

---

## Klasse 4 — Custom (Eigene)

Wenn keine der drei Default-Klassen passt: User pflegt komplette Wortlisten direkt im `brand-[user-tag].yaml`.

Felder im YAML:

```yaml
sprachraum:
  klasse: custom
  verben_whitelist: [...]
  substantive_whitelist: [...]
  substantive_blacklist: [...]
  metaphern_ok: [...]
  metaphern_nicht: [...]
  originalzitate_kaeufermund: [...]  # 3-5 Originale aus Transkripten/Mails
```

Bei Klasse `custom` wird das Quality-Gate gegen die User-Listen gepruft, nicht gegen eine Default-Klasse.

---

## Anwendung im Quality-Gate

### Drei Tests pro Anker-Wort

Beim Anker-Worte-Test ist die deklarierte Sprachraum-Klasse Pflicht-Eingabe. Pro Wort werden drei Tests gemacht:

1. **Verb-Test** — passt das implizite Verb in die Verb-Liste der Klasse?
   - z.B. "Prioritaet" impliziert "priorisieren" — bei KMU-Bestand FAIL (Anbieter-Sprache, nicht Kaeufer-Mund)
2. **Substantiv-Test** — steht das Wort in der Whitelist oder in der Blacklist der Klasse?
   - z.B. "Zukunftskraft" — bei KMU-Bestand Blacklist (heroisch)
3. **Metaphern-Test** — ruft das Wort eine OK- oder eine Nicht-Metapher auf?
   - z.B. "Hoehenflug" — bei KMU-Bestand Nicht-Metapher

### FAIL-Schwelle

- **Pro Anker-Wort:** zwei oder drei Verstoesse → Anker FAIL
- **Pro Anker-Triade:** ein oder mehr Anker FAIL → Triade FAIL
- **Korrektur-Vorschlag:** aus der Whitelist der Klasse ein passendes Ersatz-Wort vorschlagen

### Beispiel-Audit

Brand-Master `Klarheit. Prioritaet. Zukunftskraft.` gegen Klasse KMU-Bestand:

| Wort | Verb-Test | Substantiv-Test | Metaphern-Test | Verdikt |
|---|---|---|---|---|
| Klarheit | passt (klaeren) | Whitelist | OK | PASS |
| Prioritaet | "priorisieren" — Anbieter-Sprache | Blacklist | — | **FAIL** |
| Zukunftskraft | — | Blacklist (heroisch) | — | **FAIL** |

**Triade-Verdikt:** FAIL (zwei von drei Anker FAIL).

**Korrektur-Vorschlag:** `Klarheit. Entscheidung. Zukunftsfaehigkeit.`

| Wort | Verb-Test | Substantiv-Test | Metaphern-Test | Verdikt |
|---|---|---|---|---|
| Klarheit | passt | Whitelist | OK | PASS |
| Entscheidung | "entscheiden" — KMU-natuerlich | Whitelist | OK | PASS |
| Zukunftsfaehigkeit | — | Whitelist (KMU-Bestand) | OK | PASS |

**Korrigierte Triade-Verdikt:** PASS.

---

## Persona-spezifische Schaerfung (kontinuierlich)

Bei laufender Pflege schaerft sich die Klasse weiter aus echtem Kaeufer-Material:

1. `recherche-dritte`-Outputs zu konkreten Kaeufern (Personen, Firmen) — Wortlisten extrahieren
2. `transkript-analyse`-Outputs aus Verkaufsgespraechen oder Discoveries — Verben, Substantive, Metaphern sammeln
3. E-Mails von Kaeufern (falls im Mandanten-Material verfuegbar)
4. Headlines / Profile typischer Kaeufer auf LinkedIn (gesammelt im plattform-audit von `profil`)

Persona-spezifische Erweiterungen wandern in `brand-[user-tag].yaml#sprachraum.*_user_extension` (additive Listen) — die Klasse-Defaults bleiben Basis.

---

## Anti-Patterns

- **Klasse-Wahl ohne Test** — Klasse waehlen und dann alle Anker durchlassen. Klasse ist Pflicht-Eingabe ins Quality-Gate, nicht stilles Etikett.
- **Sprachraum gegen Persoenlichkeit ueberschreiben** — Wenn die PERSONA-Stimme aus Klasse-Listen ausschert (z.B. eine Stimme mit Buehnen-Praesenz im KMU-Kontext nutzt Metaphern aus der Konzern-Klasse), pruefen ob Klasse-Mismatch oder bewusste Polaritaet (Ambivalenz kann Teil des Rahmens einer Dach-Brand sein, falls eine deklariert ist).
- **Klasse-Vorlage als Endpunkt** — Default-Klasse ist Startpunkt. Persona-spezifische Schaerfung ist Pflicht-Folge.
- **Sprachraum-Test ueberspringen im Audit** — Anker-Worte ohne Sprachraum-Check sind nur Hat-/Bekommt-Test bestanden, nicht Kaeufer-Mund-Test.

---

## Hintergrund

Der WEN-Sprachraum-Test stammt aus einem realen Audit-Befund: die Anker-Triade "Klarheit. Prioritaet. Zukunftskraft." bestand den Hat-/Bekommt-Test (alle drei sind Kaeufer-Werte), fiel aber im Kaeufer-Mund-Test — "Prioritaet" ist Anbieter-Sprache, "Zukunftskraft" ist heroisch, beides passt nicht in den KMU-Bestand-Sprachraum eines Schweizer Mid-Market-CEO. Korrektur durch User-Eingriff: "Klarheit. Entscheidung. Zukunftsfaehigkeit." — seither der Goldstandard-Beleg fuer den Kaeufer-Mund-Test.
