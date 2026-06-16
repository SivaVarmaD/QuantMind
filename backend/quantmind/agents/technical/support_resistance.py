from __future__ import annotations

import pandas as pd

from quantmind.agents.technical.schemas import (
    SupportResistanceLevel,
    SupportResistanceOutput,
)

from quantmind.agents.technical.indicators import (
    validate_ohlcv,
)


def _is_support(
    data: pd.DataFrame,
    index: int,
) -> bool:
    """
    Detect local support.
    """

    return (
        data["low"].iloc[index]
        < data["low"].iloc[index - 1]
        and
        data["low"].iloc[index]
        < data["low"].iloc[index + 1]
    )


def _is_resistance(
    data: pd.DataFrame,
    index: int,
) -> bool:
    """
    Detect local resistance.
    """

    return (
        data["high"].iloc[index]
        > data["high"].iloc[index - 1]
        and
        data["high"].iloc[index]
        > data["high"].iloc[index + 1]
    )


def _merge_levels(
    levels: list[float],
    tolerance: float,
) -> list[float]:
    """
    Merge nearby levels.
    """

    if not levels:
        return []

    levels = sorted(levels)

    merged = [levels[0]]

    for level in levels[1:]:

        if (
            abs(
                level
                - merged[-1]
            )
            > tolerance
        ):
            merged.append(level)

    return merged


def detect_support_resistance(
    data: pd.DataFrame,
    tolerance_pct: float = 0.01,
) -> SupportResistanceOutput:
    """
    Detect support and resistance levels.
    """

    validate_ohlcv(data)

    if len(data) < 5:
        raise ValueError(
            "At least 5 periods "
            "are required."
        )

    support_levels = []

    resistance_levels = []

    for i in range(
        1,
        len(data) - 1,
    ):

        if _is_support(
            data,
            i,
        ):
            support_levels.append(
                data["low"].iloc[i]
            )

        if _is_resistance(
            data,
            i,
        ):
            resistance_levels.append(
                data["high"].iloc[i]
            )

    average_price = (
        data["close"]
        .mean()
    )

    tolerance = (
        average_price
        * tolerance_pct
    )

    support_levels = (
        _merge_levels(
            support_levels,
            tolerance,
        )
    )

    resistance_levels = (
        _merge_levels(
            resistance_levels,
            tolerance,
        )
    )

    supports = []

    resistances = []

    for level in support_levels:

        touches = (
            (
                abs(
                    data["low"]
                    - level
                )
                <= tolerance
            )
            .sum()
        )

        supports.append(
            SupportResistanceLevel(
                price=round(
                    level,
                    2,
                ),
                strength=int(
                    touches
                ),
                touches=int(
                    touches
                ),
            )
        )

    for level in resistance_levels:

        touches = (
            (
                abs(
                    data["high"]
                    - level
                )
                <= tolerance
            )
            .sum()
        )

        resistances.append(
            SupportResistanceLevel(
                price=round(
                    level,
                    2,
                ),
                strength=int(
                    touches
                ),
                touches=int(
                    touches
                ),
            )
        )

    return (
        SupportResistanceOutput(
            supports=supports,
            resistances=resistances,
        )
    )
