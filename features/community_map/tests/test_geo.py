from datetime import datetime, timedelta

from features.community_map.geo import bounding_box, haversine_km
from features.community_map.moderation import should_hide, validate_listing


def test_haversine_london_to_bristol():
    assert 170 < haversine_km(51.5074, -0.1278, 51.4545, -2.5879) < 180


def test_bounding_box_contains_point_at_radius():
    min_lat, max_lat, min_lon, max_lon = bounding_box(51.45, -2.58, 5)
    assert min_lat < 51.45 < max_lat and min_lon < -2.58 < max_lon
    assert haversine_km(51.45, -2.58, max_lat, -2.58) <= 5.01


def _listing(**over):
    now = datetime(2026, 1, 1, 12)
    base = dict(title="Fridge", place_name="Hall", latitude=51.4, longitude=-2.6,
                starts_at=now, ends_at=now + timedelta(hours=2))
    return {**base, **over}


def test_validate_listing_ok_and_bad_times():
    assert validate_listing(_listing()) is None
    assert validate_listing(_listing(ends_at=datetime(2026, 1, 1, 11))) is not None


def test_should_hide():
    assert not should_hide(2) and should_hide(3)
