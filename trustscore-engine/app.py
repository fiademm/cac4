from flask import Flask, request, jsonify
from scoring import compute_trust_score
from metrics import init_metrics, record_latency, record_score
import time

app = Flask(__name__)

# Initialize Prometheus metrics
init_metrics()

@app.route('/evaluate', methods=['POST'])
def evaluate():
    start = time.time()
    context = request.get_json() or {}
    score = compute_trust_score(context)
    record_score(score)
    record_latency(time.time() - start)
    return jsonify({'score': score})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7000)