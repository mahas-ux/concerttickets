# === Stage 12: Теги ===
# Project: ConcertTickets
from typing import List, Dict, Optional


class TicketTag:
    def __init__(self, name: str):
        self.name = name.lower()

    def __eq__(self, other):
        return isinstance(other, TicketTag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"TicketTag('{self.name}')"


class ConcertTicket:
    def __init__(self, artist: str, venue: str, date: str, price: float, tags: Optional[List[str]] = None):
        self.artist = artist
        self.venue = venue
        self.date = date
        self.price = price
        self._tags: List[TicketTag] = []
        if tags:
            self.add_tags(tags)

    def add_tag(self, tag: str) -> TicketTag:
        normalized = tag.strip()
        if not normalized:
            raise ValueError("Tag cannot be empty")
        ticket_tag = TicketTag(normalized)
        if ticket_tag not in self._tags:
            self._tags.append(ticket_tag)
        return ticket_tag

    def add_tags(self, tags: List[str]) -> List[TicketTag]:
        added = []
        for tag in tags:
            added.append(self.add_tag(tag))
        return added

    def remove_tag(self, tag: str) -> bool:
        target = TicketTag(tag.strip())
        if target in self._tags:
            self._tags.remove(target)
            return True
        return False

    def get_tags(self) -> List[TicketTag]:
        return list(self._tags)

    def find_by_tag(self, tag: str) -> List[ConcertTicket]:
        results = []
        for ticket in ConcertTicket._all_tickets:
            if any(t.name == tag.lower() for t in ticket._tags):
                results.append(ticket)
        return results

    @classmethod
    def register(cls, ticket: "ConcertTicket") -> "ConcertTicket":
        cls._all_tickets.append(ticket)
        return ticket

    @classmethod
    def remove_all(cls) -> None:
        cls._all_tickets.clear()


ConcertTicket._all_tickets: List[ConcertTicket] = []


if __name__ == "__main__":
    rock = ConcertTicket("Metallica", "Arena", "2025-06-15", 2500.0, ["rock", "metal"])
    jazz = ConcertTicket("Miles Davis", "Club", "2025-07-20", 1800.0, ["jazz", "music"])
    classical = ConcertTicket("Beethoven", "Hall", "2025-08-10", 3000.0, ["classical", "music"])

    ConcertTicket.register(rock)
    ConcertTicket.register(jazz)
    ConcertTicket.register(classical)

    print("All tickets:", [t.artist for t in ConcertTicket._all_tickets])
    print("Music tickets:", [t.artist for t in ConcertTicket.find_by_tag("music")])
    jazz.remove_tag("music")
    print("After removing 'music':", [t.artist for t in ConcertTicket.find_by_tag("music")])
    print("Rock tags:", [str(t) for t in rock.get_tags()])
    rock.add_tag("live")
    print("After adding 'live':", [str(t) for t in rock.get_tags()])
