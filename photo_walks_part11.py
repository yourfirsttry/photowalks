# === Stage 11: Поиск по нескольким словам ===
# Project: PhotoWalks
import re


def build_filters(tokens):
    """Разбить список ключевых слов на индексы включаемых и исключаемых.

    Слово с префиксом «-» (без знака и пробелов вокруг) считается исключением.
    Веса «включить» и «исключить» не должны конфликтовать для одного слова.
    """
    include = set()
    exclude = set()
    for token in tokens:
        if token.startswith("-"):
            exclude.add(token[1:])
        else:
            include.add(token.strip())
    return include, exclude


def normalize(text):
    """Нормализовать текст: только буквы (латиница и кириллица) и пробелы."""
    text = re.sub(r"[^a-zа-яА-Я]+", " ", text, flags=re.UNICODE)
    return " ".join(text.split())


def should_match(document, include, exclude):
    """Определить, соответствует ли документ фильтрам.

    Документ считается подходящим, если он содержит хотя бы одно слово из
    списка включаемых и не содержит ни одного слова из списка исключаемых.
    Пустой список включаемых слов означает «без ограничений по включению».
    """
    words = normalize(document).split()
    if include and not any(word in include for word in words):
        return False
    if exclude and any(word in exclude for word in words):
        return False
    return True


def search_walks(walks, query_tokens):
    """Пройти по списку прогулок и вернуть подходящие.

    Каждая прогулка описывается словарём, содержащим как минимум поля
    «название», «район», «время суток» и «длительность». Их значения
    объединяются в один текст и проверяются через фильтры.
    """
    include, exclude = build_filters(query_tokens)
    results = []
    for walk in walks:
        if should_match(walk, include, exclude):
            results.append(walk)
    return results


if __name__ == "__main__":
    sample_walks = [
        {"название": "Утренний парк", "район": "Центральный", "время суток": "Утро", "длительность": 30},
        {"название": "Вечерняя набережная", "район": "Портовый", "время суток": "Вечер", "длительность": 45},
        {"название": "Золотой час", "район": "Центральный", "время суток": "Вечер", "длительность": 20},
        {"название": "Дворик у реки", "район": "Северный", "время суток": "Утро", "длительность": 15},
    ]
    print(search_walks(sample_walks, ["парк", "центральн", "-набережн"]))
    print(search_walks(sample_walks, ["вечер", "-золотой", "река"]))
