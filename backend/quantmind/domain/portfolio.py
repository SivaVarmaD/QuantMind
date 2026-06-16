from pydantic import BaseModel


class Position(BaseModel):

    symbol: str

    quantity: float

    average_cost: float


class Portfolio(BaseModel):

    positions: list[Position]

    cash_balance: float
