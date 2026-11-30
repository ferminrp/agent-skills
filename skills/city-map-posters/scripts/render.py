import sys, os, math, pickle
import numpy as np, geopandas as gpd, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import box, Point, LineString, MultiLineString
from shapely.ops import unary_union, polygonize, linemerge
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from cities import CITIES, MAP_W, MAP_H
from common import DATA, OUT, MAPS, FONTS

# Palette from @juliusgehrig's "Island Map Palette" (GTA 6 map colors)
DEEP, OPEN, LAGOON, SHOAL = "#3399B8", "#48ACCC", "#58B9D9", "#6FC3DC"
LAND, STREET, HIGHWAY, ROOF, ROOF2 = "#B8C0C8", "#D3D5D9", "#D5D2C0", "#A4B6C9", "#8AA0B7"
SAND, GREEN = "#DBCFAA", "#85B6A0"
CARD_BG, INK, INK2 = "#E6E9EC", "#1E2A35", "#5D6B78"
F = FONTS + "/"

def hex2rgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)], float)

BEIGE = {"motorway":34,"trunk":30,"primary":26,"motorway_link":14,"trunk_link":14,"primary_link":14}
GREY = {"secondary":21,"secondary_link":12,"tertiary":17,"tertiary_link":10,"residential":13,"unclassified":13,
        "living_street":11,"road":11,"service":6,"pedestrian":9,"footway":3,"path":2.5,"cycleway":3,"steps":3,"track":3,"bridleway":2.5}
SANDY = {"beach","sand","bare_rock","scree","shingle"}

def col(g, c):
    return g[c] if (g is not None and c in g.columns) else pd.Series([None]*(0 if g is None else len(g)), index=None if g is None else g.index)

def render_map(key, wscale=1.35):
    c = CITIES[key]; d = pickle.load(open(os.path.join(DATA, f"{key}.pkl"),"rb"))
    layers = {k:v for k,v in d.items() if k!="bbox" and v is not None and len(v)}
    crs = gpd.GeoSeries([Point(c["lon"],c["lat"])], crs=4326).estimate_utm_crs()
    for k in layers: layers[k] = layers[k].set_crs(4326, allow_override=True).to_crs(crs)
    cx, cy = gpd.GeoSeries([Point(c["lon"],c["lat"])], crs=4326).to_crs(crs).iloc[0].coords[0]
    wm = c["w"]*1000; hm = wm*MAP_H/MAP_W
    ext = box(cx-wm/2, cy-hm/2, cx+wm/2, cy+hm/2)
    pad = ext.buffer(wm*0.15, join_style=2)
    pxpm = MAP_W/wm
    zoom = (pxpm/0.62)**-0.25   # thicken lines a bit for wide maps (reference is exaggerated)
    lw = lambda m: m*pxpm*0.72*wscale*zoom

    # ---------- water polygons ----------
    polys = []
    for name in ("water","green"):
        g = layers.get(name)
        if g is None: continue
        isw = (col(g,"natural")=="water") | col(g,"water").notna() | (col(g,"waterway").isin(["riverbank","dock"]))
        gg = g[isw & g.geom_type.isin(["Polygon","MultiPolygon"])]
        polys += list(gg.geometry.buffer(0))
    # sea from coastline
    coast = []
    for name in ("green","water"):
        g = layers.get(name)
        if g is None: continue
        cc = g[(col(g,"natural")=="coastline") & g.geom_type.isin(["LineString","MultiLineString"])]
        coast += list(cc.geometry)
    if coast:
        lines = unary_union(coast).intersection(pad)
        pieces = list(polygonize(unary_union([pad.boundary, lines])))
        roads = layers.get("roads"); bld = layers.get("buildings")
        rl = roads[roads.geom_type.isin(["LineString","MultiLineString"]) & (col(roads,"bridge")!="yes")] if roads is not None else None
        for p in pieces:
            score = 0
            if rl is not None: score += rl.geometry.intersection(p).length.sum()
            if bld is not None: score += 50*bld.geometry.representative_point().within(p).sum()
            if score/ max(p.area,1) < 1e-4: polys.append(p)
            if os.environ.get("DEBUG"): print("  coast piece area %.0f score %.0f -> %s" % (p.area, score, "sea" if score/max(p.area,1)<1e-4 else "land"))
    water = unary_union(polys).intersection(pad) if polys else None

    fig = plt.figure(figsize=(MAP_W/100, MAP_H/100), dpi=100)
    ax = fig.add_axes([0,0,1,1]); ax.set_axis_off()
    x0,y0,x1,y1 = ext.bounds
    ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_aspect("equal")

    # ---------- water gradient raster ----------
    if water is not None and not water.is_empty:
        R = 4; W, H = MAP_W//R, MAP_H//R
        mf = plt.figure(figsize=(W/100,H/100), dpi=100); max_ = mf.add_axes([0,0,1,1]); max_.set_axis_off()
        max_.set_xlim(x0,x1); max_.set_ylim(y0,y1); max_.set_facecolor("white")
        gpd.GeoSeries([water]).plot(ax=max_, color="black", linewidth=0)
        mf.canvas.draw(); arr = np.asarray(mf.canvas.buffer_rgba())[:,:,0]; plt.close(mf)
        wmask = arr < 128
        # pad so map edges are not treated as shore
        P = 200; wp = np.pad(wmask, P, mode="edge")
        dist = ndimage.distance_transform_edt(wp)[P:-P,P:-P] * R / pxpm  # metres
        stops = [(0,SHOAL),(35,SHOAL),(80,LAGOON),(200,LAGOON),(450,OPEN),(1100,DEEP)]
        ds = np.array([s[0] for s in stops], float); cs = np.array([hex2rgb(s[1]) for s in stops])
        rgb = np.stack([np.interp(dist, ds, cs[:,i]) for i in range(3)], -1)
        rgb = ndimage.gaussian_filter(rgb, sigma=(1.2,1.2,0))
        img = Image.fromarray(rgb.clip(0,255).astype(np.uint8)).resize((MAP_W,MAP_H), Image.BICUBIC)
        ax.imshow(np.asarray(img), extent=(x0,x1,y0,y1), zorder=0, interpolation="bilinear")
        land = ext.difference(water)
    else:
        land = ext
    gpd.GeoSeries([land]).plot(ax=ax, color=LAND, linewidth=0, zorder=1)

    # ---------- green / sand ----------
    g = layers.get("green")
    if g is not None:
        gp = g[g.geom_type.isin(["Polygon","MultiPolygon"])]
        nat = col(gp,"natural")
        isw = (nat=="water") | col(gp,"water").notna()
        sandy = gp[nat.isin(SANDY)]
        greens = gp[~isw & ~nat.isin(SANDY) & (nat!="coastline")]
        if len(greens): greens.plot(ax=ax, color=GREEN, linewidth=0, zorder=2)
        if len(sandy): sandy.plot(ax=ax, color=SAND, linewidth=0, zorder=2.1)
    # waterway lines
    g = layers.get("water")
    if g is not None:
        wl = g[g.geom_type.isin(["LineString","MultiLineString"])]
        for t, m in (("river",22),("canal",12),("stream",5)):
            s = wl[col(wl,"waterway")==t]
            s = s[col(s,"tunnel").isna() | (col(s,"tunnel")=="no")]
            if len(s): s.plot(ax=ax, color=LAGOON, linewidth=lw(m), zorder=2.5, capstyle="round")
    # ---------- terrain (only for mountain towns that are otherwise empty) ----------
    if c.get("terrain"):
        from terrain import dem_grid, hillshade
        R2 = 2; TW, TH = MAP_W//R2, MAP_H//R2
        E = dem_grid(ext.bounds, crs, TW, TH)
        E = ndimage.gaussian_filter(E, c.get("dem_sigma", 10))
        hs = hillshade(E, R2/pxpm)
        flat = hillshade(np.zeros((3,3)), 1)[1,1]
        dlt = hs - flat
        ov_ = np.zeros((TH, TW, 4))
        dark = hex2rgb("#5F7890")/255; light = np.array([1,1,1.0])
        ov_[...,:3] = np.where(dlt[...,None] < 0, dark, light)
        ov_[...,3] = np.clip(np.abs(dlt)*c.get("terrain_k",0.5), 0, 0.28)
        ax.imshow(ov_, extent=(x0,x1,y0,y1), zorder=2.8, interpolation="bilinear")
        XX = np.linspace(x0,x1,TW); YY = np.linspace(y1,y0,TH)
        step = c.get("contour", 50)
        lv = np.arange(np.floor(E.min()/step)*step, E.max()+step, step)
        ax.contour(XX, YY, E, levels=lv, colors=[STREET], linewidths=0.9, alpha=0.55, zorder=2.85)
    # ---------- buildings ----------
    b = layers.get("buildings")
    ov = os.path.join(DATA, f"{key}_overture_bld.pkl")
    if os.path.exists(ov):
        b = pd.read_pickle(ov).to_crs(crs)  # Overture = OSM buildings + Google/Microsoft ML footprints
    if b is not None:
        b = b[b.geom_type.isin(["Polygon","MultiPolygon"])]
        big = b.geometry.area > 1600
        b[~big].plot(ax=ax, color=ROOF, linewidth=0, zorder=3)
        b[big].plot(ax=ax, color=ROOF2, linewidth=0, zorder=3.1)
    # ---------- rail ----------
    r = layers.get("rail")
    if r is not None:
        r = r[r.geom_type.isin(["LineString","MultiLineString"]) & (col(r,"tunnel")!="yes")]
        if len(r): r.plot(ax=ax, color=ROOF2, linewidth=lw(4), zorder=3.5)
    # ---------- roads ----------
    rd = layers.get("roads")
    if rd is not None:
        hw = col(rd,"highway")
        area_roads = rd[rd.geom_type.isin(["Polygon","MultiPolygon"]) & hw.isin(["pedestrian","footway","service","living_street"])]
        if len(area_roads): area_roads.plot(ax=ax, color=STREET, linewidth=0, zorder=3.6)
        ln = rd[rd.geom_type.isin(["LineString","MultiLineString"]) & ~col(rd,"tunnel").isin(["yes","building_passage"])]
        z = 4
        for table, color in ((GREY,STREET),(BEIGE,HIGHWAY)):
            for t, m in sorted(table.items(), key=lambda kv: kv[1]):
                s = ln[col(ln,"highway")==t]
                if len(s):
                    s.plot(ax=ax, color=color, linewidth=lw(m), zorder=z, capstyle="round", joinstyle="round"); z += 0.01
    fig.canvas.draw()
    im = Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB")
    plt.close(fig)
    return im

def dms(v, pos, neg):
    h = pos if v>=0 else neg; v = abs(v)
    dd = int(v); mm = int((v-dd)*60); ss = round(((v-dd)*60-mm)*60)
    if ss==60: ss=0; mm+=1
    return f"{dd}°{mm:02d}'{ss:02d}\" {h}"

def poster(key):
    c = CITIES[key]
    m = render_map(key)
    m.save(os.path.join(MAPS, f"{key}_map.png"))
    PW, PH, M = 3600, 4800, 200
    P = Image.new("RGB", (PW,PH), CARD_BG)
    mask = Image.new("L", m.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0,0,m.size[0]-1,m.size[1]-1], radius=36, fill=255)
    P.paste(m, (M,M), mask)
    d = ImageDraw.Draw(P)
    # title, auto-fit
    size = 300
    while True:
        ft = ImageFont.truetype(F+"BarlowCondensed-Bold.ttf", size)
        if d.textlength(c["title"], font=ft) <= PW-2*M or size < 120: break
        size -= 6
    ty = M+MAP_H+110
    d.text((M-8, ty), c["title"], font=ft, fill=INK, anchor="la")
    tb = d.textbbox((M-8,ty), c["title"], font=ft)
    fs = ImageFont.truetype(F+"Barlow-Regular.ttf", 84)
    fc = ImageFont.truetype(F+"Barlow-Medium.ttf", 84)
    sy = tb[3] + 60
    d.text((M, sy), c["sub"], font=fs, fill=INK2, anchor="la")
    coords = f'{dms(c["lat"],"N","S")}  ·  {dms(c["lon"],"E","O")}'
    d.text((PW-M, sy), coords, font=fc, fill=INK2, anchor="ra")
    # palette bar, as in the reference palette card
    cols = [DEEP,OPEN,LAGOON,SHOAL,LAND,STREET,HIGHWAY,ROOF,ROOF2,SAND,GREEN]
    by0, bh = PH-M+40, 34
    bar = Image.new("RGB", (PW-2*M, bh)); bd = ImageDraw.Draw(bar)
    segw = (PW-2*M)/len(cols)
    for i,cc in enumerate(cols): bd.rectangle([round(i*segw),0,round((i+1)*segw),bh], fill=cc)
    bm = Image.new("L", bar.size, 0); ImageDraw.Draw(bm).rounded_rectangle([0,0,bar.size[0]-1,bh-1], radius=bh//2, fill=255)
    P.paste(bar, (M, by0), bm)
    out = os.path.join(OUT, f"{key}.png")
    P.save(out, optimize=True); print("saved", out, flush=True)

if __name__ == "__main__":
    for k in (sys.argv[1:] or CITIES): poster(k)
