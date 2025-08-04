from flask import Flask, jsonify, request
from auth import require_jwt
import boto3
import os
import json

app = Flask(__name__)

TABLE_NAME = os.environ.get("ORDER_TABLE")
sqs = boto3.client("sqs")
dynamodb = boto3.resource("dynamodb")
eventbridge = boto3.client("events")

@app.route("/order", methods=["POST"])
@require_jwt
def place_order():
    data = request.json
    user_id = request.headers.get("x-user-id")

    order_id = data.get("order_id")
    items = data.get("items")

    table = dynamodb.Table(TABLE_NAME)
    table.put_item(Item={"order_id": order_id, "user_id": user_id, "items": items, "status": "PLACED"})

    eventbridge.put_events(
        Entries=[
            {
                "Source": "order.service",
                "DetailType": "OrderPlaced",
                "Detail": json.dumps({"order_id": order_id, "user_id": user_id, "items": items}),
                "EventBusName": os.environ["EVENT_BUS"]
            }
        ]
    )

    return jsonify({"message": "Order placed successfully"}), 201
