from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

class SistemaAdm:
    def __init__(self, db_path='gestao_projetos.db'):
        self.db_path = db_path
        self._criar_tabela()

    def _criar_tabela(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS projetos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    descricao TEXT NOT NULL,
                    data_inicio TEXT NOT NULL,
                    data_prazo TEXT NOT NULL
                )
            """)
            conn.commit()

    def criar_projeto(self, nome, descricao, data_inicio, data_prazo):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO projetos (nome, descricao, data_inicio, data_prazo)
                VALUES (?, ?, ?, ?)
            """, (nome, descricao, data_inicio, data_prazo))
            conn.commit()

    def listar_projetos(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nome FROM projetos ORDER BY id DESC")
            projetos = cursor.fetchall()
        return projetos

    def limpar_banco_dados(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM projetos")
            conn.commit()

sistema = SistemaAdm()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        data_inicio = request.form['data_inicio']
        data_prazo = request.form['data_prazo']
        sistema.criar_projeto(nome, descricao, data_inicio, data_prazo)
        return redirect(url_for('index'))  # PRG

    projetos = sistema.listar_projetos()
    return render_template('index.html', projetos=projetos)  # .html

@app.route('/limpar_banco', methods=['POST'])
def limpar_banco():
    sistema.limpar_banco_dados()
    return redirect(url_for('index'))  # PRG

if __name__ == '__main__':
    app.run(debug=True)