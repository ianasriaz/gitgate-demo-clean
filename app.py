"""Hardened Clean Reference Service."""
import os
from flask import Flask, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("APP_API_KEY", "")
DB_HOST = os.environ.get("DB_HOST", "localhost")


@app.get("/health")
def health():
    return jsonify({"status": "healthy", "host": DB_HOST})
