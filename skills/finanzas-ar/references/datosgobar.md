# datosgobar — datos.gob.ar (REST) — v1
Portal nacional de datos abiertos, relanzado el 2026-12-18 sobre CKAN 2.11.5. Dos APIs, ambas públicas y sin auth. Licencia de los datasets: CC-BY 4.0.
- CKAN Action API: https://datos.gob.ar/api/3/action
- Series de Tiempo API: https://apis.datos.gob.ar/series/api
- Descargas CSV: https://infra.datos.gob.ar/catalog/...

## User-Agent (importante)
`curl` funciona siempre (incluso con `-A ''`). Python `urllib` con su User-Agent por defecto (`Python-urllib/3.x`) recibe **HTTP 403** en las dos APIs; con cualquier otro UA (`curl/8.0`, `Mozilla/5.0`) devuelve 200. En Python mandar un header `User-Agent`.

Todo verificado en vivo el 2026-12-19.

## CKAN Action API
Envelope: `{help, success, result}`.
- `/status_show` — `ckan_version` = "2.11.5"; extensions incluye `datastore`, `series_explorer`, `harvest`, `dcat`, `scheming_datasets`.
- `/organization_list?all_fields=true` — 45 organismos. Con más datasets: Subsecretaría de Programación Macroeconómica 261, Agricultura 152, Energía 116, Industria y Comercio 84, Justicia 63, Salud 63, INDEC 57, Transporte 48, Ambiente 48, Subsecretaría de Presupuesto 33.
- `/group_list?all_fields=true` — temas; `economia` 482, `gobierno-y-sector-publico` 186, `agroganaderia-pesca-y-forestacion` 159, `energia` 125.
- `/package_search?q=&fq=&rows=&start=&sort=` — `result.count`, `result.results[]` (name, title, organization, metadata_modified, resources[]). Total: **1212 datasets**, 7048 recursos (CSV 3794, ZIP 1360, PDF 596, XLSX 319, XLS 206, JSON 149…). `package_list` devuelve 1255 nombres (incluye privados/otros).
  - **Caveat:** respuestas grandes llegan truncadas (HTTP 200 pero JSON cortado; `content-length` mayor que lo recibido), de forma intermitente. Usar `rows` ≤ 25–50 y paginar con `start`; si el JSON no parsea, reintentar.
  - Búsquedas probadas (count): fiscal 27, deuda 23, presupuesto 54, recaudacion 8, inflacion 1, precios 116, salarios 34, energia 138, comercio 130, "tipo de cambio" 162, "balance cambiario" 5, reservas 10, EMAE 3, empleo 101, exportaciones 55.
- `/package_show?id={name|id}` — `resources[]`: id, name, format, url (descarga), `datastore_active`, last_modified.
- `/resource_show?id={resource_id}`
- `/datastore_search?resource_id=&limit=&offset=&q=&filters={json}&sort=` — `result.records[]`, `fields[]`, `total`. Funciona aunque `datastore_active` sea `false` (probado con recursos-tributarios mensual, `datastore_active: false`, devolvió filas). El datastore puede estar atrasado respecto del CSV: tributarios mensual en datastore llegaba a 2026-09 y el CSV a 2026-11 → para el último dato, bajar el CSV.
  - `datastore_search_sql`: no verificado (devolvió HTML).

### Datasets económicos útiles (slugs para package_show)
- `recursos-tributarios-totales-y-por-tributo` — mensual res `d3878354-c891-5c34-9c7b-03067adc6fc9` (CSV hasta 2026-11)
- `informe-mensual-de-ingresos-y-gastos-del-sector-publico-nacional-no-financiero-imig` (resultado fiscal)
- `tipos-de-cambio-historicos` — res `6039301c-5c8c-5eeb-bf34-7b0b2b4984ab`
- `titulos-publicos-de-deuda`, `deuda-externa-privada-bcra`, `reservas-internacionales-y-pasivos-del-bcra`, `agregados-monetarios`, `principales-tasas-de-interes`
- `balance-cambiario`, `indice-de-precios-al-consumidor-nacional-ipc-base-diciembre-2016`, `estimador-mensual-de-actividad-economica-emae-base-2004`, `indice-de-salarios-base-octubre-2016`, `expectativas-de-inflacion`
- `api-de-presupuesto-abierto` (link a presupuestoabierto.gob.ar/api), `presupuesto-de-la-administracion-publica-nacional-2025`
- `publicaciones-cammesa` (energía; res `1e0b634b-8afb-59ac-b38f-1a7f65e2781f` "Demanda últimos años", datastore_active true)

## Series de Tiempo API
- `/search/?q=&limit=&start=` — `data[]` con `field{id, description, title, frequency, time_index_start, time_index_end, units}` y `dataset{title, publisher, source, theme}`, más `count`. Ranking flojo: "ipc nivel general" devuelve primero series discontinuadas; revisar `time_index_end` y el dataset. `dataset_id` e `ids` en /search se ignoran (devuelven el listado completo, count 33154). `time_index_end` de /search puede estar atrasado respecto de /series.
- `/series/?ids=ID1,ID2&...` — `data` = filas `[fecha, v1, v2…]`; `meta[0]` frecuencia y rango; `meta[i]` dataset/distribution/`field`. Parámetros verificados: `ids`, `start_date`, `end_date`, `limit` (5000 OK), `sort=desc|asc`, `collapse=month|year`, `collapse_aggregation=avg|end_of_period`, `representation_mode=percent_change|percent_change_a_year_ago`, `format=json|csv`, `metadata=full`. Varias series juntas se alinean a la frecuencia más baja (las diarias quedan como promedio). `percent_change` es fracción (0.0217 = 2,17 %). ID inexistente → HTTP 400 `{"errors":[{"error":"Serie inexistente: …"}]}`.
- Sin headers de rate limit; detrás de Cloudflare/Kong. Latencia ~1–3 s.

### Series verificadas (último dato al 2026-12-19)
| id | serie | último dato |
|---|---|---|
| 148.3_INIVELNAL_DICI_M_26 | IPC nivel general nacional, mensual (145.3_INGNACNAL_DICI_M_15 da lo mismo) | 2026-10: 12785.9321 (+2,17 % m/m) |
| 175.1_DR_ESTANSE_0_0_20 | Dólar estadounidense BCRA, diario | 2026-10-04: 1477.5 |
| 168.1_T_CAMBIMAE_D_0_0_15 | Tipo de cambio MAE, diario | 2026-09-30: 1520.25 |
| 92.2_TIPO_CAMBIION_0_0_21_24 | Tipo de cambio de valuación, diario | 2026-09-30: 1517.52 |
| 92.2_RESERVAS_IRES_0_0_32_40 | Reservas internacionales BCRA, M USD, diario | 2026-09-30: 46092 |
| 94.2_UVAD_D_0_0_10 | UVA, diario | 2026-10-14: 2155.36 |
| 89.2_TS_INTELAR_0_D_20 | Badlar, diario | 2026-06-18: 21.0 (atrasada) |
| 331.1_SALDO_BASERIA__15 | Base monetaria, mensual | 2026-05 |
| 331.2_SALDO_BASERIA__15 | Base monetaria, diaria | 2023-07-21 (discontinuada) |
| 452.3_RESULTADO_RIO_0_M_18_54 | IMIG resultado primario, M ARS, mensual | 2026-09 |
| 172.3_TL_RECAION_M_0_0_17 | Recaudación total, M ARS, mensual | 2026-10 |

Las series van ~2–3 meses atrás de hoy: para datos frescos usar indec, bcra o argentinadatos. datosgobar sirve para historia larga, fiscal, deuda, energía y datasets que no están en otras fuentes.

```
curl -s https://datos.gob.ar/api/3/action/status_show
curl -s -G https://datos.gob.ar/api/3/action/package_search --data-urlencode "q=deuda publica" --data-urlencode "rows=10"
curl -s "https://datos.gob.ar/api/3/action/package_show?id=tipos-de-cambio-historicos" | jq '.result.resources[]|{id,name,url}'
curl -s "https://datos.gob.ar/api/3/action/datastore_search?resource_id=d3878354-c891-5c34-9c7b-03067adc6fc9&limit=3&sort=indice_tiempo%20desc"
curl -s "https://apis.datos.gob.ar/series/api/search/?q=reservas%20internacionales&limit=5"
curl -s "https://apis.datos.gob.ar/series/api/series/?ids=148.3_INIVELNAL_DICI_M_26&limit=3&sort=desc"
curl -s "https://apis.datos.gob.ar/series/api/series/?ids=148.3_INIVELNAL_DICI_M_26&representation_mode=percent_change&format=csv&start_date=2026-01"
```
