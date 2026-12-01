from typing import Any, TypedDict
from urllib.parse import urlsplit

from flask import Blueprint, jsonify, request
from sqlalchemy import select

from .extensions import db
from .models import Product, Stop, Line

product_bp = Blueprint("products", __name__)
stops_bp = Blueprint("stops", __name__)
lines_bp = Blueprint("lines", __name__)

import hmac
from flask import current_app


class LineData():
	name: str
	type: str
	color: str

def check_line_id(rawId):
	try:
		id = int(rawId)
	except:
		return False, ["invalid stop id", 400]
	if id < 1:
		return False, ["invalid stop id", 400]
	if db.session.get(Line, id) is None:
		return False, ["line doesn't exist", 404]
	return True, id

@lines_bp.get("")
def list_lines():
  lines = db.session.scalars(select(Line).order_by(Line.id)).all()
  return jsonify([line.to_dict() for line in lines]), 200

@lines_bp.get("/<line_id>")
def get_line(line_id):
	state, data = check_line_id(line_id)
	if state == False:
		return jsonify({"error": data[0]}), data[1]
	id = data
	line = db.session.get(Line, id)
	return jsonify(line.to_dict()), 200

class StopData(TypedDict):
	name: str
	lines: list[str]
	is_transfer: bool
	transfer_lines: list[str]
	x: float
	y: float
	wheelchair_accessible: bool
	has_shelter: bool
	has_bench: bool
	has_ticket_machine: bool
	has_display: bool
	image_url: str

def is_valid_image_url(path: str) -> bool:
	if path.startswith("src/images/stopsImages/"):
		if any(char in path for char in ("\\", "?", "#")):
			return False
		parts = path.split("/")
		filename = parts[-1].lower()
		allowed_extensions = (".png", ".jpg", ".jpeg")
		return (
			all(part not in ("", ".", "..") for part in parts)
			and filename.endswith(allowed_extensions)
		)
	try:
		parsed = urlsplit(path)
		return (
			parsed.scheme in {"http", "https"}
			and parsed.hostname is not None
			and parsed.port != 0
		)
	except ValueError:
		return False

def check_stop_id(rawId):
	try:
		id = int(rawId)
	except:
		return False, ["invalid stop id", 400]
	if id < 1:
		return False, ["invalid stop id", 400]
	if db.session.get(Stop, id) is None:
		return False, ["stop doesn't exist", 404]
	return True, id

def check_and_extract_stop():
	data: dict[str, Any] = request.get_json(silent=True) or {}
	dataRequirements = {"name": {"type": str, "minChars": 1, "maxChars": 255, "required": True},
						"lines": {"type": list[str], "required": True},
						"is_transfer": {"type": bool, "required": True},
						"transfer_lines": {"type": list[str], "required": True},
						"x": {"type": float, "required": True},
						"y": {"type": float, "required": True},
						"wheelchair_accessible": {"type": bool, "required": True},
						"has_shelter": {"type": bool, "required": True},
						"has_bench": {"type": bool, "required": True},
						"has_ticket_machine": {"type": bool, "required": True},
						"has_display": {"type": bool, "required": True},
						"image_url": {"type": str, "maxChars": 255, "required": False, "other_musts": ["validURL"]},
						}
	for name in data:
		if name not in dataRequirements.keys():
			return False, ("invalid input data", 400)
	for info in dataRequirements:
		if data.get(info) is None:
			if dataRequirements[info]["required"] == False:
				data[info] = None
			else:
				return False, ("invalid input data", 400)
		else:
			if isinstance(data[info], dataRequirements[info]["type"]):
				if dataRequirements[info].get("maxChars") is not None:
					if not len(data[info]) <= dataRequirements[info]["maxChars"]:
						return False, ("invalid input data", 400)
				if dataRequirements[info].get("minChars") is not None:
					if not len(data[info]) >= dataRequirements[info]["minChars"]:
						return False, ("invalid input data", 400)
				if dataRequirements[info].get("other_musts") is not None:
					for must in dataRequirements[info].get("other_musts"):
						if must == "validURL":
							if not is_valid_image_url(data[info]):
								return False, ("invalid input data", 400)
			else:
				return False, ("invalid input data", 400)

	return True, {name: data[name] for name in dataRequirements}

@stops_bp.before_request
def requireAdminKey():
	if request.method not in ["PUT", "DELETE", "POST"]:
		return None
	scheme, separator, token = request.headers.get("Authorization", "").partition(" ")
	admin_key = current_app.config.get("ADMIN_API_KEY", "")
	if (
		scheme.lower() != "bearer"
		or not separator
		or not admin_key
		or not hmac.compare_digest(token, admin_key)
	):
		return jsonify({"error": "Unauthorized"}), 401

	return None
	
@stops_bp.get("")
def list_stops():
	stops = db.session.scalars(select(Stop).order_by(Stop.id)).all()
	return jsonify([stop.to_dict() for stop in stops]), 200

@stops_bp.get("/<stop_id>")
def getStop(stop_id):
	state, data = check_stop_id(stop_id)
	if state == False:
		return jsonify({"error": data[0]}), data[1]
	id = data
	stop = db.session.get(Stop, id)
	return jsonify(stop.to_dict()), 200

@stops_bp.put("/<stop_id>")
def updateStop(stop_id):
	state, data = check_stop_id(stop_id)
	if state == False:
		return jsonify({"error": data[0]}), data[1]
	stop = db.session.get(Stop, data)
	state, data = check_and_extract_stop()
	if state is False:
		return jsonify({"error": data[0]}), data[1]

	for d in data:
		setattr(stop, d, data[d])

	db.session.commit()
	return jsonify(stop.to_dict()), 200

@stops_bp.delete("/<stop_id>")
def deleteStop(stop_id):
	state, data = check_stop_id(stop_id)
	if state == False:
		return jsonify({"error": data[0]}), data[1]
	stop = db.session.get(Stop, data)
	db.session.delete(stop)
	db.session.commit()
	return "", 204

@stops_bp.post("")
def createStop():
	state, data = check_and_extract_stop()
	if state is False:
		return jsonify({"error": data[0]}), data[1]
	stop = Stop()
	
	for d in data:
		setattr(stop, d, data[d])

	db.session.add(stop)
	db.session.commit()
	
	return stop.to_dict(), 201


class ProductData(TypedDict):
	name: str
	cost: int

def extract_product() -> ProductData | None:
	data: dict[str, Any] = request.get_json(silent=True) or {}
	if data.get("name") is None or data.get("cost") is None:
		return None
	return {name: data[name] for name in data}

@product_bp.get("")
def list_products():
	products = db.session.scalars(select(Product).order_by(Product.id)).all()
	return jsonify([product.to_dict() for product in products]), 200


@product_bp.post("")
def create_product():
	data = extract_product()
	if data is None:
		return jsonify({"message": "name and cost are required"}), 400

	product = Product()
	product.name = data["name"]
	product.cost = data["cost"]
	db.session.add(product)
	db.session.commit()

	return jsonify(product.to_dict()), 200


@product_bp.put("/<int:product_id>")
def update_product(product_id: int):
	product = db.session.get(Product, product_id)
	if product is None:
		return jsonify({"message": "Product does not exist"}), 404

	data = extract_product()
	if data is None:
		return jsonify({"message": "name and cost are required"}), 400

	product.name = data["name"]
	product.cost = data["cost"]
	db.session.commit()

	return jsonify(product.to_dict()), 200


@product_bp.delete("/<int:product_id>")
def delete_product(product_id: int):
	product = db.session.get(Product, product_id)
	if product is not None:
		db.session.delete(product)
		db.session.commit()

	return jsonify({"message": "Product was deleted permanently from DB."}), 200
