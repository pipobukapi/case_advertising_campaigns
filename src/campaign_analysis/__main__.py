from pathlib import Path
from .loader import load_campaigns
from .analytics import get_most_effective_platform, get_most_successful_campaign_type, get_most_successful_city
from .reports import write_platform_city_report


def main() -> None:
    df = load_campaigns(Path("data/raw/campaign_data.csv"))
    most_effective_platform = get_most_effective_platform(df)
    most_successful_campaign_type = get_most_successful_campaign_type(df)
    most_successful_city = get_most_successful_city(df)
    print(most_effective_platform, most_successful_campaign_type, most_successful_city, sep="\n")
    write_platform_city_report(df, Path("reports/platform_city_results.txt"))


if __name__ == "__main__":
    main()
