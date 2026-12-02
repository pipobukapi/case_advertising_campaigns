from pathlib import Path
import pandas as pd

from .analytics import calculate_platform_city_shares

def write_platform_city_report(df: pd.DataFrame, output_path: str | Path) -> None:
    shares = calculate_platform_city_shares(df)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as file:
        for platform, group in shares.groupby("Платформа", sort=False):
            file.write(f"Для группы {platform}:\n")
            for city, share in group[["Город", "Доля затрат"]].itertuples(index=False, name=None):
                file.write(f"- Город: {city}, доля затрат на рекламу: {float(share)}%\n")
