from flask import Flask, jsonify, request
from auth import require_jwt
import boto3
import os
import json

app = Flask(__name__)

TABLE_NAME = os.environ.get("RETURN_TABLE")
dynamodb = boto3.resource("dynamodb")
eventbridge = boto3.client("events")

@app.route("/return", methods=["POST"])
@require_jwt
def create_return():
    data = request.json
    order_id = data["order_id"]
    reason = data["reason"]

    table = dynamodb.Table(TABLE_NAME)
    table.put_item(Item={"order_id": order_id, "reason": reason})

    eventbridge.put_events(
        Entries=[
            {
                "Source": "return.service",
                "DetailType": "OrderReturned",
                "Detail": json.dumps({"order_id": order_id}),
                "EventBusName": os.environ["EVENT_BUS"]
            }
        ]
    )

    return jsonify({"message": "Return initiated"}), 201
