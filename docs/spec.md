# Specification: `kyiv-weather`

## Purpose
Fetch and parse current Kyiv weather observations from `meteo.gov.ua` into timestamped UTF-8 CSV snapshots.

## Public Functions (`ukraine_kyiv_weather_scraper.py`)
- `url_request(url: str, timeout: int = 15) -> str`
- `create_timestamp(now: datetime | None = None) -> str` (uses `zoneinfo.ZoneInfo("Europe/Kyiv")`)
- `parse_weather_html(html: str, timestamp: str | None = None) -> dict[str, str]`
- `create_csv(df: pd.DataFrame, filename: str, output_dir: str | Path = "result_csv", timestamp: str | None = None) -> Path`
- `main(url: str = KYIV_URL, output_dir: str | Path = "result_csv") -> Path`

## Invariants
1. Importing the module performs zero network I/O.
2. Uses Python 3.9+ stdlib `zoneinfo` instead of `pytz`.
3. HTTP requests enforce explicit timeouts and browser-compatible headers.
