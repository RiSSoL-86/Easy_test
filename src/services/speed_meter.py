from typing import final

from core import http_clients
from core.download_repository import DownloadRepository
from core.helpers import format_result


@final
class SpeedMeterService:
    """Measure download speed."""

    @staticmethod
    def measure(image_url: str, request_count: int) -> str:
        """Measure URL download speed."""
        if request_count <= 0:
            message = "request_count must be greater than 0"
            raise ValueError(message)

        total_elapsed_seconds = 0.0
        total_downloaded_bytes = 0

        with http_clients.httpx() as client:
            repository = DownloadRepository(client)
            for _ in range(request_count):
                elapsed_seconds, downloaded_bytes = repository.download(image_url)
                total_elapsed_seconds += elapsed_seconds
                total_downloaded_bytes += downloaded_bytes

        return format_result(
            url=image_url,
            request_count=request_count,
            total_elapsed_seconds=total_elapsed_seconds,
            total_downloaded_bytes=total_downloaded_bytes,
        )
