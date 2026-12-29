"""Typed Cotopaxi client for the Crawlora hosted API."""

from .platform import CotopaxiClient, AsyncCotopaxiClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CotopaxiClient
AsyncClient = AsyncCotopaxiClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Cotopaxi'
PLATFORM = 'cotopaxi'
CONTRACT_REVISION = 'sha256:e54861ea8068cbea37afc82c9c14daa2db7e242a5ae25630be8ead1fe710a785'

__all__ = [
    "CotopaxiClient", "AsyncCotopaxiClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
