# === Stage 9: Сортировка записей ===
# Project: ConcertTickets
def sort_tickets_by_artist(records, order="asc"):
    reverse = order == "desc"
    return sorted(records, key=lambda r: r.get("artist", ""), reverse=reverse)


def sort_tickets_by_created(records, order="asc"):
    reverse = order == "desc"
    return sorted(records, key=lambda r: r.get("created_at", ""), reverse=reverse)


def sort_tickets(records, field="artist", order="asc"):
    if field == "created_at":
        return sort_tickets_by_created(records, order)
    return sort_tickets_by_artist(records, order)


if __name__ == "__main__":
    sample = [
        {"id": 1, "artist": "Radiohead", "venue": "Площадка A", "date": "2025-06-01", "price": 1500, "created_at": "2025-01-10T09:00:00"},
        {"id": 2, "artist": "Daft Punk", "venue": "Площадка B", "date": "2025-07-01", "price": 2000, "created_at": "2025-01-11T10:00:00"},
        {"id": 3, "artist": "Radiohead", "venue": "Площадка C", "date": "2025-08-01", "price": 1800, "created_at": "2025-01-09T08:00:00"},
    ]

    print("По артисту (asc):")
    for r in sort_tickets(sample, "artist", "asc"):
        print(r["artist"], r["venue"], r["date"], r["price"])

    print("По артисту (desc):")
    for r in sort_tickets(sample, "artist", "desc"):
        print(r["artist"], r["venue"], r["date"], r["price"])

    print("По дате создания (asc):")
    for r in sort_tickets(sample, "created_at", "asc"):
        print(r["artist"], r["date"], r["price"], r["created_at"])

    print("По дате создания (desc):")
    for r in sort_tickets(sample, "created_at", "desc"):
        print(r["artist"], r["date"], r["price"], r["created_at"])
