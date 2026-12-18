<p align="center"><img src="assets/demo.gif" alt="ARA 2058 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2058 logo" width="120"></p>

# ARA 2058 — Laboratorio de Futuros de Adaptación Climática

**Caminos de adaptación en abanico: elige la rama antes que la inundación.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2058/actions/workflows/ci.yml/badge.svg)

## Qué hace

Clasifica medidas de adaptación climática por reducción de riesgo, cobeneficios y costo, abriendo opciones de ciudad y campo en orden de prioridad.

- Dark premium dashboard with its own visual metaphor (fan), accent #c084fc
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 2058](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara2058 demo
./bin/ara2058 plan exemplo/items.json
./bin/ara2058 grafico assets/grafico.svg
./bin/ara2058 serve   # http://127.0.0.1:20580
make check
```

## Demo determinística

```text
ARA 2058 — Laboratorio de Futuros de Adaptación Climática (demo, 2026-12-18)
- Wetland buffer          82.0  high
- Drought crops           77.4  high
- Early warning           76.1  high
- Shade corridors         72.7  moderate
- Cool roofs              65.3  moderate
- Flood gates             54.2  watch
average 71.3 · top Wetland buffer · 6 items
```

## Ejemplo de entrada

See [`exemplo/items.json`](exemplo/items.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Cada elemento tiene nombre y tres campos numéricos: `risk_reduction` (Reducción de riesgo (0-100)), `co_benefit` (Cobeneficios (0-100)), `cost_m` (Costo (millones)).

## API local

| Method | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2058","porta":20580}` (comprobación de salud) |
| GET | `/api/demo` | resumen de la demo determinística |
| POST | `/api/plan` | analiza elementos y devuelve el resumen clasificado `{"items":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

La prioridad aquí no es ciencia climática: deciden los riesgos locales, la ingeniería y los planes oficiales. Este laboratorio organiza opciones; no certifica seguridad. Las decisiones ambientales exigen profesionales y organismos oficiales.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
