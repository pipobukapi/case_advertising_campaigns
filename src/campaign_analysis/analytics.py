from pathlib import Path
import pandas as pd

def get_most_effective_platform(df: pd.DataFrame) -> str:
    raise NotImplementedError  # FR-01

def get_most_successful_campaign_type(df: pd.DataFrame) -> str:
    raise NotImplementedError  # FR-02

def get_most_successful_city(df: pd.DataFrame) -> str:
    raise NotImplementedError  # FR-03

def calculate_platform_city_shares(df: pd.DataFrame) -> pd.DataFrame:
    raise NotImplementedError  # FR-04

def calculate_average_budget(file_path: str | Path, platform: str) -> float:
    raise NotImplementedError  # FR-05

def group_campaign_data(file_path: str | Path) -> list[dict]:
    raise NotImplementedError  # FR-07
