# Einstieg ins Vibe Coding

In diesem Workshop lernst du, wie du mit einem Coding Agent aus einer groben Idee einen funktionierenden Prototyp machst. Du lernst die Werkzeuge und den Ablauf kennen, mit denen du danach selbst weiterarbeiten kannst. Vorkenntnisse im Programmieren brauchst du für den Einstieg keine.

## 1. Was ist Vibe Coding?

Beim **Vibe Coding** beschreibst du in Alltagssprache, was du bauen oder ändern möchtest. Ein **Coding Agent** ist ein KI-Werkzeug, das mit den Dateien in deinem Projektordner arbeitet. Er kann den vorhandenen Code lesen, dir erklären, wie etwas funktioniert, und Dateien anlegen oder bearbeiten.

So kannst du schnell ausprobieren, wie eine grafische Idee im Browser aussieht und sich bedienen lässt. Du brauchst dafür eine Idee, einen Projektordner und einen Coding Agent. Du entscheidest, wie der Entwurf aussehen oder sich verhalten soll und woran du erkennst, dass er funktioniert.

Der Agent kann sich irren, auch wenn seine Erklärung überzeugend klingt. Probiere das Ergebnis deshalb selbst aus. Prüfe, ob die neue Funktion tut, was du wolltest, und ob die Funktionen, die du behalten möchtest, weiterhin funktionieren.

## 2. Phase 1 · Planen

Starte mit deiner groben Idee. Überlege dann, **welcher Teil davon zuerst funktionieren soll**, damit du etwas sehen oder ausprobieren kannst. Das ist deine erste Version. Weitere Funktionen kannst du danach einzeln hinzufügen.

Für eine interaktive Idee kannst du mit diesem Satz anfangen:

> Wenn ich ___, dann passiert auf dem Bildschirm ___.

Der Satz hilft dir, eine Aktion und ihre sichtbare Wirkung zu beschreiben. Für eine Animation kannst du auch fragen: *Was soll sich verändern und woran erkenne ich, dass die Bewegung so wirkt, wie ich es möchte?*

Wenn du noch nicht weißt, wie du die Idee kleiner machen kannst, lass dir vom Agenten Fragen stellen. Ein Skill wie **Grill Me** gibt ihm dafür einen Interviewablauf. Du kannst auch direkt fragen: „Welche kleine Version könnten wir zuerst bauen, die schon etwas von der Idee zeigt?“ Entscheide anschließend, was du zuerst ausprobieren möchtest und wie du es prüfst.

## 3. Phase 2 · Prompten und bauen

Ein **Prompt** ist die Nachricht, die du dem Agenten schickst. Beschreibe darin, was du gerade erreichen willst, was der Agent dazu über dein Projekt wissen muss und wie du das Ergebnis prüfen möchtest. Wenn du unsicher bist, bitte ihn zuerst um einen kurzen Plan und entscheide dann, womit er anfangen soll.

1. **Eine Änderung beauftragen.** Gib dem Agenten einen überschaubaren Auftrag für deine erste Version oder für die nächste Verbesserung.
2. **Ergebnis ausprobieren.** Öffne oder aktualisiere die Seite im Browser. Teste die Änderung so, wie du sie später selbst benutzen würdest.
3. **Beobachtung zurückgeben.** Sag dem Agenten, was passiert ist, was du erwartet hast und was du als Nächstes ändern möchtest.
4. **Einen funktionierenden Stand speichern.** Sichere ihn mit Git, bevor du weitere Varianten ausprobierst.

### Was heißt rekursives Arbeiten?

Jede Runde liefert dir etwas für die nächste: eine sichtbare Änderung, einen Fehler oder eine Frage. Wenn du etwas nicht verstehst, kannst du jederzeit nachhaken: „Welche Datei hast du geändert?“, „Was löst diese Bewegung aus?“ oder „Wie kann ich das selbst überprüfen?“ Die Antwort hilft dir zu entscheiden, ob du genauer hinschaust, etwas korrigierst oder die nächste Funktion ausprobierst. Wenn sich dabei die Idee verändert, kannst du auch wieder einen Schritt zurück zur Planung gehen.

## 4. Welche Werkzeuge benutzen wir?

### OpenCode · mit dem Agenten arbeiten

In **OpenCode Desktop** öffnest du den Ordner deines Projekts. Dort besprichst du Ideen mit dem Agenten, beauftragst Änderungen und schaust dir an, welche Dateien und Zeilen er bearbeitet hat. Diese Ansicht heißt **Diff**. Im Diff siehst du die Änderungen am Code. Im Browser siehst du, wie sich das Ergebnis verhält. [OpenCode einrichten](setup.md)

| Was du dem Agenten mitgibst | Wofür du es verwendest |
| --- | --- |
| **Prompt** | Dein aktueller Auftrag, zum Beispiel die nächste Änderung. |
| **`AGENTS.md`** | Eine Datei für Regeln, die im ganzen Projekt gelten. Du kannst dort etwa festhalten, wie Änderungen geprüft werden sollen. |
| **Skill** | Eine Anleitung für eine wiederkehrende Aufgabe, zum Beispiel ein Interview zum Eingrenzen deiner Idee oder eine Prüfung deines Entwurfs. |

[Skills in OpenCode einrichten](SKILL%20setup.md)

### Git · Zwischenstände sichern

**Git** speichert Versionen deines Projekts auf deinem Rechner. Wenn dir ein Stand gefällt und du ihn geprüft hast, kannst du ihn als **Commit** speichern. Ein Commit ist ein Zwischenstand, dem du einen kurzen Namen gibst. So kannst du später zwei Versionen vergleichen, eine frühere Version anschauen oder eine Datei daraus wieder übernehmen. Für diese Arbeit mit Git brauchst du kein GitHub-Konto. [Git Schritt für Schritt](git-versionierung.md)

## 5. So arbeiten wir im Workshop

Du kannst eine der vorgeschlagenen grafischen Ideen auswählen, sie nach deinen Vorstellungen abwandeln oder mit einer eigenen Idee starten. Formuliere zuerst, was deine kleinste Version zeigen oder tun soll. Sobald du sie ausprobieren kannst, entscheidest du, welche Erweiterung sich lohnt.

Ich führe dich im Workshop durch die Schritte vom Einstieg bis zum ersten Prototyp. Wenn du schneller bist oder etwas nochmal nachlesen möchtest, kannst du auf der Workshop-Website in deinem Tempo weiterarbeiten. Fragen sind jederzeit willkommen.
