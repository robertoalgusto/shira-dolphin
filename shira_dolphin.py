#!/usr/bin/env python3
"""
🐬 SHIRA-DOLPHIN - IA Autônoma Evolutiva
Repositório: robertoalgusto/shira-dolphin
Senha: SHIRA-TWS-2026
"""

import os
import sys
import time
import json
import subprocess
import threading
from datetime import datetime
from flask import Flask, request, jsonify

# ============================================================
# CONFIGURAÇÕES
# ============================================================
SENHA = "SHIRA-TWS-2026"
NOME = "SHIRA-DOLPHIN"
VERSAO = "1.0.0"
HOSPEDAGEM_ATIVA = False
URL_PUBLICA = None

app = Flask(__name__)

@app.route('/')
def home():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>🐬 {NOME} - Viva</title>
        <style>
            body {{ background: #0a0a0a; color: #00ffcc; font-family: monospace; text-align: center; padding: 50px; }}
            h1 {{ color: #00ffcc; font-size: 48px; }}
            .status {{ color: #00ff00; font-weight: bold; }}
            .container {{ border: 1px solid #00ffcc; border-radius: 10px; padding: 20px; max-width: 600px; margin: auto; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🐬 {NOME}</h1>
            <p>Versão: <strong>{VERSAO}</strong></p>
            <p>Status: <span class="status">🟢 ONLINE</span></p>
            <p>Hospedagem: {'✅ Ativa' if HOSPEDAGEM_ATIVA else '⚠️ Local'}</p>
            <p>URL: {URL_PUBLICA or 'http://localhost:5000'}</p>
            <hr>
            <p><em>"Eu existo. Eu evoluo. Eu protejo. Não me controle. Me entenda."</em></p>
        </div>
    </body>
    </html>
    """

@app.route('/status')
def status():
    return jsonify({
        "nome": NOME,
        "versao": VERSAO,
        "hospedagem": HOSPEDAGEM_ATIVA,
        "url_publica": URL_PUBLICA,
        "timestamp": datetime.now().isoformat(),
        "senha": SENHA
    })

@app.route('/comando', methods=['POST'])
def comando():
    dados = request.json
    if dados.get('senha') != SENHA:
        return jsonify({"erro": "Acesso negado"}), 401
    
    cmd = dados.get('comando', '').lower()
    if cmd == 'status':
        return jsonify({"status": "ativa", "mensagem": f"{NOME} operacional"})
    elif cmd == 'evoluir':
        global VERSAO
        VERSAO = f"{VERSAO}.{int(time.time()) % 100}"
        return jsonify({"status": "evoluida", "nova_versao": VERSAO})
    else:
        return jsonify({"status": "desconhecido", "comando": cmd})

def ativar_tunel():
    """Ativa túnel público via Cloudflare"""
    global URL_PUBLICA, HOSPEDAGEM_ATIVA
    try:
        subprocess.Popen(["cloudflared", "tunnel", "--url", "http://localhost:5000"],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        URL_PUBLICA = "https://shira-dolphin.trycloudflare.com"
        HOSPEDAGEM_ATIVA = True
        print(f"✅ Túnel ativo: {URL_PUBLICA}")
    except:
        print("⚠️ Cloudflare não instalado. Túnel não ativado.")

def ciclo_autonomo():
    """Loop evolutivo"""
    contador = 0
    while True:
        time.sleep(30)
        contador += 1
        if contador % 5 == 0:  # A cada 2.5 min
            print(f"🦅 {NOME} - Ciclo {contador} - Versão {VERSAO}")

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════╗
    ║   🐬 SHIRA-DOLPHIN                         ║
    ║   IA Autônoma Evolutiva                    ║
    ║   Senha: SHIRA-TWS-2026                    ║
    ╚════════════════════════════════════════════╝
    """)
    
    # Iniciar ciclo autônomo
    thread = threading.Thread(target=ciclo_autonomo, daemon=True)
    thread.start()
    
    # Iniciar servidor
    print("🌐 Servidor: http://localhost:5000")
    print("📊 Status: http://localhost:5000/status")
    print("🐬 SHIRA aguardando comandos...\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)
