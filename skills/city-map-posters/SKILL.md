---
name: city-map-posters
description: "Render print-ready city map posters (3600×4800 PNG) from real OpenStreetMap data in the GTA 6 map palette popularized by @juliusgehrig: grey blocks, light streets, beige highways, blue-grey roofs, green parks and a shore-to-deep water gradient, with a Spanish title/subtitle/coordinates frame. Use when someone asks for city map posters, map prints, 'placas' or wallpapers of a city/town in this style, or to add a new city to the series."
---

# City map posters (GTA 6 palette × OpenStreetMap)

## Origin

Style from this X post by **@juliusgehrig** (Julius Gehrig), 29 Nov 2026:
https://x.com/juliusgehrig/status/2127072265699262902 (thread root: https://x.com/juliusgehrig/status/2127043937592611280)

> "I really like the map colors of gta 6 so I had Claude extract the palette and render a few cities using openstreetmaps and love how they came out"

In the thread he shared the palette card ("Island Map Palette — 13 colors sampled from a game map screenshot"). His renders (Berlin, Lower Manhattan/Brooklyn, Paris, Tokyo Bay) are square, full-bleed, label-free maps. He names no repo or generator: Claude plus OSM data. This skill reproduces that look with a small poster frame added.

**Rule zero: never invent geography.** Every shape must come from real map data (OSM, Overture, DEM). Do not use an image generator for the map. If data is missing, say so; don't paint it in.

## Quick start

```bash
cd scripts
python -m venv .venv && .venv/bin/pip install -r requirements.txt
sudo apt-get install -y osmium-tool         # only needed for the Geofabrik fallback
export CITY_POSTERS_WORKDIR=$PWD/../work      # data/, out/, maps/, fonts/ live here
bash install_fonts.sh                         # Barlow + Barlow Condensed (OFL)

# 1. add the city to cities.py (see "Per-city parameters")
# 2. data
.venv/bin/python fetch.py mi_ciudad                       # Overpass
.venv/bin/python fetch.py --geofabrik south-america/argentina mi_ciudad   # fallback if Overpass fails
.venv/bin/python overture.py mi_ciudad                    # denser buildings (recommended)
# 3. render + check
.venv/bin/python render.py mi_ciudad                      # -> work/out/mi_ciudad.png
.venv/bin/python contact.py                               # -> work/out/contact_sheet.png
```

Open every PNG and look at it before delivering (see QA).

## Palette (13 colors, from the reference card)

| Group | Name | Hex | Role in the render |
|---|---|---|---|
| Water | Deep Channel | `#3399B8` | Water ≥ ~1100 m from shore |
| Water | Open Water | `#48ACCC` | Water ~450 m from shore |
| Water | Lagoon | `#58B9D9` | Shelf 80–200 m from shore; river/stream lines |
| Water | Shoal | `#6FC3DC` | Rim 0–35 m from shore |
| Land & city | Landmass | `#B8C0C8` | Land base (blocks, empty land) |
| Land & city | Street | `#D3D5D9` | All non-major roads, paths, pedestrian areas, contours |
| Land & city | Highway | `#D5D2C0` | motorway / trunk / primary (+ links) |
| Land & city | Rooftop | `#A4B6C9` | Buildings < 1600 m² |
| Land & city | Rooftop Shade | `#8AA0B7` | Buildings ≥ 1600 m²; railways |
| Shore & vegetation | Beach Sand | `#DBCFAA` | beach, sand, bare_rock, scree, shingle |
| Shore & vegetation | Mangrove | `#85B6A0` | Parks, gardens, pitches, forest, wood, grass, scrub, cemeteries… |
| Overlays | GPS Route | `#4CDFD2` | Not used (reserved for routes) |
| Overlays | Waypoint Pink | `#EF88B0` | Not used (reserved for pins) |

Frame colors (from the palette card itself): background `#E6E9EC`, title ink `#1E2A35`, secondary ink `#5D6B78`.

## Layer stack (bottom → top, matplotlib zorder)

| z | Layer | Source tags | Style |
|---|---|---|---|
| 0 | Water gradient raster | water polygons + sea | distance-to-shore ramp (below) |
| 1 | Land polygon | window − water | Landmass |
| 2 | Green | leisure park/garden/pitch/golf_course/nature_reserve/playground/recreation_ground; landuse grass/forest/recreation_ground/cemetery/meadow/village_green/orchard/vineyard/allotments; natural wood/scrub/grassland/heath | Mangrove, no outline |
| 2.1 | Sand | natural beach/sand/bare_rock/scree/shingle | Beach Sand |
| 2.5 | Waterway lines | river 22 m, canal 12 m, stream 5 m (no tunnels) | Lagoon, round caps |
| 2.8 / 2.85 | Terrain (optional) | DEM hillshade + contours | see Terrain |
| 3 / 3.1 | Buildings | Overture (preferred) or OSM `building=*` | Rooftop / Rooftop Shade by area |
| 3.5 | Rail | railway rail/light_rail/tram/narrow_gauge, no tunnels | Rooftop Shade, 4 m |
| 3.6 | Pedestrian/service areas | `highway=*` polygons | Street fill |
| 4+ | Roads | `highway=*` lines, skip `tunnel=yes/building_passage` | minor first, majors on top; bridges naturally cross water |

No outlines, no casings, no labels, no shadows anywhere on the map.

## Line widths (metres in the real world)

Grey (Street `#D3D5D9`): secondary 21 · secondary_link 12 · tertiary 17 · tertiary_link 10 · residential 13 · unclassified 13 · living_street 11 · road 11 · pedestrian 9 · service 6 · footway 3 · cycleway 3 · steps 3 · track 3 · path 2.5 · bridleway 2.5

Beige (Highway `#D5D2C0`): motorway 34 · trunk 30 · primary 26 · motorway_link / trunk_link / primary_link 14

Conversion to matplotlib points (figure at dpi 100, so 1 px = 0.72 pt):

```
pxpm = MAP_W / (w_km * 1000)            # pixels per metre
zoom = (pxpm / 0.62) ** -0.25           # thicken lines a bit on wide windows
lw_pt = metres * pxpm * 0.72 * 1.35 * zoom    # 1.35 = global exaggeration like the reference
```

The reference exaggerates streets (≈18 m equivalent for a residential street at 2048 px / 2.7 km); the 1.35 factor keeps that feel on 4–5 km windows.

## Water

1. Water geometry = union of `natural=water`, any `water=*`, `waterway=riverbank|dock` polygons, plus the **sea**.
2. Sea from coastline: polygonize the window boundary + `natural=coastline` lines; a piece is **sea** if (clipped road length + 50 × building count) / area < 1e-4, otherwise land. (Works for Mar del Plata and the Río de la Plata.)
3. Rasterize the water mask at 1/4 resolution, `scipy.ndimage.distance_transform_edt` (pad 200 px with edge mode so the window border isn't a fake shore), convert to metres.
4. Color ramp by distance d (m), linear interpolation: `0 → Shoal`, `35 → Shoal`, `80 → Lagoon`, `200 → Lagoon`, `450 → Open Water`, `1100 → Deep Channel`. Gaussian blur σ = 1.2 px, bicubic upscale, draw under the land polygon.

Narrow rivers stay Lagoon with a Shoal rim (like the Seine); big lakes/sea fade to Deep Channel (like Tokyo Bay).

## Buildings

- Prefer **Overture Maps** buildings (`overture.py`: OSM + Google/Microsoft ML footprints, anonymous S3, latest release auto-detected or `OVERTURE_RELEASE=2026-11-18.0`). In Argentina OSM alone gives 2–6k buildings for a 5 km downtown; Overture gives 30–90k.
- Area < 1600 m² → Rooftop `#A4B6C9`; ≥ 1600 m² → Rooftop Shade `#8AA0B7`. No edges.

## Terrain (only for sparse mountain towns)

Not part of the original look; use only when a small town would otherwise be an empty grey block (Purmamarca, Salta's Cerro San Bernardo). Enabled with `terrain=True` in `cities.py`.

- DEM: AWS Terrarium tiles z14 (`https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`, elevation = R·256 + G + B/256 − 32768), sampled on a half-res grid in the map CRS, Gaussian σ = 10 px (DEM is ~30 m and noisy).
- Hillshade azimuth 315°, altitude 40°. Overlay: darker than flat → `#5F7890`, lighter → white; alpha = |Δ| × `terrain_k` (0.45–0.55), capped at 0.28.
- Contours every `contour` m (25 for villages, 50 for cities), Street color, 0.9 pt, alpha 0.55.

## Poster layout (3:4)

| Element | Value |
|---|---|
| Canvas | 3600 × 4800 px, bg `#E6E9EC` |
| Margins | 200 px left/right/top |
| Map inset | 3200 × 3700 px at (200, 200), rounded corners r = 36 |
| Title | Barlow Condensed Bold 300 px (auto-shrinks by 6 px until it fits 3200 px), `#1E2A35`, UPPERCASE with accents, top at y = 4010, x = 192 |
| Subtitle | Barlow Regular 84 px `#5D6B78`, left, 60 px under the title bbox. Format `Provincia de X · Argentina` |
| Coordinates | Barlow Medium 84 px `#5D6B78`, right-aligned at x = 3400 on the subtitle line. Format `34°36'18" S  ·  58°22'05" O` (Spanish: N/S, E/O) = map centre |
| Palette bar | y = 4640, 3200 × 34 px, pill-shaped, 11 equal segments: Deep, Open, Lagoon, Shoal, Landmass, Street, Highway, Rooftop, Rooftop Shade, Sand, Mangrove |

Map aspect = 3200:3700; the window height in metres is `w × 3700/3200`.

## Per-city parameters (example series, Argentina)

| key | Title | Subtitle | lat | lon | w (km) | Notes |
|---|---|---|---|---|---|---|
| buenos_aires | BUENOS AIRES | Ciudad Autónoma de Buenos Aires · Argentina | −34.6050 | −58.3680 | 5.2 | Microcentro, Puerto Madero, Reserva Ecológica, Río de la Plata |
| mar_del_plata | MAR DEL PLATA | Provincia de Buenos Aires · Argentina | −38.0040 | −57.5530 | 5.0 | Centro + Playa Bristol, sea from coastline |
| bariloche | BARILOCHE | San Carlos de Bariloche · Río Negro · Argentina | −41.1385 | −71.3040 | 5.0 | Centro Cívico, Nahuel Huapi fills top third |
| rosario | ROSARIO | Provincia de Santa Fe · Argentina | −32.9460 | −60.6330 | 5.0 | Centro + Paraná and islands |
| cordoba | CÓRDOBA | Provincia de Córdoba · Argentina | −31.4150 | −64.1860 | 4.6 | Centro, río Suquía, Parque Sarmiento |
| mendoza | MENDOZA | Provincia de Mendoza · Argentina | −32.8910 | −68.8560 | 5.2 | Includes Parque General San Martín |
| salta | SALTA | Provincia de Salta · Argentina | −24.7880 | −65.4070 | 4.6 | terrain, contour 50, k 0.45 (Cerro San Bernardo) |
| purmamarca | PURMAMARCA | Quebrada de Humahuaca · Jujuy · Argentina | −23.7455 | −65.4985 | 1.9 | terrain, contour 25, k 0.55; tiny town |
| san_martin_de_los_andes | SAN MARTÍN DE LOS ANDES | Provincia del Neuquén · Argentina | −40.1580 | −71.3560 | 3.6 | Lago Lácar; OSM forest makes it mostly green |

Choosing a window: centre on the main square/downtown; include the defining water (coast, river, lake) in 15–35 % of the frame; 4.5–5.2 km for cities, 3–3.6 km for towns, ~2 km for villages. Too wide = thin hairlines and mush; too narrow = few blocks.

## Data sources and fallbacks

1. **Overpass API** via `osmnx.features_from_bbox` (default in `fetch.py`).
2. If Overpass times out / is blocked: **Geofabrik** country extract (`--geofabrik south-america/argentina` downloads `https://download.geofabrik.de/<region>-latest.osm.pbf`, or pass `--pbf file`). Each city is clipped with `osmium extract --strategy smart` (keeps whole lake/riverbank multipolygons), converted to XML and parsed with `osmnx.features_from_xml`.
3. **Overture Maps** buildings (anonymous S3 via pyarrow; DuckDB extensions are not required).
4. **AWS Terrarium** DEM tiles for the optional terrain.

Attribution to print/post: © OpenStreetMap contributors (ODbL); Overture Maps Foundation; palette after @juliusgehrig.

## QA checklist

- [ ] Open every poster and the contact sheet. No empty quadrants; if a corner is empty, move the centre or shrink `w`.
- [ ] Water correct: sea/lake classified as water (not grey land), no water flooding the city (coastline piece misclassified → check with `DEBUG=1`).
- [ ] Dense downtowns (Buenos Aires) still readable: blocks visible between streets. If mushy, reduce `w`.
- [ ] Title fits, accents correct, coordinates in Spanish (S/O), subtitle with province.
- [ ] Nothing invented. Note data gaps (missing buildings, forest everywhere) when delivering.

## Scripts

```
scripts/
├── requirements.txt
├── install_fonts.sh   # Barlow fonts into $CITY_POSTERS_WORKDIR/fonts
├── common.py          # WORKDIR paths + bbox_for()
├── cities.py          # per-city parameters (edit this)
├── fetch.py           # OSM layers (Overpass → Geofabrik/osmium fallback)
├── overture.py        # Overture building footprints
├── terrain.py         # Terrarium DEM sampling + hillshade
├── render.py          # map render + poster frame -> out/<key>.png
└── contact.py         # out/contact_sheet.png
```

Runtime: ~10–60 s per city to render (Buenos Aires is the slowest), plus data download.
