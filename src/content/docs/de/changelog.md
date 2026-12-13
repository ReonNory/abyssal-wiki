---
title: Änderungsprotokoll
description: Die Spielversion, zu der die Daten passen, wie Spiel-Updates die Daten beeinflussen, und strukturelle Änderungen der Seite.
---

## Datenversion

| Punkt | Wert |
| --- | --- |
| Spielversion | 1.0.5 |
| Steam buildid | 27309189 |
| Zuletzt abgeglichen | 2026-12-13 |

Die Daten stammen aus drei Quellen: einer von einem Freund zusammengestellten Tabelle »Edelstein-Kurzreferenz (Release)«, den dekompilierten Ergebnissen eines Community-Nachschlagewerkzeugs und dem Auspacken des Spiels selbst (Lokalisierungstexte und Assets). Facettenschliffe und Upgrades des Facettiertisches wurden direkt aus den Spiel-Assets ausgelesen.

Die Seite erfasst Preise nur auf Schwierigkeit **Standard**. Das Spiel kennt drei Schwierigkeiten — Locker / Standard / Knapp — mit unterschiedlichen Kosten für Gegenstände, Rohminerale, Vereinsbeiträge und Startkapital. Bei einem Wechsel müssen die Werte selbst umgerechnet werden.

## Wie Spiel-Updates die Daten beeinflussen

Erfasst werden nur Updates, die Zahlen ändern oder bestehende Schlüsse umwerfen. Reine Events und Ankündigungen bleiben außen vor.

### 1.0.5

- Die Daten der Seite richten sich nach dieser Version. Die vollständige Mineralientabelle, die Facettenformeln, die Jägerhinweise und die Reliktboni wurden Punkt für Punkt abgeglichen.
- Die Facettenschliffe wurden von den zuvor 16 auf **42** erweitert (direkt aus den `FacetMethod`-Gegenständen des Spiels gelesen), jeweils mit Facettenzahl.
- Neue Upgrade-Daten für den »Edelstein-Facettiertisch«: 7 Stufen zusätzliche Schliffe, 3 Stufen Erinnerungsvermögen, 4 Stufen Restmaterial-Rückgewinnung — mit Lizenzanforderung, Millenniumsmünzen, Zeitaufwand und Materialien.
- Auslastungsmatrix, bester Schliff je Voxelstufe und Erzformen werden derzeit nicht veröffentlicht.

## Änderungen an der Seite

Erfasst werden Seiten hinzufügen/entfernen, strukturelle Änderungen und Datenkorrekturen. Stil- und Layout-Anpassungen nicht.

### 2026-12-13

- Seite geht online: <https://reonnory.github.io/abyssal-wiki/>
- »Mechanik-Übersicht« wurde zu »Wissen für Juweliere« und bildet die beiden Kodex-Abschnitte »Mineraleigenschaften« und »Sonstiges Wissen« nach, jeweils als eigene Seite (`/lapidary/mineral`, `/lapidary/other`); die alte Adresse `/start-here` gibt es nicht mehr
- Minerale in 11 Kategorieseiten aufgeteilt (`/minerals/<slug>`); die Übersicht `/minerals` bleibt
- Erzanomalien laut Kodex auf 7 korrigiert und die fehlenden »Auge« und »Herz« ergänzt
- Neue Spalte »Auftrag« in der Mineralientabelle, getrennt von »Bezugsquellen«
- Der alte Name »Jade- und Pigmenthändler« in den Bezugsquellen vereinheitlicht zum offiziellen Spielnamen »Jadehändler«
