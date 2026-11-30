"""Shared paths and bbox helpers. All paths live under WORKDIR (env CITY_POSTERS_WORKDIR, default ./city-posters-work)."""
import math, os
from cities import MAP_W, MAP_H

WORKDIR = os.path.abspath(os.environ.get("CITY_POSTERS_WORKDIR", "./city-posters-work"))
DATA = os.path.join(WORKDIR, "data")          # per-city OSM/Overture pickles
OUT = os.path.join(WORKDIR, "out")            # final posters + contact sheet
MAPS = os.path.join(WORKDIR, "maps")          # bare map renders (no frame)
FONTS = os.path.join(WORKDIR, "fonts")        # Barlow TTFs (see install step)
DEM = os.path.join(WORKDIR, "dem-tiles")      # Terrarium elevation tile cache
PBF = os.path.join(WORKDIR, "pbf")            # Geofabrik extracts (fallback)
for d in (DATA, OUT, MAPS, FONTS, DEM, PBF): os.makedirs(d, exist_ok=True)

def bbox_for(c, pad=1.08):
    """(west, south, east, north) covering the map window of width c['w'] km, padded."""
    wm = c["w"]*1000*pad; hm = wm*MAP_H/MAP_W
    dlat = hm/2/111320; dlon = wm/2/(111320*math.cos(math.radians(c["lat"])))
    return (c["lon"]-dlon, c["lat"]-dlat, c["lon"]+dlon, c["lat"]+dlat)
