# Competitive Research: kyiv-weather

**Document Type:** Weather Data API & Python Scraper Ecosystem Analysis  
**Target System:** `kyiv-weather` — lightweight heritage Python script fetching Kyiv's current temperature from `meteo.gov.ua`, timestamping with `zoneinfo.ZoneInfo("Europe/Kyiv")`, and archiving UTF-8 CSV snapshots.

---

## 1. Executive Summary

While single-page HTML scrapers are simple for learning and archival snapshots, production weather applications rely on structured APIs that avoid brittle CSS selectors and supply global forecasts and historical time series. The four leading Python-friendly weather APIs are **`Open-Meteo`**, **`OpenWeatherMap`**, **`Tomorrow.io`**, and **`Visual Crossing`**.

`kyiv-weather` is intentionally preserved as a **zero-API-key heritage example** demonstrating clean stdlib `urllib.request` timeouts, explicit `ValueError` checks on DOM drift, stdlib `zoneinfo` timekeeping, and offline fixture testing.

---

## 2. Key Research Findings

1. **`Open-Meteo` (~6.9k+ GitHub stars) is the top open-source weather API.** Free for non-commercial use with **no API key required**, it aggregates official national models (ECMWF, GFS, DWD, MeteoFrance) and ships official Python SDKs supporting fast FlatBuffers.
   - Source: https://github.com/open-meteo/open-meteo
2. **`OpenWeatherMap` (`pyOWM`) offers a mature developer ecosystem.** Widely used across Python CLI tools, it exposes OneCall 3.0, air pollution, UV index, and agricultural soil data with a rate-limited free tier.
   - Source: https://github.com/csparpa/pyowm
3. **`Tomorrow.io` targets hyper-local operational weather alerts.** Designed for aviation, energy, logistics, and insurance, it provides minute-by-minute precipitation tracking via REST and ETL connectors.
   - Source: https://www.tomorrow.io/weather-api/
4. **`Visual Crossing` unifies historical records and future forecasts.** Its Timeline API returns clean CSV/JSON outputs spanning past and future dates with a 1,000-request/day free tier and community wrapper `pyVisualCrossing`.
   - Source: https://github.com/briis/pyVisualCrossing
5. **Python 3.9+ stdlib `zoneinfo` replaces third-party timezone packages.** Using `ZoneInfo("Europe/Kyiv")` handles DST transitions deterministically without requiring `pytz`.
   - Source: https://docs.python.org/3/library/zoneinfo.html
6. **Ukrainian Hydrometeorological Center (`meteo.gov.ua`) serves official local observations.** As a public HTML portal without a developer REST API, scraping requires explicit timeouts and layout-drift detection.
   - Source: https://www.meteo.gov.ua/

---

## 3. Competitor Profiles

### 3.1 `Open-Meteo` (`open-meteo/open-meteo`)

- **Architecture:** Open-source weather API server and time-series backend aggregating national numerical models.
- **Strengths:** No API key for non-commercial use, official Python SDKs, historical archive, and ~6.9k+ GitHub stars.
- **Gaps vs `kyiv-weather`:** Overkill if you only want a minimal single-file HTML-scraping heritage demo for `meteo.gov.ua`.
- **Source:** https://github.com/open-meteo/open-meteo

### 3.2 `OpenWeatherMap` (`csparpa/pyowm`)

- **Architecture:** REST API with mature Python wrapper (`pyOWM`).
- **Strengths:** Broad global coverage, air quality, UV index, and extensive community CLI examples.
- **Gaps vs `kyiv-weather`:** Requires API key registration and rate-limit management.
- **Source:** https://github.com/csparpa/pyowm

### 3.3 `Tomorrow.io`

- **Architecture:** Enterprise REST weather intelligence platform.
- **Strengths:** Hyper-local minute-by-minute precipitation and operational risk alerts.
- **Gaps vs `kyiv-weather`:** Requires API key and commercial tier for heavy usage.
- **Source:** https://www.tomorrow.io/weather-api/

### 3.4 `Visual Crossing` (`briis/pyVisualCrossing`)

- **Architecture:** Unified historical + forecast Timeline API with CSV/JSON responses.
- **Strengths:** Seamless historical gaps and generous free tier (1,000 req/day).
- **Gaps vs `kyiv-weather`:** Requires API key registration.
- **Source:** https://github.com/briis/pyVisualCrossing

---

## 4. Multi-Dimensional Comparison Matrix

| Dimension | `kyiv-weather` | `Open-Meteo` | `OpenWeatherMap` | `Tomorrow.io` | `Visual Crossing` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **API key required** | No | No (non-comm.) | Yes | Yes | Yes |
| **Multi-city global coverage** | No (Kyiv only) | Yes | Yes | Yes | Yes |
| **Historical time-series** | CSV snapshots | Built-in | Paid/tier | Paid/tier | Built-in |
| **Multi-day forecast** | No | Built-in | Built-in | Built-in | Built-in |
| **Zero-external timezone (`zoneinfo`)** | Yes | ISO-8601 | Epoch/ISO | ISO-8601 | ISO-8601 |
| **Offline parse fixture demo** | Built-in | N/A | N/A | N/A | N/A |
| **Air quality / UV index** | No | Separate API | Built-in | Built-in | Limited |
| **Layout-drift resilience** | Selector-based | Stable JSON | Stable JSON | Stable JSON | Stable JSON |

---

## 5. When Competitors Are Strictly Superior

- Choose **`Open-Meteo`** for any new open-source or non-commercial Python project needing global forecasts, historical weather, and zero API keys.
- Choose **`OpenWeatherMap`** when you need air-quality, UV index, or mature community wrappers like `pyOWM`.
- Choose **`Tomorrow.io`** for hyper-local operational alerting in aviation, energy, or logistics.
- Choose **`Visual Crossing`** for unified historical + forecast CSV/JSON timelines.

---

## 6. Verified Primary Sources

- https://github.com/open-meteo/open-meteo
- https://github.com/csparpa/pyowm
- https://www.tomorrow.io/weather-api/
- https://github.com/briis/pyVisualCrossing
- https://docs.python.org/3/library/zoneinfo.html
- https://www.meteo.gov.ua/
