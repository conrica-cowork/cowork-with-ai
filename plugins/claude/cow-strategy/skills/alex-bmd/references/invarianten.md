---
name: bmd-invarianten
date: 2026-05-31
content_digest: sha256:aa17dae11412ac7077c15839beb423129efe32edf18f65fb047d4da8771d3d0b
---

# bmd — Pflicht-Invarianten

Die folgenden sechs Regeln gelten ueber alle drei Modi (`ideation-bis-solid`, `eintritt-spezifische-phase`, `reopen`) und ueber alle Referenzen hinweg. Sie sind nicht verhandelbar — Verletzung bricht die Methodik-Disziplin.

1. **Vier-Layer-Disziplin.** Process, Flow, Models, Scrutiny werden nie vermischt. Process-Referenz beschreibt **was** in der Phase geschieht, nicht **wie** ein Modell gebaut wird; Models-Referenz beschreibt **die Methode**, nicht **wann** sie eingesetzt wird; Flow-Referenz beschreibt **die Sequenz**; Scrutiny-Referenz beschreibt **den Pflicht-Test**. Layer-Leakage ist Smell.

2. **Stage-Transition durch Scrutiny-Gate.** Jede Process-Phase endet mit dem zugehoerigen Quality-Gate als Pflicht-Pass (`ideation-exit`, `research-exit`, `outline-exit`, `test-exit`); `solid-revisit` ist Re-Entry-Gate. Confirm-vor-Transition erst nach **N×PASS** (N je Gate).

3. **Negativ-Fall-Eval pro Scrutiny-Gate.** Per `RFC-LINT-AND-EVAL`: jede der fuenf Scrutiny-Referenzen traegt `evals/eval-*.md` mit konkretem Negativ-Fall (Stage-1a aufgesetzt). Gate-Aenderungen koennen Eval brechen.

4. **PERSONA + POSITIONING + PROFIL read-only.** bmd schreibt nie in einen dieser drei Contracts. PERSONA-Konsumtion ueber `modules/persona/`-Gate (read-only Interface); POSITIONING + PROFIL ueber `profil`-Skill (`depends_on_skills`).

5. **Confirm-vor-Write.** Vor jeder persistenten Output-Datei (BMC-Workspace, VPC-Fit-Workspace, JTBD-Interview-Capture, Riskiest-Assumption-Liste) wird ein Diff oder Vorschlag angezeigt und User-Bestaetigung eingeholt.

6. **Modus-Wahl per AskUserQuestion.** Kein implizites Routing in einen Modus. Bei Unklarheit: User explizit fragen, welcher Modus.

Querbezug: Input-Challenge und Quality-Gate-vor-Write gemäß `spec_skill-dev` — bmd implementiert das mit fuenf Scrutiny-Gates (`ideation-exit`, `research-exit`, `outline-exit`, `test-exit`, `solid-revisit`).
