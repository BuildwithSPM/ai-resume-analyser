from dataclasses import dataclass


@dataclass(frozen=True)
class CacheConfig:
    """Configuration for caching behavior."""

    enabled: bool  # whether caching is enabled in the application
    ttl_seconds: int  # cache entry time-to-live in seconds