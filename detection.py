"""Transparent threshold-based anomaly rules; alerts never trigger actions."""
CPU_THRESHOLD = 80.0
MEMORY_THRESHOLD = 25.0

def detect_suspicious(processes):
    alerts = []
    for process in processes:
        reasons = []
        if process["cpu"] >= CPU_THRESHOLD: reasons.append("CPU usage at or above %.0f%%" % CPU_THRESHOLD)
        if process["memory"] >= MEMORY_THRESHOLD: reasons.append("Memory usage at or above %.0f%%" % MEMORY_THRESHOLD)
        if reasons:
            alerts.append(dict(process, severity="high" if len(reasons) > 1 else "medium", reasons=reasons))
    return alerts
