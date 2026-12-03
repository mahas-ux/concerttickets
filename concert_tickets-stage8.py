# === Stage 8: Фильтрация записей ===
# Project: ConcertTickets
def filter_tickets_by_venue(tickets, venue):
    return [t for t in tickets if t.get("venue") == venue]


def filter_tickets_by_date_range(tickets, start_date, end_date):
    return [t for t in tickets if start_date <= t.get("date") <= end_date]


def filter_tickets_by_venue_and_date_range(tickets, venue, start_date, end_date):
    return filter_tickets_by_date_range(filter_tickets_by_venue(tickets, venue), start_date, end_date)
