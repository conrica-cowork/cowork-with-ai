---
name: ref_output-gate
conrica_dev_id: 20260622-065103092-CBANoK7jmK68s
description: Output-Gate — die Schreibgrenze der profil-master-Modi (Confirm-vor-Write
  mit ganzem Diff, Marker) und die Leak-Prüfung, dass anti_targets in keinem Text
  erscheint.
locale: de-CH
lifecycle: o1:new
content_digest: sha256:6ce42f4ad717264a11c0aeb6f8b5908fe26a43c5fde4d712ed293d26bcd7ad10
---

# profile — output-gate

Querschnitt-Referenz mit zwei Aufgaben: die Schreibgrenze der vier Modi von
`profil-master` (`intake`, `pflege`, `master-diagnose`, `plattform-audit`) und
die Leak-Prüfung für jeden gelieferten Text. Die Qualität eines Profiltexts
prüft dieses Gate nicht; das tun die Kriterien-Instanzen in
[ref_qualitaetschecks](ref_qualitaetschecks.md).

## Confirm-vor-Write

Ein Contract wird nie ohne Bestätigung der Person geschrieben (Invariante 5,
schützt die `POSITIONING`- und `PROFIL`-Instanz). Vor dem Schreiben stehen die
betroffenen Sektionen, der ganze Alt/Neu-Diff und die Begründung; zusammengehörige
Änderungen, die in einem Diff gezeigt werden, dürfen zusammen bestätigt
werden. Ein Write ohne gezeigten Diff ist verboten. Bewusste Abweichungen sind
sichtbar markiert: `[ENTSCHEIDUNG: …]` oder `[QUELLEN-LÜCKE: …]`.

Ein Marker ersetzt keine Grenze eines Kanals: die 100-Wörter-Grenze des
LinkedIn-Info-Texts lässt sich mit `[ENTSCHEIDUNG: …]` nicht aufheben, weil eine
so eingeführte Toleranz eine übergangene Prüfung wäre (FM-8).

## anti_targets bleibt intern

Kein Eintrag aus `POSITIONING`.anti_targets erscheint in einem gelieferten Text
(Invariante 4, schützt die interne Steuer-Substanz des `POSITIONING`-Contracts).
Geprüft wird das als exakte Suche je Eintrag, deterministisch
([ref_kritik](ref_kritik.md)).
