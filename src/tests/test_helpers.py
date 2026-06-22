from core.helpers import format_result


def test_format_result_calculates_expected_values() -> None:
    """Report contains calculated metrics."""
    report = format_result(
        url="https://example.com/file.jpg",
        request_count=2,
        total_elapsed_seconds=4.0,
        total_downloaded_bytes=2 * 1024 * 1024,
    )

    assert "URL: https://example.com/file.jpg" in report
    assert "Requests: 2" in report
    assert "Average request time: 2.000 s" in report
    assert "Downloaded: 2.00 MiB" in report
    assert "Speed: 0.50 MiB/s (4.19 Mbit/s)" in report
