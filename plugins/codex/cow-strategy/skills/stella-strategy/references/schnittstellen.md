# Schnittstellen — strategie (outgoing)

`strategie` ist Wissenslieferant — kein Owner-File. Andere Skills konsumieren
die fachliche Unterlegung (Frameworks, Slot-Logik, Strategility-Konzepte) und
verantworten Form, Ablage und Schreibvorgang.

## Outgoing-Edges

| Skill | Beziehung | Datenfluss |
|---|---|---|
| **`workshop`** | konsumiert bei Strategie-Retraite — `strategie` liefert die fachlichen Inhalte (Frameworks pro Tagesblock), `workshop` die didaktische Konzeption. | Beide werden vom User parallel getriggert; `workshop` ownt das Konzept, `strategie` liefert Framework-Bausteine pro Tagesblock. |
| **`angebotserstellung`** | konsumiert bei Strategie-Mandats-Angeboten — `strategie` liefert die fachliche Vorgehens-Begruendung, `angebotserstellung` baut das Angebotsdokument. | `strategie` formuliert Phasen/Ergebnisse fachlich; `angebotserstellung` ownt Struktur, Investition, Team. |
| **`edith-editorial`** / **`profil`** | konsumieren bei fachlichen Publikationen — `strategie` liefert das Framework als Anker, die anderen rendern den Text. | Eine zentrale These plus max. ein Framework; `edith-editorial`/`profil` ownen den Publikationstext. |
| **`brand-voice-{{USER}}`** / **`anti-ai`** | werden von rendernden Skills (`edith-editorial`, `profil`) konsultiert — `strategie` selbst nutzt sie nicht direkt. | Indirekt: Sprach- und Stilfilter liegen bei den Render-Skills, nicht bei `strategie`. |

## Was strategie NICHT macht

Klare Out-of-Scope-Abgrenzung — diese Verantwortungen liegen bei anderen
Skills:

| Verantwortung | Owner |
|---|---|
| Retraite-Konzeption (Tagesablauf, Methoden-Mix) | `workshop` |
| Angebotsstruktur und Verfassen | `angebotserstellung` |
| Publikationstexte (LinkedIn, Fachartikel) | `edith-editorial` |
| Profil-Texte | `profil` |
| Sprach- und Stilfilter | `brand-voice-{{USER}}` / `anti-ai` |
| SharePoint-/OneDrive-Schreiben | Connector-Storage-Tools (`storage_write` → `storage_confirm`) |
