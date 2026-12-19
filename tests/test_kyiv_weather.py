"""Offline unit tests for ukraine_kyiv_weather_scraper."""

from __future__ import annotations

import datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

import ukraine_kyiv_weather_scraper as scraper

SAMPLE_HTML = """
<html>
  <body>
    <div class="hdr_fr_bl1_sity">Kyiv</div>
    <span id="curWeatherT">+12°C</span>
  </body>
</html>
"""


def test_create_timestamp_uses_kyiv_timezone() -> None:
    utc_dt = datetime.datetime(2026, 12, 8, 10, 30, tzinfo=datetime.UTC)
    # In December, Kyiv is UTC+2 -> 12:30
    assert scraper.create_timestamp(utc_dt) == "2026-12-08-12-30"


def test_parse_weather_html_extracts_fields() -> None:
    record = scraper.parse_weather_html(SAMPLE_HTML, timestamp="2026-12-08-12-30")
    assert record == {
        "date": "2026-12-08-12-30",
        "city": "Kyiv",
        "current_weather": "+12°C",
    }


def test_parse_weather_html_raises_on_missing_elements() -> None:
    with pytest.raises(ValueError, match="expected weather elements"):
        scraper.parse_weather_html("<html><body><p>Empty</p></body></html>")


def test_create_csv_writes_file(tmp_path: Path) -> None:
    df = pd.DataFrame(
        [{"date": "2026-12-08-12-30", "city": "Kyiv", "current_weather": "+12°C"}]
    )
    out_path = scraper.create_csv(
        df, "weather_kyiv", output_dir=tmp_path, timestamp="2026-12-08-12-30"
    )
    assert out_path.exists()
    loaded = pd.read_csv(out_path)
    assert loaded.loc[0, "city"] == "Kyiv"


def test_main_with_mocked_urlopen(tmp_path: Path) -> None:
    mock_resp = MagicMock()
    mock_resp.status = 200
    mock_resp.read.return_value = SAMPLE_HTML.encode("utf-8")
    mock_resp.__enter__.return_value = mock_resp

    with patch("urllib.request.urlopen", return_value=mock_resp):
        out_path = scraper.main(output_dir=tmp_path)

    assert out_path.exists()
    assert out_path.name.startswith("weather_kyiv_")
