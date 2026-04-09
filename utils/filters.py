"""Filtering utilities for search results."""


def apply_filters(items, args):
    """Apply common filters to a list of model objects."""
    min_price = args.get('min_price', type=float)
    max_price = args.get('max_price', type=float)
    min_rating = args.get('min_rating', type=float)
    sort_by = args.get('sort_by', 'price')

    # Price filter
    if min_price is not None:
        items = [i for i in items if _get_price(i) >= min_price]
    if max_price is not None:
        items = [i for i in items if _get_price(i) <= max_price]

    # Rating filter
    if min_rating is not None:
        items = [i for i in items if float(i.rating or 0) >= min_rating]

    # Sort
    if sort_by == 'price':
        items.sort(key=lambda x: _get_price(x))
    elif sort_by == 'price_desc':
        items.sort(key=lambda x: _get_price(x), reverse=True)
    elif sort_by == 'rating':
        items.sort(key=lambda x: float(x.rating or 0), reverse=True)

    return items


def _get_price(item):
    for attr in ['price', 'price_per_night', 'price_per_day']:
        val = getattr(item, attr, None)
        if val is not None:
            return float(val)
    return 0
