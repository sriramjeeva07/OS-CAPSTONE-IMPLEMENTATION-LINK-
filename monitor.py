"""Read-only process and system metrics using psutil."""
import psutil

def get_system_stats():
    return {"cpu": psutil.cpu_percent(interval=0.2), "memory": psutil.virtual_memory().percent,
            "process_count": len(psutil.pids())}

def get_processes(limit=150):
    rows = []
    for proc in psutil.process_iter(["pid", "name", "username", "status", "memory_percent", "cpu_percent"]):
        try:
            info = proc.info
            rows.append({"pid": info["pid"], "name": info.get("name") or "unknown",
                         "user": info.get("username") or "unknown", "status": info.get("status") or "unknown",
                         "cpu": round(float(info.get("cpu_percent") or 0), 1),
                         "memory": round(float(info.get("memory_percent") or 0), 1)})
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess, TypeError, ValueError):
            continue
    return sorted(rows, key=lambda item: item["cpu"], reverse=True)[:limit]
