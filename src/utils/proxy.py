"""Proxy management for rotating proxies during scraping."""

import random
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


class ProxyManager:
    """Manages proxy rotation for scraping."""

    def __init__(self, proxy_url: Optional[str] = None, proxy_list_file: Optional[str] = None):
        """
        Initialize proxy manager.

        Args:
            proxy_url: Single proxy URL
            proxy_list_file: Path to file containing list of proxy URLs
        """
        self.proxies: List[str] = []
        self.current_index = 0

        if proxy_url:
            self.proxies.append(proxy_url)

        if proxy_list_file:
            self._load_from_file(proxy_list_file)

        if self.proxies:
            logger.info(f"Loaded {len(self.proxies)} proxies")

    def _load_from_file(self, filepath: str):
        """Load proxies from a file (one per line)."""
        try:
            with open(filepath, 'r') as f:
                proxies = [line.strip() for line in f if line.strip()]
                self.proxies.extend(proxies)
        except FileNotFoundError:
            logger.error(f"Proxy file not found: {filepath}")
        except Exception as e:
            logger.error(f"Error loading proxies from file: {e}")

    def get_next_proxy(self) -> Optional[str]:
        """Get the next proxy in rotation."""
        if not self.proxies:
            return None

        proxy = self.proxies[self.current_index]
        self.current_index = (self.current_index + 1) % len(self.proxies)
        return proxy

    def get_random_proxy(self) -> Optional[str]:
        """Get a random proxy from the list."""
        if not self.proxies:
            return None
        return random.choice(self.proxies)

    def mark_failed(self, proxy: str):
        """Mark a proxy as failed and remove it from rotation."""
        if proxy in self.proxies:
            self.proxies.remove(proxy)
            logger.warning(f"Removed failed proxy: {proxy}. Remaining: {len(self.proxies)}")

    def has_proxies(self) -> bool:
        """Check if there are any proxies available."""
        return len(self.proxies) > 0
