from types import TracebackType

import pytest

from core import http_clients
from services.speed_meter import SpeedMeterService


def test_measure_sends_sequential_requests_and_formats_report(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []

    class FakeClientRepository:
        def __enter__(self) -> "FakeClientRepository":
            return self

        def __exit__(
            self,
            exc_type: type[BaseException] | None,
            exc_value: BaseException | None,
            traceback: TracebackType | None,
        ) -> None:
            pass

        def download(self, url: str) -> tuple[float, int]:
            calls.append(url)
            return 0.5, 1024 * 1024

    def fake_httpx() -> FakeClientRepository:
        return FakeClientRepository()

    monkeypatch.setattr(http_clients, "httpx", fake_httpx)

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
