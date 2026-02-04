from flask import Flask, request, jsonify
import time
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
app = Flask(__name__)

@app.before_request
def before_request():
    """Store request start time for latency calculation"""
    request.start_time = time.time()

@app.after_request
def after_request(response):
    """Log request details after processing"""
    latency_ms = int((time.time() - request.start_time) * 1000)
    endpoint = request.path
    status_code = response.status_code
    status = "ok" if status_code < 400 else "error"
    logging.info(f'service=A endpoint={endpoint} status={status} status_code={status_code} latency_ms={latency_ms}')
    return response

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/echo")
def echo():
    msg = request.args.get("msg", "")
    resp = {"echo": msg}
    return jsonify(resp)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
