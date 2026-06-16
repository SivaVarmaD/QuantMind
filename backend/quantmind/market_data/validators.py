import pandas as pd


REQUIRED_PRICE_COLUMNS = {
    "open",
    "high",
    "low",
    "close",
    "volume",
}


def validate_price_frame(
    frame: pd.DataFrame,
) -> None:

    missing = REQUIRED_PRICE_COLUMNS - set(
        frame.columns
    )

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

    if frame.empty:
        raise ValueError(
            "Price dataframe is empty."
        )
