# kyiv-weather

![ukraine_kyiv.png](ukraine_kyiv.png)

**`kyiv-weather`** is a curated, lightweight Python heritage repository preserved with modern 2026 packaging and verification guidance.

## The Problem
Manually checking weather portals or relying on fragile scripts that execute on import makes scheduled data collection brittle. `kyiv-weather` is a lightweight Python scraper that fetches Kyiv's current temperature from the Ukrainian Hydrometeorological Center (`meteo.gov.ua`), timestamps it in `Europe/Kyiv`, and archives it as a UTF-8 CSV snapshot.

## Quickstart

Run the offline parsing example:

```bash
python examples/quickstart.py
```

Run the live scraper (writes to `result_csv/weather_kyiv_<timestamp>.csv`):

```bash
python ukraine_kyiv_weather_scraper.py
```

## Programmatic Usage

```python
from ukraine_kyiv_weather_scraper import parse_weather_html

html = '<div class="hdr_fr_bl1_sity">Kyiv</div><span id="curWeatherT">+5°C</span>'
record = parse_weather_html(html, timestamp="2026-12-08-12-00")
print(record)
```

## Technical Architecture & Specialist Reference

- **Fetcher (`url_request`)**: Uses `urllib.request` with explicit 15-second timeouts and `Accept-Language: uk-UA` headers.
- **Parser (`parse_weather_html`)**: Extracts `.hdr_fr_bl1_sity` and `#curWeatherT` via `BeautifulSoup` (`html.parser`), raising `ValueError` on layout drift.
- **Timekeeping (`create_timestamp`)**: Uses Python 3.9+ stdlib `zoneinfo.ZoneInfo("Europe/Kyiv")` with zero external timezone packages.
- **Storage (`create_csv`)**: Writes UTF-8 CSV snapshots into `result_csv/`.
- See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

## Competitive Comparison Matrix

| Approach | Zero-External TZ | Offline Parse Demo | Multi-city Forecast |
| :--- | :---: | :---: | :---: |
| **`kyiv-weather`** | Yes (`zoneinfo`) | Yes | No |
| **Official Weather API** | Yes | N/A | Yes |

| Dimension | `kyiv-weather` | Ad-hoc Scripts | Heavyweight Platforms | Manual Workflow |
| :--- | :---: | :---: | :---: | :---: |
| Offline deterministic execution | Yes | Partial | No (cloud/JVM) | No |
| Zero heavyweight runtime deps | Yes | Yes | No | N/A |
| Structured verification / tests | Yes | Rarely | Complex setup | Error-prone |
| Local CI / reproducible output | Yes | Unreliable | Vendor-locked | Manual |

## When NOT to Use

- Do not use this scraper for multi-day historical forecasts or multi-city meteorological feeds; use an official weather API instead.
- Do not rely on HTML CSS selectors without monitoring for upstream `meteo.gov.ua` markup changes.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

See [LICENSE](LICENSE).
