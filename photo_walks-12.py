# === Stage 12: Быстрые фильтры ===
# Project: PhotoWalks
import datetime


def get_today(walks):
    today = datetime.date.today()
    return [walk for walk in walks if walk.get("date") == today.strftime("%Y-%m-%d")]


def get_this_week(walks):
    today = datetime.date.today()
    start_of_week = today - datetime.timedelta(days=today.weekday())
    end_of_week = start_of_week + datetime.timedelta(days=6)
    return [walk for walk in walks if start_of_week <= walk.get("date") <= end_of_week]


def get_overdue(walks):
    today = datetime.date.today()
    return [walk for walk in walks if walk.get("date") < today.strftime("%Y-%m-%d")]


def filter_walks(walks, filter_name):
    return {
        "today": get_today(walks),
        "this_week": get_this_week(walks),
        "overdue": get_overdue(walks),
    }.get(filter_name, [])


if __name__ == "__main__":
    sample_walks = [
        {"id": 1, "name": "Рассвет у реки", "date": "2025-01-15"},
        {"id": 2, "name": "Вечерний парк", "date": "2025-01-10"},
        {"id": 3, "name": "Закат на набережной", "date": "2025-01-15"},
    ]

    print("Сегодня:", filter_walks(sample_walks, "today"))
    print("На этой неделе:", filter_walks(sample_walks, "this_week"))
    print("Просроченные:", filter_walks(sample_walks, "overdue"))
