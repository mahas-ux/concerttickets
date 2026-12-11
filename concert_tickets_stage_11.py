# === Stage 11: Поиск по нескольким словам ===
# Project: ConcertTickets
def normalize_token(token):
    return token.strip().lower().replace("-", " ").replace("_", " ")

def parse_query(query):
    tokens = []
    for raw in query.split():
        token = normalize_token(raw)
        if not token:
            continue
        if token.startswith("-"):
            if len(token) == 1:
                raise ValueError("пустое исключение")
            tokens.append(("exclude", normalize_token(token[1:])))
        else:
            tokens.append(("include", token))
    return tokens

def matches(item, tokens):
    if not tokens:
        return True
    include = [t for kind, t in tokens if kind == "include"]
    exclude = [t for kind, t in tokens if kind == "exclude"]
    if exclude:
        haystack = " ".join(item.get(field, "") for field in ("artist", "venue", "date", "price"))
        haystack = normalize_token(haystack)
        if any(term in haystack for term in exclude):
            return False
    if include:
        haystack = " ".join(item.get(field, "") for field in ("artist", "venue", "date", "price"))
        haystack = normalize_token(haystack)
        return all(term in haystack for term in include)
    return True

def search_tickets(items, query=None):
    if query:
        tokens = parse_query(query)
    else:
        tokens = []
    return [item for item in items if matches(item, tokens)]

if __name__ == "__main__":
    items = [
        {"artist": "Radiohead", "venue": "O2 Arena", "date": "2025-06-15", "price": 3000},
        {"artist": "The Beatles", "venue": "Wembley", "date": "2025-07-01", "price": 4500},
        {"artist": "Coldplay", "venue": "O2 Arena", "date": "2025-08-10", "price": 2800},
        {"artist": "Muse", "venue": "Wembley", "date": "2025-09-05", "price": 3200},
    ]
    print(search_tickets(items, "O2 Arena"))
    print(search_tickets(items, "wembley -radiohead"))
    print(search_tickets(items, "-wembley -coldplay"))
