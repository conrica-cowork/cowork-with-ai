---
name: ref_generation
conrica_dev_id: 20260622-193214635-6GuuWduPHASms
purpose: Produziert 300–1500 Kandidaten über 8 Techniken, getaggt nach Igor-Typ und
  Generation-Technik.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:20dcc6813091d95f104c358bf4c6ba6754265dc633b747ef7a0178a1535cc208
---

# generation

Produziert 300–1500 Naming-Kandidaten ueber Multi-Technik-Mix. Pflicht-Vorlauf: Brief-Quality-Gate-Pass aus `briefing`. Output: Kandidaten-Liste mit Typ-Tag (Igor) und Technik-Tag (Generation-Technik). Kein Quality-Gate auf dieser Referenz — Filterung geschieht in `research` (Gate) und `validation`.

## Inputs

| Input | Pflicht | Beschreibung |
|---|---|---|
| `brief` | ja | Brief-Artefakt aus `briefing` (12-Element, Quality-Gate-gepasst) |

## Outputs

| Output | Inhalt |
|---|---|
| `naming-candidates-[entity-slug]-[YYYY-MM-DD].md` | 300-1500 Kandidaten, je mit Typ-Tag und Technik-Tag |

## Akzeptanzkriterien

- **≥ 300 Kandidaten pro Lauf** (Volumen-Disziplin, Pflicht-Invariante 3 des Skills).
- Bei Volumen-Unterschreitung: Re-Generation mit zusaetzlichen Techniken / Phonem-Variationen.
- Jeder Kandidat traegt Typ-Tag (einer der 8 Igor-Typen) und Technik-Tag (eine der 8 Techniken).
- Mix-Profil aus Brief abgeleitet (Default-Mix / Premium-Mix / B2B-Tech-Mix / Authentizitaets-Mix; siehe `GENERATION-METHODIK.md`).
- Anti-Liste aus dem Brief in der Generation aktiv (Konkurrenz-Echos und Tabu-Klang-Raeume in Prompt-Constraints uebernommen).
- Kandidaten-Output nach Igor-Typ gruppiert.

## Vorgehen

### A — Mix-Profil aus Brief ableiten

Aus den Brief-Elementen 1 (Entitaet) + 5 (Brand-Architektur) + 6 (Typen-Vorgabe) + 7 (Tonalitaet) das passende Mix-Profil waehlen:

- **Default-Mix:** KMU / Startup, breites Anwendungsfeld
- **Premium-Mix:** Premium-Marken, globale Vermarktung
- **B2B-Tech-Mix:** B2B-Tools, SaaS, Enterprise-Tech
- **Authentizitaets-Mix:** Manufakturen, Beratungs-Brands, Familienunternehmen

Mix-Profil dokumentiert im Output-Header.

### B — Multi-Technik-Generation

Pro Technik (aus dem gewaehlten Mix) Prompt-Skelett aus [GENERATION-METHODIK.md](GENERATION-METHODIK.md) ausfuehren. Brief-Constraints (Typ-Vorgabe, Tonalitaet, Sprachraeume, Anti-Liste) als Constraint-Pack im Prompt.

Mindestens drei Techniken parallel. LLM-Breit-Generation (Technik 7) nie als Solo-Technik.

### C — Tagging

Pro Kandidat zwei Tags:

- Typ-Tag: einer der 8 Igor-Typen (functional / invented / experiential / evocative / lexical / acronymic / geographic / founder)
- Technik-Tag: eine der 8 Techniken (morphology / metaphor / sound-first / concept-shift / founder-mythology / linguistic / llm-broad / etymology)

### D — Volumen-Pruefung

Wenn < 300 Kandidaten: Re-Generation mit zusaetzlichen Techniken oder Phonem-Variationen.

### E — Confirm-vor-Write

Output-Datei `naming-candidates-[entity-slug]-[YYYY-MM-DD].md` schreiben — nach User-Bestaetigung. Datei traegt Header mit Mix-Profil, Brief-Referenz, Volumen-Statistik.

## Anti-Patterns dieser Referenz

- Eine einzige Technik (oft "LLM-Breit" als Komplettloesung) — produziert Mittelmass.
- Volumen-Unterschreitung (< 300 Kandidaten) — Sample zu klein fuer 50:1-Pre-Screen.
- Anti-Liste-Ignoranz — Konkurrenz-Echos in der Liste.
- Tagging-Versaeumnis — Output ist nicht analysierbar.
- Pre-Screen in der Generation einbauen — Pre-Screen ist erster Schritt in der `research`-Referenz.
- "Nice-but-naive-Trap" — nette Kandidaten ohne Brief-Konformitaet aufnehmen (Filterung kommt in Pre-Screen).
