from campaign_analysis.reports import write_platform_city_report

def test_report(campaigns, tmp_path):
    path = tmp_path / "platform_city_results.txt"
    write_platform_city_report(campaigns[0], path)
    result = path.read_text(encoding="utf-8")
    assert result.index("Для группы Google:") < result.index("Для группы Telegram:")
    assert result.index("Город: Казань") < result.index("Город: Москва")
    assert "75.0%" in result or "75.00%" in result
