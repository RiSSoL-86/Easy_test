from core.download_repository import DownloadRepository
from core.http_clients.base import BaseClient


class FakeClient(BaseClient):
    """Test download client."""

    def __init__(self) -> None:
        """Create fake client."""
        self.urls: list[str] = []
        self.closed = False

    def download(self, url: str) -> tuple[float, int]:
        """Store URL and return result."""
        self.urls.append(url)
        return 0.25, 512

    def close(self) -> None:
        """Mark client as closed."""
        self.closed = True


def test_download_repository_delegates_to_client() -> None:
    """Repository calls client."""
    client = FakeClient()
    repository = DownloadRepository(client)

    result = repository.download("https://example.com/file.jpg")

    assert result == (0.25, 512)
    assert client.urls == ["https://example.com/file.jpg"]


def test_base_client_context_manager_closes_client() -> None:
    """Context manager closes client."""
    client = FakeClient()

    with client as entered_client:
        assert entered_client is client
        assert client.closed is False

    assert client.closed is True
