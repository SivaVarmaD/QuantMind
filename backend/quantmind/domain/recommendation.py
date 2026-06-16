from datetime import datetime

from pydantic import BaseModel

from quantmind.domain.enums import TradingSignal


class Recommendation(BaseModel):

    asset: str

    recommendation: TradingSignal

    confidence: float

    rationale: str

    generated_at: datetime
