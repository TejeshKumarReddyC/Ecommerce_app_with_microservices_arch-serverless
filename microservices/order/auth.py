import jwt
import os
from functools import wraps
from flask import request, jsonify

COGNITO_PUBLIC_KEY = "your_cognito_jwk_public_key_here"

def require_jwt(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            return jsonify({"error": "Missing or invalid token"}), 401
        token = auth.split(" ")[1]
        try:
            payload = jwt.decode(token, options={"verify_signature": False})
            request.user = payload
        except Exception:
            return jsonify({"error": "Invalid token"}), 401
        return f(*args, **kwargs)
    return decorated

