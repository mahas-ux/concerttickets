# === Stage 13: Группировка ===
# Project: ConcertTickets
def group_by_venue(tickets):
    """Группирует билеты по полю venue и считает количество в каждой группе.

    Возвращает список кортежей (venue, count), отсортированный по venue.
    """
    counts = {}
    for ticket in tickets:
        venue = ticket["venue"]
        counts[venue] = counts.get(venue, 0) + 1
    return sorted(counts.items(), key=lambda item: item[0])


def main():
    sample_tickets = [
        {"artist": "Radiohead", "venue": "O2 Arena", "date": "2025-06-01", "price": 1200},
        {"artist": "Coldplay", "venue": "Wembley Stadium", "date": "2025-07-15", "price": 2500},
        {"artist": "Arctic Monkeys", "venue": "O2 Arena", "date": "2025-08-20", "price": 1500},
        {"artist": "The Killers", "venue": "Wembley Stadium", "date": "2025-09-10", "price": 3000},
        {"artist": "Muse", "venue": "O2 Arena", "date": "2025-10-05", "price": 1300},
        {"artist": "Foo Fighters", "venue": "Wembley Stadium", "date": "2025-11-12", "price": 2800},
    ]

    print("Билеты сгруппированы по площадке:\n")
    for venue, count in group_by_venue(sample_tickets):
        print(f"  {venue}: {count} билетов")


if __name__ == "__main__":
    main()
