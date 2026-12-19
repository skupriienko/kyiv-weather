"""Scrape and archive current Kyiv weather from meteo.gov.ua."""

from __future__ import annotations

import datetime
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
from bs4 import BeautifulSoup

KYIV_URL = "https://meteo.gov.ua/en/33345"
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "uk-UA,uk;q=0.9,en-US;q=0.8,en;q=0.7",
}


def url_request(url: str, timeout: int = 15) -> str:
    """Fetch HTML content from ``url`` with an explicit timeout."""
    request = urllib.request.Request(url, headers=DEFAULT_HEADERS)
    with urllib.request.urlopen(request, timeout=timeout) as response:  # nosec B310
        status_code = getattr(response, "status", 200)
        if not (200 <= status_code < 300):
            raise RuntimeError(f"Unexpected HTTP status {status_code} for {url}")
        return response.read().decode("utf-8")


def create_timestamp(now: datetime.datetime | None = None) -> str:
    """Return a ``YYYY-MM-DD-HH-MM`` timestamp in the Europe/Kyiv timezone."""
    utc_now = now or datetime.datetime.now(tz=datetime.UTC)
    if utc_now.tzinfo is None:
        utc_now = utc_now.replace(tzinfo=datetime.UTC)
    kyiv_now = utc_now.astimezone(ZoneInfo("Europe/Kyiv"))
    return kyiv_now.strftime("%Y-%m-%d-%H-%M")


def parse_weather_html(html: str, timestamp: str | None = None) -> dict[str, str]:
    """Extract city name and current temperature from meteo.gov.ua HTML."""
    soup = BeautifulSoup(html, "html.parser")
    city_el = soup.find("div", {"class": "hdr_fr_bl1_sity"})
    temp_el = soup.find(id="curWeatherT")
    if city_el is None or temp_el is None:
        raise ValueError("Could not locate expected weather elements in HTML")
    return {
        "date": timestamp or create_timestamp(),
        "city": city_el.get_text(strip=True),
        "current_weather": temp_el.get_text(strip=True),
    }


def create_csv(
    df: pd.DataFrame,
    filename: str,
    output_dir: str | Path = "result_csv",
    timestamp: str | None = None,
) -> Path:
    """Write ``df`` to a timestamped CSV file under ``output_dir`` and return its path."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    file_timestamp = timestamp or create_timestamp()
    out_path = out_dir / f"{filename}_{file_timestamp}.csv"
    df.to_csv(out_path, index=False, encoding="utf-8")
    return out_path


def main(url: str = KYIV_URL, output_dir: str | Path = "result_csv") -> Path:
    """Fetch Kyiv weather, parse it, and save a timestamped CSV snapshot."""
    html = url_request(url)
    record = parse_weather_html(html)
    weather_df = pd.DataFrame([record])
    out_path = create_csv(
        weather_df, "weather_kyiv", output_dir=output_dir, timestamp=record["date"]
    )
    print(f"File '{out_path}' was created successfully!")
    return out_path


if __name__ == "__main__":
    main()
