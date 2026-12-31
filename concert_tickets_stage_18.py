# === Stage 18: Избранное ===
# Project: ConcertTickets
from datetime import datetime


class ConcertTicket:
    def __init__(self, artist, venue, date, price):
        self.artist = artist
        self.venue = venue
        self.date = date
        self.price = price
        self.is_favorite = False

    def mark_favorite(self):
        self.is_favorite = True

    def unmark_favorite(self):
        self.is_favorite = False

    def is_favorited(self):
        return self.is_favorite


class FavoriteManager:
    def __init__(self):
        self.favorites = []

    def add_favorite(self, ticket):
        if ticket not in self.favorites:
            self.favorites.append(ticket)

    def remove_favorite(self, ticket):
        if ticket in self.favorites:
            self.favorites.remove(ticket)

    def get_favorites(self):
        return self.favorites

    def is_favorite(self, ticket):
        return ticket in self.favorites


def format_favorite_date(date):
    if isinstance(date, datetime):
        return date.strftime("%Y-%m-%d")
    return str(date)


def format_ticket(ticket):
    return f"{ticket.artist} @ {ticket.venue}, {format_favorite_date(ticket.date)}, {ticket.price} руб."


def find_favorite(manager, artist=None, venue=None):
    results = []
    for ticket in manager.get_favorites():
        if artist and ticket.artist != artist:
            continue
        if venue and ticket.venue != venue:
            continue
        results.append(ticket)
    return results


def toggle_favorite(ticket):
    if ticket.is_favorited():
        ticket.unmark_favorite()
        return False
    ticket.mark_favorite()
    return True
