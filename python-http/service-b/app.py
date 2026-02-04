from flask import Flask, request, jsonify
import time
import logging
import requests

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
app = Flask(__name__)

SERVICE_A = "http://127.0.0.1:8080"
TIMEOUT_SECONDS = 2.0  # Timeout for calls to Service A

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
    logging.info(f'service=B endpoint={endpoint} status={status} status_code={status_code} latency_ms={latency_ms}')
    return response

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/call-echo")
def call_echo():
    msg = request.args.get("msg", "")
    try:
        # Call Service A with timeout
        r = requests.get(f"{SERVICE_A}/echo", params={"msg": msg}, timeout=TIMEOUT_SECONDS)
        r.raise_for_status()
        data = r.json()
        return jsonify(service_b="ok", service_a=data)
    except requests.exceptions.Timeout:
        error_msg = f"Timeout after {TIMEOUT_SECONDS}s calling Service A"
        logging.error(f'service=B endpoint=/call-echo error="{error_msg}"')
        return jsonify(service_b="ok", service_a="unavailable", error=error_msg), 503
    except requests.exceptions.ConnectionError:
        error_msg = "Connection error: Service A is not available"
        logging.error(f'service=B endpoint=/call-echo error="{error_msg}"')
        return jsonify(service_b="ok", service_a="unavailable", error=error_msg), 503
    except requests.exceptions.RequestException as e:
        error_msg = f"Request error: {str(e)}"
        logging.error(f'service=B endpoint=/call-echo error="{error_msg}"')
        return jsonify(service_b="ok", service_a="unavailable", error=error_msg), 503
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        logging.error(f'service=B endpoint=/call-echo error="{error_msg}"')
        return jsonify(service_b="ok", service_a="unavailable", error=error_msg), 503

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8081)
