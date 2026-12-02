from datetime import date
from campaign_analysis.generators import get_missing_campaign_dates, campaign_generator

def test_dates(campaigns):
    assert list(get_missing_campaign_dates(campaigns[1])) == [date(2022, 1, 2)]

def test_campaigns(campaigns):
    assert list(campaign_generator(campaigns[1], "Москва", 100)) == [
        {"ID Кампании": "3", "Тип": "Контекстная", "Платформа": "Telegram", "Доход": "500"}
    ]
