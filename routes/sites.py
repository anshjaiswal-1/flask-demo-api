
import os
import json
from flask import Blueprint, jsonify, request, current_app

sites_bp = Blueprint(
    "sites",
    __name__,
    url_prefix="/api/v1/sites"
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# -------------------- Helper Functions --------------------

def load_sites():
    with open(current_app.config["SITES_DATA"], "r") as file:
        return json.load(file)


def save_sites(sites):
    with open(current_app.config["SITES_DATA"], "w") as file:
        json.dump(sites, file, indent=4)


def load_config():
    with open(current_app.config["CONFIG_FILE"], "r") as file:
        return json.load(file)


def error_response(message, code, errors=None):
    response = {
        "status": "error",
        "message": message,
        "code": code
    }

    if errors:
        response["errors"] = errors

    return jsonify(response), code


def validate_site_data(data, require_id=False):
    errors = {}

    if not isinstance(data, dict):
        return None, {"body": "Request body must be a JSON object"}

    required_fields = ["site", "country", "status"]

    if require_id:
        required_fields.append("rayze_id")

    validated_data = {}

    for field in required_fields:
        value = data.get(field)

        if not isinstance(value, str) or not value.strip():
            errors[field] = f"{field} is required and must be a non-empty string"
        else:
            validated_data[field] = value.strip()

    if "status" not in errors and "status" in validated_data:
        config = load_config()
        allowed_statuses = config.get("allowed_statuses", [])

        status_lookup = {
            status.lower(): status
            for status in allowed_statuses
        }

        normalized_status = validated_data["status"].lower()

        if normalized_status not in status_lookup:
            errors["status"] = (
                f"Invalid status. Allowed values: {', '.join(allowed_statuses)}"
            )
        else:
            validated_data["status"] = status_lookup[normalized_status]

    if errors:
        return None, errors

    return validated_data, None


# -------------------- GET: Retrieve All Sites --------------------

@sites_bp.route("/", methods=["GET"])
def get_sites():
    sites = load_sites()

    country = request.args.get("country")

    if country:
        sites = [
            site for site in sites
            if site["country"].lower() == country.lower()
        ]

    current_app.logger.info(
        "Retrieved sites. Country filter: %s",
        country or "None"
    )

    return jsonify({
        "status": "success",
        "total": len(sites),
        "data": sites
    }), 200


# -------------------- GET: Retrieve Single Site --------------------

@sites_bp.route("/<rayze_id>", methods=["GET"])
def get_site(rayze_id):
    sites = load_sites()

    for site in sites:
        if site["rayze_id"] == rayze_id:
            current_app.logger.info(
                "Retrieved site: %s",
                rayze_id
            )

            return jsonify({
                "status": "success",
                "data": site
            }), 200

    current_app.logger.warning(
        "Site retrieval failed. Site not found: %s",
        rayze_id
    )

    return error_response("Site not found", 404)


# -------------------- POST: Create New Site --------------------

@sites_bp.route("/", methods=["POST"])
def create_site():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        current_app.logger.warning(
            "Site creation failed: Invalid JSON request body"
        )
        return error_response("Request body must be a JSON object", 400)

    validated_data, errors = validate_site_data(data, require_id=True)

    if errors:
        current_app.logger.warning(
            "Site creation failed due to validation errors: %s",
            errors
        )
        return error_response("Validation failed", 400, errors)

    sites = load_sites()

    for site in sites:
        if site["rayze_id"] == validated_data["rayze_id"]:
            current_app.logger.warning(
                "Duplicate site ID attempted: %s",
                validated_data["rayze_id"]
            )
            return error_response("Site already exists", 409)

    new_site = validated_data

    sites.append(new_site)
    save_sites(sites)

    current_app.logger.info(
        "Site created successfully: %s",
        new_site["rayze_id"]
    )

    return jsonify({
        "status": "success",
        "message": "Site created successfully",
        "data": new_site
    }), 201


# -------------------- PUT: Update Existing Site --------------------

@sites_bp.route("/<rayze_id>", methods=["PUT"])
def update_site(rayze_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        current_app.logger.warning(
            "Site update failed: Invalid JSON request body for %s",
            rayze_id
        )
        return error_response("Request body must be a JSON object", 400)

    validated_data, errors = validate_site_data(data)

    if errors:
        current_app.logger.warning(
            "Site update failed due to validation errors for %s: %s",
            rayze_id,
            errors
        )
        return error_response("Validation failed", 400, errors)

    sites = load_sites()

    for site in sites:
        if site["rayze_id"] == rayze_id:
            site.update(validated_data)
            save_sites(sites)

            current_app.logger.info(
                "Site updated successfully: %s",
                rayze_id
            )

            return jsonify({
                "status": "success",
                "message": "Site updated successfully",
                "data": site
            }), 200

    current_app.logger.warning(
        "Site update failed. Site not found: %s",
        rayze_id
    )

    return error_response("Site not found", 404)


# -------------------- DELETE: Remove Existing Site --------------------

@sites_bp.route("/<rayze_id>", methods=["DELETE"])
def delete_site(rayze_id):
    sites = load_sites()

    for index, site in enumerate(sites):
        if site["rayze_id"] == rayze_id:
            deleted_site = sites.pop(index)
            save_sites(sites)

            current_app.logger.info(
                "Site deleted successfully: %s",
                rayze_id
            )

            return jsonify({
                "status": "success",
                "message": "Site deleted successfully",
                "data": deleted_site
            }), 200

    current_app.logger.warning(
        "Site deletion failed. Site not found: %s",
        rayze_id
    )

    return error_response("Site not found", 404)
