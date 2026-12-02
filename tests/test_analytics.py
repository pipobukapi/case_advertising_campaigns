from campaign_analysis.analytics import *

def test_platform(campaigns):
    assert get_most_effective_platform(campaigns[0]) == "Telegram"

def test_type(campaigns):from campaign_analysis.analytics import *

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

def test_shares_order_and_totals(campaigns):
    result = calculate_platform_city_shares(campaigns[0])
    assert result.to_dict('records') == [
        {'Платформа': 'Google', 'Город': 'Казань', 'Бюджет': 300, 'Доля затрат': 75.0},
        {'Платформа': 'Google', 'Город': 'Москва', 'Бюджет': 100, 'Доля затрат': 25.0},
        {'Платформа': 'Telegram', 'Город': 'Москва', 'Бюджет': 200, 'Доля затрат': 100.0},
    ]

def test_shares_aggregate_and_round():
    df = pd.DataFrame({'Платформа': ['Z', 'A', 'Z', 'Z'], 'Город': ['X', 'Y', 'X', 'Y'], 'Бюджет': [1, 5, 1, 1]})
    result = calculate_platform_city_shares(df)
    assert result['Платформа'].tolist() == ['Z', 'Z', 'A']
    assert result['Бюджет'].tolist() == [2, 1, 5]
    assert result['Доля затрат'].tolist() == [66.67, 33.33, 100.0]

def test_shares_zero_budget():
    df = pd.DataFrame({'Платформа': ['A'], 'Город': ['X'], 'Бюджет': [0]})
    with pytest.raises(ValueError):
        calculate_platform_city_shares(df)

def test_shares_empty(campaigns):
    assert calculate_platform_city_shares(campaigns[0].iloc[:0]).empty

def test_budget_unknown(campaigns):
    with pytest.raises(ValueError):
        calculate_average_budget(campaigns[1], 'Unknown')

def test_budget_rounding(campaigns):
    df, path = campaigns
    df['Платформа'] = 'Google'
    df['Бюджет'] = [1, 1, 2]
    df.to_csv(path, index=False)
    assert calculate_average_budget(path, 'Google') == 1.33

def test_group_types_and_key_order(campaigns):
    for row in group_campaign_data(campaigns[1]):
        assert list(row) == ['Город', 'Количество кликов', 'Суммарный бюджет']
        assert type(row['Количество кликов']) is float
        assert type(row['Суммарный бюджет']) is int

def test_group_empty(campaigns):
    df, path = campaigns
    df.iloc[:0].to_csv(path, index=False)
    assert group_campaign_data(path) == []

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
