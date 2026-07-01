# app.py
from flask import Flask
from controllers.usuario_routes import usuario_bp # Importa o arquivo de rotas blueprint porque senao o codigo fica imenso

app = Flask(__name__)

# Registra as rotas de usuário no Flask
app.register_blueprint(usuario_bp)

@app.route("/")
def home():
    return "API canhelp tá rodando"

if __name__ == "__main__":
    app.run(debug=True)