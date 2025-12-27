"""Rate limiting functionality to prevent overwhelming the target server."""

import asyncio
import time
from collections import deque
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class RateLimiter:
    """Token bucket rate limiter for controlling request frequency."""

    def __init__(
        self,
        requests_per_minute: int = 20,
        min_delay: float = 2.0,
        max_delay: float = 5.0
    ):
        """
        Initialize rate limiter.

        Args:
            requests_per_minute: Maximum requests allowed per minute
            min_delay: Minimum delay between requests in seconds
            max_delay: Maximum random delay to add
        """
        self.requests_per_minute = requests_per_minute
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.request_times: deque = deque(maxlen=requests_per_minute)
        self._lock = asyncio.Lock()

    async def acquire(self):
        """Acquire permission to make a request, waiting if necessary."""
        async with self._lock:
            now = time.time()

            # Remove requests older than 1 minute
            while self.request_times and now - self.request_times[0] > 60:
                self.request_times.popleft()

            # If we've hit the limit, wait
            if len(self.request_times) >= self.requests_per_minute:
                sleep_time = 60 - (now - self.request_times[0])
                if sleep_time > 0:
                    logger.debug(f"Rate limit reached. Sleeping for {sleep_time:.2f}s")
                    await asyncio.sleep(sleep_time)
                    self.request_times.clear()

            # Add random delay
            import random
            delay = random.uniform(self.min_delay, self.max_delay)
            await asyncio.sleep(delay)

            # Record this request
            self.request_times.append(time.time())

    def reset(self):
        """Reset the rate limiter."""
        self.request_times.clear()


class SyncRateLimiter:
    """Synchronous version of rate limiter for non-async code."""

    def __init__(
        self,
        requests_per_minute: int = 20,
        min_delay: float = 2.0,
        max_delay: float = 5.0
    ):
        """
        Initialize rate limiter.

        Args:
            requests_per_minute: Maximum requests allowed per minute
            min_delay: Minimum delay between requests in seconds
            max_delay: Maximum random delay to add
        """
        self.requests_per_minute = requests_per_minute
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.request_times: deque = deque(maxlen=requests_per_minute)

    def acquire(self):
        """Acquire permission to make a request, waiting if necessary."""
        now = time.time()

        # Remove requests older than 1 minute
        while self.request_times and now - self.request_times[0] > 60:
            self.request_times.popleft()

        # If we've hit the limit, wait
        if len(self.request_times) >= self.requests_per_minute:
            sleep_time = 60 - (now - self.request_times[0])
            if sleep_time > 0:
                logger.debug(f"Rate limit reached. Sleeping for {sleep_time:.2f}s")
                time.sleep(sleep_time)
                self.request_times.clear()

        # Add random delay
        import random
        delay = random.uniform(self.min_delay, self.max_delay)
        time.sleep(delay)

        # Record this request
        self.request_times.append(time.time())

    def reset(self):
        """Reset the rate limiter."""
        self.request_times.clear()
