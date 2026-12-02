# Проверка стартового каркаса

Команда: `python -m pytest -q`.

Первоначально: 3 ошибки импорта при сборе. Исправление: `pythonpath = ["src"]` в pyproject.toml.

Повторный запуск: 8 failed, 0 ошибок сбора. Все падения вызваны NotImplementedError. Исходные тесты и функции не изменены.

Загрузка CSV и эталонов: URLError, Temporary failure in name resolution.

```text
FFFFFFFF                                                                 [100%]
=================================== FAILURES ===================================
________________________________ test_platform _________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ....0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_platform0/campaign_data.csv'))

    def test_platform(campaigns):
>       assert get_most_effective_platform(campaigns[0]) == "Telegram"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_analytics.py:5: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

df =    ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  .....  30.0        20    400
2            3     2022-01-03    2022-01-06  ...  40.0        40    500

[3 rows x 11 columns]

    def get_most_effective_platform(df: pd.DataFrame) -> str:
>       raise NotImplementedError  # FR-01
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/analytics.py:6: NotImplementedError
__________________________________ test_type ___________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ...  40.0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_type0/campaign_data.csv'))

    def test_type(campaigns):
>       assert get_most_successful_campaign_type(campaigns[0]) == "Контекстная"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_analytics.py:9: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

df =    ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  .....  30.0        20    400
2            3     2022-01-03    2022-01-06  ...  40.0        40    500

[3 rows x 11 columns]

    def get_most_successful_campaign_type(df: pd.DataFrame) -> str:
>       raise NotImplementedError  # FR-02
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/analytics.py:10: NotImplementedError
__________________________________ test_city ___________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ...  40.0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_city0/campaign_data.csv'))

    def test_city(campaigns):
>       assert get_most_successful_city(campaigns[0]) == "Москва"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_analytics.py:13: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

df =    ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  .....  30.0        20    400
2            3     2022-01-03    2022-01-06  ...  40.0        40    500

[3 rows x 11 columns]

    def get_most_successful_city(df: pd.DataFrame) -> str:
>       raise NotImplementedError  # FR-03
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/analytics.py:14: NotImplementedError
_________________________________ test_budget __________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ...40.0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_budget0/campaign_data.csv'))

    def test_budget(campaigns):
>       assert calculate_average_budget(campaigns[1], "Google") == 200.0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_analytics.py:17: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

file_path = PosixPath('/tmp/pytest-of-root/pytest-0/test_budget0/campaign_data.csv')
platform = 'Google'

    def calculate_average_budget(file_path: str | Path, platform: str) -> float:
>       raise NotImplementedError  # FR-05
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/analytics.py:22: NotImplementedError
__________________________________ test_group __________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ... 40.0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_group0/campaign_data.csv'))

    def test_group(campaigns):
>       assert group_campaign_data(campaigns[1]) == [
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            {"Город": "Казань", "Количество кликов": 30.0, "Суммарный бюджет": 300},
            {"Город": "Москва", "Количество кликов": 60.0, "Суммарный бюджет": 300},
        ]

tests/test_analytics.py:21: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

file_path = PosixPath('/tmp/pytest-of-root/pytest-0/test_group0/campaign_data.csv')

    def group_campaign_data(file_path: str | Path) -> list[dict]:
>       raise NotImplementedError  # FR-07
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/analytics.py:26: NotImplementedError
__________________________________ test_dates __________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ... 40.0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_dates0/campaign_data.csv'))

    def test_dates(campaigns):
>       assert list(get_missing_campaign_dates(campaigns[1])) == [date(2022, 1, 2)]
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_generators.py:6: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

file_path = PosixPath('/tmp/pytest-of-root/pytest-0/test_dates0/campaign_data.csv')

    def get_missing_campaign_dates(file_path: str | Path) -> Iterator[date]:
>       raise NotImplementedError  # FR-06: реализовать через yield
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/generators.py:7: NotImplementedError
________________________________ test_campaigns ________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ...0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_campaigns0/campaign_data.csv'))

    def test_campaigns(campaigns):
>       assert list(campaign_generator(campaigns[1], "Москва", 100)) == [
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            {"ID Кампании": "3", "Тип": "Контекстная", "Платформа": "Telegram", "Доход": "500"}
        ]

tests/test_generators.py:10: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

file_path = PosixPath('/tmp/pytest-of-root/pytest-0/test_campaigns0/campaign_data.csv')
city = 'Москва', budget = 100

    def campaign_generator(file_path: str | Path, city: str, budget: int) -> Iterator[dict[str, str]]:
>       raise NotImplementedError  # FR-08: реализовать через yield
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/generators.py:11: NotImplementedError
_________________________________ test_report __________________________________

campaigns = (   ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  ...40.0        40    500

[3 rows x 11 columns], PosixPath('/tmp/pytest-of-root/pytest-0/test_report0/campaign_data.csv'))
tmp_path = PosixPath('/tmp/pytest-of-root/pytest-0/test_report0')

    def test_report(campaigns, tmp_path):
        path = tmp_path / "platform_city_results.txt"
>       write_platform_city_report(campaigns[0], path)

tests/test_reports.py:6: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

df =    ID Кампании Начальная дата Конечная дата  ... Клики Конверсия  Доход
0            1     2022-01-01    2022-01-05  .....  30.0        20    400
2            3     2022-01-03    2022-01-06  ...  40.0        40    500

[3 rows x 11 columns]
output_path = PosixPath('/tmp/pytest-of-root/pytest-0/test_report0/platform_city_results.txt')

    def write_platform_city_report(df: pd.DataFrame, output_path: str | Path) -> None:
        """Записать platform_city_results.txt согласно формату задания."""
>       raise NotImplementedError  # FR-04
        ^^^^^^^^^^^^^^^^^^^^^^^^^
E       NotImplementedError

src/campaign_analysis/reports.py:7: NotImplementedError
=========================== short test summary info ============================
FAILED tests/test_analytics.py::test_platform - NotImplementedError
FAILED tests/test_analytics.py::test_type - NotImplementedError
FAILED tests/test_analytics.py::test_city - NotImplementedError
FAILED tests/test_analytics.py::test_budget - NotImplementedError
FAILED tests/test_analytics.py::test_group - NotImplementedError
FAILED tests/test_generators.py::test_dates - NotImplementedError
FAILED tests/test_generators.py::test_campaigns - NotImplementedError
FAILED tests/test_reports.py::test_report - NotImplementedError
8 failed in 0.17s

```
