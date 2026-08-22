import os
from datetime import datetime, timezone

from flask import Flask, Response, jsonify
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

REQUESTS = Counter("app_http_requests_total", "Total HTTP requests", ["method", "endpoint"])


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "development-only-change-me")

    @app.before_request
    def count_request():
        from flask import request

        REQUESTS.labels(request.method, request.endpoint or "unknown").inc()

    @app.get("/")
    def index():
        return jsonify({"service": "myapp", "status": "ok"})

    @app.get("/health")
    def health():
        return jsonify({"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()})

    @app.get("/metrics")
    def metrics():
        return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
