from pathlib import Path
from datetime import date
from collections.abc import Iterator

def get_missing_campaign_dates(file_path: str | Path) -> Iterator[date]:
    raise NotImplementedError

def campaign_generator(file_path: str | Path, city: str, budget: int) -> Iterator[dict[str, str]]:
    raise NotImplementedError