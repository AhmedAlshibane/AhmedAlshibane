"""Provider-neutral pagination example using an injected transport."""
def collect(fetch_page, max_pages=100):
    if max_pages < 1:
        raise ValueError("max_pages must be positive")
    cursor = None
    seen = set()
    results = []
    for _ in range(max_pages):
        page = fetch_page(cursor)
        items = page["items"]
        if not isinstance(items, list):
            raise ValueError("Expected list of items")
        results.extend(items)
        cursor = page.get("next_cursor")
        if cursor is None:
            return results
        if not isinstance(cursor, str) or not cursor or cursor in seen:
            raise ValueError("Invalid or repeated cursor")
        seen.add(cursor)
    raise ValueError("Page limit exceeded")
