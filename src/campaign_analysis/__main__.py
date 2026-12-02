import argparse
import json
from pathlib import Path

from .loader import load_campaigns
from .analytics import (get_most_effective_platform, get_most_successful_campaign_type,
                        get_most_successful_city, calculate_average_budget, group_campaign_data)
from .generators import get_missing_campaign_dates, campaign_generator
from .reports import write_platform_city_report

def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description='Анализ рекламных кампаний')
    parser.add_argument('--input', type=Path, default=Path('data/raw/campaign_data.csv'))
    parser.add_argument('--output', type=Path, default=Path('reports/platform_city_results.txt'))
    parser.add_argument('--platform', default='Google')
    parser.add_argument('--city', default='Москва')
    parser.add_argument('--budget', type=int, default=25000)
    args = parser.parse_args(argv)
    try:
        if args.input.resolve() == args.output.resolve():
            raise ValueError('Входной и выходной файлы должны различаться')
        df = load_campaigns(args.input)
        result = {
            'most_effective_platform': get_most_effective_platform(df),
            'most_successful_campaign_type': get_most_successful_campaign_type(df),
            'most_successful_city': get_most_successful_city(df),
            'average_budget': calculate_average_budget(args.input, args.platform),
            'missing_dates': [d.isoformat() for d in get_missing_campaign_dates(args.input)],
            'city_totals': group_campaign_data(args.input),
            'campaigns': list(campaign_generator(args.input, args.city, args.budget)),
        }
        write_platform_city_report(df, args.output)
    except (OSError, ValueError) as exc:
        parser.exit(1, f'Ошибка: {exc}\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
