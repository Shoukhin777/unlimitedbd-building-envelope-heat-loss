from decimal import Decimal


def number(value, name, positive=False, signed=False):
    """Read a JSON number exactly as written, so 0.1 + 0.2 is 0.3."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    value = Decimal(str(value))
    if not value.is_finite() or abs(value) > 10**12:
        raise ValueError(f"{name} is out of range")
    if positive and value <= 0:
        raise ValueError(f"{name} must be more than 0")
    if value < 0 and not signed:
        raise ValueError(f"{name} must not be negative")
    return value


def plain(value, digits=6):
    value = round(value, digits)
    return int(value) if value == int(value) else float(value)


def fields(data, required, optional=()):
    if not isinstance(data, dict):
        raise ValueError("the file must hold a JSON object")
    missing, extra = set(required) - set(data), set(data) - set(required) - set(optional)
    if missing:
        raise ValueError("missing: " + ", ".join(sorted(missing)))
    if extra:
        raise ValueError("unknown: " + ", ".join(sorted(map(str, extra))))


AIR = Decimal("0.33")  # Wh needed to warm 1 m3 of air by 1 degree


def evaluate(data):
    """Steady-state heat flow: U x area x temperature difference, plus air changes."""
    fields(data, ["surfaces", "inside_c", "outside_c"], ["air"])
    inside, outside = (number(data[k], k, signed=True) for k in ("inside_c", "outside_c"))
    if min(inside, outside) < Decimal("-273.15"):
        raise ValueError("temperatures are in degrees Celsius")
    if not isinstance(data["surfaces"], dict) or not 1 <= len(data["surfaces"]) <= 1000:
        raise ValueError("surfaces must be an object with 1 to 1000 surfaces")
    step, parts = abs(inside - outside), {}
    for name, s in data["surfaces"].items():
        fields(s, ["area_m2", "u_value"])
        parts[name] = number(s["area_m2"], f"area_m2 of {name!r}") * number(s["u_value"], f"u_value of {name!r}")
    if "air" in data:
        fields(data["air"], ["volume_m3", "changes_per_hour"])
        if "air leaks" in parts:
            raise ValueError("a surface may not be called 'air leaks'")
        parts["air leaks"] = AIR * number(data["air"]["volume_m3"], "volume_m3") * number(data["air"]["changes_per_hour"], "changes_per_hour")
    whole = sum(parts.values())
    return {"heat_flow": "none" if not step else "out of the building" if inside > outside else "into the building",
            "total_watts": plain(whole * step, 1), "kwh_per_day": plain(whole * step * 24 / 1000, 2), "watts_per_degree": plain(whole, 2),
            "parts": [{"name": n, "watts": plain(v * step, 1), "share_percent": plain(100 * v / whole, 1) if whole else 0}
                      for n, v in sorted(parts.items(), key=lambda x: (-x[1], x[0]))]}
