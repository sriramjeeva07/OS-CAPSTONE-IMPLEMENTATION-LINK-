# ProcessGuard

Linux process monitoring capstone built with Flask and psutil.

Install: python -m venv .venv; activate it; pip install -r requirements.txt; python app.py. Open http://127.0.0.1:5000/.

Read-only process metrics and threshold alerts are provided. Isolation requests and approvals are simulated only; no process is stopped, killed, reprioritized, or modified. Keep the server on localhost unless authentication is added.
