"""ProcessGuard: defensive Linux process monitoring dashboard."""
from flask import Flask, jsonify, render_template, request
from monitor import get_processes, get_system_stats
from detection import detect_suspicious
from isolation import request_isolation, approve_isolation, get_actions

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

@app.get("/")
def dashboard():
    return render_template("dashboard.html")

@app.get("/api/overview")
def overview():
    processes = get_processes()
    return jsonify({"system": get_system_stats(), "processes": processes,
                    "alerts": detect_suspicious(processes), "actions": get_actions()})

@app.post("/api/isolation/request")
def isolation_request():
    result, status = request_isolation((request.get_json(silent=True) or {}).get("pid"))
    return jsonify(result), status

@app.post("/api/isolation/approve")
def isolation_approval():
    result, status = approve_isolation((request.get_json(silent=True) or {}).get("pid"))
    return jsonify(result), status

@app.get("/health")
def health():
    return jsonify({"status": "ok", "application": "ProcessGuard"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
