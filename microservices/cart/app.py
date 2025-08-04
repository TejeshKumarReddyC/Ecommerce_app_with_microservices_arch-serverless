from flask import Flask, request, jsonify
from auth import require_jwt
import boto3
import os
import json

app = Flask(__name__)

TABLE_NAME = os.environ.get("CART_TABLE")
dynamodb = boto3.resource("dynamodb")

@app.route("/cart", methods=["POST"])
@require_jwt
def add_to_cart():
    data = request.json
    user_id = request.headers.get("x-user-id")
    item_id = data["item_id"]
    quantity = data["quantity"]

    table = dynamodb.Table(TABLE_NAME)
    table.put_item(Item={"user_id": user_id, "item_id": item_id, "quantity": quantity})

    return jsonify({"message": "Item added to cart"}), 201

@app.route("/cart/<user_id>", methods=["GET"])
@require_jwt
def get_cart(user_id):
    table = dynamodb.Table(TABLE_NAME)
    resp = table.query(KeyConditionExpression=boto3.dynamodb.conditions.Key("user_id").eq(user_id))
    return jsonify(resp.get("Items", [])), 200
