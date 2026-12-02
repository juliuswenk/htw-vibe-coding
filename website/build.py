"""Render the Markdown workshop materials to the GitHub Pages directory."""

from html import escape
from pathlib import Path
import re
from urllib.parse import unquote

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parent.parent
DESTINATION = ROOT / "docs"

# The order here is also the order of the workshop navigation.
LESSONS = {
    "einstieg": ("Einstieg", "Vibe Coding verstehen", "Eine Idee eingrenzen und mit einem Coding Agent weiterentwickeln."),
    "setup": ("Setup", "Tools einrichten", "OpenCode Desktop oder Zed starten und Git vorbereiten."),
    "projektstart": ("Projektstart", "Ein eigenes Projekt starten", "Die erste Version beschreiben, öffnen und im Browser ausprobieren."),
    "git": ("Git", "Zwischenstände sichern", "Einen funktionierenden Stand speichern und Versionen vergleichen."),
    "skills": ("Prompts & Skills", "Prompts, Regeln & Skills", "Aufträge formulieren und OpenCode wiederverwendbare Anleitungen geben."),
    "weiterbauen": ("Weiterbauen", "Weiterbauen & zeigen", "Den Prototyp verändern, prüfen und im Workshop zeigen."),
}
REFERENCES = {"projektideen": "Projektideen", "scanner": "Scanner-Beispiel"}
MARKDOWN_LINKS = {
    "Intro & Input.md": "einstieg.html",
    "setup.md": "setup.html",
    "git-versionierung.md": "git.html",
    "SKILL setup.md": "skills.html",
    "Projektideen.md": "projektideen.html",
}


def slug(title):
    return re.sub(r"[^\w\s-]", "", title.lower()).replace(" ", "-")


def render(markdown):
    parser = MarkdownIt("commonmark", {"html": False}).enable("table")
    parser.renderer.rules["table_open"] = lambda *_: '<div class="table-wrap" role="region" aria-label="Tabelle" tabindex="0"><table>\n'
    parser.renderer.rules["table_close"] = lambda *_: "</table></div>\n"
    tokens = parser.parse(markdown)
    sections = []
    headings = set()
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            heading = tokens[index + 1].content.replace("`", "")
            anchor = slug(heading)
            suffix = 1
            while anchor in headings:
                anchor = f"{slug(heading)}-{suffix}"
                suffix += 1
            headings.add(anchor)
            token.attrSet("id", anchor)
            if token.tag == "h2":
                sections.append((anchor, heading))
        for child in token.children or []:
            if child.type == "link_open":
                target = child.attrGet("href")
                path, separator, fragment = target.partition("#")
                if unquote(path) in MARKDOWN_LINKS:
                    child.attrSet("href", MARKDOWN_LINKS[unquote(path)] + separator + fragment)
    return parser.renderer.render(tokens, parser.options, {}), sections


def document(title, description, body, page=None):
    full_title = f"{title} · Vibe Coding an der HTW" if page else title
    ideas_current = ' aria-current="page"' if page == "projektideen" else ""
    theme = "landing" if page is None else "reading"
    return f'''<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#101010">
  <title>{escape(full_title)}</title>
  <link rel="stylesheet" href="assets/site.css">
  <script src="assets/site.js" defer></script>
</head>
<body class="{theme}">
  <a class="skip-link" href="#inhalt">Zum Inhalt</a>
  <header class="top">
    <div class="shell top-inner">
      <a class="wordmark" href="index.html"><span aria-hidden="true"></span> HTW BERLIN</a>
      <nav class="top-nav" aria-label="Hauptnavigation">
        <a href="index.html#ablauf">Ablauf</a>
        <a href="projektideen.html"{ideas_current}>Projektideen</a>
      </nav>
    </div>
  </header>
  {body}
  <footer class="site-footer">
    <div class="shell footer-inner"><span>Vibe Coding · HTW Berlin</span><a href="#inhalt">Nach oben ↑</a></div>
  </footer>
  <div class="visually-hidden" role="status" id="copy-status"></div>
</body>
</html>
'''


def home():
    cards = "\n".join(
        f'''<li><a class="lesson-card" href="{page}.html">
          <span class="card-index">{index:02}</span><span class="card-arrow" aria-hidden="true">↗</span>
          <h3>{escape(title)}</h3><p>{escape(description)}</p>
        </a></li>'''
        for index, (page, (_, title, description)) in enumerate(LESSONS.items(), start=1)
    )
    return document(
        "Vibe Coding · HTW Berlin",
        "Workshop für Designstudierende. Von der Idee zum eigenen Browser-Prototyp mit OpenCode und Git.",
        f'''<main class="shell" id="inhalt">
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero-copy">
      <p class="eyebrow">Workshop · Kommunikationsdesign</p>
      <h1 id="hero-title">Vibe<br>Coding<span>.</span></h1>
      <div class="hero-bottom">
        <p>Von der Idee zum Prototyp im Browser. Für Designstudierende, die mit einem Coding Agent arbeiten wollen.</p>
        <a class="primary-link" href="einstieg.html">Zum Einstieg <span aria-hidden="true">↗</span></a>
      </div>
    </div>
    <div class="hero-art" aria-hidden="true"><div class="art-circle"></div><div class="art-block"></div><div class="art-cross"></div></div>
  </section>
  <section class="workshop" id="ablauf" aria-labelledby="ablauf-titel">
    <div class="section-heading"><h2 id="ablauf-titel">Workshop-Ablauf</h2></div>
    <ol class="lesson-grid">
      {cards}
    </ol>
  </section>
  <section class="reference-strip" aria-label="Weitere Materialien">
    <a href="projektideen.html"><span><strong>Projektideen</strong><small>Grafische Ideen mit Basisversion und Erweiterungen</small></span><span aria-hidden="true">↗</span></a>
    <a href="scanner.html"><span><strong>Der kaputte Scanner</strong><small>Ein Entwicklungsprozess mit OpenCode-Chat</small></span><span aria-hidden="true">↗</span></a>
  </section>
</main>''',
    )


def lesson_navigation(page):
    links = []
    for index, (key, (name, _, _)) in enumerate(LESSONS.items(), start=1):
        current = ' aria-current="page"' if key == page else ""
        links.append(f'<li><a href="{key}.html"{current}><span>{index:02}</span>{escape(name)}</a></li>')
    return f'<nav class="lesson-nav" aria-label="Workshop-Ablauf"><a class="sidebar-label" href="index.html#ablauf">Workshop-Ablauf</a><ol>{"".join(links)}</ol></nav>'


def next_links(page):
    order = list(LESSONS)
    if page not in LESSONS:
        return '<a class="primary-link" href="projektstart.html">Zum Projektstart <span aria-hidden="true">↗</span></a>'
    index = order.index(page)
    if index == len(order) - 1:
        return '<a class="primary-link" href="index.html#ablauf">Zum Workshop-Ablauf <span aria-hidden="true">↗</span></a>'
    following = order[index + 1]
    return f'<a class="primary-link" href="{following}.html">Weiter · {escape(LESSONS[following][0])} <span aria-hidden="true">→</span></a>'


def article(page, source):
    heading, _, markdown = source.strip().partition("\n")
    source_title = heading.removeprefix("# ")
    if page in LESSONS:
        _, title, description = LESSONS[page]
        label = f"Workshop · {list(LESSONS).index(page) + 1:02}"
    else:
        title = source_title
        description = REFERENCES[page] + " zum Vibe-Coding-Workshop der HTW Berlin."
        label = "Workshop · Material"
    rendered, sections = render(markdown)
    contents = "".join(f'<li><a href="#{escape(anchor)}">{escape(text)}</a></li>' for anchor, text in sections)
    table_of_contents = f'<nav class="contents" aria-label="Auf dieser Seite"><p class="sidebar-label">Auf dieser Seite</p><ul>{contents}</ul></nav>' if contents else ""
    return document(
        title,
        description,
        f'''<main id="inhalt">
  <div class="article-banner"><div class="shell article-heading"><p class="eyebrow">{escape(label)}</p><h1>{escape(title)}</h1></div></div>
  <div class="shell article-layout">
    <aside class="article-sidebar">{lesson_navigation(page)}{table_of_contents}</aside>
    <article class="prose">
      {rendered}
      <div class="article-next">{next_links(page)}</div>
    </article>
  </div>
</main>''',
        page=page,
    )


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def build():
    setup, project_start = read("setup.md").split("\n## 6. Erste Version im Browser öffnen\n", maxsplit=1)
    project_start = """# Ein eigenes Projekt starten

Beginne mit einem geöffneten Projektordner und einer Idee, die du im Browser ausprobieren willst. [Zum Setup](setup.md)

## Erste Version im Browser öffnen
""" + project_start + """
## Ein Beispiel zum Nachlesen

Der [kaputte Scanner](scanner.html) zeigt anhand eines OpenCode-Chats, wie du Projektregeln festhältst, einen Fehler nachbesserst und wo dir Skills helfen können.
"""
    skills = read("SKILL setup.md").replace("\n## Eine Projektregel", """
## Einen Prompt formulieren

Ein Prompt ist dein Auftrag für die nächste Änderung. Beschreibe das Ziel, den nötigen Kontext und wie du das Ergebnis prüfst. Wenn der Weg noch unklar ist, bitte OpenCode zuerst um einen kurzen Plan. [Mehr zum Arbeitsablauf](einstieg.html#3-phase-2--prompten-und-bauen)

## Eine Projektregel""", 1)
    sources = {
        "einstieg": read("Intro & Input.md"),
        "setup": setup,
        "projektstart": project_start,
        "git": read("git-versionierung.md"),
        "skills": skills,
        "weiterbauen": read("website/inhalte/weiterbauen.md"),
        "projektideen": read("Projektideen.md"),
        "scanner": read("website/inhalte/scanner.md"),
    }
    DESTINATION.mkdir(exist_ok=True)
    (DESTINATION / "index.html").write_text(home(), encoding="utf-8")
    for page, source in sources.items():
        (DESTINATION / f"{page}.html").write_text(article(page, source), encoding="utf-8")


if __name__ == "__main__":
    build()
