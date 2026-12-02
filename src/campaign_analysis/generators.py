from pathlib import Path
from datetime import date, timedelta
from collections.abc import Iterator

from .loader import load_campaigns

def get_missing_campaign_dates(file_path: str | Path) -> Iterator[date]:
    df = load_campaigns(file_path)
    starts = set(df['Начальная дата'].dt.date)
    if not starts:
        return
    current, end = min(starts), max(starts)
    while current < end:
        if current not in starts:
            yield current
        current += timedelta(days=1)

def campaign_generator(file_path: str | Path, city: str, budget: int) -> Iterator[dict[str, str]]:
    df = load_campaigns(file_path)
    selected = df.loc[(df['Город'] == city) & (df['Бюджет'] > budget)]
    columns = ['ID Кампании', 'Тип кампании', 'Платформа', 'Доход']
    for campaign_id, kind, platform, revenue in selected.sort_values('ID Кампании')[columns].itertuples(index=False, name=None):
        yield {'ID Кампании': str(campaign_id), 'Тип': str(kind),
               'Платформа': str(platform), 'Доход': str(revenue)}
