from __future__ import annotations


def percentage_score(
    value: float,
    excellent: float,
    acceptable: float,
    inverse: bool = False,
) -> int:
    """
    Convert financial metrics into a
    normalized score between 0 and 100.
    """

    if inverse:

        if value <= excellent:
            return 100

        if value >= acceptable:
            return 0

        return int(
            100
            * (
                acceptable
                - value
            )
            / (
                acceptable
                - excellent
            )
        )

    if value >= excellent:
        return 100

    if value <= acceptable:
        return 0

    return int(
        100
        * (
            value
            - acceptable
        )
        / (
            excellent
            - acceptable
        )
    )
