# === Stage 15: Поиск дубликатов ===
# Project: ConcertTickets
def normalize_text(value):
    if value is None:
        return ""
    return " ".join(str(value).lower().split())


def normalize_date(value):
    if value is None:
        return ""
    text = str(value).strip()
    for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%d %b %Y", "%d %B %Y", "%Y/%m/%d"):
        try:
            return fmt % tuple(int(p) for p in text.split(" ")[0].split("-")[:2] if p.isdigit())
        except Exception:
            continue
    return text


def normalize_price(value):
    if value is None:
        return ""
    return str(float(value)).replace(",", ".")


def normalize_venue(value):
    if value is None:
        return ""
    return normalize_text(value).replace("(", "[").replace(")", "]").replace("/", " / ")


def normalize_artist(value):
    if value is None:
        return ""
    return normalize_text(value).replace("И", "и")


def normalize_place(value):
    if value is None:
        return ""
    return normalize_text(value).replace("(", "[").replace(")", "]")


def make_key(ticket):
    return (
        normalize_artist(ticket.get("artist")),
        normalize_venue(ticket.get("venue")),
        normalize_date(ticket.get("date")),
        normalize_price(ticket.get("price")),
    )


def find_duplicates(tickets):
    seen = {}
    duplicates = []
    for ticket in tickets:
        key = make_key(ticket)
        if key in seen:
            duplicates.append((ticket, seen[key]))
        else:
            seen[key] = ticket
    return duplicates


def print_duplicates(tickets):
    duplicates = find_duplicates(tickets)
    if not duplicates:
        print("Дубликатов не найдено")
    else:
        print(f"Найдено {len(duplicates)} пар дубликатов")
        for first, second in duplicates:
            print("Первый билет:", first)
            print("Второй билет:", second)
            print()
