from flask import Flask, jsonify, request
from auth import require_jwt
import boto3
import os
import json

app = Flask(__name__)

TABLE_NAME = os.environ.get("ORDER_TABLE")
dynamodb = boto3.resource("dynamodb")
eventbridge = boto3.client("events")

@app.route("/cancel/<order_id>", methods=["POST"])
@require_jwt
def cancel_order(order_id):
    table = dynamodb.Table(TABLE_NAME)

    # Mark order as cancelled
    table.update_item(
        Key={"order_id": order_id},
        UpdateExpression="SET #s = :s",
        ExpressionAttributeNames={"#s": "status"},
        ExpressionAttributeValues={":s": "CANCELLED"}
    )

    eventbridge.put_events(
        Entries=[
            {
                "Source": "cancel.service",
                "DetailType": "OrderCancelled",
                "Detail": json.dumps({"order_id": order_id}),
                "EventBusName": os.environ["EVENT_BUS"]
            }
        ]
    )

    return jsonify({"message": "Order cancelled"}), 200
