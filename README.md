# MDE page mockups

Draft HTML mockups of MDE pages for site reviewers. GitHub Pages serves them at https://ethanteague.github.io/mde-mockups/.

WARNING: The site and this repo are public. Anyone with a link can open a page. Add only pages that are OK for anyone to see.

## Add a mockup

1. Put the HTML file in `pages/<program>/`, for example `pages/oil-control/oil-control-1.html`.
2. Use lowercase file names with hyphens and no spaces.
3. Link mockups to each other with relative paths, for example `oil-control-2.html`.
4. Commit and push to `main`.
5. Wait about a minute. The page is at `https://ethanteague.github.io/mde-mockups/<program>/<file>.html`.

The home page lists each mockup by folder. The link text is the page `<title>`.

The build adds a robots `noindex` tag to each HTML page. It asks search engines not to list the pages. It doesn't cover PDFs or other files.

To push, ask Ethan Teague to add you as a collaborator.

## Preview on your computer

```
python3 tools/build_site.py
python3 -m http.server 8000 -d _site
```

Then open http://localhost:8000/.
