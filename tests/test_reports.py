from campaign_analysis.reports import write_platform_city_report

def test_report(campaigns, tmp_path):
    path = tmp_path / "platform_city_results.txt"
    write_platform_city_report(campaigns[0], path)
    result = path.read_text(encoding="utf-8")
    assert result.index("Для группы Google:") < result.index("Для группы Telegram:")
    assert result.index("Город: Казань") < result.index("Город: Москва")
    assert "75.0%" in result or "75.00%" in result

def test_exact_report_format(campaigns, tmp_path):
    path = tmp_path / "nested" / "report.txt"
    write_platform_city_report(campaigns[0], path)
    assert path.read_bytes() == (
        "Для группы Google:\n"
        "- Город: Казань, доля затрат на рекламу: 75.0%\n"
        "- Город: Москва, доля затрат на рекламу: 25.0%\n"
        "Для группы Telegram:\n"
        "- Город: Москва, доля затрат на рекламу: 100.0%\n"
    ).encode("utf-8")

def test_report_rounding_and_order(tmp_path):
    import pandas as pd
    df = pd.DataFrame({"Платформа": ["Z", "A", "Z", "Z"],
                       "Город": ["X", "X", "Y", "W"],
                       "Бюджет": [162, 1, 675, 163]})
    path = tmp_path / "report.txt"
    write_platform_city_report(df, path)
    assert path.read_text(encoding="utf-8") == (
        "Для группы Z:\n"
        "- Город: Y, доля затрат на рекламу: 67.5%\n"
        "- Город: W, доля затрат на рекламу: 16.3%\n"
        "- Город: X, доля затрат на рекламу: 16.2%\n"
        "Для группы A:\n"
        "- Город: X, доля затрат на рекламу: 100.0%\n"
    )

def test_empty_report_overwrites_existing_file(campaigns, tmp_path):
    path = tmp_path / "report.txt"
    path.write_text("old", encoding="utf-8")
    write_platform_city_report(campaigns[0].iloc[:0], path)
    assert path.read_bytes() == b""

def test_report_zero_budget_does_not_overwrite(campaigns, tmp_path):
    import pytest
    df = campaigns[0].assign(Бюджет=0)
    path = tmp_path / "report.txt"
    path.write_text("old", encoding="utf-8")
    with pytest.raises(ValueError):
        write_platform_city_report(df, path)
    assert path.read_text(encoding="utf-8") == "old"
