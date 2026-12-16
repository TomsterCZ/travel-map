#!/usr/bin/env python3
"""Turn Natural Earth GeoJSON (public domain) into compact files for the map. Run once; needs the downloaded sources in SRC."""
import json, os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
def rnd(v, nd): return round(v, nd)
def ring_flat(r, nd):
    out = []; last = None
    for x, y in r:
        p = (rnd(x, nd), rnd(y, nd))
        if p != last: out += [p[0], p[1]]; last = p
    return out
def polys(g):  # -> list of flat rings
    t = g["type"]
    P = [g["coordinates"]] if t == "Polygon" else g["coordinates"] if t == "MultiPolygon" else []
    return [r for poly in P for r in poly]
def countries(fn, nd, out):
    d = json.load(open(os.path.join(SRC, fn)))
    res = []
    for f in d["features"]:
        pr = f["properties"]
        rings = [ring_flat(r, nd) for r in polys(f["geometry"])]
        rings = [r for r in rings if len(r) >= 6]
        res.append({"id": pr.get("ADM0_A3"), "n": pr.get("NAME"), "lx": pr.get("LABEL_X"), "ly": pr.get("LABEL_Y"), "mr": pr.get("MIN_LABEL"), "r": rings})
    json.dump(res, open(os.path.join(OUT, out), "w"), separators=(",", ":")); print(out, os.path.getsize(os.path.join(OUT, out)) // 1024, "KB")
def lines(fn, nd, out):
    d = json.load(open(os.path.join(SRC, fn))); res = []
    for f in d["features"]:
        g = f["geometry"]
        if not g: continue
        L = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        for l in L:
            fl = ring_flat(l, nd)
            if len(fl) >= 4: res.append(fl)
    json.dump(res, open(os.path.join(OUT, out), "w"), separators=(",", ":")); print(out, os.path.getsize(os.path.join(OUT, out)) // 1024, "KB")
def lakes(fn, nd, out):
    d = json.load(open(os.path.join(SRC, fn))); res = []
    for f in d["features"]:
        if f["geometry"]:
            res += [r for r in (ring_flat(r, nd) for r in polys(f["geometry"])) if len(r) >= 6]
    json.dump(res, open(os.path.join(OUT, out), "w"), separators=(",", ":")); print(out, os.path.getsize(os.path.join(OUT, out)) // 1024, "KB")
def places(fn, out, minpop):
    d = json.load(open(os.path.join(SRC, fn))); res = []
    for f in d["features"]:
        p = f["properties"]; x, y = f["geometry"]["coordinates"]; pop = int(p.get("pop_max") or p.get("POP_MAX") or 0)
        if pop >= minpop: res.append([p.get("name") or p.get("NAME"), round(x, 3), round(y, 3), pop, p.get("adm0_a3") or p.get("ADM0_A3")])
    res.sort(key=lambda r: -r[3])
    json.dump(res, open(os.path.join(OUT, out), "w"), separators=(",", ":"), ensure_ascii=False); print(out, len(res), os.path.getsize(os.path.join(OUT, out)) // 1024, "KB")
if __name__ == "__main__":
    countries("ne_50m_admin_0_countries.geojson", 2, "countries-50m.json")
    countries("ne_10m_admin_0_countries.geojson", 2, "countries-10m.json")
    lines("ne_50m_admin_1_states_provinces_lines.geojson", 2, "admin1-50m.json")
    lines("ne_10m_admin_1_states_provinces_lines.geojson", 2, "admin1-10m.json")
    lakes("ne_50m_lakes.geojson", 2, "lakes-50m.json")
    places("ne_50m_populated_places_simple.geojson", "places-50m.json", 0)
    places("ne_10m_populated_places_simple.geojson", "places-10m.json", 30000)
