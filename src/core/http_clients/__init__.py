from core.http_clients.httpx import HttpxClient


def httpx() -> HttpxClient:
    """Create httpx client."""
    return HttpxClient()
