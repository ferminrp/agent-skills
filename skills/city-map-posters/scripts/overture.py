"""Building footprints from Overture Maps (OSM + Google/Microsoft ML buildings), anonymous S3 read.
Use it when OSM buildings are sparse (most of Latin America). Writes DATA/<key>_overture_bld.pkl,
which render.py prefers over the OSM building layer when present."""
import sys, os, geopandas as gpd, shapely
import pyarrow.dataset as ds, pyarrow.fs as pfs, pyarrow.compute as pc
from cities import CITIES
from common import DATA, bbox_for
fs = pfs.S3FileSystem(anonymous=True, region="us-west-2")
rel = os.environ.get("OVERTURE_RELEASE") or sorted(
    i.path.split("/")[-1] for i in fs.get_file_info(pfs.FileSelector("overturemaps-us-west-2/release/")) if i.type == pfs.FileType.Directory)[-1]
print("Overture release", rel)
dset = ds.dataset(f"overturemaps-us-west-2/release/{rel}/theme=buildings/type=building/", filesystem=fs, format="parquet")
for key in (sys.argv[1:] or CITIES):
    x0,y0,x1,y1 = bbox_for(CITIES[key])
    f = (pc.field("bbox","xmin") > x0) & (pc.field("bbox","xmax") < x1) & (pc.field("bbox","ymin") > y0) & (pc.field("bbox","ymax") < y1)
    t = dset.to_table(columns=["geometry"], filter=f)
    g = gpd.GeoDataFrame(geometry=shapely.from_wkb(t.column("geometry").to_numpy(zero_copy_only=False)), crs=4326)
    g.to_pickle(os.path.join(DATA, f"{key}_overture_bld.pkl")); print(key, len(g), flush=True)
