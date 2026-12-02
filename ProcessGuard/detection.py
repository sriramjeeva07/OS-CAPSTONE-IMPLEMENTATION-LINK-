CPU_THRESHOLD=80.0
MEMORY_THRESHOLD=25.0
def detect_suspicious(processes):
 alerts=[]
 for p in processes:
  reasons=[]
  if p['cpu']>=CPU_THRESHOLD: reasons.append('CPU usage at or above 80%')
  if p['memory']>=MEMORY_THRESHOLD: reasons.append('Memory usage at or above 25%')
  if reasons: alerts.append(dict(p,severity='high' if len(reasons)>1 else 'medium',reasons=reasons))
 return alerts
