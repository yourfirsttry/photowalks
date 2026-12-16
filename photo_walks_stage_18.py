# === Stage 18: История изменений ===
# Project: PhotoWalks
from datetime import datetime


class WalkChange:
    def __init__(self, field, old_value, new_value, timestamp):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.timestamp = timestamp

    def describe(self):
        if self.old_value == self.new_value:
            return f"{self.field} установлен на {self.new_value}"
        return f"{self.field}: {self.old_value} -> {self.new_value}"

    def __repr__(self):
        return (f"WalkChange(field={self.field!r}, "
                f"old={self.old_value!r}, "
                f"new={self.new_value!r}, "
                f"timestamp={self.timestamp!r})")


class WalkHistory:
    def __init__(self):
        self.changes = []

    def add(self, field, old_value, new_value, timestamp=None):
        timestamp = timestamp or datetime.now()
        change = WalkChange(field, old_value, new_value, timestamp)
        self.changes.append(change)
        return change

    def summary(self):
        return f"Внесено изменений: {len(self.changes)}"

    def recent(self, limit=5):
        return self.changes[-limit:]

    def by_field(self, field):
        return [c for c in self.changes if c.field == field]

    def format_log(self):
        lines = [f"{self.summary()}"]
        lines.append("=" * 50)
        for change in reversed(self.changes):
            lines.append(
                f"{change.timestamp:%Y-%m-%d %H:%M:%S} | "
                f"{change.describe()}"
            )
        return "\n".join(lines)


def build_history_for_walk(walk):
    history = WalkHistory()
    history.add("название", None, walk.title, walk.created_at)
    history.add("район", None, walk.district, walk.created_at)
    history.add("время суток", None, walk.time_of_day, walk.created_at)
    history.add("длительность", None, walk.duration, walk.created_at)
    return history
