# Travel map

An interactive world map of every place the photo catalog has GPS for, drawn as curved arrows from stop to stop in time order.

- `index.html` is the public version. The journey data is inside the file. The map layers are loaded from `data/` as you zoom in (same site, nothing from outside). Positions are rounded to about 11 km.
- `data/` holds the map layers: countries (50 m and 10 m detail), state and province borders, lakes, and places. They are made by `make_geo.py` from Natural Earth (public domain).
- `index.local.html` is the same page with exact positions. Keep it private.
- `build.py` rebuilds both files from the catalog (`../catalog/catalog.db`, opened read-only).
- `template.html` is the page itself. `build.py` fills in the map and the data.

## Rebuild

    cd "/Users/tomster/AI/09. Fotky/travel-map" && python3 build.py

The page loads its map layers with fetch(), so it must be served over http (GitHub Pages or a local server), not opened as a file. Preview: `python3 -m http.server 8794 --bind 127.0.0.1` in this folder, then open http://127.0.0.1:8794/index.html

## Use

- Drag the two handles of the slider to choose a time range, or click a year in the side panel (the ‹ button hides the panel for more room).
- Play (or press Space) animates the journeys. Old legs fade while it plays.
- The + / − / ⌂ buttons in the top bar zoom in, zoom out and reset the view (keys: + − 0).
- Mouse wheel zooms, drag pans, double-click zooms in. Hover a dot for country, dates and photo count.
- "Hide short legs" removes trips under 150 km, which clears the clutter around home.
- The projection menu switches between Natural Earth (default, balanced), Equal Earth (true areas) and Mercator (the familiar web-map shape).

## Source of the data

See `METHOD.md`.

## Map detail

Zoom in and the map sharpens in steps: country outlines at 50 m, then 10 m detail; state and province borders from about 2x; cities and country names from about 1.6x. Lakes are drawn as water.
