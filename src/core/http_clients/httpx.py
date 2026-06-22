from typing import final, override

import httpx as httpx_lib

from app_settings.config import settings
from core.http_clients.base import BaseClient


@final
class HttpxClient(BaseClient):
    """httpx download client."""

    def __init__(self) -> None:
        """Create inner httpx client."""
        self._client = httpx_lib.Client(
            follow_redirects=True,
            headers={
                "User-Agent": settings.USER_AGENT,
            },
            timeout=settings.REQUEST_TIMEOUT_SECONDS,
        )

    @override
    def download(self, url: str) -> tuple[float, int]:
        """Download URL."""
        response = self._client.get(url)
        response.raise_for_status()

        return response.elapsed.total_seconds(), response.num_bytes_downloaded

    @override
    def close(self) -> None:
        """Close inner client."""
        self._client.close()
