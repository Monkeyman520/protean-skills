"""Quote a single parcel in integer cents."""

FREE_SHIPPING = 5_000
SHIPPING_FEE = 499


def quote(lines, *, member=False):
    """Return a breakdown for a collection of (unit price, quantity) pairs."""
    if not isinstance(member, bool):
        raise TypeError("member must be boolean")

    subtotal = 0
    count = 0
    for price, quantity in lines:
        if isinstance(price, bool) or not isinstance(price, int) or price < 0:
            raise ValueError("invalid unit price")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("invalid quantity")
        subtotal += price * quantity
        count += 1
    if not count:
        raise ValueError("empty order")

    discount = (subtotal + 5) // 10 if member else 0
    shipping = 0 if subtotal >= FREE_SHIPPING else SHIPPING_FEE
    return {
        "subtotal": subtotal,
        "discount": discount,
        "shipping": shipping,
        "total": subtotal - discount + shipping,
    }
