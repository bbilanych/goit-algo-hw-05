import sys
from hw3 import (
    load_logs,
    count_logs_by_level,
    filter_logs_by_level,
    display_log_counts,
    ALLOWED_LEVELS,
)


def print_usage():
    print("Використання:")
    print("  python task3/\\main.py <шлях_до_лог_файлу> [рівень]")
    print("Приклад:")
    print("  python task3/\\main.py logs.log")
    print("  python task3/\\main.py logs.log error")


def main(argv):
    if len(argv) < 2:
        print("Помилка: не вказано шлях до лог-файлу.\n")
        print_usage()
        return 1

    file_path = argv[1]
    selected_level = argv[2] if len(argv) >= 3 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError as e:
        print(str(e))
        return 2
    except OSError as e:
        print(str(e))
        return 3

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if selected_level:
        lvl = selected_level.upper()
        if lvl not in ALLOWED_LEVELS:
            print(f"\nПопередження: рівень '{selected_level}' не розпізнано. Доступні: {', '.join(ALLOWED_LEVELS)}.")
            # Все одно намагаємось відфільтрувати за наданим значенням рівня
        filtered = filter_logs_by_level(logs, selected_level)
        print(f"\nДеталі логів для рівня '{lvl}':")
        for rec in filtered:
            print(f"{rec['date']} {rec['time']} - {rec['message']}")
        if not filtered:
            print("(Немає записів)")

    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
