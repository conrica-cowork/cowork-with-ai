---
name: ref_schnittstellen
conrica_dev_id: 20260622-065103093-242gRcQAWzPS7
description: Outgoing-Edges von profile zu brand-voice, brand-voice-generator (read-only
  brand_definition), anti-ai und vision, plus Out-of-Scope-Matrix gegen verwandte
  Skills.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:f1e52cfd8feaf01a5baaafee9f2101ca19555aa01537b9ae6a310e2a241b6e83
---

# profile — Schnittstellen (outgoing)

profil als Identity-Lieferant hat klare Outgoing-Edges zu vier Skill-Familien plus eine Out-of-Scope-Matrix gegen verwandte Skills.

## Outgoing-Edges

| Skill | Beziehung | Datenfluss |
|---|---|---|
| **`viktor-voice`** | Tonalitäts-Delegation | In `formulierung` von `profiltext` läuft das Apply von `viktor-voice` (Voice- und Brand-Pass), wenn es aktiv ist und das Ziel Voice erlaubt; sein Apply endet selbst mit dem `anti-ai`-Lint. Ohne `viktor-voice` bleibt der Stil neutral, mit dem Hinweis "ohne Brand-Voice-Pass". `viktor-voice` ist nicht Pflicht. |
| **`bruno-branding`** | `brand_definition` read-only | profil liest Tier-Befund (target_tier), Anker-Render-Logik, Plattform-Regeln und Anti-Wording-Liste; schreibt **nichts** zurück. Wer brand_definition ändern will, geht über den generator. |
| **`anti-ai`** | Lint jedes gelieferten Profiltexts | Jeder gelieferte Profiltext geht genau einmal durch `anti-ai`: über das Apply von `viktor-voice`, oder direkt, wenn `viktor-voice` nicht läuft ([ref_phasen](ref_phasen.md#formulierung)). Interne Diagnose-Ausgaben sind keine Profiltexte. |
| **`vivian-vision`** | Substanz-Hypothesen | Nach `vivian-vision` Phase 5 liefert `vivian-vision` Substanz-Hypothesen (Anker-Worte, Themen-Hoheit, Plattform-Brückenwörter), die via `pflege` nach Bestätigung der Person in die Contracts (typisch `POSITIONING`) einfliessen. |

## Out-of-Scope-Matrix

| Concern | Owner | Wieso nicht profil |
|---|---|---|
| Drittpartei-Profile (Personen-/Firmen-/Branchen-Profile) | `recherche-dritte` | profil ist Identity-Lieferant für *einen* User, kein Recherche-Skill |
| Content-Plan, Publikations-Kadenz | `maria-marketing` | Plan-Owner; profil liefert nur Identity-Substanz |
| Publikationstexte (LinkedIn-Post, Artikel, Pitch) | `edith-editorial` | Substanz + Struktur kommt von dort; profil liefert nur Profiltexte |
| Brand-Wording (Tagline, Anker, Anti-Wording) | `bruno-branding` | profil liest die brand_definition; generator schreibt sie |
| Lebens-Vision, Ikigai, langfristige Sinn-Substanz | `vivian-vision` | profil ist heutiges Profil; vision ist 25-Jahre-Sicht |

## Stage-Hinweise

Bei jedem Schreibvorgang auf `POSITIONING` / `PROFIL` / `PERSONALITY-PROFILE` gilt: [ref_outside-in-gate](ref_outside-in-gate.md) für POSITIONING, [ref_output-gate](ref_output-gate.md) als Schreibgrenze vor dem Write. Beide sind Querschnitt-Referenzen, keine eigenen Modi.
