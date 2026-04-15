from flask import Flask, json, make_response # Importa o framework Flask para criar a aplicacao web
from db import db  # Importa a instancia do banco de dados SQLAlchemy
from routes.filme_routes import filme_routes # Importa as rotas do modulo de filmes

app = Flask(__name__) # Cria a instancia da aplicacao Flask

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///filmes.db' # Configura a URI do banco de dados SQLite

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Desativa o rastreamento de modificacoes do SQLAlchemy

db.init_app(app)  # Inicializa a aplicacao com a instancia do banco de dados

app.register_blueprint(filme_routes) # Registra o blueprint das rotas de filme na aplicacao Flask

# Tratamento global de erros HTTP para respostas JSON consistentes
@app.errorhandler(404)
def not_found(error):
    response = make_response(
        json.dumps({'mensagem': 'Rota nao encontrada.'}, ensure_ascii=False),
        404
    )
    response.headers['Content-Type'] = 'application/json'
    return response

@app.errorhandler(405)
def method_not_allowed(error):
    response = make_response(
        json.dumps({'mensagem': 'Metodo HTTP nao permitido.'}, ensure_ascii=False),
        405
    )
    response.headers['Content-Type'] = 'application/json'
    return response

@app.errorhandler(500)
def internal_error(error):
    response = make_response(
        json.dumps({'mensagem': 'Erro interno do servidor.'}, ensure_ascii=False),
        500
    )
    response.headers['Content-Type'] = 'application/json'
    return response

# Verifica se o script esta sendo executado diretamente
if __name__ == '__main__':  
    # Garante que as tabelas do banco de dados sejam criadas dentro do contexto da aplicacao
    with app.app_context():  
        db.create_all()  

    app.run(debug=True)  # Inicia o servidor Flask no modo debug (util para desenvolvimento)
