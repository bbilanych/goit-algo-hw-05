from pathlib import Path
from typing import List, Dict, Optional


ALLOWED_LEVELS = ("INFO", "ERROR", "DEBUG", "WARNING")


def parse_log_line(line: str) -> Optional[Dict[str, str]]:
    """
    Розбір одного рядка логу у форматі:
    YYYY-MM-DD HH:MM:SS LEVEL текст повідомлення...

    Повертає словник з ключами: date, time, level, message
    або None, якщо рядок неможливо розібрати.
    """
    if not line:
        return None

    # Очікуємо щонайменше 4 частини: дата, час, рівень, повідомлення
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return None

    date, time, level, message = parts[0], parts[1], parts[2], parts[3]
    level_up = level.upper()
    return {"date": date, "time": time, "level": level_up, "message": message}


def load_logs(file_path: str) -> List[Dict[str, str]]:
    """
    Завантажує та розбирає логи з файлу. Пропускає некоректні рядки.
    Підіймає FileNotFoundError, якщо файл не існує.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")

    logs: List[Dict[str, str]] = []
    try:
        with path.open(encoding="utf-8") as f:
            # Розбір за допомогою спискового виразу (функціональний стиль) та фільтрація None
            parsed = [parse_log_line(line) for line in f]
            logs = [item for item in parsed if item is not None]
    except OSError as e:
        # Повторно підіймаємо виняток із більш зрозумілим повідомленням
        raise OSError(f"Failed to read log file '{file_path}': {e}")
    return logs


def filter_logs_by_level(logs: List[Dict[str, str]], level: str) -> List[Dict[str, str]]:
    """Повертає логи, відфільтровані за рівнем (незалежно від регістру). Використано filter + lambda."""
    target = (level or "").upper()
    return list(filter(lambda rec: rec.get("level", "").upper() == target, logs))


def count_logs_by_level(logs: List[Dict[str, str]]) -> Dict[str, int]:
    """Підраховує кількість записів для кожного рівня логування. Гарантує наявність усіх стандартних рівнів."""
    counts: Dict[str, int] = {lvl: 0 for lvl in ALLOWED_LEVELS}
    for rec in logs:
        lvl = rec.get("level", "").upper()
        if lvl in counts:
            counts[lvl] += 1
        else:
            # Якщо з'являється невідомий рівень, його можна також відстежувати; тут ігноруємо за вимогами
            pass
    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    """Друкує просту таблицю з кількістю записів для кожного рівня."""
    header1 = "Рівень логування"
    header2 = "Кількість"
    # Ширини підібрані, щоб відповідати прикладу форматування
    print(f"{header1} | {header2}")
    print("-" * len(header1) + "-|" + "-" * (1 + len(header2)))
    for level in ALLOWED_LEVELS:
        print(f"{level:<16} | {counts.get(level, 0)}")


__all__ = [
    "parse_log_line",
    "load_logs",
    "filter_logs_by_level",
    "count_logs_by_level",
    "display_log_counts",
    "ALLOWED_LEVELS",
]