from flask import Flask, jsonify, request
from auth import require_jwt
import boto3
import os
import json

app = Flask(__name__)

TABLE_NAME = os.environ.get("INVENTORY_TABLE")
sqs = boto3.client("sqs")
dynamodb = boto3.resource("dynamodb")

@app.route("/inventory/<item_id>", methods=["GET"])
@require_jwt
def get_inventory(item_id):
    table = dynamodb.Table(TABLE_NAME)
    resp = table.get_item(Key={"item_id": item_id})
    item = resp.get("Item")
    return jsonify(item or {}), 200

@app.route("/inventory", methods=["PUT"])
@require_jwt
def update_inventory():
    data = request.json
    item_id = data["item_id"]
    quantity = data["quantity"]

    table = dynamodb.Table(TABLE_NAME)
    table.update_item(
        Key={"item_id": item_id},
        UpdateExpression="SET quantity = :q",
        ExpressionAttributeValues={":q": quantity}
    )

    return jsonify({"message": "Inventory updated"}), 200
