<h1 align="center">Paramood – Parameterverwaltung für Autodesk Fusion</h1>
<p align="center">
  <strong>Hüter der Maße. Jedes Maß hat seinen Grund.</strong><br>
  Bearbeiten Sie Parameter, Formeln und Modellvarianten in Autodesk Fusion, während Ihre Konstruktion sichtbar bleibt.
</p>

<p align="center"><img src="assets/paramood-icon.png" alt="Paramood – ein Weiser mit Schiebereglern für Parameter" width="160"></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.ru.md">Русский</a> ·
  <strong>Deutsch</strong> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.zh.md">简体中文</a> ·
  <a href="https://github.com/4FusionLab/Paramood/releases">Download</a> ·
  <a href="https://github.com/4FusionLab/Paramood/issues">Fehlermeldungen und Feedback</a>
</p>

<p align="center">
  <a href="https://github.com/4FusionLab/Paramood/actions/workflows/ci.yml"><img src="https://github.com/4FusionLab/Paramood/actions/workflows/ci.yml/badge.svg" alt="Status der CI-Prüfungen"></a>
</p>

## Fusion-Parameter verwalten, während das Modell sichtbar bleibt

Paramood ist ein Add-in für **Autodesk Fusion** (früher Fusion 360), das einen Parametereditor, einen Rechner und eine durchsuchbare Parameterliste in **einer Fusion-Palette** vereint. Erstellen und bearbeiten Sie Benutzerparameter, prüfen Sie Modellbemaßungen und arbeiten Sie mit Formeln, während Ihre Konstruktion sichtbar bleibt. Definieren Sie mehrere Maße in einem Schritt und prüfen Sie die Vorschau. Die Änderungen lassen sich direkt in der Palette anwenden.

Paramood verbindet **die Präzision parametrischer CAD-Konstruktion mit der Geschwindigkeit einer IDE**. Die Palette greift direkt auf die in Fusion gespeicherten Parameter zu.

**Vor dem Bearbeiten beachten.** Änderungen an konfigurierten Parametern aktualisieren automatisch die aktive Variante. Parameter außerhalb der Konfiguration bleiben global. Wählen Sie **Ohne Variante**, damit gespeicherte Varianten unverändert bleiben. Angewendete Werte bleiben auch dann erhalten, wenn bei einem nachgelagerten Konstruktionselement in Fusion ein Fehler auftritt. Prüfen Sie die Geometrie und die Zeitachse, bevor Sie eine Konfiguration speichern oder weitergeben.

> [!WARNING]
> **Upgrade von 1.x.** Paramood 2.0 verwendet den separaten Speicherbereich `variants.v2`. Vorhandene `variants.v1`-Einträge bleiben im Modell erhalten. Version 2.0 liest oder migriert diese Einträge nicht. Legen Sie die alten Varianten in der neuen Tabelle erneut an, um sie in 2.0 zu verwenden.

## Eine Palette für Parameterliste und Eingabe

In der Standardansicht **Kombiniert** bleibt die Parameterliste sichtbar, und das gemeinsame Eingabefeld ist am unteren Rand fixiert. Ergebnisse, letzte Berechnungen und Zuweisungsvorschauen erscheinen in einem Bereich oberhalb der Eingabe, den Sie schließen können. **Rechner** und **Parameterliste** stehen auch als separate Ansichten zur Verfügung. Beim Wechsel der Ansicht bleibt die Eingabe erhalten.

Die Kopfzeile zeigt die aktuelle Konstruktion, ihre Längeneinheit und die aktive Variante. Die Synchronisierung mit Fusion erfolgt automatisch.

## Die Palette in Fusion

Die kombinierte Palette zeigt Parameterbaum und Ausdruckseingabe zusammen. IntelliSense schlägt beim Tippen Modellparameter vor. Der Rechner wertet Ausdrücke mit den aktuellen Parameterwerten aus.

<p align="center"><img src="assets/screenshots/2.5.0/palette-intellisense.jpg" alt="Paramood-Palette mit einem Vervollständigungsvorschlag für einen Parameter und einem Rechenergebnis" width="360"></p>

Ab 640 px Breite zeigen **Rechner** und **Parameterliste** Eingabe und Ergebnisse links und den unabhängig scrollbaren Parameterbaum rechts. Beide Spalten beginnen auf derselben Höhe.

![Breite Paramood-Palette mit Rechner und Parameterbaum nebeneinander](assets/screenshots/2.5.0/palette-wide.jpg)

Geben Sie mehrere Zuweisungen ein, um die aktuellen und vorgeschlagenen Werte vor dem Anwenden zu prüfen. Die Vorschau zeigt geplante Änderungen an der Variante **Compact**. Die bisherigen Werte gelten weiterhin.

<p align="center"><img src="assets/screenshots/2.5.0/palette-preview.jpg" alt="Vorschau von zwei Parameteränderungen in Paramood vor dem Anwenden" width="360"></p>

Wechseln Sie gespeicherte Varianten in der Kopfzeile oder öffnen Sie die Tabelle, um die Ausdrücke konfigurierter Parameter und die Zustände unterstützter Konstruktionselemente zu vergleichen und zu bearbeiten. Die Schale der Variante **Compact** ist 120 mm breit. Scrollen Sie horizontal zu weiteren Spalten.

<p align="center">
  <img src="assets/screenshots/2.5.0/palette-variants.jpg" alt="Variantenauswahl in Paramood" width="360">
  <img src="assets/screenshots/2.5.0/palette-variant-table.jpg" alt="Variantentabelle in Paramood mit den Maßen der Variante Compact" width="360">
</p>

Die Konfiguration **Compact** des Beispielmodells Cedar & Sage. [Vergleichen Sie die Beschriftungen der Varianten am Modell](docs/DEMO_V2.de.md#variant-labels).

![Cedar & Sage mit der Wandbeschriftung Compact neben den caption.variant-Zellen in Fusion](assets/screenshots/2.5.0/palette-variant-table-caption.jpg)

Die Palette öffnet sich zunächst mit einer Breite von 425 px. Beim erneuten Öffnen behält sie ihre Größe. Über das Zahnrad erreichen Sie die **Einstellungen** für Hintergrund, Farbton, Sprache, Farbschema und Statusleiste. Bei einer neuen Installation ist **Hohe Transparenz** voreingestellt.

<p align="center"><img src="assets/screenshots/2.5.0/palette-settings.jpg" alt="Paramood-Einstellungen für den Hintergrund der Palette und die Statusleiste" width="425"></p>

Die Bildschirmfotos zeigen die installierte Paramood-Palette in Fusion unter macOS.

## Funktionen

Laden Sie die aktuelle [Paramood-Version](https://github.com/4FusionLab/Paramood/releases/latest) aus GitHub Releases herunter.

| Bereich | Funktion |
| --- | --- |
| **Schnelle Eingabe** | Ein Feld für Berechnungen und Parameterzuweisungen. Ausdrücke ohne `=` werden ausgewertet. Zuweisungen öffnen eine Vorschau und werden erst übernommen, wenn Sie **Parameter anwenden** wählen. |
| **Mehrere Parameter auf einmal** | Erstellen und aktualisieren Sie Parameter mit durch Semikolons getrennten Definitionen. Formelverweise bleiben erhalten. Die Palette öffnet die Gruppen, in denen neue Parameter angelegt wurden. |
| **IntelliSense** | CodeMirror vervollständigt Parameter, virtuelle Pfade, alle 26 Fusion-Funktionen und vier Konstanten. Die Signaturhilfe unterstützt verschachtelte Aufrufe, hebt das aktive Argument hervor und meldet nur eindeutig erkennbare Probleme. [Ausdrucksreferenz](docs/EXPRESSION_REFERENCE.de.md). |
| **Parameternavigation** | Durchsuchen Sie Modellparameter nach Baugruppe, verschachtelter Komponente und dem Element, das den Parameter erzeugt hat. Die Reihenfolge folgt der Zeitachse. In beiden Parameterbäumen können Sie nach Namen, Pfaden, Ausdrücken und Kommentaren suchen. Der Eingabefokus und die vorherige Scrollposition bleiben erhalten. |
| **Direktbearbeitung** | Klicken Sie auf einen Wert, um ihn mit IntelliSense zu bearbeiten. Drücken Sie die **Eingabetaste**, um zu prüfen und anzuwenden, oder **Esc**, um abzubrechen. |
| **Namen und Abhängigkeiten** | Klicken Sie auf den Namen eines bearbeitbaren Parameters, um ihn umzubenennen. Beim Umbenennen einer Gruppe ändert sich ihr Name auf der aktuellen Ebene. Verschieben Sie Parameter oder Gruppen per Drag-and-drop. Ein Modellwert wie `20 (d_min)` zeigt seinen Ausdruck an. Abhängige Skizzenbemaßungen stehen in Klammern und sind schreibgeschützt. |
| **Verschachtelte Definitionen** | Über **+** bei einem benannten Benutzerparameter oder einer virtuellen Gruppe erstellen Sie verschachtelte Parameter. Bei `box` erzeugt `width=4 mm` zum Beispiel `box_width`. |
| **Paletteneinstellungen** | Wählen Sie unter anderem aus fünf Hintergrundvoreinstellungen, einem Farbton, hellen oder dunklen Farben, fünf Sprachen, Zeilendichte, Standardansicht und mehreren Statusleistenmodi. |
| **Referenzen suchen** | Über das Lupensymbol finden Sie direkte und indirekte Parameterverwendungen. Untersuchen Sie abhängige Parameter und wählen Sie Elemente in der Zeitachse aus. Gestrichelt unterstrichene Namen kennzeichnen Benutzerparameter, deren Nichtverwendung bestätigt wurde. |
| **Erstellen bei der Bearbeitung** | Geben Sie in einem bearbeitbaren Wert einen neuen Namen, `name=25` oder eine unterstützte Gleichung wie `-name/5=50` ein, um einen Parameter anzulegen und zu verknüpfen. |
| **Parameter entfernen** | Löschen Sie einzelne Parameter aus der Liste, sofern Fusion dies zulässt. Fehlgeschlagene oder nicht unterstützte Löschvorgänge melden einen Fehler. |
| **Modellkontext** | Die Palette aktualisiert sich bei Dokumentänderungen und zeigt bekannte Verknüpfungen mit Skizzen, Konstruktionselementen oder anderen Parametern an. |
| **Native Ausdrücke** | Vorschau und Anwenden unterstützen physikalische und zusammengesetzte Einheiten, bedingte Ausdrücke mit verzögerter Zweigauswertung, native Einheitenaliase und `random()`. Vorschauwerte aus Stichproben sind mit `≈` gekennzeichnet. |
| **Rechner** | Werten Sie Ausdrücke anhand der aktuellen Konstruktion aus, sehen Sie formatierte Ergebnisse, verwenden Sie letzte Berechnungen erneut und kopieren Sie Ergebnisse oder Ausdrücke. |
| **Gespeicherte Varianten** | Eine modellweite Tabelle speichert Parameterausdrücke und Zustände unterstützter Konstruktionselemente in der Konstruktion. Varianten lassen sich in der Kopfzeile wechseln. |
| **Textparameter** | Text in Anführungszeichen, Verweise, Verkettung und unterstützte bedingte Ausdrücke. Die Liste zeigt den berechneten Text, und bei der Bearbeitung bleibt die Formel erhalten. |
| **Modelleinheiten** | Wählen Sie `mm`, `cm`, `m`, `in` oder `ft` neben dem Namen der Konstruktion. Die physikalischen Abmessungen bleiben erhalten. |

### Ein kurzes Beispiel

Geben Sie Folgendes in das Paramood-Feld ein.

```text
box.inner.size = 25mm; box.width = box.inner.size * 2
```

Paramood zeigt die Definitionen zur Prüfung an. Nach dem Anwenden lauten die **tatsächlichen Fusion-Parameternamen** `box_inner_size` und `box_width`. Die Schreibweise mit Punkten ist eine lesbare virtuelle Darstellung dieser Namen. Fusion speichert und berechnet weiterhin reguläre Parameterausdrücke.

Die virtuelle Hierarchie wird auch zur Vervollständigung verwendet.

| Fusion-Parameter | Paramood-Editor |
| --- | --- |
| `box_size` | `box.size` |
| `box_wall_thickness` | `box.wall.thickness` |
| `box_width` | `box.width` |

Bei der Eingabe von `b` erscheint `box` als vorrangiger Vorschlag. Bei `box.` werden nur die untergeordneten Einträge vorgeschlagen. Die ursprünglichen Namen mit Unterstrichen bleiben verwendbar.

Weitere Beispiele für unterstützte Eingaben.

```text
2 + 3                 # berechnen, ohne das Modell zu ändern
width = 15mm          # Vorschau anzeigen, dann erstellen oder aktualisieren
width += 2mm          # vorhandenen Ausdruck ändern
height = width / 2    # Parameterabhängigkeit beibehalten
```

Die Beispiele sind unabhängig voneinander. Geben Sie den jeweiligen Ausdruck oder die Definition ohne den erläuternden Kommentar ein.

### Beim Bearbeiten eines Werts einen Parameter erstellen

Klicken Sie im Parameterbaum auf einen bearbeitbaren Wert. Der Inline-Editor unterstützt dieselbe Parametervervollständigung und dieselben virtuellen Namen mit Punkten wie der Haupteditor.

| Eingabe | Ergebnis |
| --- | --- |
| `height` | Verweist auf `height`, wenn der Parameter vorhanden ist. Bei einem neuen Namen wird der Parameter aus dem aktuellen Wert des bearbeiteten Parameters angelegt und verknüpft. |
| `height=25` | Erstellt `height` mit dem Wert 25 und verknüpft ihn. Eine Zahl ohne Einheit übernimmt die Einheit des bearbeiteten Parameters. |
| `-height/5=50` | Erstellt `height=-250` und setzt den bearbeiteten Ausdruck auf `-height/5`. Der Ausdruck ergibt 50 in der Einheit des bearbeiteten Parameters. |

Erstellung und Verknüpfung werden gemeinsam geprüft. Bei Gleichungen kann ein neuer Name mit Zahlen oder vorhandenen einheitenlosen Parametern multipliziert oder durch diese dividiert werden. Andere Formen werden abgelehnt. Falls ein Fusion-Befehl oder die Bearbeitung einer Skizze die Transaktion blockiert, schließen Sie den laufenden Vorgang ab, bevor Sie den Parameter anlegen und verknüpfen. Bestehende Namen werden durch neue Definitionen nicht überschrieben.

## Varianten speichern und wechseln

1. Öffnen Sie das Variantenmenü und wählen Sie **Variante erstellen** oder die gemeinsame Schaltfläche **Varianten bearbeiten** in der Kopfzeile des Menüs.
2. Wählen Sie unter **Konfigurieren** die modellweit verwendeten Parameter und Elemente der Zeitachse aus.
3. Varianten stehen immer in Zeilen. Parameter und Konstruktionselemente stehen immer in Spalten. Klicken Sie auf einen Wert, um den Ausdruck dieser Variante zu bearbeiten. Ein markiertes Konstruktionselement ist **Aktiviert**. Ein Element ohne Häkchen ist **Unterdrückt**. Ziehen Sie die Griffe, um Parameter und Varianten neu anzuordnen. Mausgesten und das Wiederherstellen der gespeicherten Reihenfolge wurden in Fusion unter macOS geprüft.
4. **Speichern** speichert die gesamte Tabelle und wendet die bearbeitete aktive Variante an. Andere Varianten werden gespeichert, ohne zu ihnen zu wechseln. Mit **Abbrechen** verwerfen Sie den Entwurf, ohne das Modell zu ändern.

Konfigurierte Parameter tragen in der gemeinsamen Liste ein kleines Tabellensymbol. Parameter außerhalb der Konfiguration bleiben global. Paramood nimmt sie nie automatisch in die Konfiguration auf. **Ohne Variante** behält die aktuelle Geometrie bei. Änderungen an Parametern wirken sich in diesem Modus auf keine gespeicherte Variante aus. Die Bedienung der Variantenauswahl bleibt wie bisher.

Format 2 wird separat im Modell gespeichert. Alte 1.x-Varianten bleiben erhalten. Version 2.0 liest und migriert sie nicht. Legen Sie sie in der neuen Tabelle erneut an, um sie in 2.0 zu nutzen.

Das ursprüngliche Cedar-&-Sage-Beispiel für 1.x behält das alte Format bei. Verwenden Sie das separate [2.0-Beispiel](docs/DEMO_V2.de.md) oder legen Sie die Varianten erneut an.

Unter [Varianten 2.0](docs/VARIANTS_V2.de.md) finden Sie den Ablauf, die Prüfergebnisse und die Einschränkungen.

## Textparameter erstellen

Geben Sie einen Wert in Anführungszeichen ein. Eine Typauswahl ist nicht erforderlich.

```text
caption = 'Body'
```

Doppelte Anführungszeichen werden ebenfalls akzeptiert, etwa in `caption="Body"`. Paramood wandelt sie in die Schreibweise von Fusion mit einfachen Anführungszeichen um. Verweise und Formeln bleiben bearbeitbar.

```text
label = caption + ' / ' + 'Compact'
```

Ein unterstützter bedingter Ausdruck ist `label=if(width<20 mm; 'Short'; 'Long')`. Dabei ist `width` ein vorhandener Längenparameter. Semikolons und Gleichheitszeichen in Anführungszeichen gehören zum Text. Bei vorhandenen Parametern kann der Typ nicht zwischen Zahl und Text geändert werden. Hinweise zu Escape-Sequenzen, Einheiten, Varianten und Einschränkungen finden Sie im [Benutzerhandbuch](docs/USER_GUIDE.de.md).

## Add-in für Fusion 360 installieren

1. Laden Sie die aktuelle **Paramood-ZIP-Datei** aus den [Veröffentlichungen](https://github.com/4FusionLab/Paramood/releases) herunter und entpacken Sie sie.
2. Öffnen Sie in Autodesk Fusion **Dienstprogramme → Skripte und Zusatzmodule → Zusatzmodule**.
3. Klicken Sie auf **+** und wählen Sie den entpackten Ordner `Paramood`. Wählen Sie anschließend **Paramood** aus und klicken Sie auf **Ausführen**.
4. Aktivieren Sie **Beim Start ausführen**. Paramood öffnet sich als andockbare Palette. Über den Werkzeugleistenbefehl **Paramood** können Sie die Palette erneut öffnen.

Das Add-in-Paket enthält das kompilierte Frontend. **Für die Installation ist kein Node.js erforderlich.**

## Kompatibilität und Einschränkungen

- **Plattformen.** Windows und macOS sind im Manifest angegeben. Automatisierte Prüfungen laufen auf beiden Plattformen sowie unter Linux. Interaktive Tests in Fusion wurden unter macOS durchgeführt. Die native Validierung unter Windows steht aus.
- **Geltungsbereich.** Paramood arbeitet mit der aktiven Fusion-Konstruktion. Paramood unterstützt Benutzerparameter und bearbeitbare Modellparameter, sofern Fusion Änderungen zulässt. Parameter in extern verknüpften Komponenten werden nicht bearbeitet.
- **Sicherheit.** Vor dem Anwenden werden Zuweisungsvorschauen erneut anhand des aktuellen Dokuments geprüft. Fusion prüft und berechnet die ursprünglichen numerischen Formeln. Veraltete Vorschauen werden abgelehnt. Zufallsabhängige Vorschauwerte werden als Stichproben gekennzeichnet. Beim Anwenden bleibt die ursprüngliche Formel erhalten. Fusion kann nach einer zulässigen Parameteränderung Fehler an nachgelagerten Konstruktionselementen melden. Paramood behält angewendete Werte und Varianten bei Fehlern und Warnungen in der Zeitachse bei. Prüfen Sie nach einem Wechsel die Geometrie.
- **Löschen.** Beim Löschen einzelner Parameter gelten die Einschränkungen von Fusion. Das Besensymbol neben der Baumsuche öffnet eine Vorschau der ungenutzten Benutzerparameter. Entfernen Sie das Häkchen bei Parametern, die Sie behalten möchten. Deren Abhängigkeiten bleiben ebenfalls erhalten. Favoriten, Geometrie und gespeicherte Varianten sind geschützt. Das Löschen der ausgewählten Parameter erfordert eine Bestätigung und einen aktuellen Modellstand. Der gesamte Vorgang lässt sich in Fusion als eine Transaktion rückgängig machen. Solange Abhängigkeiten nicht vollständig geprüft werden können, bleibt die Bereinigung gesperrt.
- **Bekannte Einschränkungen.** Die native Ausdrucksauswertung unterstützt die dokumentierten Fusion-Funktionen, physikalische und zusammengesetzte Einheiten sowie Zufallsformeln. Die virtuellen Namen mit Punkten erleichtern die Eingabe in Paramood. In Fusion entstehen dadurch keine Objekte.

## Häufig gestellte Fragen

### Kann ich Benutzer- und Modellparameter in Autodesk Fusion bearbeiten?

Ja. Paramood listet Benutzer- und Modellparameter auf und ermöglicht das Bearbeiten von Werten, sofern Fusion dies zulässt. Abhängige Skizzenbemaßungen werden in Klammern angezeigt und lassen sich in der Palette nicht bearbeiten.

### Kann ich Formeln verwenden und auf andere Parameter verweisen?

Ja. Geben Sie einen Ausdruck wie `height=width/2` ein, um die Abhängigkeit von `width` zu erhalten. Der Editor bietet Parametervervollständigung. Die Vorschau prüft Zuweisungen vor dem Anwenden.

### Funktioniert das Add-in unter Windows und macOS?

Das Paket weist beide Plattformen als unterstützt aus, und auf beiden laufen automatisierte Prüfungen. Interaktive Tests in Fusion wurden unter macOS durchgeführt. Die native Validierung unter Windows steht aus.

## Anleitungen und Versionshinweise

- [Benutzerhandbuch](docs/USER_GUIDE.de.md) für Eingaben, Einheiten, Varianten, Text und Einschränkungen.
- [Referenz für Fusion-Ausdrücke](docs/EXPRESSION_REFERENCE.de.md)
- [Variantentabelle](docs/VARIANTS_V2.de.md)
- [Einführung in Cedar & Sage 2.0](docs/DEMO_V2.de.md) mit einem Futterhaus-Modell und Variantenbeispielen.
- [Veröffentlichte Versionen](https://github.com/4FusionLab/Paramood/releases) mit Downloads und Versionshinweisen.

## Aus dem Quellcode erstellen

Die Entwicklung verwendet **Node.js ab 22.12** und Python. Die Python-Umgebung der CI verwendet Version **3.14**.

```sh
cd frontend
npm ci
npm run lint
npm run format:check
npm test
npm run build
cd ..
python -m pip install pytest ruff==0.17.3
python -m ruff check Paramood scripts tests
python -m ruff format --check Paramood scripts tests
npm test
python -m pytest -q
python scripts/build_release.py
```

Das Build-Skript erstellt `dist/Paramood-<version>.zip` und eine passende `.sha256`-Datei. GitVersion berechnet Versionsnummern aus Tags und Commit-Nachrichten im Conventional-Commits-Format. Nach erfolgreichen CI-Prüfungen können Pushes auf `main` eine Veröffentlichung auslösen, wenn auslieferbare Laufzeitänderungen dafür infrage kommen. Ein reiner Dokumentations-Push kann außerdem einen zuvor ausgebliebenen Laufzeit-Release erneut auslösen. Änderungen allein an der Dokumentation ergeben keine eigene Veröffentlichung.

**Technologien** · Fusion Python API · Preact · TypeScript · CodeMirror 6 · Vite · Vitest · Pytest.

## Teil von 4FusionLab

**[Perfora](https://github.com/4FusionLab/Perfora)** · **[Selectra](https://github.com/4FusionLab/Selectra)** · **[Ejix](https://github.com/4FusionLab/Ejix)** · **[RuEn](https://github.com/4FusionLab/RuEn)** · **[Planara](https://github.com/4FusionLab/Planara)**

Paramood ist ein unabhängiges Projekt von [4FusionLab](https://github.com/4FusionLab) ohne Verbindung zu Autodesk.

## Lizenz

Paramood steht unter der [PolyForm Noncommercial License 1.0.0](LICENSE). Eine kommerzielle Nutzung außerhalb der von der Lizenz erlaubten Zwecke erfordert eine separate Vereinbarung mit 4FusionLab. Für Komponenten von Drittanbietern gelten deren eigene Lizenzen.

[Abnahmeergebnisse und Plattformgrenzen](docs/ACCEPTANCE.md).
