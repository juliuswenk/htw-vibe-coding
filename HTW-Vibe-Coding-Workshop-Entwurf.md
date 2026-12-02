# Vibe Coding an der HTW

**Entwurf für zwei Stunden · Stand 1. Dezember 2026**

Für Designstudierende mit wenig oder keiner Programmiererfahrung. Arbeitshypothese für Version 0.1: Ein Laptop pro Person oder Zweiergruppe ist vorab eingerichtet. Die ersten 15 Minuten enthalten einen Funktionstest und einen kurzen Wechsel zum Ersatzweg.

## Was die Teilnehmenden am Ende können

Die Teilnehmenden können einer kleinen Web-Anwendung eine sichtbare Funktion hinzufügen, das Ergebnis selbst im Browser prüfen und einen funktionierenden Stand mit Git sichern. Sie haben einen Prompt, eine Projektregel und einen wiederverwendbaren Skill an demselben Projekt eingesetzt.

## Ablauf

| Zeit | Inhalt | Ergebnis |
| --- | --- | --- |
| 00–08 | Einstieg mit zwei Versionen desselben Posters. Was sollte sich ändern? Was hat sich tatsächlich geändert? | Die Gruppe formuliert einen überprüfbaren Unterschied. |
| 08–15 | Setup-Check. Starterordner in Zed öffnen, `index.html` im Browser laden und OpenCode nach den Projektdateien fragen. Bei Problemen zu zweit arbeiten oder auf den Ersatzweg wechseln. | Ein sichtbares Poster und eine Antwort mit Bezug auf die lokalen Dateien. |
| 15–30 | Live-Demo. Einen Palettenwechsel planen und bauen lassen. Browser neu laden, die Änderung im Diff ansehen und gezielt nachbessern. | Ein kompletter Durchlauf mit einem sichtbaren Ergebnis. |
| 30–55 | Geführte Praxis. Paare ergänzen einen Layoutwechsel. Eine Person bedient Agent und Editor, die andere prüft im Browser. Danach Rollen tauschen. | Zwei unterscheidbare Layouts, ein überprüfter Palettenwechsel. |
| 55–65 | Git am eigenen Projekt. Die geprüfte Version lokal committen. Eine kleine, absichtlich schlechte CSS-Änderung in einer bereits von Git erfassten Datei machen, im Diff lokalisieren und über Zeds Git-Ansicht verwerfen. | Ein gespeicherter Stand und ein geübter Rückweg. |
| 65–85 | Prompt, `AGENTS.md` und Skill am selben Beispiel. Eine Projektregel ergänzen, den vorbereiteten Poster-Review laden und daraus einen konkreten Test auswählen. | Eine wiederverwendbare Prüfroutine und ein Befund aus dem eigenen Browser. |
| 85–108 | Eigene Variation. Eine Änderung auswählen, ein Erfolgskriterium festlegen, Umsetzung prüfen und den Stand sichern. Beispiele sind ein Titel-Eingabefeld, ein asymmetrisches Raster oder neue Formen innerhalb der aktiven Palette. | Eine eigene gestalterische Entscheidung im laufenden Prototyp. |
| 108–120 | Kurzshow und Auswertung. Zeigt das Poster, eine Änderung und den Test, mit dem ihr sie geprüft habt. | Alle können den Arbeitsablauf auf ein eigenes Projekt übertragen. |

## Einstieg zum Vortragen

> Ein Coding Agent arbeitet in eurem Projektordner. Er kann Dateien lesen, Änderungen schreiben und je nach Berechtigung Befehle ausführen. Wir bauen heute einen Poster-Generator. Ihr bestimmt, wie das Poster sich verhalten soll und woran man erkennt, dass es funktioniert. Der Agent baut eine kleine Änderung. Ihr schaut sie euch im Browser und in den Dateien an. Was ihr dabei seht, wird zur nächsten Aufgabe.

Zeige zwei vorher gespeicherte Posterstände. In beiden ändert der Button die Palette. In einer Version verschwindet dabei der Titel fast im Hintergrund. Lass die Gruppe formulieren, was sie beobachten kann und wie sie die Korrektur testen würde. Der Test für diese Demo: Beide Paletten sind unterscheidbar und der Titel bleibt in beiden lesbar.

### Fünf Begriffe am laufenden Beispiel

| Begriff | Erklärung am Poster |
| --- | --- |
| Editor | In Zed öffne ich den Projektordner, lese den Code und sehe, welche Zeilen sich geändert haben. |
| Coding Agent | OpenCode liest die Projektdateien, schlägt eine Änderung vor und kann sie umsetzen. |
| Modell | Das Modell verarbeitet Prompt und Projektkontext. Die Agent-Oberfläche verbindet es mit Werkzeugen für die Projektarbeit. |
| Diff | Der Diff zeigt die hinzugefügten und entfernten Zeilen. Der Browser zeigt, wie sich die Anwendung verhält. |
| Git und GitHub | Git speichert einen Stand lokal. GitHub kann diesen Stand online speichern und mit anderen teilen. Ein Commit ist ein gespeicherter Stand. |

Die wiederkehrende Schleife aus Black Box Breakout: Ziel und Prüfkriterium → Plan → kleine Änderung → Browser und Diff → Feedback → Commit, wenn der Stand funktioniert. Der Agent kann Änderungen schnell ausprobieren und Fehler erklären. Ein überzeugend formulierter Bericht kann trotzdem falsch sein. Im Workshop zählt, welche Dateien und welches Verhalten die Teilnehmenden selbst überprüft haben.

## Drei Arbeitsaufträge für die Übung

### 1. Eine kleine Änderung planen

```text
Lies die Dateien in diesem Projektordner. Ich möchte für das Poster einen
Schalter mit zwei gut unterscheidbaren Farbpaletten. Der Titel soll in
beiden lesbar sein. Nutze das vorhandene HTML, CSS und JavaScript.
Welche Dateien würdest du ändern und wie kann ich das Ergebnis prüfen?
Warte mit Änderungen, bis ich den Plan bestätigt habe.
```

Für die Planungsphase den Plan-Agenten auswählen, sofern die Oberfläche ihn anbietet. Zum Umsetzen in Build wechseln. Bei einem Vorschlag für eine Installation oder einen neuen Dienst nach dem Grund fragen. Für diese Aufgabe reichen die vorhandenen Dateien und ein Browser.

### 2. Die Änderung prüfen und konkret korrigieren

```text
Beim Umschalten auf die helle Palette wird der Titel schwer lesbar.
Passe die Titelfarbe dieser Palette an. Ich prüfe anschließend die
Lesbarkeit in beiden Paletten und klicke den Umschalter zweimal.
Sag mir, welche Datei du dafür geändert hast.
```

In der Praxis nutzen die Paare denselben Ablauf für zwei Layouts. Der Test dafür: Beide Layouts sind deutlich unterscheidbar, der Titel bleibt sichtbar und der Palettenwechsel funktioniert auch nach einem Layoutwechsel.

### 3. Projektregel und Skill ausprobieren

- **Prompt** für die aktuelle Aufgabe. Beispiel: „Mach das zweite Layout diagonal.“
- **`AGENTS.md`** für wiederkehrende Projektregeln. Beispiel: „`index.html` muss sich direkt im Browser öffnen lassen. Verwende die vorhandenen Dateien. Beschreibe zu jeder Änderung einen manuellen Prüfschritt.“
- **Skill** für einen wiederverwendbaren Ablauf. In der Demo lädt OpenCode den mitgelieferten Skill auf Anfrage. Der Skill liefert eine Prüfung, bevor die Gruppe entscheidet, ob sie eine Änderung umsetzt.

Beispiel für `.agents/skills/poster-review/SKILL.md`:

```markdown
---
name: poster-review
description: Prüft einen interaktiven Poster-Generator auf Lesbarkeit und Bedienung.
---

1. Lies die Projektdateien und prüfe, welche Bedienelemente vorhanden sind.
2. Formuliere manuelle Tests für Titel, Paletten und Layoutwechsel.
3. Trenne im Bericht belegbare Codebefunde von Browserprüfungen, die noch ausstehen.
4. Schlage genau eine kleine Verbesserung vor. Bearbeite beim Review keine Dateien.
```

Prompt für die Demo: „Lade den Skill `poster-review` und prüfe unseren Stand.“ Die Gruppe führt mindestens einen der vorgeschlagenen Browserchecks selbst durch. Für die spätere Vertiefung eignet sich ein Interview-Skill wie Grill Me, wenn eine eigene Projektidee noch zu groß oder unklar ist.

## Empfehlung für den Workshop-Stack

| Weg | Stärken für die Lehre | Aufwand und Entscheidung |
| --- | --- | --- |
| **Zed + OpenCode** | Projektdateien, Agent, Diff und Git lassen sich gemeinsam zeigen. Zed führt OpenCode als externen Agenten über die ACP Registry. | **Erste Wahl bei erfolgreichem Vorabtest.** Zed verlangt für externe Agents keine Gebühr. Gratis-Modellzugang hängt von OpenCode und dem Anbieter ab. OpenCode auf einem frischen Profil starten und die Modellwahl und einen Dateizugriff prüfen. |
| **OpenCode Desktop** | Ein Installationspaket, Dateidiffs und integrierte Vorschau. Die Gruppe kann mit demselben Projekt und derselben OpenCode-Anleitung weiterarbeiten. | **Ersatz bei einem Zed- oder Registry-Problem.** OpenCode Desktop nutzt ebenfalls einen Modellzugang. Wenn dieser ausfällt, hilft ein anderes Frontend allein nicht. |
| **VS Code + GitHub Copilot Free** | Editor, Agent und Versionskontrolle sind in einer Oberfläche. Naheliegend, wenn die Gruppe VS Code und einen GitHub-Account schon nutzt. | GitHub-Anmeldung und Gratis-Kontingent. Für diesen Workshop vorrangig dann sinnvoll, wenn diese Strecke auf den Geräten ohnehin eingerichtet ist. |
| **Gemini Canvas** | Browserbasierte Eingabe und App-Vorschau. Der Arbeitszyklus und dieselben visuellen Aufgaben funktionieren mit einem Beispielprompt. | **Ersatz bei Installation oder OpenCode-Modellzugang**, sofern ein Google-Login und Internet verfügbar sind. Die lokale Arbeit mit Git, `AGENTS.md` und Skill demonstriert die Kursleitung am vorbereiteten Beispiel. |

### Setup vorab und im Raum

1. Für den Hauptweg Zed über den offiziellen Installer öffnen, `zed: acp registry` aufrufen, OpenCode installieren und im Agent Panel einen OpenCode-Thread starten. Der SRH-Guide beschreibt die Registry bereits; die separate CLI-Installation ist nur für die CLI-Variante relevant.
2. Im vorbereiteten Projektordner die Datei `index.html` öffnen und mit OpenCode einen echten Testprompt ausführen: „Lies `index.html` und nenne mir den Titel auf dem Poster.“ Vor dem Termin auf einem frischen macOS- und Windows-Profil testen, möglichst im HTW-Netz. Ein Gratis-Modell auswählen und auf demselben Weg den Skill laden. Die Kostenfreiheit hängt am konkreten Modellzugang.
3. Git und eine lokale Commit-Identität vorab prüfen. Der Commit gehört zur Übung, ein GitHub-Login sowie Clone, Push und GitHub Pages in den Vertiefungsteil. Für das Starterpaket eignet sich ein öffentlicher ZIP-Download mit Anleitung zum lokalen Initialisieren oder eine vorab verteilte Arbeitskopie mit Basiscommit.
4. Nach dem Setup-Check im Raum bei Bedarf paarweise weiterarbeiten. Für den Browserweg liegen eine Baseline und dieselben Aufgaben als kopierbarer Prompt bereit. Bei fehlender Verbindung lässt sich an vorbereiteten Vorher-nachher-Ständen der Diff lesen, der Test formulieren und das Poster lokal ausprobieren.

## Übernahme aus den früheren Workshops

| Vorlage | Übernahme für HTW |
| --- | --- |
| HTW `Workshop-Structure.md` | Einstieg, Werkzeugrollen, Setup, Prompts und Projektregeln, Poster. Der Poster-Generator taucht schon in der Einleitung auf und verbindet diese fünf Punkte. |
| SRH `Vibe-Coding Input.md` und `tutorials/opencode.md` | Kleine Aufträge, Planungsphase, beschränktes Änderungsziel, konkretes Feedback und Prüfung. Die fünf Teile eines Prompts erscheinen an einem echten Beispiel. |
| SRH `setup/mac.md`, `setup/windows.md`, `tutorials/zed.md` und `tutorials/github.md` | Eine kurze Setup-Karte für beide Systeme aus den bisherigen Anleitungen. Browser, Diff und Commit werden im Raum geübt. Ausführliche Installations- und GitHub-Schritte können danach nachgeschlagen werden. |
| SRH `mein-erstes-projekt.md` | Poster, Titel, Formen, Farbpaletten und Layouts. Zwei Paletten und zwei Layouts genügen. Randomize oder Animation passen als mögliche eigene Variation. |
| Black Box Breakout `01-intro/01-lesson-plan.md` und `01-intro/vibe-coding-101.md` | Rapid Prototyping, Poster und wiederholbarer Zyklus. Toolkit-Setup aus dem mehrteiligen Kurs entfällt für den Web-Prototyp. |
| Black Box Breakout `03-system-prompts-skills/03-lesson-plan.md` | Wie Anweisungen das Verhalten beeinflussen. Eine dauerhafte Projektregel und ein auf Abruf geladener Review-Ablauf machen das am selben Projekt sichtbar. |

Für die Vorbereitung dieses Entwurfs sind als nächste Arbeitsmaterialien ein Starterordner mit `index.html`, `style.css`, `script.js`, `AGENTS.md` und dem Review-Skill sowie zwei getestete Posterstände für die Demo vorgesehen.

## Dokumentation zum Werkzeugstand

- [Zed-Installation](https://zed.dev/docs/installation) und [externe Agents in Zed](https://zed.dev/docs/ai/external-agents)
- [OpenCode-Modelle](https://opencode.ai/docs/models/), [Gratis-Modelle in OpenCode Console](https://opencode.ai/docs/console/models/), [OpenCode Desktop](https://opencode.ai/desktop)
- [Plan und Build](https://opencode.ai/docs/agents/), [Projektanweisungen](https://opencode.ai/docs/instructions/) und [Skills](https://opencode.ai/docs/skills/)
- [Git in Zed](https://zed.dev/docs/git), [Copilot in VS Code](https://code.visualstudio.com/docs/setup/copilot/) und [Gemini Canvas](https://support.google.com/gemini/answer/16047321)

## Erste Entscheidung zur Kursplanung

**Kannst du vorab eine kurze Setup-Aufgabe verschicken und erwarten, dass die meisten mit einem funktionierenden Agenten erscheinen?**

Empfehlung: Vorab-Aufgabe mit einem echten Testprompt. Dadurch kann die Gruppe in Minute 15 mit dem ersten vollständigen Arbeitsablauf anfangen. Falls alle erst im Raum installieren können, würde ich die erste Poster-Iteration mit einem vorbereiteten Stand im Browser beginnen und den lokalen Durchlauf anschließend gemeinsam oder paarweise durchführen.
