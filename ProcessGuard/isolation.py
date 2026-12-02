from datetime import datetime,timezone
from threading import Lock
_lock=Lock(); _actions={}
def _now(): return datetime.now(timezone.utc).isoformat()
def request_isolation(pid):
 try:
  pid=int(pid)
  if pid<=0: raise ValueError
 except (TypeError,ValueError): return {'error':'A positive numeric PID is required.'},400
 with _lock: _actions[pid]={'pid':pid,'status':'pending approval','requested_at':_now(),'note':'Demo only: no process was stopped, modified, or isolated.'}
 return {'message':'Isolation request recorded.','action':_actions[pid]},200
def approve_isolation(pid):
 try: pid=int(pid)
 except (TypeError,ValueError): return {'error':'A numeric PID is required.'},400
 with _lock:
  a=_actions.get(pid)
  if not a: return {'error':'No pending request for this PID.'},404
  a['status']='approved (simulation only)'; a['approved_at']=_now(); a['note']='Approval recorded; no OS process action performed.'
 return {'message':'Demo approval recorded.','action':a},200
def get_actions():
 with _lock: return list(reversed(list(_actions.values())))
