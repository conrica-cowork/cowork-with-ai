---
name: naming-sources
date: 2026-05-31
content_digest: sha256:875dbe98092094f8c5741c62dcba5a7a60a917701e0820f354713b10d5e8117a
---

# Quellen — Naming-Disziplin

Konsolidierte Quellenliste, auf die die anderen Knowledge-Files dieses Skills unter `references/` verweisen.

## Naming-Methodik (primaer)

- Igor International: "Naming Brands" und "Building the Perfect Beast" (Igor Naming Guide). https://www.igorinternational.com/
- Manning, Steve / Igor: "The 8 Types of Brand Names". White Paper.
- Watkins, Alexandra: "Hello, My Name is Awesome — How to Create Brand Names That Stick". Berrett-Koehler, 2014. SMILE/SCRATCH-Framework.
- Neumeier, Marty: "The Brand Gap". New Riders, 2003.
- Neumeier, Marty: "Zag — The Number-One Strategy of High-Performance Brands". New Riders, 2006. (Naming-Kapitel mit 7-Kriterien-Test und Bumper-Sticker-Test.)
- Olins, Wally: "On Brand". Thames & Hudson, 2003. Brand-Architektur-Modell.
- Lippincott: Naming-Case-Studien. https://lippincott.com/insight/category/naming/
- Interbrand: Naming Process Framework. https://interbrand.com/

## Linguistik und Sound-Symbolism

- Sapir, Edward: "A Study in Phonetic Symbolism". *Journal of Experimental Psychology*, 1929.
- Koehler, Wolfgang: "Gestalt Psychology". Liveright, 1929. (Maluma/Takete-Experiment, spaeter Kiki/Bouba.)
- Ramachandran, V. S. / Hubbard, E. M.: "Synaesthesia — A Window into Perception, Thought and Language". *Journal of Consciousness Studies*, 2001.
- Lockwood, Gwilym / Dingemanse, Mark: "Iconicity in the Lab — A Review of Behavioral, Developmental, and Neuroimaging Research into Sound-Symbolism". *Frontiers in Psychology*, 2015.
- Lexicon Branding: David Placek, Methodologie-Uebersichten. https://www.lexiconbranding.com/

## Strategie-Grundlagen (Naming als Wahl)

- Lafley, A. G. / Martin, Roger L.: "Playing to Win — How Strategy Really Works". Harvard Business Review Press, 2013.

## Markenrecht und Validation-Tools

- USPTO Trademark Electronic Search System (TESS). https://www.uspto.gov/trademarks/search
- EUIPO TMview. https://www.tmdn.org/tmview/
- WIPO Global Brand Database. https://www3.wipo.int/branddb/
- IGE/IPI Swissreg. https://www.swissreg.ch/
- Nizza-Klassifikation. WIPO. https://www.wipo.int/classifications/nice/en/
- ICANN WHOIS Lookup. https://lookup.icann.org/

## Brand-Architektur und Naming-System

- Aaker, David / Joachimsthaler, Erich: "Brand Leadership". Free Press, 2000.
- Kapferer, Jean-Noel: "The New Strategic Brand Management". Kogan Page, 2012.

## Phonetische Algorithmen (Stage-1b-Tool-Vorbereitung)

- Philips, Lawrence: "Hanging on the Metaphone". *Computer Language Magazine*, 1990. Metaphone-Algorithmus.
- Philips, Lawrence: "The Double Metaphone Search Algorithm". *C/C++ Users Journal*, 2000.
- Soundex: Robert C. Russell, US-Patent 1261167, 1918. (Klassischer phonetischer Hashing-Algorithmus, in fast jeder Programmiersprache standardisiert.)
- Levenshtein, V. I.: "Binary codes capable of correcting deletions, insertions, and reversals". *Soviet Physics Doklady*, 1966. Edit-Distanz-Metrik.

## Praxis-Reflexion und Anti-Patterns

- Neumeier, Marty: "Zag" Kapitel 13: "How to Name a Brand". Anti-Pattern-Liste (Voting-Trap, Default-zur-Sicherheit).
- Igor: "The Process of Naming — Anti-Patterns of Corporate Naming". Online-Publikation.

## Skill-Architektur-Quellen (Repo-intern)

- `spec_skill-dev` (Input-Challenge, Quality-Gate-vor-Write, Anti-Patterns generell; Quality-Gate, Frontmatter, Filenames).
- `docs/rfcs/applied/RFC-LINT-AND-EVAL.md` (Negativ-Fall-Pflicht fuer Quality-Gates).
- `docs/rfcs/applied/RFC-CONTRACT-COOPERATION.md` (Outgoing edges only).
- `docs/rfcs/applied/RFC-KNOWLEDGE-CONTAINER.md` (Knowledge-File-Form).
- `library/research/naming-skill-proposal.md` (Goldstandard-Recherche und urspruenglicher Skill-Proposal) *(lost source — see [#113](https://github.com/tqhaas/conrica-dev/issues/113))*.

## Hinweis

Diese Liste wird mit jeder Stage erweitert. Stage-1a-Stand: Methodik-Quellen vollstaendig. Stage-1b ergaenzt eventuelle Tools (Python-Bibliotheken fuer Soundex/Metaphone/Levenshtein). Stage-2 ergaenzt MCP-Server-Quellen (Trademark-Search-MCP, WHOIS-MCP), wenn verfuegbar.
