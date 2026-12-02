import pandas as pd
import pytest
from campaign_analysis.loader import load_campaigns

def test_load_campaigns(campaigns):
    original, path = campaigns
    result = load_campaigns(path)
    assert list(result.columns) == list(original.columns)
    assert len(result) == len(original)
    for column in ('ID Кампании', 'Бюджет', 'Конверсия', 'Доход'):
        assert str(result[column].dtype) == 'int64'
    for column in ('Показы', 'Клики'):
        assert str(result[column].dtype) == 'float64'
    assert pd.api.types.is_datetime64_any_dtype(result['Начальная дата'])
    assert result.loc[0, 'Начальная дата'] == pd.Timestamp('2022-01-01')
    assert result.loc[0, 'Город'] == 'Москва'

def test_missing_column(campaigns):
    df, path = campaigns
    df.drop(columns='Бюджет').to_csv(path, index=False)
    with pytest.raises(ValueError, match='Бюджет'):
        load_campaigns(path)

@pytest.mark.parametrize('column,value', [
    ('Бюджет', 'abc'), ('Бюджет', '1.5'), ('Бюджет', '-1'),
    ('Клики', 'inf'), ('Начальная дата', '2022-02-29'),
    ('Конечная дата', '2021-12-31'), ('Город', ''),
    ('ID Кампании', '2'), ('Показы', '-1'), ('Платформа', '   '),
])
def test_invalid_values(campaigns, column, value):
    df, path = campaigns
    df = df.astype(str)
    df.loc[0, column] = value
    df.to_csv(path, index=False)
    with pytest.raises(ValueError):
        load_campaigns(path)

def test_empty_dataset(campaigns):
    df, path = campaigns
    df.iloc[:0].to_csv(path, index=False)
    assert load_campaigns(path).empty

def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_campaigns(tmp_path / 'missing.csv')
