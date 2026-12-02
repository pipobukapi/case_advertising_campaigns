import json
import os
import subprocess
import sys
from pathlib import Path

from campaign_analysis.__main__ import main

def test_full_pipeline(campaigns, tmp_path, capsys):
    _, source = campaigns
    report = tmp_path / 'out' / 'report.txt'
    main(['--input', str(source), '--output', str(report), '--budget', '100'])
    result = json.loads(capsys.readouterr().out)
    assert result == {
        'most_effective_platform': 'Telegram',
        'most_successful_campaign_type': 'Контекстная',
        'most_successful_city': 'Москва',
        'average_budget': 200.0,
        'missing_dates': ['2022-01-02'],
        'city_totals': [
            {'Город': 'Казань', 'Количество кликов': 30.0, 'Суммарный бюджет': 300},
            {'Город': 'Москва', 'Количество кликов': 60.0, 'Суммарный бюджет': 300}],
        'campaigns': [{'ID Кампании': '3', 'Тип': 'Контекстная', 'Платформа': 'Telegram', 'Доход': '500'}],
    }
    assert report.read_text(encoding='utf-8') == ('Для группы Google:\n- Город: Казань, доля затрат на рекламу: 75.0%\n- Город: Москва, доля затрат на рекламу: 25.0%\nДля группы Telegram:\n- Город: Москва, доля затрат на рекламу: 100.0%\n')

def run_cli(*args):
    env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1] / 'src'), PYTHONIOENCODING='utf-8')
    return subprocess.run([sys.executable, '-m', 'campaign_analysis', *map(str, args)], env=env, capture_output=True, encoding='utf-8')

def test_cli_module(campaigns, tmp_path):
    result = run_cli('--input', campaigns[1], '--output', tmp_path / 'report.txt')
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)['average_budget'] == 200.0

def test_cli_missing_file(tmp_path):
    result = run_cli('--input', tmp_path / 'missing.csv')
    assert result.returncode == 1
    assert 'Ошибка:' in result.stderr
    assert 'Traceback' not in result.stderr

def test_cli_preserves_input(campaigns):
    path = campaigns[1]
    before = path.read_bytes()
    result = run_cli('--input', path, '--output', path)
    assert result.returncode == 1
    assert path.read_bytes() == before
