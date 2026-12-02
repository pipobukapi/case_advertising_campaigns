from datetime import date
from campaign_analysis.generators import get_missing_campaign_dates, campaign_generator

def test_dates(campaigns):
    assert list(get_missing_campaign_dates(campaigns[1])) == [date(2022, 1, 2)]

def test_campaigns(campaigns):
    assert list(campaign_generator(campaigns[1], "Москва", 100)) == [
        {"ID Кампании": "3", "Тип": "Контекстная", "Платформа": "Telegram", "Доход": "500"}
    ]

def test_dates_empty(campaigns):
    df, path = campaigns
    df.iloc[:0].to_csv(path, index=False)
    assert list(get_missing_campaign_dates(path)) == []

def test_dates_single_start(campaigns):
    df, path = campaigns
    df.iloc[:1].to_csv(path, index=False)
    assert list(get_missing_campaign_dates(path)) == []

def test_dates_leap_day(campaigns):
    df, path = campaigns
    df['Начальная дата'] = ['2024-03-02', '2024-02-28', '2024-02-28']
    df['Конечная дата'] = '2024-03-05'
    df.to_csv(path, index=False)
    assert list(get_missing_campaign_dates(path)) == [date(2024, 2, 29), date(2024, 3, 1)]

def test_campaigns_numeric_order(campaigns):
    df, path = campaigns
    df['ID Кампании'] = [10, 5, 2]
    df.to_csv(path, index=False)
    result = list(campaign_generator(path, 'Москва', 0))
    assert [row['ID Кампании'] for row in result] == ['2', '10']
    assert all(isinstance(value, str) for row in result for value in row.values())
    assert list(result[0]) == ['ID Кампании', 'Тип', 'Платформа', 'Доход']

def test_campaigns_strict_budget(campaigns):
    assert list(campaign_generator(campaigns[1], 'Москва', 200)) == []

def test_campaigns_unknown_city(campaigns):
    assert list(campaign_generator(campaigns[1], 'Неизвестный город', 0)) == []

def test_generators_are_lazy(tmp_path):
    from types import GeneratorType
    import pytest
    path = tmp_path / 'missing.csv'
    for result in (get_missing_campaign_dates(path), campaign_generator(path, 'Москва', 0)):
        assert isinstance(result, GeneratorType)
        with pytest.raises(FileNotFoundError):
            next(result)
