# Architecture: kyiv-weather

This document specifies the internal architecture, HTTP fetcher, HTML parser, `zoneinfo` timekeeping, UTF-8 CSV archival, and AIAG-VDA FMEA for the **`kyiv-weather`** heritage repository.

---

## 1. Architectural Overview

`kyiv-weather` is a lightweight heritage Python script designed to fetch Kyiv's current temperature from the Ukrainian Hydrometeorological Center (`meteo.gov.ua`), timestamp it deterministically in `Europe/Kyiv` via Python stdlib `zoneinfo`, and archive snapshots as UTF-8 CSV files inside `result_csv/`.

---

## 2. End-to-End Fetch, Parse & Archive Pipeline

```text
  +----------------------------+     +----------------------------+
  | meteo.gov.ua HTML          | --> | url_request()              |
  | (live or offline fixture)  |     | urllib.request (15s timeout|
  +----------------------------+     | Accept-Language: uk-UA)    |
                                     +-------------+--------------+
                                                   |
                                                   v
                                     +----------------------------+
                                     | parse_weather_html()       |
                                     | BeautifulSoup (html.parser)|
                                     | .hdr_fr_bl1_sity           |
                                     | #curWeatherT               |
                                     +-------------+--------------+
                                                   |
                                                   v
                                     +----------------------------+
                                     | create_timestamp()         |
                                     | ZoneInfo("Europe/Kyiv")    |
                                     +-------------+--------------+
                                                   |
                                                   v
                                     +----------------------------+
                                     | create_csv()               |
                                     | result_csv/weather_kyiv_*  |
                                     | UTF-8 CSV Snapshot         |
                                     +----------------------------+
```

---

## 3. Core Module Responsibilities

| File / Symbol | Responsibility |
| :--- | :--- |
| `ukraine_kyiv_weather_scraper.py` | Main script containing `url_request()`, `parse_weather_html()`, `create_timestamp()`, and `create_csv()`. |
| `url_request()` | Fetches `meteo.gov.ua` using stdlib `urllib.request` with explicit 15-second timeout and `Accept-Language: uk-UA`. |
| `parse_weather_html()` | Parses `.hdr_fr_bl1_sity` and `#curWeatherT` via `BeautifulSoup` (`html.parser`), raising `ValueError` on layout drift. |
| `create_timestamp()` | Formats local Kyiv timestamps using Python 3.9+ stdlib `zoneinfo.ZoneInfo("Europe/Kyiv")`. |
| `create_csv()` | Appends or writes UTF-8 CSV snapshots into `result_csv/`. |
| `examples/quickstart.py` | Offline parsing demo verifying `parse_weather_html()` without network access. |

---

## 4. AIAG-VDA Failure Mode & Effects Analysis (FMEA)

| Failure Mode | Potential Effect | Root Cause | Severity | Mitigation | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Upstream markup change | Parse failure | `meteo.gov.ua` redesign | Medium | Explicit `ValueError` on missing selector | Offline fixture test |
| Network hang | Stuck cron job | Missing HTTP timeout | Medium | Explicit 15s timeout in `url_request()` | Code review |
| Wrong timezone/DST | Misaligned timestamps | Hardcoded UTC offset | Low | Stdlib `ZoneInfo("Europe/Kyiv")` | Timestamp unit test |
| Side effects on import | Unintended live scrape | Missing `__main__` guard | Medium | Clean function separation + guard | Import test |

---

## 5. Related Documentation

- [README](../README.md) — overview, quickstart, programmatic usage, and competitive matrix
- [Competitive Research](COMPETITIVE_RESEARCH.md) — comparison vs `Open-Meteo`, `OpenWeatherMap`, `Tomorrow.io`, and `Visual Crossing`
- [Changelog](../CHANGELOG.md) — historical preservation notes

## 6. Operational Constraints

- Heritage single-city scraper: not a multi-day forecast or multi-city meteorological feed.
- Relies on CSS selectors (`.hdr_fr_bl1_sity`, `#curWeatherT`) that require monitoring if `meteo.gov.ua` changes its HTML layout.
- Zero external timezone dependencies (`zoneinfo` is stdlib on Python `>=3.9`).

## 7. Verification Summary

- Run `python examples/quickstart.py` to test offline HTML parsing with zero network calls.
- Run `pytest` inside `tests/` to verify parser and timestamp behavior.
