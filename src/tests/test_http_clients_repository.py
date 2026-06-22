from core import http_clients
from core.http_clients.base import BaseClient
from core.http_clients.httpx import HttpxClient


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


def test_base_client_repository_context_manager_closes_client() -> None:
    """Context manager closes client."""
    client = FakeClient()

    with client as entered_client:
        assert entered_client is client
        assert client.closed is False

    assert client.closed is True


def test_httpx_factory_returns_httpx_client_repository() -> None:
    """Factory returns httpx repository."""
    client = http_clients.httpx()

    try:
        assert isinstance(client, HttpxClient)
    finally:
        client.close()
