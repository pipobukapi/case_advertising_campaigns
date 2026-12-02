from pathlib import Path

import numpy as np
import pandas as pd

INTEGER_COLUMNS = ('ID Кампании', 'Бюджет', 'Конверсия', 'Доход')
FLOAT_COLUMNS = ('Показы', 'Клики')
DATE_COLUMNS = ('Начальная дата', 'Конечная дата')
TEXT_COLUMNS = ('Тип кампании', 'Платформа', 'Город')
REQUIRED_COLUMNS = (*INTEGER_COLUMNS, *FLOAT_COLUMNS, *DATE_COLUMNS, *TEXT_COLUMNS)


def load_campaigns(file_path: str | Path) -> pd.DataFrame:
    """Загрузить UTF-8 CSV и проверить обязательные поля и типы.

    Даты возвращаются как datetime64, числовые поля — int64/float64.
    Некорректные данные вызывают ValueError; ошибки файлов не скрываются.
    """
    df = pd.read_csv(file_path, encoding='utf-8-sig', dtype=str)
    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f'Отсутствуют столбцы: {", ".join(missing)}')
    for column in REQUIRED_COLUMNS:
        df[column] = df[column].str.strip()
        if df[column].isna().any() or df[column].eq('').any():
            raise ValueError(f'Пустые значения: {column}')
    for column in (*INTEGER_COLUMNS, *FLOAT_COLUMNS):
        try:
            values = pd.to_numeric(df[column], errors='raise')
            if not np.isfinite(values).all():
                raise ValueError('Неконечное число')
            if column in INTEGER_COLUMNS:
                if (values % 1 != 0).any() or any(not -(2**63) <= int(v) < 2**63 for v in values):
                    raise ValueError('Ожидалось целое число int64')
                df[column] = values.astype('int64')
            else:
                df[column] = values.astype('float64')
        except (ValueError, TypeError, OverflowError) as exc:
            raise ValueError(f'Некорректное число: {column}') from exc
    for column in DATE_COLUMNS:
        try:
            if not df[column].str.fullmatch(r'\d{4}-\d{2}-\d{2}').all():
                raise ValueError('Ожидается YYYY-MM-DD')
            df[column] = pd.to_datetime(df[column], format='%Y-%m-%d', errors='raise')
        except ValueError as exc:
            raise ValueError(f'Некорректная дата: {column}') from exc
    if df['ID Кампании'].duplicated().any():
        raise ValueError('Повторяющийся ID Кампании')
    if (df['Конечная дата'] < df['Начальная дата']).any():
        raise ValueError('Конечная дата раньше начальной')
    for column in ('Бюджет', 'Показы', 'Клики', 'Конверсия'):
        if (df[column] < 0).any():
            raise ValueError(f'Отрицательное значение: {column}')
    return df
