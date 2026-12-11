# === Stage 16: Избранное ===
# Project: PhotoWalks
import uuid


def is_favorite(walk):
    return walk.get("favorite", False)


def set_favorite(walk, value=True):
    walk["favorite"] = bool(value)


def toggle_favorite(walk):
    walk["favorite"] = not walk.get("favorite", False)


def add_favorite(walks):
    for walk in walks:
        if not is_favorite(walk):
            set_favorite(walk, True)
            return walk
    return None


def remove_favorite(walks, walk_id):
    for walk in walks:
        if walk.get("id") == walk_id:
            set_favorite(walk, False)
            return walk
    return None


def get_favorite_walks(walks):
    return [walk for walk in walks if is_favorite(walk)]


def has_favorite(walk):
    return is_favorite(walk)


def count_favorites(walks):
    return len(get_favorite_walks(walks))


def ensure_favorite_fields(walk):
    if "id" not in walk:
        walk["id"] = uuid.uuid4().hex
    if "favorite" not in walk:
        set_favorite(walk, False)
    return walk


def build_favorite_record(name, district, time_of_day, duration, favorite=False):
    walk = {
        "id": uuid.uuid4().hex,
        "name": name,
        "district": district,
        "time_of_day": time_of_day,
        "duration": duration,
        "favorite": bool(favorite),
    }
    return walk


def export_favorite_report(walks):
    favorites = get_favorite_walks(walks)
    report = {
        "total": len(favorites),
        "walks": [
            {
                "id": walk.get("id"),
                "name": walk.get("name"),
                "district": walk.get("district"),
                "time_of_day": walk.get("time_of_day"),
                "duration": walk.get("duration"),
            }
            for walk in favorites
        ],
    }
    return report
