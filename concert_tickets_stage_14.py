# === Stage 14: Постраничный вывод ===
# Project: ConcertTickets
from typing import List, Tuple, Dict

Page = int
PageSize = int

def clamp(value: int, low: int, high: int) -> int:
    return max(low, min(high, value))

def normalize_page(page: object, default: int = 1) -> Page:
    try:
        page = int(page)
    except (TypeError, ValueError):
        page = default
    return clamp(page, 1, Page.MAX) if hasattr(Page, "MAX") else max(1, page)

def normalize_size(size: object, default: int = 20) -> PageSize:
    try:
        size = int(size)
    except (TypeError, ValueError):
        size = default
    return clamp(size, 1, 100)


class TicketPage:
    """Результат пагинации списка билетов."""

    __slots__ = ("items", "page", "page_size", "total", "total_pages")

    def __init__(
        self,
        items: List[Dict],
        page: int,
        page_size: int,
        total: int,
    ) -> None:
        self.items = items
        self.page = page
        self.page_size = page_size
        self.total = total
        self.total_pages = (total + page_size - 1) // page_size if page_size else 0

    def __iter__(self) -> List[Dict]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)

    def has_next(self) -> bool:
        return self.page < self.total_pages

    def has_prev(self) -> bool:
        return self.page > 1

    def page_range(self) -> Tuple[int, int]:
        start = (self.page - 1) * self.page_size + 1
        end = min(self.page * self.page_size, self.total)
        return start, end

    def __repr__(self) -> str:
        return (
            f"<TicketPage page={self.page} page_size={self.page_size} "
            f"total={self.total} total_pages={self.total_pages} "
            f"items={len(self.items)}>"
        )


def paginate_tickets(
    tickets: List[Dict],
    page: object,
    page_size: object,
) -> TicketPage:
    """Разбивает список билетов на страницы по номеру и размеру."""
    safe_page = normalize_page(page)
    safe_size = normalize_size(page_size)
    total = len(tickets)
    start = (safe_page - 1) * safe_size
    end = min(start + safe_size, total)
    sliced = tickets[start:end]
    return TicketPage(sliced, safe_page, safe_size, total)
