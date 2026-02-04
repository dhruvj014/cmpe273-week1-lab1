# CMPE 273 – Week 1 Lab 1: Your First Distributed System
Dhruv Sachin Jain - MSSE Grad Student

dhruvsachin.jain@sjsu.edu

SJSU ID - 019150859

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

**Failure Case:**
1. Stop Service A (Ctrl+C in Terminal 1)
2. Run the same curl command:
```bash
curl "http://127.0.0.1:8081/call-echo?msg=hello"
```

## Success + Failure Proof

### Success Scenario

Both Service A and Service B running in separate terminals

![Services Running](images/bothservicesrunning.png)

Service A health logs:

![Success Service A](images/healthsuccess-A.png)

Service B health logs: 

![Success Service B](images/healthsuccess-B.png)

Successful curl command execution with the JSON response: `{"service_a":{"echo":"hello"},"service_b":"ok"}`

![Curl A from B](images/curlsuccess.png)

### Failure Scenario (Service A Stopped)

Service A terminal stopped (Ctrl+C executed)

![Service A Ended](images/serviceAended.png)

Service B terminal still running

![Service B Running](images/serviceBrunning.png)

Failed curl command execution with the JSON response:

![Failed Curl A from B](images/failedcurl.png)

Service B terminal logs showing the error message: 

![Service B logs](images/terminalBlogs.png)

## What Makes This Distributed?

This system is distributed because it consists of **two independent processes** (Service A and Service B) that communicate over the **network** using HTTP. Each service runs in its own process space, can be started/stopped independently, and they interact through network calls rather than in-process function calls. This demonstrates key distributed systems characteristics:

1. **Network Communication**: Services communicate via HTTP over TCP/IP, not shared memory
2. **Independent Failure**: When Service A fails, Service B continues to operate and handles the failure gracefully by returning a 503 status
3. **Latency**: Network calls introduce measurable latency (visible in logs)
4. **Timeout Handling**: Service B implements timeout protection (2 seconds) to prevent indefinite blocking when Service A is unresponsive
5. **Decoupled Architecture**: Each service can be developed, deployed, and scaled independently

This is a microservices-style architecture where services are loosely coupled and communicate through well-defined network protocols.

## Lab Goal

Build **two services** that communicate over the network:
- **Service A** (port 8080): `/health`, `/echo?msg=...`
- **Service B** (port 8081): `/health`, `/call-echo?msg=...` calls Service A

### Minimum Requirements
- Two independent processes
- HTTP (or gRPC if you choose stretch)
- Basic logging per request (service name, endpoint, status, latency)
- Timeout handling in Service B
- Demonstrate independent failure (stop A; B returns 503 and logs error)

### Implementation Track
This project uses the `python-http/` track (Flask + requests). The `go-http/` track (net/http) is also available in this starter repository.

## Deliverables
1. ✅ GitHub repository link
2. ✅ README updates:
   - ✅ How to run locally
   - ✅ Success + failure proof (screenshots in images folder)
   - ✅ 1 short paragraph: "What makes this distributed?"
