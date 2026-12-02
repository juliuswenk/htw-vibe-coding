# Vibe Coding an der HTW Berlin

## Website ansehen

Öffne `docs/index.html` im Browser. Alternativ kannst du die Website lokal mit `python3 -m http.server 8000 --directory docs` starten und [localhost:8000](http://localhost:8000/) öffnen.

## Inhalte aktualisieren

Die Markdown-Anleitungen liegen im Repo. Der Generator baut daraus die HTML-Dateien unter `docs/`. Die Texte zum Scanner und zum Weiterbauen liegen in `website/inhalte/`. Nach einer Änderung in Markdown baust du die Website neu.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r website/requirements.txt
.venv/bin/python website/build.py
```

Unter Windows verwendest du `.venv\Scripts\python.exe` für die letzten beiden Befehle. Committe anschließend die geänderten Markdown- und HTML-Dateien gemeinsam.

## Auf GitHub Pages veröffentlichen

Pushe den Stand mit `docs/` nach GitHub. Stelle im Repo unter **Settings → Pages** die Quelle **Deploy from a branch** ein. Wähle **`main`** und **`/docs`** und speichere. Die erwartete Adresse ist [juliuswenk.github.io/htw-vibe-coding](https://juliuswenk.github.io/htw-vibe-coding/).
