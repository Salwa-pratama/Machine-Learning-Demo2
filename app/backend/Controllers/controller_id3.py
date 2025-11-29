from flask import Blueprint, jsonify

id3_route = Blueprint("id3_route", __name__)

@id3_route.route("/test", methods=["GET"])
def test():
    return jsonify({"status": "ID3 route OK"})
