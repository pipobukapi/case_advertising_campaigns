from pathlib import Path
import pandas as pd


def _leader_by_mean_conversion(df: pd.DataFrame, column: str) -> str:
    """Return the group with the highest mean conversion count.

    Ties are resolved by alphabetical group order; empty data raises ValueError.
    """
    means = df.groupby(column, sort=True)["Конверсия"].mean().dropna()
    if means.empty:
        raise ValueError("No valid conversion data")
    return str(means.idxmax())


def get_most_effective_platform(df: pd.DataFrame) -> str:
    return _leader_by_mean_conversion(df, "Платформа")


def get_most_successful_campaign_type(df: pd.DataFrame) -> str:
    return _leader_by_mean_conversion(df, "Тип кампании")


def get_most_successful_city(df: pd.DataFrame) -> str:
    return _leader_by_mean_conversion(df, "Город")


def calculate_platform_city_shares(df: pd.DataFrame) -> pd.DataFrame:
    raise NotImplementedError  # FR-04


def calculate_average_budget(file_path: str | Path, platform: str) -> float:
    raise NotImplementedError  # FR-05


def group_campaign_data(file_path: str | Path) -> list[dict]:
    raise NotImplementedError  # FR-07
