from campaign_analysis.analytics import *

def test_platform(campaigns):
    assert get_most_effective_platform(campaigns[0]) == "Telegram"

def test_type(campaigns):
    assert get_most_successful_campaign_type(campaigns[0]) == "Контекстная"

def test_city(campaigns):
    assert get_most_successful_city(campaigns[0]) == "Москва"

def test_budget(campaigns):
    assert calculate_average_budget(campaigns[1], "Google") == 200.0

def test_group(campaigns):
    assert group_campaign_data(campaigns[1]) == [
        {"Город": "Казань", "Количество кликов": 30.0, "Суммарный бюджет": 300},
        {"Город": "Москва", "Количество кликов": 60.0, "Суммарный бюджет": 300},
    ]

import pandas as pd
import pytest

@pytest.mark.parametrize("column, function", [
    ("Платформа", get_most_effective_platform),
    ("Тип кампании", get_most_successful_campaign_type),
    ("Город", get_most_successful_city),
])
def test_leader_uses_mean(column, function):
    df = pd.DataFrame({column: ["A", "A", "B"], "Конверсия": [6, 6, 10]})
    assert function(df) == "B"

@pytest.mark.parametrize("column, function", [
    ("Платформа", get_most_effective_platform),
    ("Тип кампании", get_most_successful_campaign_type),
    ("Город", get_most_successful_city),
])
def test_leader_tie(column, function):
    df = pd.DataFrame({column: ["B", "A"], "Конверсия": [10, 10]})
    assert function(df) == "A"

@pytest.mark.parametrize("column, function", [
    ("Платформа", get_most_effective_platform),
    ("Тип кампании", get_most_successful_campaign_type),
    ("Город", get_most_successful_city),
])
def test_leader_empty(column, function):
    df = pd.DataFrame({column: pd.Series(dtype=str), "Конверсия": pd.Series(dtype=float)})
    with pytest.raises(ValueError):
        function(df)
