"""Pure B50 score arithmetic, independent of AstrBot and network services."""
from decimal import Decimal


def sssp_rating(ds: float) -> int:
    """Truncate only after multiplying chart constant, 100.5% and factor 22.4."""
    return int(Decimal(str(ds)) * Decimal("22.512"))


def rating_gain(max_ra: int, own_ra: int | None, floor: int, full: bool) -> tuple[int, str]:
    """Return the attainable change and its basis for a single chart."""
    if own_ra is not None:
        baseline = own_ra
        reason = f"替换本谱 {own_ra}"
    elif full:
        baseline = floor
        reason = f"替换分区最低 {floor}"
    else:
        baseline = 0
        reason = "补入空位"
    return max(0, max_ra - baseline), reason
