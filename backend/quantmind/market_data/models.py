from datetime import datetime

from pydantic import BaseModel


class PriceHistoryRequest(BaseModel):

    symbol: str

    start_date: datetime | None = None

    end_date: datetime | None = None

    interval: str = "1d"


class NewsRequest(BaseModel):

    symbol: str

    limit: int = 20


class EconomicIndicatorRequest(BaseModel):

    indicator_name: str
