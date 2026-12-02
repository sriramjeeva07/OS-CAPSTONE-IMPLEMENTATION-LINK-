"""Safe classroom isolation workflow: records approval only; never alters processes."""
from datetime import datetime, timezone
from threading import Lock
_lock = Lock()
_actions = {}

def _timestamp(): return datetime.now(timezone.utc).isoformat()

def request_isolation(pid):
    try:
        pid = int(pid)
        if pid <= 0: raise ValueError
    except (TypeError, ValueError): return {"error": "A positive numeric PID is required."}, 400
    with _lock:
        _actions[pid] = {"pid": pid, "status": "pending approval", "requested_at": _timestamp(),
                        "note": "Demo only: no process was stopped, modified, or isolated."}
    return {"message": "Isolation request recorded for administrator review.", "action": _actions[pid]}, 200

def approve_isolation(pid):
    try: pid = int(pid)
    except (TypeError, ValueError): return {"error": "A numeric PID is required."}, 400
    with _lock:
        action = _actions.get(pid)
        if not action: return {"error": "No pending request exists for this PID."}, 404
        action["status"] = "approved (simulation only)"
        action["approved_at"] = _timestamp()
        action["note"] = "Approval recorded. No operating-system process action was performed."
    return {"message": "Demo approval recorded.", "action": action}, 200

def get_actions():
    with _lock: return list(reversed(list(_actions.values())))
