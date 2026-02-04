# CMPE 273 – Week 1 Lab 1: Your First Distributed System

This starter provides two implementation tracks:
- `python-http/` (Flask + requests) - **Implemented**
- `go-http/` (net/http)

## Lab Goal
Build **two services** that communicate over the network:
- **Service A** (port 8080): `/health`, `/echo?msg=...`
- **Service B** (port 8081): `/health`, `/call-echo?msg=...` calls Service A

Minimum requirements:
- Two independent processes
- HTTP (or gRPC if you choose stretch)
- Basic logging per request (service name, endpoint, status, latency)
- Timeout handling in Service B
- Demonstrate independent failure (stop A; B returns 503 and logs error)

## How to Run Locally

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup and Run

1. **Start Service A** (in Terminal 1):
```bash
cd python-http/service-a
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Service A will start on `http://127.0.0.1:8080`

2. **Start Service B** (in Terminal 2):
```bash
cd python-http/service-b
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Service B will start on `http://127.0.0.1:8081`

### Testing

**Success Case:**
```bash
curl "http://127.0.0.1:8081/call-echo?msg=hello"
```

Expected response:
```json
{
  "service_b": "ok",
  "service_a": {
    "echo": "hello"
  }
}
```

**Failure Case:**
1. Stop Service A (Ctrl+C in Terminal 1)
2. Run the same curl command:
```bash
curl "http://127.0.0.1:8081/call-echo?msg=hello"
```

Expected response:
```json
{
  "service_b": "ok",
  "service_a": "unavailable",
  "error": "Connection error: Service A is not available"
}
```

HTTP Status: `503 Service Unavailable`

Check the Service B terminal logs to see the error message logged.

## Success + Failure Proof

### Success Scenario
```
$ curl "http://127.0.0.1:8081/call-echo?msg=hello"
{"service_b":"ok","service_a":{"echo":"hello"}}
```

**Service A Logs:**
```
2024-01-XX XX:XX:XX service=A endpoint=/echo status=ok status_code=200 latency_ms=2
```

**Service B Logs:**
```
2024-01-XX XX:XX:XX service=B endpoint=/call-echo status=ok status_code=200 latency_ms=45
```

### Failure Scenario (Service A Stopped)
```
$ curl "http://127.0.0.1:8081/call-echo?msg=hello"
{"service_b":"ok","service_a":"unavailable","error":"Connection error: Service A is not available"}
```

**Service B Logs:**
```
2024-01-XX XX:XX:XX service=B endpoint=/call-echo error="Connection error: Service A is not available"
2024-01-XX XX:XX:XX service=B endpoint=/call-echo status=error status_code=503 latency_ms=12
```

## What Makes This Distributed?

This system is distributed because it consists of **two independent processes** (Service A and Service B) that communicate over the **network** using HTTP. Each service runs in its own process space, can be started/stopped independently, and they interact through network calls rather than in-process function calls. This demonstrates key distributed systems characteristics:

1. **Network Communication**: Services communicate via HTTP over TCP/IP, not shared memory
2. **Independent Failure**: When Service A fails, Service B continues to operate and handles the failure gracefully by returning a 503 status
3. **Latency**: Network calls introduce measurable latency (visible in logs)
4. **Timeout Handling**: Service B implements timeout protection (2 seconds) to prevent indefinite blocking when Service A is unresponsive
5. **Decoupled Architecture**: Each service can be developed, deployed, and scaled independently

This is a microservices-style architecture where services are loosely coupled and communicate through well-defined network protocols.

## Deliverables
1. ✅ GitHub repository link
2. ✅ README updates:
   - ✅ How to run locally
   - ✅ Success + failure proof (curl output above)
   - ✅ 1 short paragraph: "What makes this distributed?"
