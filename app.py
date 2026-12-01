from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3, re
from pathlib import Path

app = Flask(__name__)
CORS(app)
DB = Path(__file__).resolve().parent / 'solicitacoes.db'

def init_db():
    with sqlite3.connect(DB) as con:
        con.execute('''CREATE TABLE IF NOT EXISTS solicitacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL, telefone TEXT NOT NULL, email TEXT NOT NULL,
            equipamento TEXT NOT NULL, problema TEXT NOT NULL,
            criado_em DATETIME DEFAULT CURRENT_TIMESTAMP)''')

@app.post('/api/solicitacoes')
def criar_solicitacao():
    data = request.get_json(silent=True) or request.form
    campos = ['nome','telefone','email','equipamento','problema']
    values = {campo: str(data.get(campo, '')).strip() for campo in campos}
    if any(not values[c] for c in campos):
        return jsonify(message='Preencha todos os campos obrigatórios.'), 400
    if len(values['nome']) < 2 or len(values['problema']) < 10:
        return jsonify(message='Confira o nome e descreva melhor o problema (mínimo de 10 caracteres).'), 400
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', values['email']):
        return jsonify(message='Informe um e-mail válido.'), 400
    try:
        with sqlite3.connect(DB) as con:
            con.execute('INSERT INTO solicitacoes (nome,telefone,email,equipamento,problema) VALUES (?,?,?,?,?)', tuple(values[c] for c in campos))
        return jsonify(message='Solicitação recebida com sucesso! Entraremos em contato.'), 201
    except sqlite3.Error:
        app.logger.exception('Erro ao armazenar solicitação')
        return jsonify(message='Ocorreu um erro ao registrar. Tente novamente mais tarde.'), 500

@app.get('/api/health')
def health():
    return jsonify(status='ok')

if __name__ == '__main__':
    init_db()
    app.run(debug=False, port=5000)
