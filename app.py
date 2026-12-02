from flask import Flask, jsonify, render_template, request
from monitor import get_processes, get_system_stats
from detection import detect_suspicious
from isolation import request_isolation, approve_isolation, get_actions
app=Flask(__name__)
@app.get('/')
def dashboard(): return render_template('dashboard.html')
@app.get('/api/overview')
def overview():
 p=get_processes(); return jsonify({'system':get_system_stats(),'processes':p,'alerts':detect_suspicious(p),'actions':get_actions()})
@app.post('/api/isolation/request')
def isolate():
 d,s=request_isolation((request.get_json(silent=True) or {}).get('pid')); return jsonify(d),s
@app.post('/api/isolation/approve')
def approve():
 d,s=approve_isolation((request.get_json(silent=True) or {}).get('pid')); return jsonify(d),s
@app.get('/health')
def health(): return jsonify({'status':'ok','application':'ProcessGuard'})
if __name__=='__main__': app.run(host='127.0.0.1',port=5000,debug=False)
