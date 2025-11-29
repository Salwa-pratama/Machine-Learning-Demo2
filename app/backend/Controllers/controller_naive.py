from flask import Blueprint, jsonify, request

naive_route = Blueprint("naive_route", __name__)

@naive_route.route("/test", methods=["GET"])
def test():
    return jsonify({"status": "Naive route OK"})
