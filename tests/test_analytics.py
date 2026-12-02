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
