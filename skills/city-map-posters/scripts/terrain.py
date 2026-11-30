import math, os, io, numpy as np, requests
from PIL import Image
from pyproj import Transformer
from scipy import ndimage
from common import DEM as CACHE
def tile(z,x,y):
    p = f"{CACHE}/{z}_{x}_{y}.png"
    if not os.path.exists(p):
        r = requests.get(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png", timeout=60); r.raise_for_status()
        open(p,"wb").write(r.content)
    a = np.asarray(Image.open(p).convert("RGB")).astype(float)
    return a[:,:,0]*256 + a[:,:,1] + a[:,:,2]/256 - 32768
def lonlat2px(lon, lat, z):
    n = 2**z*256
    x = (lon+180)/360*n
    y = (1-math.log(math.tan(math.radians(lat))+1/math.cos(math.radians(lat)))/math.pi)/2*n
    return x, y
def dem_grid(ext_bounds, crs, W, H, z=14):
    """Elevation sampled on a W x H grid covering projected bounds (row 0 = top)."""
    x0,y0,x1,y1 = ext_bounds
    xs = np.linspace(x0, x1, W); ys = np.linspace(y1, y0, H)
    X, Y = np.meshgrid(xs, ys)
    lon, lat = Transformer.from_crs(crs, 4326, always_xy=True).transform(X, Y)
    n = 2**z*256
    px = (lon+180)/360*n
    py = (1-np.log(np.tan(np.radians(lat))+1/np.cos(np.radians(lat)))/np.pi)/2*n
    tx0, ty0 = int(px.min()//256), int(py.min()//256); tx1, ty1 = int(px.max()//256), int(py.max()//256)
    mos = np.zeros(((ty1-ty0+1)*256, (tx1-tx0+1)*256))
    for ty in range(ty0, ty1+1):
        for tx in range(tx0, tx1+1):
            mos[(ty-ty0)*256:(ty-ty0+1)*256, (tx-tx0)*256:(tx-tx0+1)*256] = tile(z,tx,ty)
    return ndimage.map_coordinates(mos, [py-ty0*256, px-tx0*256], order=1)
def hillshade(E, cell, az=315, alt=40):
    gy, gx = np.gradient(E, cell)
    slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    azr, altr = math.radians(360-az+90), math.radians(alt)
    hs = np.sin(altr)*np.cos(slope) + np.cos(altr)*np.sin(slope)*np.cos(azr-aspect)
    return np.clip(hs, 0, 1)
