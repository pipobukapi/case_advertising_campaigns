from pathlib import Path
from datetime import date, timedelta
from collections.abc import Iterator

from .loader import load_campaigns

def get_missing_campaign_dates(file_path: str | Path) -> Iterator[date]:
    df = load_campaigns(file_path)
    # A set stores unique launch dates and speeds up membership checks.
    starts = set(df['Начальная дата'].dt.date)
    if not starts:
        return
    # The date range is bounded by the first and last campaign launch dates.
    current, end = min(starts), max(starts)
    # The final date is already present in the data, so exclude it from the loop.
    while current < end:
        if current not in starts:
            # Yield each missing date without building a list.
            yield current
        # timedelta handles month boundaries and leap years.
        current += timedelta(days=1)

def campaign_generator(file_path: str | Path, city: str, budget: int) -> Iterator[dict[str, str]]:
    df = load_campaigns(file_path)
    # Select campaigns in the requested city with budgets strictly above the threshold.
    selected = df.loc[(df['Город'] == city) & (df['Бюджет'] > budget)]
    # Keep only the fields required by the assignment.
    columns = ['ID Кампании', 'Тип кампании', 'Платформа', 'Доход']
    # Sort numeric IDs before converting values to strings.
    for campaign_id, kind, platform, revenue in selected.sort_values('ID Кампании')[columns].itertuples(index=False, name=None):
        yield {'ID Кампании': str(campaign_id), 'Тип': str(kind),
               'Платформа': str(platform), 'Доход': str(revenue)}
