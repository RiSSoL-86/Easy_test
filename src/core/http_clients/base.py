from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from types import TracebackType
    from typing import Self


class BaseClient(ABC):
    """Download client interface."""

    def __enter__(self) -> "Self":
        """Enter client context."""
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: "TracebackType | None",
    ) -> None:
        """Close client context."""
        self.close()

    @abstractmethod
    def download(self, url: str) -> tuple[float, int]:
        """Download URL."""
        pass

    @abstractmethod
    def close(self) -> None:
        """Close client."""
        pass
