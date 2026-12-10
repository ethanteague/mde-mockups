# Oil Control program mockups

Seven static HTML mockups of the Maryland Department of the Environment (MDE) Oil Control program pages, built on the Maryland Drupal theme. They are exploratory mockups for SME review, not final designs.

## Hosting
- Open `index.html` (the program's main page). Every page links to the others with relative links, so the files only need to sit in one folder.
- On GitHub, serve them with **GitHub Pages**. Links to the files on `github.com` or `raw.githubusercontent.com` show the HTML as text instead of a page.
- Each file is self-contained (theme CSS, icons and images are inlined, about 1 MB each). The only outside loads are Google Fonts and the links to live pages on mde.maryland.gov.

## Pages
| File | Page |
| --- | --- |
| `index.html` | The Oil Control Program |
| `underground-storage-tanks.html` | Underground Storage Tanks |
| `ust-certification-programs.html` | Underground Storage Tank Certification Programs |
| `aboveground-storage-tanks-and-permits.html` | Aboveground Storage Tanks and Permits |
| `residential-heating-oil.html` | Residential Heating Oil |
| `oil-transportation-licenses-and-permits.html` | Oil Transportation Licenses and Permits |
| `joint-base-andrews-jet-fuel-release.html` | Joint Base Andrews Jet Fuel Release |

## Review layer
The banner at the top, the yellow Q tags and question callouts, the citation markers and the "Show sources" drawer are review aids. Each carries `data-mockup="extra"`, so they can be stripped before the content goes into Drupal. Highlighted text is a proposed addition and struck-through text is a proposed removal; both are marked with the classes `mockup-added` and `mockup-removed`.
