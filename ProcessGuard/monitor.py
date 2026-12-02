import psutil

def get_system_stats():
 return {'cpu':psutil.cpu_percent(interval=0.2),'memory':psutil.virtual_memory().percent,'process_count':len(psutil.pids())}
def get_processes(limit=150):
 rows=[]
 for p in psutil.process_iter(['pid','name','username','status','memory_percent','cpu_percent']):
  try:
   i=p.info; rows.append({'pid':i['pid'],'name':i.get('name') or 'unknown','user':i.get('username') or 'unknown','status':i.get('status') or 'unknown','cpu':round(float(i.get('cpu_percent') or 0),1),'memory':round(float(i.get('memory_percent') or 0),1)})
  except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess,TypeError,ValueError): continue
 return sorted(rows,key=lambda x:x['cpu'],reverse=True)[:limit]
