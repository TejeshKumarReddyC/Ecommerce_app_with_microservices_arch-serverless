from flask import Flask, jsonify, request
from auth import require_jwt
import boto3
import os

app = Flask(__name__)

OPENSEARCH_ENDPOINT = os.environ.get("OPENSEARCH_ENDPOINT")
INDEX = os.environ.get("INDEX_NAME")

from opensearchpy import OpenSearch, RequestsHttpConnection
import requests
from requests_aws4auth import AWS4Auth

region = os.environ["AWS_REGION"]
credentials = boto3.Session().get_credentials()
awsauth = AWS4Auth(credentials.access_key, credentials.secret_key, region, "es", session_token=credentials.token)

client = OpenSearch(
    hosts=[{"host": OPENSEARCH_ENDPOINT, "port": 443}],
    http_auth=awsauth,
    use_ssl=True,
    verify_certs=True,
    connection_class=RequestsHttpConnection
)

@app.route("/search", methods=["GET"])
@require_jwt
def search_items():
    q = request.args.get("q", "")
    query = {
        "query": {
            "multi_match": {
                "query": q,
                "fields": ["name", "description"]
            }
        }
    }

    res = client.search(index=INDEX, body=query)
    results = [hit["_source"] for hit in res["hits"]["hits"]]
    return jsonify(results), 200
