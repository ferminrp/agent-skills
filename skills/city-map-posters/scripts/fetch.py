"""Download OSM layers for each city into DATA/<key>.pkl.

Order of sources:
  1. Overpass API through osmnx (default).
  2. Fallback: a Geofabrik .osm.pbf extract, clipped per city with osmium-tool.
     python fetch.py --pbf path/to/country-latest.osm.pbf  [keys...]
     python fetch.py --geofabrik south-america/argentina      [keys...]   (downloads it)
"""
import sys, os, pickle, subprocess, argparse, urllib.request
import osmnx as ox
from cities import CITIES
from common import DATA, PBF, WORKDIR, bbox_for

ox.settings.use_cache = True
ox.settings.cache_folder = os.path.join(WORKDIR, "osm-http-cache")
ox.settings.requests_timeout = 600
ox.settings.max_query_area_size = 50e9

LAYERS = {
 "roads": {"highway": True},
 "buildings": {"building": True},
 "green": {"leisure": ["park","garden","pitch","golf_course","nature_reserve","playground","recreation_ground"],
           "landuse": ["grass","forest","recreation_ground","cemetery","meadow","village_green","orchard","vineyard","allotments"],
           "natural": ["wood","scrub","grassland","heath","beach","sand","bare_rock","scree","water","coastline","shingle"]},
 "water": {"water": True, "waterway": True},
 "rail": {"railway": ["rail","light_rail","tram","narrow_gauge"]},
}
KEEP = ("geometry","highway","building","leisure","landuse","natural","water","waterway","railway","tunnel","bridge","layer","area","service")

def load(key, pbf=None):
    c = CITIES[key]; bb = bbox_for(c); d = {"bbox": bb}
    xml = None
    if pbf:
        xb = bbox_for(c, pad=1.4)
        small = os.path.join(DATA, f"{key}.osm.pbf"); xml = os.path.join(DATA, f"{key}.osm")
        subprocess.run(["osmium","extract","-O","--strategy","smart","-b",",".join(map(str,xb)),pbf,"-o",small], check=True)
        subprocess.run(["osmium","cat","-O",small,"-o",xml], check=True)
    for name, tags in LAYERS.items():
        try:
            g = ox.features_from_xml(xml, tags=tags) if xml else ox.features_from_bbox(bb, tags)
            d[name] = g[[c_ for c_ in g.columns if c_ in KEEP]].reset_index()
        except Exception as e:
            if not xml and "No matching features" not in repr(e): raise
            d[name] = None
        print(key, name, None if d[name] is None else len(d[name]), flush=True)
    return d

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("keys", nargs="*")
    ap.add_argument("--pbf"); ap.add_argument("--geofabrik", help="e.g. south-america/argentina")
    ap.add_argument("--force", action="store_true"); a = ap.parse_args()
    pbf = a.pbf
    if a.geofabrik and not pbf:
        pbf = os.path.join(PBF, a.geofabrik.replace("/","_")+"-latest.osm.pbf")
        if not os.path.exists(pbf):
            url = f"https://download.geofabrik.de/{a.geofabrik}-latest.osm.pbf"; print("downloading", url)
            urllib.request.urlretrieve(url, pbf)
    for key in (a.keys or CITIES):
        out = os.path.join(DATA, f"{key}.pkl")
        if os.path.exists(out) and not a.force: print("skip", key); continue
        try:
            d = load(key, pbf)
        except Exception as e:
            print(f"{key}: Overpass failed ({repr(e)[:120]}). Re-run with --pbf or --geofabrik.", file=sys.stderr); continue
        pickle.dump(d, open(out, "wb"))
