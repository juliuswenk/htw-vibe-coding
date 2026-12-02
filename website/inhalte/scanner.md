# Der kaputte Scanner

Der Scanner verzerrt Bilder wie ein fehlerhaftes Scan-Gerät. Im OpenCode-Chat siehst du zwei Ausschnitte aus der Arbeit daran. Zuerst ging es um Regeln für den Coding Agent, später um einen Fehler beim Laden von Bildern.

## Die grafische Idee

Eine kleine erste Version braucht ein Bild und eine waagerechte Scanlinie. Beim Ziehen verrutschen die Bildstreifen oberhalb der Linie. Unterhalb bleibt das Bild unverändert. Zieh die Linie bis zur Bildmitte, um zu prüfen, ob der Unterschied deutlich sichtbar bleibt und du das Motiv noch erkennst.

## Wie Julius gearbeitet hat

**Projektregeln festlegen.** Julius bittet OpenCode, Regeln für das gesamte Projekt aufzuschreiben. Ihm sind verständliche Variablennamen, früh beendete Schleifen und einfache Lösungen wichtig. OpenCode legt dafür eine `AGENTS.md` im Projektordner an. Für dein erstes Projekt reichen ein oder zwei Regeln, die du bei Änderungen tatsächlich brauchst. [Beispiel für eine `AGENTS.md`](skills.html#eine-projektregel-in-agentsmd-festhalten)

**Einen konkreten Fehler nachbessern.** Im zweiten Ausschnitt berichtet OpenCode, dass eine Sperre nach dem Scan sowohl den Dateiauswahldialog als auch das Laden per Drag-and-drop blockiert hatte. Der Agent beschreibt die Änderung und seine Browserprüfungen. Beim Laden eines neuen Bilds verschwindet jetzt das vorige Scan-Ergebnis. Ob sich das richtig anfühlt, lässt sich direkt ausprobieren. Scanne ein Bild, lade danach ein weiteres und schau, was mit dem Ergebnis passiert.

## Wo Skills ins Spiel kommen

Die `AGENTS.md` enthält Regeln, die für das ganze Projekt gelten. Ein Skill bringt einen Ablauf für eine bestimmte Aufgabe mit. In den gezeigten Chat-Ausschnitten ist kein geladener Skill dokumentiert. Am Scanner lässt sich aber zeigen, wo die beiden Werkzeuge zusammenpassen.

- **Grill Me** hilft beim Eingrenzen. Für den Scanner könnte der Skill nachfragen, was beim Ziehen der Scanlinie sichtbar werden soll und welcher Effekt für die erste Version reicht.
- **Ponytail** hilft bei der Suche nach einer einfachen Umsetzung. Beim Ladefehler könnte der Skill den Agenten dazu anleiten, zuerst die vorhandene Sperre und die Ladefunktion anzuschauen und eine kleine Änderung vorzuschlagen.

[Skills in OpenCode einrichten](skills.html)

## OpenCode-Chat im Original

Der Ausschnitt enthält den Auftrag zu den Projektregeln und zwei Antworten von OpenCode. Zwischen der Einrichtung und der Fehlerbehebung fehlen Gesprächsschritte. Der englische Wortlaut ist beibehalten.

### Julius · Projektregeln anfordern

> Lets write some instructions for your code agent to follow to ensure quality and consistent coding. It should describe variable naming rules, early exit loop strategies, using the least complicated methods first and other important details you deem important. Make sure it is created in a format that this coding agent always follows when creating code.

### OpenCode · `AGENTS.md` erstellen

I'll check the project first, and confirm the exact instructions-file convention OpenCode uses.

Let me confirm the current rules-file convention in the V2 docs before writing.

The project is empty (fresh git repo), so I'll create the standard **`AGENTS.md`** at the root — OpenCode loads it automatically for every session in this workspace, no config needed.

Created **`AGENTS.md`** at the project root — 209 lines. OpenCode auto-loads it for every session in this workspace (the instructions are already active in this conversation), so the rules apply to all future code, no config needed.

**What's in it**

| **Section** | **Covers** |
| --- | --- |
| Precedence | Correctness → Clarity → Consistency → Simplicity → Brevity |
| Project facts | Placeholders for build/typecheck/lint/test commands |
| Least complicated thing | A 7-rung ladder ending in "write new code," plus no speculative abstraction |
| Read before write | Smallest diff, match surrounding style, don't delete what you don't understand |
| **Naming** | Table by kind, booleans as **`is/has/can`**, no magic values, banned filler names, no shadowing |
| **Control flow** | Guard clauses, no **`else`** after return, max 2 nesting levels, positive conditions |
| **Loops** | Built-ins over index loops, **`continue`** over nesting, no **`forEach`** for early exit, bounded **`while`** |
| Functions | ≤3 params, no boolean flags, pure by default, I/O at the edges |
| Errors / Types / Comments / Tests / Security / Deps | Fail fast, no **`any`**, comment *why*, deterministic tests, parameterized queries |
| Definition of done | A checklist the agent must satisfy before claiming success |

**Two things worth doing next**

1. Fill in section 1 (language, build, lint, test commands) — right now agents will search the repo or ask instead of guessing.
2. It's currently untracked (**`?? AGENTS.md`**). Want me to commit it?

If you'd rather these rules apply to *every* project, copy it to **`~/.config/opencode/AGENTS.md`** instead — global rules load before project ones, and project rules can override the specifics.

### OpenCode · Bilder nach dem Scan wieder laden

Fixed. The button and drop were wired correctly — the bug was the state lock I added: after a scan finished, **`updateUI()`** disabled the file input and **`addFiles()`** returned early, so the picker never opened and drops showed the hint but added nothing.

**Change:** loading is now allowed in every state. If the platen is frozen from a finished scan, **`addFiles()`** resets the scan first, then loads, so you can always add more images. Removed the input disabling and the now-dead **`fileBtn`** reference and CSS.

**Verified in the browser**

- Clicking **`LOAD IMAGES`** fires the hidden input's click.
- The change handler loads a picked file.
- A drop event loads a file.
- After a completed scan: input is enabled, dropping a new image clears the output to **`NO SIGNAL`**, returns to the editable platen, and adds the image (2 total in the test).
- No console errors.

One consequence worth knowing: loading after a scan discards that scan result, since the platen has to go live again.
