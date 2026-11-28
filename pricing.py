"""Order pricing."""

TAX_RATE = 0.08


def subtotal(items: list[dict]) -> float:
    return round(sum(i["price"] * i["qty"] for i in items), 2)


def total_with_tax(items: list[dict]) -> float:
    return round(subtotal(items) * (1 + TAX_RATE), 2)


def greet(name: str) -> str:
    return f"Hello, {name}!"
