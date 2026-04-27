import asyncio
from inspect import isawaitable
from typing import Any, Awaitable, Dict, Iterable, Mapping, Optional, Union

import aioredis

from ..types import Serializable
from ..core import CacheURL
from .base import BaseBackend


class RedisBackend(BaseBackend):
    _pool: aioredis.RedisConnection

    def __init__(self, cache_url: Union[CacheURL, str], **options: Any) -> None:
        self._cache_url = CacheURL(cache_url)
        self._options = options
        self._pool = None

    def _get_connection_kwargs(self) -> dict:
        pass

    async def connect(self):
        # pylint: disable=attribute-defined-outside-init
        pass

    async def disconnect(self):
        pass

    async def get(self, key: str, default: Any) -> Any:
        pass

    async def set(self, key: str, value: Serializable, *, ttl: Optional[int]) -> Any:
        pass

    async def add(self, key: str, value: Serializable, *, ttl: Optional[int]):
        pass

    async def get_or_set(
        self, key: str, default: Union[Awaitable[Serializable], Serializable], *, ttl: Optional[int]
    ) -> Any:
        pass

    async def get_many(self, keys: Iterable[str]) -> Dict[str, Any]:
        pass

    async def set_many(
        self, mapping: Mapping[str, Serializable], *, ttl: Optional[int]
    ):
        pass

    async def delete(self, key: str):
        pass

    async def delete_many(self, keys: Iterable[str]):
        pass

    async def clear(self):
        pass

    async def touch(self, key: str, ttl: Optional[int]) -> bool:
        pass

    async def incr(self, key: str, delta: Union[float, int]) -> Union[float, int]:
        pass

    async def decr(self, key: str, delta: Union[float, int]) -> Union[float, int]:
        pass
