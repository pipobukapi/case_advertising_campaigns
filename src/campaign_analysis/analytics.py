from pathlib import Path
import pandas as pd

from .loader import load_campaigns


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
    grouped = df.groupby(["Платформа", "Город"], sort=False, as_index=False)["Бюджет"].sum()
    totals = grouped.groupby("Платформа", sort=False)["Бюджет"].transform("sum")
    if totals.eq(0).any():
        raise ValueError("Platform total budget is zero")
    grouped["Доля затрат"] = grouped["Бюджет"] / totals * 100
    order = {platform: i for i, platform in enumerate(df["Платформа"].unique())}
    grouped["_order"] = grouped["Платформа"].map(order)
    grouped = grouped.sort_values(["_order", "Доля затрат"], ascending=[True, False], kind="stable")
    grouped["Доля затрат"] = grouped["Доля затрат"].round(2)
    return grouped.drop(columns="_order").reset_index(drop=True)


def calculate_average_budget(file_path: str | Path, platform: str) -> float:
    df = load_campaigns(file_path)
    budgets = df.loc[df["Платформа"] == platform, "Бюджет"]
    if budgets.empty:
        raise ValueError(f"No campaigns for platform: {platform}")
    return round(float(budgets.mean()), 2)


def group_campaign_data(file_path: str | Path) -> list[dict]:
    df = load_campaigns(file_path)
    grouped = df.groupby("Город", sort=True)[["Клики", "Бюджет"]].sum()
    return [
        {"Город": city, "Количество кликов": float(clicks), "Суммарный бюджет": int(budget)}
        for city, clicks, budget in grouped.itertuples(name=None)
    ]
