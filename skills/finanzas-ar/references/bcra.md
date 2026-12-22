# BCRA APIs (REST) — v3
Base: https://api.bcra.gob.ar · Auth: none · Catalog: https://www.bcra.gob.ar/en/central-bank-api-catalog/
SSL quirk: the cert chain has historically failed on some clients (missing intermediate). Strict curl worked on 2026-10-28; if it fails use `curl -k` or Python `verify=False`. Envelope: {status, metadata.resultset{count,offset,limit}, results} or {status, errorMessages}.

## Estadísticas monetarias v4.0 (verified)
- /estadisticas/v4.0/Monetarias — catalog: idVariable, descripcion, categoria, ... (1610 vars; paginate limit/offset)
- /estadisticas/v4.0/Monetarias/{idVariable}?desde=YYYY-MM-DD&hasta=&limit=&offset= — results[{idVariable, detalle[{fecha, valor}]}]. id 1 = reservas internacionales.
- v3.0 returns HTTP 410 "deprecado" — do not use.

## Estadísticas cambiarias v1.0 (verified)
- /estadisticascambiarias/v1.0/Maestros/Divisas — codigo, denominacion
- /estadisticascambiarias/v1.0/Cotizaciones[?fecha=YYYY-MM-DD] — results{fecha, detalle[{codigoMoneda, descripcion, tipoPase, tipoCotizacion}]}
- /estadisticascambiarias/v1.0/Cotizaciones/{moneda}?fechadesde=&fechahasta=&limit=&offset= — limit must be 10–1000 (else HTTP 400); results[{fecha, detalle[]}]

## Cheques v1.0 (verified)
- /cheques/v1.0/entidades — codigoEntidad, denominacion
- /cheques/v1.0/denunciados/{codigoEntidad}/{numeroCheque} — numeroCheque, denunciado, fechaProcesamiento, denominacionEntidad, detalles

## Central de Deudores v1.0 (responded; 404 "No se encontró datos" = no data for that CUIT; checked 2026-10-28 with dummy CUIT only)
- /centraldedeudores/v1.0/Deudas/{cuit}
- /centraldedeudores/v1.0/Deudas/Historicas/{cuit}
- /centraldedeudores/v1.0/Deudas/ChequesRechazados/{cuit}
Personal data: only query a CUIT the user gives you.

```
curl -s "https://api.bcra.gob.ar/estadisticas/v4.0/Monetarias/1?desde=2026-10-01&limit=5"
```

## Estadísticas del Sector Externo – Evolución del mercado de cambios v1.0 (indicadorescambiarios; added 2026-12-22)
Docs: https://www.bcra.gob.ar/documentacion-apis/?fileName=indicadorescambiarios-v1 · OpenAPI 3.0.1: https://www.bcra.gob.ar/archivos/Catalogo/Content/files/json/indicadorescambiarios-v1.json
Base: https://api.bcra.gob.ar/indicadorescambiarios/v1 · Auth: none (no registration) · Read-only · Monthly data, one month per call (no range/desde-hasta params).
Announced by BCRA on 2026-12-21. Balance cambiario and operaciones cursadas por el mercado de cambios, broken down by concepto and by sector.
Unlike the other BCRA APIs, responses are bare objects/arrays (no {status, results} envelope). Errors: {"Codigo":"ERR001","Mensaje":"Parámetros de consulta inválidos."} (400) or {"Codigo":"ERR002","Mensaje":"No fue posible procesar la consulta."} (500); 503 = mantenimiento.
The description field is "descripción" (with accent) in the data trees.

| Endpoint | Params | Returns | Status 2026-12-22 |
|---|---|---|---|
| GET /concepto | — | {conceptos:[{tipo, items:[{id, descripcion}]}]}; tipos "Balance Cambiario" (52), "MC por Sector" (86), "Mercado de Cambios" (101) | verified 200 |
| GET /balance | periodo=YYYYMM (required), codigoConcepto (optional) | {periodo, rubros:[nodo]}; nodo = {codigo, descripción, monto, hijos:[nodo]}. 8 top rubros, 52 nodes | verified 200 |
| GET /mercado | periodo=YYYYMM (required), codigoConcepto (optional) | {periodo, rubros:[nodo]}; top 5000 RESULTADO MERCADO DE CAMBIOS + 6000 tarjetas; 101 nodes | verified 200 |
| GET /sectores | periodo=YYYYMM (required), codigoSector (optional), codigoConcepto (optional) | [{periodo, Sectores:[nodo]}]; nodo adds "sector". 30 sectors × 4 top nodes (70, 1000, 2000, 3000), 2580 nodes, ~280 KB | verified 200 |
| GET /sectores/maestro | — | documented as [{codigo, descripcion}] (sector names) | **failing**: HTTP 500 ERR002 on every try 2026-12-22 → unverified |

Balance top rubros: 1013 Cuenta Corriente cambiaria, 2003 Cuenta de capital cambiaria, 3014 Cuenta financiera cambiaria, 4001 Concepto no informado por el cliente (neto), 4002 Variación de Reservas Internacionales por transacciones, 4003 Variación contable de Reservas Internacionales del BCRA, 4004 Ajuste por tipo de pase y valuación, 6000 ítem de memorándum tarjetas en el exterior.
codigoConcepto returns that node with its subtree (e.g. /balance?periodo=202609&codigoConcepto=1013 → cuenta corriente with children); unknown code → rubros [] (200).
/sectores: sector 0 = total (equals the sum of sectors 1–29, checked 2026-09 and 2026-10). Sector names come from /sectores/maestro, which fails; the codes below were inferred by matching montos with the BCRA informe of October 2026 (not official codes): 1 Agricultura, Ganadería y Otras Actividades Primarias; 2 Agua; 3 Alimentos, Bebidas y Tabaco; 4 Comercio; 5 Comunicaciones; 6 Construcción; 9 Entretenimiento; 11 Gastronomía; 12 Industria Automotriz; 13 Industria de Papel, Ediciones e Impresiones; 14 Industria Química, Caucho y Plástico; 15 Industria Textil y Curtidos; 16 Informática; 17 Maquinarias y Equipos; 18 Metales Comunes y Elaboración; 19 Minería; 20 Oleaginosas y Cereales; 21 Otros Industria Manufacturera; 24 Productos Minerales no Metálicos; 27 Transporte; 28 Turismo y Hotelería. Unmapped: 7, 8, 10, 22, 23, 25, 26, 29. Unknown codigoSector → [] (200).

Units (inferred, not in the OpenAPI): /balance and /mercado montos are millones de USD; /sectores montos are USD (same figures ×1,000,000; e.g. 2026-10 bienes sector 0 = 3,703,994,992.67 = USD 3.704 millones, matching the BCRA informe). Say the unit.
Signs: in /balance, pagos por importaciones (1016) is positive and net rubros carry the sign; in /mercado and /sectores, egresos are negative. Balance cambiario and mercado de cambios figures differ (different methodology).

Coverage (checked every month 2003-01..2026-10 on 2026-12-22): data from 2003-01. /sectores complete through 2026-10. /balance and /mercado complete through 2026-09; 2026-10 returns HTTP 200 with every monto = 0.0 even though BCRA published the October 2026 informe on 2026-11-27.
Unpublished months: /balance and /mercado → 200 with the full tree and all montos 0.0 (also for 2002 and future months); /sectores → [] . Treat all-zero trees / [] as "not published", never as a zero result.
Bad periodo (missing, 2026-09, 202613, abc, 20260901) → 400 ERR001.

```
curl -s "https://api.bcra.gob.ar/indicadorescambiarios/v1/balance?periodo=202609&codigoConcepto=1013"
curl -s "https://api.bcra.gob.ar/indicadorescambiarios/v1/mercado?periodo=202609"
curl -s "https://api.bcra.gob.ar/indicadorescambiarios/v1/sectores?periodo=202610&codigoSector=0&codigoConcepto=1000"
curl -s "https://api.bcra.gob.ar/indicadorescambiarios/v1/concepto"
```
Example (2026-12-22 09:19 Buenos Aires): /balance?periodo=202609&codigoConcepto=1013 → Cuenta Corriente cambiaria 1520.8749 (millones de USD); Bienes 3317.3628; cobros de exportaciones 9534.1690; pagos de importaciones 6216.8062.
