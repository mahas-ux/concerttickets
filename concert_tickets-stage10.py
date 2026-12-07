# === Stage 10: Текстовый поиск ===
# Project: ConcertTickets
def highlight_search(text, needle):
    """Подсвечивает совпадения needle в text, без учёта регистра.

    Возвращает строку, где совпадения обёрнуты в маркеры подсветки.
    """
    if not needle:
        return text
    needle = needle.lower()
    result = []
    start = 0
    index = 0
    while True:
        index = text.lower().find(needle, start)
        if index == -1:
            result.append(text[start:])
            break
        result.append(text[start:index])
        result.append(HIGHLIGHT_OPEN)
        result.append(text[index:index + len(needle)])
        result.append(HIGHLIGHT_CLOSE)
        start = index + len(needle)
    return "".join(result)


HIGHLIGHT_OPEN = "\033[1;33m"
HIGHLIGHT_CLOSE = "\033[0m"


def search_tickets(tickets, query):
    """Поиск билетов по текстовым полям без учёта регистра.

    Текстовые поля: артист, площадка.
    Возвращает список (наименование билета, подсвеченный текст).
    """
    matches = []
    query = query.strip()
    if not query:
        return matches
    for ticket in tickets:
        artist = ticket.get("artist", "")
        venue = ticket.get("venue", "")
        combined = f"{artist} {venue}".lower()
        if query.lower() in combined:
            label = f"{artist} | {venue}"
            highlighted = highlight_search(label, query)
            matches.append((label, highlighted))
    return matches


if __name__ == "__main__":
    sample_tickets = [
        {"artist": "The Beatles", "venue": "Olympic Stadium", "date": "2024-06-01", "price": 1500},
        {"artist": "Queen", "venue": "Concert Hall", "date": "2024-07-15", "price": 2500},
        {"artist": "Led Zeppelin", "venue": "Open Air", "date": "2024-08-20", "price": 1800},
    ]
    query = input("Введите текст для поиска: ")
    results = search_tickets(sample_tickets, query)
    if results:
        for label, highlighted in results:
            print(highlighted)
    else:
        print("Ничего не найдено")
