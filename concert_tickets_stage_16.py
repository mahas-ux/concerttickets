# === Stage 16: Слияние записей ===
# Project: ConcertTickets
def combine_tickets(ticket1, ticket2):
    """Объединяет две записи «билет» полей-победителей.

    Для каждого поля извлекается значение из первой записи, если оно
    присутствует, иначе берётся значение из второй. Поля, которые есть
    только во второй записи, добавляются к результату.
    """
    result = {}
    for field in ("artist", "venue", "date", "price"):
        if field in ticket1:
            result[field] = ticket1[field]
        elif field in ticket2:
            result[field] = ticket2[field]
    return result


def winner_field(field, ticket1, ticket2):
    """Определяет победителя для одного поля между двумя билетами.

    Победителем считается запись, в которой поле присутствует.
    Если поле есть в обеих записях, побеждает первая. Если только во
    второй, то победителем становится вторая запись.
    """
    if field in ticket1:
        return ticket1
    return ticket2 if field in ticket2 else None


def merge_tickets_by_field(field, ticket1, ticket2):
    """Объединяет две записи, выбирая победителя именно для одного поля.

    Для указанного поля определяется победитель через winner_field, а
    для всех остальных полей применяется логика combine_tickets.
    """
    winner = winner_field(field, ticket1, ticket2)
    combined = combine_tickets(ticket1, ticket2)
    if winner is not None:
        combined[field] = winner[field]
    return combined


if __name__ == "__main__":
    ticket_a = {"artist": "Radiohead", "venue": "Palace", "date": "2025-06-01", "price": 2500}
    ticket_b = {"artist": "Muse", "venue": "O2 Arena", "date": "2025-06-02", "price": 3000}

    print("Объединение по всем полям:")
    print(combine_tickets(ticket_a, ticket_b))

    print("Победитель по полю artist:")
    print(winner_field("artist", ticket_a, ticket_b))

    print("Слияние с победителем по полю venue:")
    print(merge_tickets_by_field("venue", ticket_a, ticket_b))
