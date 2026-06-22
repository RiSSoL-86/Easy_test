from typing import final

from core.http_clients.base import BaseClient


@final
class DownloadRepository:
    """Download data source."""

    def __init__(self, client: BaseClient) -> None:
        """Store download client."""
        self._client = client

    def download(self, url: str) -> tuple[float, int]:
        """Download URL."""
        return self._client.download(url)
