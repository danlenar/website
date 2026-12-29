# Lenar genealogy site

Static site (HTML, CSS, a little JavaScript; no build step). All links are relative, so the same
files work at **genealogy.lenar.com** or at **lenar.com/genealogy/**.

| Page | File |
|---|---|
| Home | `index.html` (edit the "Our story" timeline) |
| Genealogy | `genealogy/` (generated, see below) |
| Soldiers | `soldiers/`: add entries in `soldiers/collection.js`, photos in `soldiers/photos/` |
| About Me | `about.html` (placeholder text to replace) |

Shared colours, header and the lance navigation: `css/header.css` (lance art `img/lance-tip.svg`, current-page pennant `img/pennant.svg`). Page styles: `css/site.css` (dark steel with crimson and gold; parchment in light mode).
The wing emblem is `img/wing.svg`, favicon `img/favicon.svg`.

## Genealogy (family index)
The genealogy website's **Admin → Maintenance → Publish to the home website** builds the family index in public
mode (possibly-living people hidden, Admin tab removed) into `genealogy/`. It also adds the site header and the
hussar skin (`theme/hussar.css`) to the copied page, so edit `theme/hussar.css`, not `genealogy/hussar.css`.
Publish again after each tree update.

## Preview
`python3 -m http.server 8771 --bind 127.0.0.1`, then open http://127.0.0.1:8771/
(the records map tiles need http, not file://).

## Publish
Upload the whole folder to any static host. For the subdomain, point `genealogy` at the host; for
the path, put the folder at `/genealogy/` on lenar.com.
