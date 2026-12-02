"""Build the offline HTML reading view from the Markdown source notes.

Run from the repository root with:

    uv run --frozen python docs/new_developer_guide/sourcecodeex/_build.py
"""

from __future__ import annotations

import html
import re
from pathlib import Path

import markdown

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta, text[end + 5 :]


def field(pattern: str, text: str, default: str = "") -> str:
    match = re.search(pattern, text, re.M)
    return match.group(1).strip() if match else default


notes = {}
for file in sorted(OUT.glob("*.md")):
    if file.name in {"Index.md", "_template.md"}:
        continue
    raw = file.read_text(encoding="utf-8")
    meta, body = frontmatter(raw)
    notes[file.stem] = {
        "id": file.stem,
        "title": field(r"^# `([^`]+)`", body, file.stem),
        "path": field(r"\*\*Path\*\*: `([^`]+)`", body, file.stem),
        "layer": field(r"\*\*Layer\*\*: (.+)", body, "Core"),
        "abstract": field(r"> \[!abstract\][^\n]*\n> (.+)", body, ""),
        "sha": meta.get("source_sha256", ""),
        "version": meta.get("documented_version", "2.2.0"),
        "body": body,
    }

index_md = (OUT / "Index.md").read_text(encoding="utf-8")
order = [m.group(1) for m in re.finditer(r"^\| \[\[([^\]]+)\]\] \|", index_md, re.M) if m.group(1) in notes]
order += [note_id for note_id in sorted(notes) if note_id not in order]

# Groups used by the sidebar and index.
groups = [
    ("Plugin", [i for i in order if notes[i]["layer"].startswith("Plugin")]),
    ("Core", [i for i in order if notes[i]["layer"].startswith("Core")]),
    ("GUI", [i for i in order if notes[i]["layer"].startswith("GUI")]),
]


def sidebar(current: str) -> str:
    out = [
        '<aside class="sidebar">',
        '<a class="brand" href="index.html"><img src="../../../icons/light/add.svg" alt=""><span><strong>Freehand Digitize</strong><small>Source notes</small></span></a>',
        '<a class="back" href="../index.html">Developer guide</a>',
        '<nav aria-label="Module notes">',
    ]
    for layer, ids in groups:
        out.append(f'<p class="nav-label">{layer}</p>')
        for note_id in ids:
            current_class = ' class="current"' if note_id == current else ""
            out.append(f'<a{current_class} href="{note_id}.html">{html.escape(notes[note_id]["path"])}</a>')
    out.append("</nav>")
    out.append('<div class="sidebar-foot"><a href="index.html">All source notes</a><a href="../../README.md">Repository docs</a></div>')
    out.append("</aside>")
    return "\n".join(out)


PATH_TO_NOTE = {note["path"]: note_id for note_id, note in notes.items()}


def link_module_paths(rendered: str) -> str:
    """Wrap exact production module paths in inline code with HTML links."""
    def replace(match: re.Match[str]) -> str:
        raw = match.group(1)
        path = html.unescape(raw)
        target = PATH_TO_NOTE.get(path)
        if not target:
            return match.group(0)
        return f'<a class="module-link" href="{target}.html"><code>{raw}</code></a>'
    return re.sub(r'<code>([^<]+)</code>', replace, rendered)


def relation_map(source: str) -> str:
    """Render the small Mermaid graph as an offline CSS relationship map."""
    this = "this module"
    targets: list[tuple[str, str]] = []
    for line in html.unescape(source).splitlines():
        line = line.strip()
        m = re.search(r'THIS\["([^"]+)"\]', line)
        if m:
            this = m.group(1)
        m = re.match(r'(\w+)\s*-->\s*(\w+)\["([^"]+)"\]', line)
        if m:
            targets.append((m.group(2), m.group(3)))
    cards = []
    for node, label in targets:
        target = label if label in notes else node
        if target in notes:
            cards.append(f'<a class="rel-card" href="{target}.html"><small>{html.escape(label)}</small><span>{target}</span></a>')
        else:
            cards.append(f'<span class="rel-card"><small>{html.escape(label)}</small><span>{target}</span></span>')
    body = "".join(cards) or '<span class="muted">No direct collaborators.</span>'
    return f'''<div class="relation-map"><div class="rel-node"><small>THIS MODULE</small><strong>{html.escape(this)}</strong></div><div class="rel-arrow" aria-hidden="true">→</div><div class="rel-targets">{body}</div></div><details class="raw-mermaid"><summary>Mermaid source</summary><pre><code>{html.escape(source)}</code></pre></details>'''


def render_markdown(note: dict[str, str]) -> tuple[str, list[tuple[str, str, str]]]:
    body = note["body"].lstrip("\n")
    body = re.sub(r"^# `.*?`\n+", "", body, count=1, flags=re.S)

    def wikilink(match: re.Match[str]) -> str:
        target = match.group(1).split("|", 1)[0].strip()
        if target == "Index":
            return "[Index](index.html)"
        if target in notes:
            return f"[{target}]({target}.html)"
        return match.group(0)

    body = re.sub(r"\[\[([^\]]+)\]\]", wikilink, body)
    converter = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"])
    rendered = converter.convert(body)
    rendered = re.sub(
        r'<pre><code class="language-mermaid">(.*?)</code></pre>',
        lambda m: relation_map(html.unescape(m.group(1))),
        rendered,
        flags=re.S,
    )
    rendered = link_module_paths(rendered)
    rendered = rendered.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    def callout_repl(match: re.Match[str]) -> str:
        kind = match.group(1).lower()
        text = html.unescape(match.group(2)).strip()
        title, _, body = text.partition("\n")
        title = title.strip() or kind.title()
        body = body.strip()
        return f'<blockquote class="callout {kind}"><p class="callout-title">{html.escape(title)}</p>{body}</blockquote>'

    rendered = re.sub(
        r"<blockquote>\s*<p>\[!(\w+)\](.*?)</p>\s*</blockquote>",
        callout_repl,
        rendered,
        flags=re.S,
    )
    toc = []
    for match in re.finditer(r'<(h[23]) id="([^"]+)">(.*?)</\1>', rendered):
        label = re.sub(r"<[^>]+>", "", match.group(3))
        toc.append((match.group(1), match.group(2), label))
    return rendered, toc


def toc_html(toc: list[tuple[str, str, str]]) -> str:
    if not toc:
        return ""
    links = "".join(
        f'<a class="toc-{tag}" href="#{anchor}">{html.escape(label)}</a>'
        for tag, anchor, label in toc
    )
    return f'<aside class="toc"><p class="toc-label">On this page</p><nav aria-label="Table of contents">{links}</nav></aside>'


def shell(title: str, current: str, content: str, toc: list[tuple[str, str, str]] | None = None) -> str:
    toc_markup = toc_html(toc or [])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — Freehand Digitize source notes</title>
<meta name="description" content="Source walkthrough for {html.escape(title)} in Freehand Digitize.">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<div class="site">
{sidebar(current)}
<main class="main" id="content">
{content}
<footer class="footer"><p>Freehand Digitize source notes · v2.2.0 (unreleased) · Generated from the Markdown notes on 2026-12-01.</p><p><a href="index.html">All modules</a> · <a href="../index.html">Developer guide</a> · <a href="Index.md">Markdown source</a></p></footer>
</main>
</div>
</body>
</html>
'''


def inline(text: str) -> str:
    text = html.escape(text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


for position, note_id in enumerate(order):
    note = notes[note_id]
    rendered, toc = render_markdown(note)
    header = f'''<header class="page-head">
<div class="crumbs"><a href="index.html">Source notes</a><span>/</span><span>{html.escape(note["path"])}</span></div>
<p class="eyebrow">{html.escape(note["layer"])}</p>
<h1>{html.escape(note["path"])}</h1>
<p class="lede">{inline(note["abstract"])}</p>
<div class="badges"><span class="badge">{html.escape(note["layer"])}</span><span class="badge">v{html.escape(note["version"])}</span><span class="badge">source {html.escape(note["sha"][:10])}</span></div>
</header>'''
    previous = order[position - 1] if position > 0 else None
    following = order[position + 1] if position + 1 < len(order) else None
    nav = '<nav class="prevnext" aria-label="Module navigation">'
    nav += f'<a href="{previous}.html"><small>Previous</small><span>← {html.escape(notes[previous]["path"])}</span></a>' if previous else '<span></span>'
    nav += f'<a class="next" href="{following}.html"><small>Next</small><span>{html.escape(notes[following]["path"])} →</span></a>' if following else '<span></span>'
    nav += "</nav>"
    content = f'{header}<div class="page-grid"><article class="content">{rendered}</article>{toc_html(toc)}</div>{nav}'
    (OUT / f"{note_id}.html").write_text(shell(note["path"], note_id, content, toc), encoding="utf-8")


def module_card(note_id: str) -> str:
    note = notes[note_id]
    return f'''<a class="module-card" href="{note_id}.html">
<span class="card-path">{html.escape(note["path"])}</span>
<strong>{html.escape(note["title"])}</strong>
<span class="card-summary">{inline(note["abstract"])}</span>
<span class="card-meta">{html.escape(note["layer"])} · {html.escape(note["sha"][:10])}</span>
</a>'''


sections = ""
for layer, ids in groups:
    sections += f'<section><div class="section-head"><h2>{layer}</h2><span>{len(ids)} notes</span></div><div class="cards">'
    sections += "".join(module_card(i) for i in ids)
    sections += "</div></section>"

index_content = f'''<header class="page-head index-head">
<div class="crumbs"><a href="../index.html">Developer guide</a><span>/</span><span>Source notes</span></div>
<p class="eyebrow">Code walkthrough</p>
<h1>Freehand Digitize<br>source notes</h1>
<p class="lede">One page per Python module: why it exists, how it collaborates, its real
signatures, contracts, edge cases and tests. The Markdown notes remain the source;
this HTML is the offline reading view.</p>
<div class="badges"><span class="badge">27 modules</span><span class="badge">6 Core</span><span class="badge">19 GUI</span><span class="badge">2 Plugin</span></div>
</header>
<div class="start-grid">
<div class="start-card"><small>START HERE</small><h3>Create a feature</h3><p><a href="root.html">root</a> → <a href="freehand_plugin.html">freehand_plugin</a> → <a href="gui_freehand_tool.html">freehand_tool</a> → <a href="gui_feature_creator.html">feature_creator</a></p></div>
<div class="start-card"><small>SMALLEST EDITOR</small><h3>Clip</h3><p><a href="gui_difference_pick_tool.html">pick_tool</a> → <a href="gui_difference_dialog.html">dialog</a> → <a href="gui_clip_creator.html">clip_creator</a></p></div>
<div class="start-card"><small>BOUNDARY</small><h3>Core vs GUI</h3><p><a href="core_package.html">core</a> → <a href="core_stroke.html">stroke</a> → <a href="gui_freehand_tool.html">freehand_tool</a></p></div>
</div>
{sections}
<div class="index-note"><strong>Open in Obsidian</strong> Open this folder as a vault and enable Mermaid to read the Markdown source notes. The HTML pages are self-contained and work offline.</div>'''
(OUT / "index.html").write_text(shell("Source notes", "", index_content, None), encoding="utf-8")
print(f"built {len(notes)} module pages + index")
