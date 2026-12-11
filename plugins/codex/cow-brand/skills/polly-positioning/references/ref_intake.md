---
name: ref_intake
conrica_dev_id: 20260622-065103091-5MzZNxgpaJY8B
description: Intake-Modus — die profil-Contracts (POSITIONING, PROFIL) und das komponierte
  PERSONALITY-PROFILE aus User-Quellen aufbauen, Brand-Material delegieren, Confirm-vor-Write.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:a335e20f2583b729a3b69f3a38d649bef47a2d164f400c37305a4c8eff525b86
---

# profile — intake

Baut aus User-Quellen (LinkedIn-Export, CV, Interview, Arbeitszeugnisse/Empfehlungen/Testimonials, Auszeichnungen/Zertifikate, alte Bios, Selbsteingabe) die zwei profil-eigenen Contracts `POSITIONING` und `PROFIL` sowie das durch `profil/intake` komponierte `PERSONALITY-PROFILE` (Owner: `perla-personality`-Skill) auf oder ergänzt sie.

## Trennung

- Positionierungs-Substanz → `POSITIONING` (Owner profil).
- CV-Substanz → `PROFIL` (Owner profil).
- Persönlichkeits-Substanz → `PERSONALITY-PROFILE` — Schreiben läuft durch das Gate des Owner-Skills, nicht direkt durch profil; `profil/intake` reicht die Substanz an den Gate-Eingang.
- **Brand-Wording** (Tagline, Edge-Metaphern, Plattform-Regeln, Anti-Wording, Visual) gehört nicht in einen profil-Contract — es ist `brand_definition` (Owner `bruno-branding`) und wird delegiert.

## Vorgehen

1. Quellen identifizieren.
2. Pro Quelle ein persistentes Extract-File (`{{TYP}}-extract-{{DATUM}}.md`): Roh-Daten plus Mapping-Hypothese pro Block, keine Voice, keine Interpretation — bleibt als Audit-Trail.
3. Extract nach Contract-Schema mappen. Bei Selbsteingabe: jedes User-Wort, das in einen Contract einfliessen soll, durch Test 6 (User-Wort-Übernahme-Filter, `outside-in-gate`) — nie 1:1 übernehmen.
4. Brand-Material in den Block `brand-material-hypothesen` aussondern → Delegation an `bruno-branding`.
5. Outside-In-Quality-Gate über `POSITIONING` (Pflicht, via `outside-in-gate`); bei FAIL Korrektur mit User klären.
6. Contracts schreiben — Confirm-vor-Write pro Contract.
7. Vollständigkeits-Befund: was fehlt für welche Bio-Targets.

## Quellen-Mapping (Kurz)

LinkedIn: Experience → `PROFIL`.B2, Featured → B5, Education/Licenses → B4, Recommendations → B7, Headline/About → Brand-Material. CV: Stationen → B2, Publikationen → B3, Auszeichnungen → B7, Zertifikate → B4, Hobbys → `PERSONALITY-PROFILE`. Interview: Geschichte → B2 + Identitäts-Kern, Werte → Motivation, Käufer/Problem → Brand-Material. Arbeitszeugnisse, Empfehlungen, Testimonials → `PROFIL`.B7 Aussensicht — fremd-attribuiert, mit Quelle; Testimonial-Wording ist Beleg, nicht Voice-Material.

## Anti-Patterns

- Brand-Substanz in einen profil-Contract schreiben.
- Voice 1:1 übernehmen statt in sachliche Substanz-Listen umzubauen.
- User-Worte 1:1 in ein Contract-Schema übernehmen, ohne Test 6.
- Buzzword-Salat als Substanz missdeuten; Lücken raten statt benennen.
