# === Stage 17: Массовое обновление ===
# Project: ConcertTickets
from datetime import datetime


class Ticket:
    def __init__(self, ticket_id, artist, venue, date, price):
        self.ticket_id = ticket_id
        self.artist = artist
        self.venue = venue
        self.date = date
        self.price = price

    def set_price(self, new_price):
        self.price = new_price

    def get_price(self):
        return self.price


class Event:
    def __init__(self, event_id, concert_name, venue, date):
        self.event_id = event_id
        self.concert_name = concert_name
        self.venue = venue
        self.date = date

    def get_venue(self):
        return self.venue

    def get_date(self):
        return self.date


def preview_price_change(tickets, new_price):
    preview = []
    for ticket in tickets:
        old_price = ticket.get_price()
        delta = round(new_price - old_price, 2)
        preview.append((ticket.ticket_id, ticket.artist, old_price, new_price, delta))
    return preview


def apply_price_change(tickets, new_price):
    for ticket in tickets:
        ticket.set_price(new_price)
    return tickets


def select_tickets_by_venue(events, venue_filter):
    selected = []
    for event in events:
        if event.get_venue() == venue_filter:
            selected.extend([
                Ticket(
                    ticket_id=f"T-{i}",
                    artist=f"Artist {i}",
                    venue=event.get_venue(),
                    date=event.get_date(),
                    price=1000
                )
                for i in range(5)
            ])
    return selected


def mass_update_tickets(events, venue_filter, new_price, preview=True):
    selected = select_tickets_by_venue(events, venue_filter)
    if preview:
        print("Предварительный просмотр изменений:")
        for ticket_id, artist, old_price, new_price, delta in preview_price_change(selected, new_price):
            print(f"Билет {ticket_id} ({artist}): {old_price} -> {new_price} (изменение: {delta})")
    apply_price_change(selected, new_price)
    return selected


if __name__ == "__main__":
    sample_events = [
        Event(1, "Rock Fest", "Arena A", "2024-07-15"),
        Event(2, "Jazz Night", "Club B", "2024-08-20"),
        Event(3, "Rock Fest", "Arena A", "2024-09-10"),
    ]
    mass_update_tickets(sample_events, "Arena A", 1500)
