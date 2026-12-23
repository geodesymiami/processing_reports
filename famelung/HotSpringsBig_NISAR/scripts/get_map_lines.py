#!/usr/bin/env python3
"""Interstates and major rivers around the Hot Springs area from OpenStreetMap (data/map_lines.json)."""
import argparse, json, re, urllib.parse, urllib.request
from pathlib import Path
from shapely.geometry import LineString
from shapely.ops import linemerge
OUT = Path(__file__).resolve().parents[1] / "data/map_lines.json"
BOX = "35.5,-83.5,36.28,-82.3"
RIVERS = ("French Broad River", "Pigeon River", "Nolichucky River")
# the Pigeon River has no name in OpenStreetMap above Walters Dam
PIGEON_BOX = "35.53,-83.08,35.72,-82.84"
QUERY = f'[out:json][timeout:80];(way[highway=motorway][ref~"^I "]({BOX});way[waterway=river][name~"^({"|".join(RIVERS)})$"]({BOX});way[waterway=river][!name]({PIGEON_BOX}););out tags geom;'

def main():
    argparse.ArgumentParser(description=__doc__, epilog="Examples:\n  get_map_lines.py", formatter_class=argparse.RawDescriptionHelpFormatter).parse_args()
    request = urllib.request.Request("https://overpass-api.de/api/interpreter", urllib.parse.urlencode({"data": QUERY}).encode(), {"User-Agent": "curl"})
    ways = json.load(urllib.request.urlopen(request, timeout=90))["elements"]
    groups = {}
    for w in ways:
        tags = w["tags"]; name = tags.get("name", "Pigeon River") if "waterway" in tags else re.match(r"I \d+", tags["ref"])[0].replace(" ", "-")
        groups.setdefault(name, []).append(LineString([(p["lon"], p["lat"]) for p in w["geometry"]]))
    lines = {}
    for name, parts in sorted(groups.items()):
        merged = linemerge(parts) if len(parts) > 1 else parts[0]
        lines[name] = [[[round(x, 4), round(y, 4)] for x, y in g.simplify(.0008).coords] for g in getattr(merged, "geoms", [merged])]
        print(name, len(lines[name]), sum(map(len, lines[name])))
    OUT.write_text(json.dumps(lines, separators=(",", ":")))

if __name__ == "__main__":
    main()
