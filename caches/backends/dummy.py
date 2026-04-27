from inspect import isawaitable
from typing import Any, Awaitable, Dict, Iterable, Mapping, Optional, Union

from ..types import Serializable
from .base import BaseBackend


class DummyBackend(BaseBackend):
    async def connect(self):
        pass

    async def disconnect(self):
        pass

    async def get(self, key: str, default: Any) -> Any:
        pass

    async def set(
        self,
        key: str,
        value: Serializable,
        *,
        ttl: Optional[int],  # pylint: disable=unused-argument
    ) -> Any:
        pass

    async def add(
        self,
        key: str,
        value: Serializable,
        *,
        ttl: Optional[int],  # pylint: disable=unused-argument
    ) -> bool:
        pass

    async def get_or_set(
        self,
        key: str,
        default: Union[Awaitable[Serializable], Serializable],
        *,
        ttl: Optional[int],  # pylint: disable=unused-argument
    ) -> Any:
        pass

    async def get_many(self, keys: Iterable[str]) -> Dict[str, Any]:
        pass

    async def set_many(
        self,
        mapping: Mapping[str, Serializable],
        *,
        ttl: Optional[int],  # pylint: disable=unused-argument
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
        raise ValueError(f"'{key}' is not set in the cache")

    async def decr(self, key: str, delta: Union[float, int]) -> Union[float, int]:
        raise ValueError(f"'{key}' is not set in the cache")
