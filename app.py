import platform
import psutil
import os
import json
from flask import Flask, jsonify 

_NOME_ = "André Luís Scharaiber Alves" 

APP = Flask(__name__)
def _coletar_metricas_sistema():
    
    _so = platform.platform()
    _pid = os.getpid()
    _uso_cpu = psutil.cpu_percent(interval=0.1) 
    _memoria_mb = psutil.virtual_memory().used // 1024 ** 2 
    _metricas = {
        'so': _so,
        'pid': _pid,
        'uso_cpu': round(_uso_cpu, 2),
        'memoria_mb': _memoria_mb
    }
    
    return _metricas
@APP.route('/')
def _home():
    _metricas = _coletar_metricas_sistema()
    
    _output = (
        f"Nome: {_NOME_}<br>"
        f"PID: {_metricas['pid']}<br>"
        f"Memória usada: {_metricas['memoria_mb']} MB<br>"
        f"CPU: {_metricas['uso_cpu']}%<br>"
        f"Sistema Operacional: {platform.system()} ({_metricas['so'].split('-')[1].split('.')[0]})"
    )
    return _output
@APP.route('/info')
def _info():
    return jsonify({"Integrantes": _NOME_})

@APP.route('/metricas')
def _metricas():
    _dados = _coletar_metricas_sistema()
    
    return jsonify(_dados)

if __name__ == '__main__':
    APP.run(debug=True, host='0.0.0.0', port=5000)