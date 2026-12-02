from pathlib import Path
import pandas as pd

from .analytics import calculate_platform_city_shares

def write_platform_city_report(df: pd.DataFrame, output_path: str | Path) -> None:
    # Reuse the analytics function instead of duplicating share calculations.
    shares = calculate_platform_city_shares(df)
    path = Path(output_path)
    # Create parent directories if they do not already exist.
    path.parent.mkdir(parents=True, exist_ok=True)
    # UTF-8 and LF ensure consistent report formatting across operating systems.
    with path.open("w", encoding="utf-8", newline="\n") as file:
        # sort=False preserves the platform order produced by the analytics function.
        for platform, group in shares.groupby("Платформа", sort=False):
            file.write(f"Для группы {platform}:\n")
            for city, share in group[["Город", "Доля затрат"]].itertuples(index=False, name=None):
                # Float formatting preserves the percentage format used in the reference report.
                file.write(f"- Город: {city}, доля затрат на рекламу: {float(share)}%\n")
