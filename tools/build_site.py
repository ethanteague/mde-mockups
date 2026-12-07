"""Build the GitHub Pages site from the mockup folder.

Usage: python3 tools/build_site.py [src] [out]
The defaults are `pages` and `_site`.

The script copies every file from src to out. It adds a robots noindex meta
tag to each HTML page that has no robots tag. It writes out/index.html with a
link to each page, grouped by folder, unless src already has an index.html.
"""
import html
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else 'pages')
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else '_site')
ROBOTS = '<meta name="robots" content="noindex, nofollow">'
FLAGS = re.I | re.S
COMMENT = re.compile(r'<!--.*?-->', re.S)
ROBOTS_TAG = re.compile(r'<meta\b[^>]*\bname\s*=\s*["\']?robots\b', FLAGS)
HEAD_TAG = re.compile(r'<head(?:\s[^>]*)?>', FLAGS)
HTML_TAG = re.compile(r'<html(?:\s[^>]*)?>', FLAGS)
DOCTYPE = re.compile(r'<!doctype[^>]*>', FLAGS)
TITLE = re.compile(r'<title[^>]*>(.*?)</title>', FLAGS)


def first_match(pattern, text):
    """Return the first match that isn't inside an HTML comment."""
    comments = [m.span() for m in COMMENT.finditer(text)]
    for m in pattern.finditer(text):
        if not any(a <= m.start() < b for a, b in comments):
            return m
    return None


def add_robots(text):
    if first_match(ROBOTS_TAG, text):
        return text
    for pattern in (HEAD_TAG, HTML_TAG, DOCTYPE):
        m = first_match(pattern, text)
        if m:
            return text[:m.end()] + '\n' + ROBOTS + text[m.end():]
    return ROBOTS + '\n' + text


def page_title(text, path):
    m = first_match(TITLE, text)
    title = ' '.join(html.unescape(m.group(1)).split()) if m else ''
    return title or path.stem


def folder_label(folder):
    if folder == '.':
        return 'Other pages'
    return ' / '.join(part.replace('-', ' ').replace('_', ' ').title()
                      for part in Path(folder).parts)


def index_page(pages):
    groups = {}
    for rel, title in pages:
        groups.setdefault(rel.parent.as_posix(), []).append((rel, title))
    body = []
    for folder in sorted(groups, key=lambda f: (f == '.', f)):
        body.append(f'<h2>{html.escape(folder_label(folder))}</h2>\n<ul>')
        for rel, title in groups[folder]:
            href = quote(rel.as_posix())
            body.append(f'<li><a href="{href}">{html.escape(title)}</a></li>')
        body.append('</ul>')
    if not pages:
        body.append('<p>No mockups yet.</p>')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{ROBOTS}
<title>MDE page mockups</title>
<style>
:root {{ color-scheme: light; }}
body {{ margin: 0 auto; max-width: 48rem; padding: 2rem 1rem; background: #fff; color: #1b1b1b;
  font: 1.0625rem/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
h1 {{ margin: 0 0 .5rem; font-size: 1.75rem; }}
h2 {{ margin: 2rem 0 .5rem; font-size: 1.25rem; }}
.note {{ margin: 0; padding: .75rem 1rem; background: #fff3cd; border-left: 4px solid #e5a000; }}
ul {{ padding-left: 1.25rem; }}
li {{ margin: .25rem 0; }}
a {{ color: #005ea2; }}
</style>
</head>
<body>
<main>
<h1>MDE page mockups</h1>
<p class="note">Draft mockups for review. These aren't official Maryland pages.</p>
{chr(10).join(body)}
</main>
</body>
</html>
'''


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    if SRC.is_dir():
        shutil.copytree(SRC, OUT)
    else:
        OUT.mkdir(parents=True)
    pages = []
    for path in sorted(OUT.rglob('*')):
        if not path.is_file() or path.suffix.lower() not in ('.html', '.htm'):
            continue
        rel = path.relative_to(OUT)
        if any(part.startswith('.') for part in rel.parts):
            continue
        text = path.read_text(encoding='utf-8', errors='surrogateescape')
        new = add_robots(text)
        if new != text:
            path.write_text(new, encoding='utf-8', errors='surrogateescape')
        if rel.as_posix() != 'index.html':
            pages.append((rel, page_title(new, path)))
    if not (OUT / 'index.html').exists():
        (OUT / 'index.html').write_text(index_page(pages), encoding='utf-8')
    print(f'Built {OUT} with {len(pages)} pages.')


if __name__ == '__main__':
    main()
