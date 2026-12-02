# Setup für den HTW Vibe-Coding-Workshop

Wähle einen Weg. **OpenCode Desktop** ist der direkte Einstieg für den Workshop. Wenn du mit **Zed** arbeiten möchtest, installierst du OpenCode als Agent direkt in Zed.

## 1. Projektordner vorbereiten


Erstelle in einen leeren Ordner, an einem Ort, **den du schnell wiederfindest**. Hier ist Platz für deine Idee, zum Beispiel `Mein-Webprojekt`.

## 2. App installieren

| | macOS | Windows |
| --- | --- | --- |
| **OpenCode Desktop** | Auf der [Downloadseite von OpenCode Desktop](https://opencode.ai/desktop#download) **Apple Silicon** für Macs mit Apple-Chip oder **Intel** auswählen. Unter ** → Über diesen Mac** findest du deinen Chip oder Prozessor. Die `.dmg`-Datei öffnen, **OpenCode** nach **Programme** ziehen und dort starten. | Auf der [Downloadseite von OpenCode Desktop](https://opencode.ai/desktop#download) **Windows x64** für Intel- und AMD-Rechner oder **Windows ARM64** für Windows-on-Arm auswählen. Unter **Einstellungen → System → Info** steht der Systemtyp. Die heruntergeladene `.exe` ausführen und **OpenCode** über das Startmenü öffnen. |
| **Zed** | [Zed für macOS herunterladen](https://zed.dev/download), die `.dmg`-Datei öffnen, **Zed** nach **Programme** ziehen und dort starten. | [Zed für Windows herunterladen](https://zed.dev/download), den Installer ausführen und **Zed** über das Startmenü öffnen. Wenn der Download mehrere Varianten anbietet, wähle **x64** oder **ARM64** passend zum Systemtyp. |

## 3. Projekt öffnen und OpenCode starten

### Weg A · OpenCode Desktop

1. Klicke auf **Open project** oder auf das **+** bei den Projekten in der Seitenleiste.
2. Wähle deinen Projektordner aus.
3. Falls das Eingabefeld noch fehlt, öffne für dieses Projekt eine **New session**.

### Weg B · Zed mit OpenCode

1. Öffne mit `Cmd + O` auf dem Mac oder `Ctrl + O` unter Windows deinen Projektordner in Zed.
2. Öffne die Befehlspalette mit `Cmd + Shift + P` auf dem Mac oder `Ctrl + Shift + P` unter Windows. Suche nach `zed: acp registry` und drücke Enter.
3. Suche in der Registry nach **OpenCode** und klicke auf **Install**. Die Registry richtet den Agenten für Zed ein.
4. Öffne erneut die Befehlspalette, wähle `agent: new thread` und wähle im Agent-Menü **OpenCode** aus. Im Agent Panel sollte jetzt ein OpenCode-Chat mit Eingabefeld erscheinen.

## 4. Kostenloses Modell auswählen

1. Öffne die Modellauswahl am Eingabefeld und wähle ein verfügbares OpenCode-Modell mit der Kennzeichnung **Free**. Die Modellnamen können sich ändern. Die [aktuelle Modellliste](https://opencode.ai/docs/console/models/#free-models) zeigt, welche Modelle als kostenlos geführt werden.
2. Wenn kein Free-Modell erscheint oder OpenCode eine Anmeldung anfordert, öffne **Connect provider** beziehungsweise den Anmeldedialog im OpenCode-Thread. Wähle dort den Anbieter **OpenCode** und folge der Anmeldung. Kehre danach zum Projekt zurück und prüfe die Modellauswahl erneut. Falls der Dialog nur kostenpflichtige Optionen anbietet, frag im Workshop nach dem vorgesehenen Gratis-Zugang.

Du bist bereit für den ersten Prompt, wenn dein Projektordner geöffnet ist, du das OpenCode-Eingabefeld siehst und ein kostenloses Modell ausgewählt ist.

## 5. Git lokal einrichten

Für den Workshop speicherst du deine Projektstände auf deinem Rechner. Dafür brauchst du kein GitHub-Konto.

### Git installieren

Öffne auf dem Mac **Terminal** oder unter Windows **PowerShell**. Gib dort `git --version` ein. Wenn eine Versionsnummer erscheint, kannst du direkt mit der Einrichtung weitermachen.

| macOS | Windows |
| --- | --- |
| Wenn Git fehlt, gib `xcode-select --install` im Terminal ein und bestätige im Dialog die Installation der Command Line Tools. Öffne danach ein neues Terminal und prüfe noch einmal mit `git --version`. [Git für macOS](https://git-scm.com/install/mac) | Lade den passenden Installer für **x64** oder **ARM64** herunter. Führe ihn aus und übernimm die vorgeschlagenen Einstellungen. Öffne danach ein neues PowerShell-Fenster und prüfe noch einmal mit `git --version`. [Git für Windows](https://git-scm.com/install/windows) |

### Name und E-Mail für Git hinterlegen

Führe die beiden Befehle im Terminal oder in PowerShell aus. Ersetze den Beispielnamen und die Beispieladresse durch deine Angaben. Git trägt sie in deine zukünftigen Commits ein. Dieser Schritt ist einmal pro Benutzerkonto auf dem Rechner nötig. [Git-Dokumentation zur Ersteinrichtung](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)

```sh
git config --global user.name "Dein Name"
git config --global user.email "du@example.com"
```

### Projektordner für Git vorbereiten

1. **macOS:** Tippe im Terminal `cd` gefolgt von einem Leerzeichen. Ziehe deinen Projektordner aus dem Finder ins Terminal und drücke Enter.
2. **Windows:** Öffne deinen Projektordner im Explorer. Klicke in die Adressleiste, tippe `powershell` und drücke Enter. PowerShell öffnet sich in diesem Ordner.
3. Gib `git status` ein. Wenn Git bereits einen Projektstatus anzeigt, ist der Ordner schon in einer Git-Arbeitskopie. Wenn Git meldet, dass der Ordner zu keinem Repository gehört, führe `git init` aus. [Git-Dokumentation zu git init](https://git-scm.com/docs/git-init)
4. Gib erneut `git status` ein. Wenn du jetzt den Projektstatus siehst, ist Git bereit. Sobald deine erste Version funktioniert, kannst du sie als [ersten Commit speichern](git-versionierung.md).

## 6. Erste Version im Browser öffnen

1. Schreib im OpenCode-Chat, was deine erste Version zeigen soll. Wenn dir noch eine Idee fehlt, schau in die [Projektideen](Projektideen.md). Diesen Prompt kannst du anpassen.

   > Lege in diesem Ordner eine `index.html` an, die ich direkt im Browser öffnen kann. Wenn ich [Aktion], dann passiert [sichtbare Veränderung].

2. Öffne den Projektordner im Finder oder Explorer und ziehe `index.html` in ein Browserfenster. Falls die Datei dort fehlt, frag den Agenten, in welchem Ordner er sie gespeichert hat.
3. Probiere die Aktion aus, die du im Prompt beschrieben hast. Wenn das Ergebnis anders aussieht oder reagiert als erwartet, beschreib dem Agenten genau, was du beobachtest. Lade die Seite nach jeder Änderung mit `Cmd + R` (Mac) oder `Ctrl + R` (Windows) neu und probiere es erneut.
