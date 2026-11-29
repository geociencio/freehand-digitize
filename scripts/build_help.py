#!/usr/bin/env python3
"""Build the offline user guide from the Markdown source."""

from __future__ import annotations

import argparse
import posixpath
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "user" / "USER_GUIDE.md"
TARGET = ROOT / "help" / "index-en.html"
GITHUB = "https://github.com/geociencio/freehand-digitize/blob/main/docs/user/"
LINK_RE = re.compile(r"\]\((?!https?://|#|mailto:)([^)]+)\)")
CSS = """
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
       max-width: 860px; margin: 2rem auto; padding: 0 1.2rem; line-height: 1.55;
       color: #202124; }
h1, h2, h3 { color: #1f4e79; }
code { background: #f1f3f4; padding: .1rem .25rem; border-radius: 3px; }
pre { background: #f6f8fa; padding: 1rem; overflow-x: auto; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #dadce0; padding: .35rem .5rem; text-align: left; }
blockquote { border-left: 4px solid #1f4e79; margin-left: 0; padding-left: 1rem;
             color: #555; }
.note { background: #eef4fb; border: 1px solid #c7d8ec; padding: .75rem 1rem; }
"""


def absolute_links(text: str) -> str:
    """Rewrite relative Markdown links to the GitHub guide location."""

    def replace(match: re.Match[str]) -> str:
        target = match.group(1)
        path = posixpath.normpath(posixpath.join("docs/user", target))
        return f"]({GITHUB}{path.removeprefix('docs/user/')})"

    return LINK_RE.sub(replace, text)


def render() -> str:
    """Return the complete offline HTML document."""
    body = markdown.markdown(
        absolute_links(SOURCE.read_text(encoding="utf-8")),
        extensions=["tables", "fenced_code", "toc"],
    )
    # The offline page lives one level below the plugin root.
    body = body.replace('src="../../icons/', 'src="../icons/')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Freehand Digitize — User Guide</title>
<style>{CSS}</style>
</head>
<body>
<div class="note">Offline help generated from the Freehand Digitize user guide.
The online version is at <a href="{GITHUB}USER_GUIDE.md">GitHub</a>.</div>
{body}
</body>
</html>
"""


def main() -> int:
    """Write or check the offline guide."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the file is stale")
    args = parser.parse_args()
    content = render()
    if args.check:
        if not TARGET.is_file() or TARGET.read_text(encoding="utf-8") != content:
            print(f"❌ Offline help is stale: {TARGET}")
            return 1
        print(f"✅ Offline help is current: {TARGET}")
        return 0
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(content, encoding="utf-8")
    print(f"✅ Wrote {TARGET}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
