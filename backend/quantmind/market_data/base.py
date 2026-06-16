from abc import ABC
from abc import abstractmethod
from typing import Generic
from typing import TypeVar


T = TypeVar("T")


class MarketDataProvider(ABC, Generic[T]):

    @abstractmethod
    async def fetch(
        self,
        symbol: str,
    ) -> T:
        raise NotImplementedError
