from flask import Flask, request, jsonify, Response
from app import crypto, context_collector, access_control, auth
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
from app.db import engine, Base
from app.db import SessionLocal, AccessLog

# Create tables if missing
Base.metadata.create_all(bind=engine)


# Metrics
REQUEST_COUNT = Counter('backend_requests_total', 'Total backend requests', ['method', 'endpoint', 'http_status'])
REQUEST_LATENCY = Histogram('backend_request_latency_seconds', 'Backend request latency', ['endpoint'])

app = Flask(__name__)

@app.before_request
def start_timer():
    request._start_time = time.time()

@app.after_request
def record_metrics(response):
    endpoint = request.path
    method = request.method
    latency = time.time() - getattr(request, "_start_time", time.time())
    REQUEST_LATENCY.labels(endpoint=endpoint).observe(latency)
    REQUEST_COUNT.labels(method=method, endpoint=endpoint, http_status=response.status_code).inc()
    return response

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.route("/encrypt", methods=["POST"])
@auth.require_auth
def encrypt(user_info):
    data = request.json.get("data")
    policy = request.json.get("policy")
    ciphertext = crypto.encrypt(data, policy)
    return jsonify({"ciphertext": ciphertext})

@app.route("/decrypt", methods=["POST"])
@auth.require_auth
def decrypt(user_info):
    ct = request.json.get("ciphertext")
    attributes = user_info.get("attributes", {})
    context = context_collector.collect(request)
    allowed = access_control.authorize(attributes, context)
    if not allowed:
        return jsonify({"error": "Access denied"}), 403
    plaintext = crypto.decrypt(ct, attributes)
    return jsonify({"plaintext": plaintext})

# @app.route("/request_access", methods=["POST"])
# @auth.require_auth
# def request_access(user_info):
#     attributes = user_info.get("attributes", {})
#     context = context_collector.collect(request)
#     access = access_control.authorize(attributes, context)
#     return jsonify({"access": access})

@app.route("/request_access", methods=["POST"])
def request_access():
    user_info = request.json
    context = context_collector.collect(request)
    trust_score = access_control.get_trust_score(context)
    decision = access_control.authorize(user_info["attributes"], context)

    # Log to audit table
    db = SessionLocal()
    log_entry = AccessLog(
        user_id=user_info.get("user_id"),
        action=user_info.get("action"),
        resource=user_info.get("resource", {}).get("type"),
        trust_score=trust_score,
        decision=decision
    )
    db.add(log_entry)
    db.commit()
    db.close()

    return jsonify({"access": decision})