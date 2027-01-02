# === Stage 19: Статусы записей ===
# Project: ConcertTickets
from __future__ import annotations


class TicketStatus:
    """Статусы жизненного цикла билета."""

    SELLING = "selling"
    SOLD_OUT = "sold_out"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"
    EXPIRED = "expired"


_TRANSITIONS = {
    TicketStatus.SELLING: {
        TicketStatus.SOLD_OUT,
        TicketStatus.CANCELLED,
    },
    TicketStatus.SOLD_OUT: {
        TicketStatus.CANCELLED,
    },
    TicketStatus.CANCELLED: {
        TicketStatus.REFUNDED,
    },
    TicketStatus.REFUNDED: set(),
    TicketStatus.EXPIRED: set(),
}


class TransitionError(Exception):
    """Попытка несуществующего перехода между статусами."""


def can_transition(from_status: str, to_status: str) -> bool:
    """Проверка допустимости перехода между статусами."""
    return to_status in _TRANSITIONS.get(from_status, set())


def transition(status: str, to_status: str) -> str:
    """Переход статуса билета; возвращает новый статус.

    :raises TransitionError: если переход невозможен
    """
    if not can_transition(status, to_status):
        raise TransitionError(
            f"Переход из '{status}' в '{to_status}' запрещён"
        )
    return to_status


def build_transitions() -> dict[str, set[str]]:
    """Строит таблицу допустимых переходов из статусов билета.

    Состояния:
        selling   — продажи открыты
        sold_out  — все билеты проданы
        cancelled — событие отменено
        refunded  — покупка возвращена
        expired   — срок продаж истёк
    """
    return {
        TicketStatus.SELLING: {
            TicketStatus.SOLD_OUT,
            TicketStatus.CANCELLED,
        },
        TicketStatus.SOLD_OUT: {
            TicketStatus.CANCELLED,
        },
        TicketStatus.CANCELLED: {
            TicketStatus.REFUNDED,
        },
        TicketStatus.EXPIRED: set(),
    }


if __name__ == "__main__":
    for frm in _TRANSITIONS:
        print(f"{frm} -> {', '.join(sorted(_TRANSITIONS[frm])) or '—'}")
    try:
        transition(TicketStatus.SOLD_OUT, TicketStatus.SELLING)
    except TransitionError as exc:
        print(exc)
