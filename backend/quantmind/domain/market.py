from datetime import datetime
from pydantic import BaseModel


class OHLCV(BaseModel):

    timestamp: datetime

    open: float

    high: float

    low: float

    close: float

    volume: float


class NewsArticle(BaseModel):

    title: str

    source: str

    published_at: datetime

    content: str


class EconomicIndicator(BaseModel):

    name: str

    value: float

    timestamp: datetime
