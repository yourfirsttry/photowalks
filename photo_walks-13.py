# === Stage 13: Поиск дубликатов ===
# Project: PhotoWalks
def _normalize(value):
    if value is None:
        return ""
    text = str(value).strip()
    if len(text) > 0:
        text = text.lower()
        text = " ".join(text.split())
        if len(text) > 0:
            return text
    return ""


def _normalize_district(district):
    if district is None:
        return ""
    text = str(district).strip().lower()
    if len(text) > 0:
        text = text.replace("район", "")
        text = " ".join(text.split())
        if len(text) > 0:
            return text
    return ""


def _normalize_time_of_day(time_of_day):
    if time_of_day is None:
        return ""
    text = str(time_of_day).strip().lower()
    if len(text) > 0:
        text = text.replace("утро", "morning")
        text = text.replace("день", "day")
        text = text.replace("вечер", "evening")
        text = text.replace("ночь", "night")
        text = " ".join(text.split())
        if len(text) > 0:
            return text
    return ""


def _normalize_duration(duration):
    if duration is None:
        return ""
    value = duration
    if isinstance(value, str):
        value = value.strip()
        if len(value) > 0:
            value = value.replace("мин", "min")
            value = value.replace("минут", "min")
            value = value.replace("час", "hour")
            value = value.replace("часов", "hour")
            value = value.replace("ч", "hour")
            value = value.replace("минут", "min")
            value = value.replace("мин", "min")
            value = " ".join(value.split())
            if len(value) > 0:
                return value
    if isinstance(value, (int, float)):
        return str(int(value))
    return ""


def _walk_signature(walk):
    try:
        name = _normalize(getattr(walk, "name", None))
        district = _normalize_district(getattr(walk, "district", None))
        time_of_day = _normalize_time_of_day(getattr(walk, "time_of_day", None))
        duration = _normalize_duration(getattr(walk, "duration", None))
    except Exception:
        name = ""
        district = ""
        time_of_day = ""
        duration = ""
    signature = "|".join([name, district, time_of_day, duration])
    return signature


def find_duplicate_walks(walks):
    signature_to_walks = {}
    for walk in walks:
        signature = _walk_signature(walk)
        if signature:
            signature_to_walks.setdefault(signature, []).append(walk)
    duplicates = []
    for signature, group in signature_to_walks.items():
        if len(group) > 1:
            duplicates.extend(group)
    return duplicates


def is_duplicate_walk(walk, existing_walks):
    signature = _walk_signature(walk)
    if not signature:
        return False
    for existing in existing_walks:
        if _walk_signature(existing) == signature:
            return True
    return False
