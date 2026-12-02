# Этап 5 — результаты тестирования

Команда: `pytest -q`

```text
.............................................F                           [100%]
=================================== FAILURES ===================================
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
FAILED tests/test_reports.py::test_report - NotImplementedError
1 failed, 45 passed in 0.52s

```
