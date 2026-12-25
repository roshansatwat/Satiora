from datetime import datetime, timedelta

REPORTS_TO_HIDE = 3
MAX_LISTING_HOURS = 24 * 7


def validate_listing(data: dict) -> str | None:
    """Return an error message, or None if the listing is acceptable."""
    for field in ("title", "place_name", "latitude", "longitude", "starts_at", "ends_at"):
        if not data.get(field):
            return f"Missing field: {field}"
    try:
        lat, lon = float(data["latitude"]), float(data["longitude"])
    except (TypeError, ValueError):
        return "Location must be numbers."
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return "Location is out of range."
    starts, ends = data["starts_at"], data["ends_at"]
    if not isinstance(starts, datetime) or not isinstance(ends, datetime):
        return "Times must be dates."
    if ends <= starts:
        return "End time must be after the start time."
    if ends - starts > timedelta(hours=MAX_LISTING_HOURS):
        return "Listings can run for 7 days at most."
    return None


def should_hide(report_count: int) -> bool:
    return report_count >= REPORTS_TO_HIDE
