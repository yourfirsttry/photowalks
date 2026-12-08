# === Stage 15: Массовое обновление ===
# Project: PhotoWalks
class PhotoWalk:
    def __init__(self, walk_id, title, district, time_of_day, duration):
        self.walk_id = walk_id
        self.title = title
        self.district = district
        self.time_of_day = time_of_day
        self.duration = duration

    def __repr__(self):
        return f"PhotoWalk(id={self.walk_id}, title={self.title!r}, district={self.district!r}, time_of_day={self.time_of_day!r}, duration={self.duration})"


def preview_changes(walks, district, new_title, new_time_of_day, new_duration):
    changed = []
    unchanged = []
    for walk in walks:
        if walk.district == district:
            old_time = walk.time_of_day
            old_duration = walk.duration
            new_time = new_time_of_day
            new_duration = new_duration
            if walk.title != new_title or old_time != new_time or old_duration != new_duration:
                changed.append({
                    "walk_id": walk.walk_id,
                    "title": {"old": walk.title, "new": new_title},
                    "time_of_day": {"old": old_time, "new": new_time},
                    "duration": {"old": old_duration, "new": new_duration},
                })
            else:
                unchanged.append(walk.walk_id)
        else:
            unchanged.append(walk.walk_id)
    return changed, unchanged


def apply_changes(walks, district, new_title, new_time_of_day, new_duration):
    for walk in walks:
        if walk.district == district:
            walk.title = new_title
            walk.time_of_day = new_time_of_day
            walk.duration = new_duration
    return walks


if __name__ == "__main__":
    sample_walks = [
        PhotoWalk(1, "Речной парк", "Центр", "утро", 60),
        PhotoWalk(2, "Золотое кольцо", "Центр", "вечер", 90),
        PhotoWalk(3, "Горный массив", "Север", "день", 120),
        PhotoWalk(4, "Лесная поляна", "Центр", "день", 45),
    ]

    print("Предпросмотр изменений для района 'Центр':")
    changed, unchanged = preview_changes(
        sample_walks, "Центр", "Обзор Центрального", "вечер", 75
    )
    for change in changed:
        print(change)
    print("Не затронутые ID:", unchanged)

    print("\nПрименение изменений:")
    apply_changes(sample_walks, "Центр", "Обзор Центрального", "вечер", 75)
    for walk in sample_walks:
        print(walk)
