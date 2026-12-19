"""Runnable offline quickstart for kyiv-weather."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import ukraine_kyiv_weather_scraper as scraper


def main() -> None:
    sample_html = """
    <html><body>
      <div class="hdr_fr_bl1_sity">Kyiv</div>
      <span id="curWeatherT">+5°C</span>
    </body></html>
    """
    record = scraper.parse_weather_html(sample_html, timestamp="2026-12-08-12-00")
    print("Parsed weather record:", record)


if __name__ == "__main__":
    main()
