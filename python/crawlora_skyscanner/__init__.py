"""Typed Skyscanner client for the Crawlora hosted API."""

from .platform import SkyscannerClient, AsyncSkyscannerClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SkyscannerClient
AsyncClient = AsyncSkyscannerClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Skyscanner'
PLATFORM = 'skyscanner'
CONTRACT_REVISION = 'sha256:8ac3ba34f39f3e77ce9ab921146cca489dbe53c3456a41b99b44cec86221b472'

__all__ = [
    "SkyscannerClient", "AsyncSkyscannerClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
