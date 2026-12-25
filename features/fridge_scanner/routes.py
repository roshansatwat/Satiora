from flask import Blueprint, jsonify, render_template, request

from extensions import limiter

from . import vision

bp = Blueprint(
    "fridge_scanner",
    __name__,
    url_prefix="/fridge-scanner",
    template_folder="templates",
    static_folder="static",
    static_url_path="/fridge-scanner/static",
)


@bp.get("/")
def page():
    return render_template("fridge_scanner.html", active_page="fridge-scanner")


@bp.post("/scan")
@limiter.limit("10 per hour")
def scan():
    file = request.files.get("image")
    if file is None:
        return jsonify(error="No image uploaded."), 400
    data = file.read()
    error = vision.validate_upload(data, file.mimetype)
    if error:
        return jsonify(error=error), 400
    items = vision.get_provider().detect_items(data, file.mimetype)
    return jsonify(items=[item.__dict__ for item in items])


@bp.post("/plan")
@limiter.limit("10 per hour")
def plan():
    # TODO: validate the JSON body, build a PlanRequest and call planner.build_plan
    return jsonify(error="Not implemented yet."), 501
