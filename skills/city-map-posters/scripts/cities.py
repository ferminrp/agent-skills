"""Per-city parameters. Add a new entry to make a new poster.

lat/lon : map centre (WGS84). Also printed on the poster as the coordinates.
w       : map window width in km (height = w * MAP_H / MAP_W). ~5 km for big downtowns,
          ~3.5 km for small towns, ~2 km for villages.
title   : big uppercase title (with accents).  sub: subtitle "Provincia · País".
terrain : optional, True for sparse mountain towns -> subtle hillshade + contours.
contour : contour interval in metres (default 50).  terrain_k: hillshade strength (0.45-0.55).
"""
CITIES = {
 "buenos_aires":   dict(lat=-34.6050, lon=-58.3680, w=5.2, title="BUENOS AIRES", sub="Ciudad Autónoma de Buenos Aires · Argentina"),
 "mar_del_plata":  dict(lat=-38.0040, lon=-57.5530, w=5.0, title="MAR DEL PLATA", sub="Provincia de Buenos Aires · Argentina"),
 "bariloche":      dict(lat=-41.1385, lon=-71.3040, w=5.0, title="BARILOCHE", sub="San Carlos de Bariloche · Río Negro · Argentina"),
 "rosario":        dict(lat=-32.9460, lon=-60.6330, w=5.0, title="ROSARIO", sub="Provincia de Santa Fe · Argentina"),
 "cordoba":        dict(lat=-31.4150, lon=-64.1860, w=4.6, title="CÓRDOBA", sub="Provincia de Córdoba · Argentina"),
 "mendoza":        dict(lat=-32.8910, lon=-68.8560, w=5.2, title="MENDOZA", sub="Provincia de Mendoza · Argentina"),
 "salta":          dict(lat=-24.7880, lon=-65.4070, w=4.6, terrain=True, contour=50, terrain_k=0.45, title="SALTA", sub="Provincia de Salta · Argentina"),
 "purmamarca":     dict(lat=-23.7455, lon=-65.4985, w=1.9, terrain=True, contour=25, terrain_k=0.55, title="PURMAMARCA", sub="Quebrada de Humahuaca · Jujuy · Argentina"),
 "san_martin_de_los_andes": dict(lat=-40.1580, lon=-71.3560, w=3.6, title="SAN MARTÍN DE LOS ANDES", sub="Provincia del Neuquén · Argentina"),
}
MAP_W, MAP_H = 3200, 3700   # px of the map inset inside the 3600x4800 poster
