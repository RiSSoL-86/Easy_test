import pytest

import services.speed_meter as speed_meter_module
from services.speed_meter import SpeedMeterService


def test_measure_sends_sequential_requests_and_formats_report(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []

    class FakeDownloadRepository:
        def __init__(self, client: object) -> None:
            self._client = client

        def download(self, url: str) -> tuple[float, int]:
            calls.append(url)
            return 0.5, 1024 * 1024

    monkeypatch.setattr(speed_meter_module, "DownloadRepository", FakeDownloadRepository)

    report = SpeedMeterService().measure("https://example.com/heavy-image.jpg", 3)

    assert calls == [
        "https://example.com/heavy-image.jpg",
        "https://example.com/heavy-image.jpg",
        "https://example.com/heavy-image.jpg",
    ]
    assert "Average request time: 0.500 s" in report
    assert "Requests: 3" in report
    assert "Downloaded: 3.00 MiB" in report
    assert "Speed: 2.00 MiB/s" in report


def test_measure_rejects_invalid_request_count() -> None:
    with pytest.raises(ValueError, match="request_count must be greater than 0"):
        SpeedMeterService().measure("https://example.com/heavy-image.jpg", 0)
