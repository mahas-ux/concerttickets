# === Stage 7: Генерация идентификаторов ===
# Project: ConcertTickets
import uuid
from datetime import datetime


PROJECT_PREFIX = "ct"


def generate_ticket_id():
    raw = uuid.uuid4().hex
    candidate = f"{PROJECT_PREFIX}-{raw}"
    if candidate in ID_REGISTRY:
        return generate_ticket_id()
    ID_REGISTRY.add(candidate)
    return candidate


ID_REGISTRY = set()


def generate_event_id():
    raw = uuid.uuid4().hex
    candidate = f"{PROJECT_PREFIX}-evt-{raw[:8]}"
    if candidate in EVENT_ID_REGISTRY:
        return generate_event_id()
    EVENT_ID_REGISTRY.add(candidate)
    return candidate


EVENT_ID_REGISTRY = set()


def validate_sale_date(event_id, date_str):
    if event_id not in EVENT_SALE_DATES:
        return True
    if date_str in EVENT_SALE_DATES[event_id]:
        return False
    EVENT_SALE_DATES[event_id].add(date_str)
    return True


EVENT_SALE_DATES = {}


def register_sale(event_id, date_str):
    if event_id not in EVENT_SALE_DATES:
        EVENT_SALE_DATES[event_id] = set()
    return validate_sale_date(event_id, date_str)


def get_sale_dates(event_id):
    return sorted(EVENT_SALE_DATES.get(event_id, set()))


def clear_id_registry():
    ID_REGISTRY.clear()
    EVENT_ID_REGISTRY.clear()
    EVENT_SALE_DATES.clear()
