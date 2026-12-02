# Skills in OpenCode Desktop einrichten

Für den HTW-Workshop brauchst du einen Projektordner, der sich in OpenCode Desktop öffnen lässt. Die Schritte zum Start findest du in `setup.md`. Die Skills kommen in deinen Projektordner und können mit ihm weitergegeben werden.

## 1. Den Ordner für Skills anlegen

Öffne **Terminal** oder **PowerShell** in deinem Projektordner, wie im Git-Abschnitt von `setup.md` beschrieben. Führe den Befehl für dein Betriebssystem aus.

**macOS**

```sh
mkdir -p .agents/skills
```

**Windows (PowerShell)**

```powershell
New-Item -ItemType Directory -Force -Path ".agents/skills"
```

Damit legst du zwei verschachtelte Ordner an. Im Finder blendest du Ordner mit einem Punkt am Anfang mit `Cmd + Shift + .` ein. Im Windows-Explorer kannst du `.agents` direkt öffnen, indem du den Pfad zum Projektordner in der Adressleiste um `\.agents` ergänzt. [OpenCode-Dokumentation zu Skill-Ordnern](https://opencode.ai/docs/skills/)

## 2. Grill with Docs und Grill Me hinzufügen

**Grill with Docs** stellt Rückfragen zu einer Projektidee und hält geklärte Begriffe im Glossar fest. Grundlegende Entscheidungen können als kurze Entscheidungsnotizen im Projekt landen. **Grill Me** ist die Variante für ein Interview über eine Idee oder einen Plan. [Matt Pococks Übersicht](https://github.com/mattpocock/skills#reference)

1. Öffne [Matt Pococks Skills auf GitHub](https://github.com/mattpocock/skills), klicke auf **Code → Download ZIP** und entpacke die Datei.
2. Suche im entpackten Ordner unter `skills` nach `grill-with-docs`, `grilling` und `domain-modeling`. Kopiere **alle drei Ordner** nach `.agents/skills`. Grill with Docs lädt die beiden anderen Skills für das Interview und die Dokumentation.
3. Für **Grill Me** kopierst du zusätzlich den Ordner `grill-me` an dieselbe Stelle. Er verwendet den bereits kopierten `grilling`-Skill.
4. Kopiere immer den vollständigen Skill-Ordner mitsamt `SKILL.md` und den übrigen Dateien. So bleiben zum Beispiel die Glossar- und Entscheidungsvorlagen verfügbar. [Grill with Docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md) · [Grill Me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md)

## 3. Ponytail hinzufügen (optional)

Für den Workshop reicht der **Ponytail-Skill**, den du bei Bedarf im Chat laden lässt. Er hilft dir dabei, für eine Änderung die einfachste Lösung zu suchen, die deine Anforderungen erfüllt.

1. Öffne [Ponytail auf GitHub](https://github.com/DietrichGebert/ponytail), klicke auf **Code → Download ZIP** und entpacke die Datei.
2. Kopiere den Ordner `skills/ponytail` samt Inhalt nach `.agents/skills`. [Ponytail-Installationsanleitung](https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md)

Deine Projektordner sehen jetzt ungefähr so aus. `grill-me` ist optional.

```text
HTW-Poster/
└── .agents/
    └── skills/
        ├── grill-with-docs/SKILL.md
        ├── grill-me/SKILL.md
        └── ponytail/SKILL.md
        └── ponytail-audit/SKILL.md
```

### Optional · Ponytail dauerhaft als Plugin nutzen

Das Plugin wendet die Ponytail-Regeln in jeder Runde an und ergänzt Befehle wie `/ponytail lite`. Für diese Variante kannst du den manuellen Kopierschritt für Ponytail überspringen.

Erstelle im Projektordner eine Datei `opencode.json`. Wenn dort bereits eine `opencode.json` oder `opencode.jsonc` liegt, ergänze den Eintrag in der vorhandenen Datei und behalte die übrigen Einstellungen. Bei einem vorhandenen `plugins`-Array füge den Paketnamen in diese Liste ein.

```json
{
  "plugins": ["@dietrichgebert/ponytail"]
}
```

Diese Schreibweise gilt für **OpenCode 2**. In **OpenCode 1** heißt der Schlüssel `plugin` im Singular. Schließe OpenCode Desktop nach der Änderung, öffne es erneut und starte eine neue Session im Projektordner. [Ponytail für OpenCode](https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md#opencode) · [OpenCode-Dokumentation zu Plugins](https://opencode.ai/docs/plugins/)

## 4. Skills in OpenCode Desktop ausprobieren

Öffne den Projektordner in OpenCode Desktop und starte eine neue Session. Du kannst einen Skill direkt im Chat beim Namen nennen. [OpenCode-Dokumentation zum Laden von Skills](https://opencode.ai/docs/skills/)

| Was du ausprobieren möchtest | Prompt für den Chat |
| --- | --- |
| **Grill with Docs** | Lade `grill-with-docs` und prüfe mit mir die Idee für einen interaktiven Poster-Generator. Stell mir für den Workshop jeweils eine Frage und warte auf meine Antwort. |
| **Grill Me** | Lade `grill-me` und hinterfrage meinen Plan für den Poster-Generator. Gib mir zu jeder Frage eine Empfehlung. |
| **Ponytail** | Lade `ponytail` und schlage die einfachste Umsetzung für einen Wechsel zwischen zwei Farbpaletten vor. Besprich den Vorschlag zuerst mit mir. |

Wenn OpenCode einen Skill nicht findet, prüfe, ob du den Ordner **HTW-Poster** in Desktop geöffnet hast und ob die Datei wirklich `SKILL.md` heißt. Unter Windows kannst du im Explorer die Dateinamenerweiterungen einblenden, um die Endung zu prüfen. Starte dann eine neue Session und probiere den Prompt erneut.
