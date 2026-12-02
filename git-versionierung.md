# Git im HTW-Workshop: Versionen speichern und wechseln

Ein **Commit** ist ein gespeicherter Zwischenstand deines Projekts. Du kannst Versionen vergleichen und einen früheren Stand öffnen. Alles passiert lokal auf deinem Rechner. Für die Installation von Git und die Einrichtung von Name und E-Mail siehe [Setup](setup.md#5-git-lokal-einrichten).

## Wichtig:

Git funktioniert in erster Linie über das Terminal in eurem Rechner, dafür muss man sich normalerweise eine Reihe an Befehlen merken. Wenn man auf Dauer damit arbeiten will, ist es sinnvoll, das alles zu wissen. **ABER:** Man kann auch einfach dem eigenen Coding Agent sagen, das man einen Commit erstellen will, Versionen wechseln will etc.

## 1. Git im Projektordner starten

1. **macOS:** Öffne **Terminal**, tippe `cd` und ein Leerzeichen. Ziehe deinen Projektordner aus dem Finder ins Terminal und drücke Enter.
2. **Windows:** Öffne deinen Projektordner im **Explorer**. Klicke in die Adressleiste, tippe `powershell` und drücke Enter.
3. Gib `git status` ein. Wenn Git meldet, dass hier kein Repository existiert, führe diese beiden Befehle aus:

   ```sh
   git init
   git status
   ```

   `git init` richtet die Versionsverwaltung für diesen Ordner ein. Eine Meldung wie `No commits yet` bedeutet, dass Git bereit ist und du noch keinen Stand gespeichert hast. Falls `git status` schon vor der Einrichtung funktioniert hat, zeigt `git rev-parse --show-toplevel` den Ordner, dessen Verlauf du gerade siehst. Prüfe, ob das der Workshop-Projektordner ist. [Git-Dokumentation zu git init](https://git-scm.com/docs/git-init)

## 2. Den ersten Zwischenstand speichern

Prüfe zuerst im Browser, ob deine erste Version funktioniert. In diesem Beispiel heißt die Hauptdatei `index.html`. Falls dein Projekt auch eine CSS- oder JavaScript-Datei hat, nimm deren tatsächliche Dateinamen ebenfalls in den ersten Commit auf.

1. **Dateien ansehen.** `git status --short` zeigt dir die neuen und geänderten Dateien.
2. **Dateien für den Commit auswählen.** Gib `git add -- index.html` ein. Wiederhole den Befehl für jede weitere Projektdatei, die zum Stand gehört. Du kannst mehrere Namen auf einmal angeben, zum Beispiel `git add -- index.html style.css script.js`, wenn diese drei Dateien existieren.
3. **Auswahl prüfen.** `git diff --staged` zeigt, welche Änderungen im nächsten Commit gespeichert werden. Mit `q` verlässt du die Ansicht, falls Git sie seitenweise öffnet.
4. **Stand speichern.** Gib diesen Befehl ein:

   ```sh
   git commit -m "Erste Version speichern"
   ```

5. **Commit finden.** `git log --oneline` zeigt die Versionen mit ihrer kurzen Kennung und ihrem Namen. Die neueste steht oben. Mit `q` verlässt du bei Bedarf die Ansicht. [Git-Dokumentation zu Commits](https://git-scm.com/docs/git-commit)

## 3. Eine zweite Version speichern

Wenn eine weitere Änderung funktioniert, kannst du sie auf dieselbe Weise speichern. Wähle die Dateien, die zu dieser Änderung gehören. Im Beispiel ist es nur `index.html`.

```sh
git diff -- index.html
git add -- index.html
git diff --staged
git commit -m "Oberfläche überarbeiten"
git log --oneline -2
```

Jetzt siehst du zwei Einträge. In den nächsten Beispielen steht `a1b2c3d` für die **ältere Commit-Kennung**. Ersetze sie durch die Kennung aus deinem eigenen Verlauf.

## 4. Versionen vergleichen und kurz wechseln

1. **Vergleichen.** `git diff a1b2c3d HEAD` zeigt die Unterschiede zwischen der älteren Version und deinem aktuellen Commit. `HEAD` bezeichnet hier den Stand, den du gerade geöffnet hast.
2. **Vor dem Wechsel prüfen.** Gib `git status --short` ein. Wechsle die Version, sobald die Ausgabe leer ist. Falls Dateien aufgelistet sind, sichere die Änderungen, die du behalten möchtest, zuerst in einem Commit.
3. **Ältere Version öffnen.** Gib `git switch --detach a1b2c3d` ein. Git zeigt möglicherweise `detached HEAD` an. Du befindest dich jetzt vorübergehend in einem früheren Zwischenstand. Öffne oder lade `index.html` im Browser neu. Behandle diese Ansicht als Vorschau.
4. **Zurück zur Arbeitsversion.** Gib `git switch -` ein und lade die Seite im Browser neu. Prüfe mit `git log --oneline -2`, ob du wieder beim neueren Stand bist. [Git-Dokumentation zum Versionswechsel](https://git-scm.com/docs/git-switch)

## 5. Eine alte Datei übernehmen und als neuen Stand speichern

Wenn du eine frühere Fassung von `index.html` übernehmen möchtest, starte auf deiner Arbeitsversion und prüfe mit `git status --short`, dass keine offenen Änderungen vorliegen. Der erste Befehl übernimmt die **gesamte frühere Fassung dieser Datei**.

```sh
git restore --source=a1b2c3d -- index.html
git diff -- index.html
```

Prüfe die Datei im Browser. Wenn du sie übernehmen möchtest, speichere den neuen Stand.

```sh
git add -- index.html
git commit -m "Frühere Fassung übernehmen"
git log --oneline -3
```

Im Verlauf siehst du jetzt alle drei Commits. [Git-Dokumentation zum Wiederherstellen von Dateien](https://git-scm.com/docs/git-restore)
