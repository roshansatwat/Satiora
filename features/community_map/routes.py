from flask import Blueprint, jsonify, render_template, request

from extensions import limiter

bp = Blueprint(
    "community_map",
    __name__,
    url_prefix="/free-food-map",
    template_folder="templates",
    static_folder="static",
    static_url_path="/free-food-map/static",
)


@bp.get("/")
def page():
    return render_template("community_map.html", active_page="free-food-map")


@bp.get("/api/listings")
def listings():
    # TODO: read lat, lng, radius_km from the query string, use geo.bounding_box
    # to narrow the SQL, then geo.haversine_km to filter. Only status = 'active'
    # and ends_at in the future.
    return jsonify(listings=[])


@bp.post("/api/listings")
@limiter.limit("5 per hour")
def create_listing():
    # TODO: reject if the honeypot field is filled, run moderation.validate_listing, insert as 'pending'.
    return jsonify(error="Not implemented yet."), 501


@bp.post("/api/listings/<int:listing_id>/report")
@limiter.limit("20 per hour")
def report_listing(listing_id: int):
    # TODO: insert a report, then hide the listing if moderation.should_hide(count).
    return jsonify(error="Not implemented yet."), 501
