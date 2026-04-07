from models.filme_models import Filme  # Importa o modelo Carro
from db import db  # Importa a conexão com o banco de dados
import json
from flask import make_response, request

# Função para obter todos os carros
def get_filmes():
    filmes = Filme.query.all()  # Busca todos os carros no banco de dados
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de filmes.',
            'dados': [filme.json() for filme in filmes]  # Converte os objetos de carro para JSON
        }, ensure_ascii=False, sort_keys=False)  # Mantém caracteres especiais corretamente formatados
    )
    response.headers['Content-Type'] = 'application/json'  # Define o tipo de conteúdo como JSON
    return response

# Função para obter um carro específico por ID
def get_filme_by_id(filme_id):
    filme = Filme.query.get(filme_id)  # Busca o carro pelo ID

    if filme:  # Verifica se o carro foi encontrado
        response = make_response(
            json.dumps({
                'mensagem': 'Filme encontrado.',
                'dados': filme.json()  # Converte os dados do carro para formato JSON
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'  # Garante que o tipo da resposta seja JSON
        return response
    else:
        # Se o carro não for encontrado, retorna erro com código 404
        response = make_response(
            json.dumps({'mensagem': 'Filme não encontrado.', 'dados': {}}, ensure_ascii=False),
            404  # Código HTTP 404 para "Não encontrado"
        )
        response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
        return response

# Função para criar um novo carro
def create_filme(filme_data):
    # Valida se todos os campos obrigatórios foram fornecidos
    if not all(key in filme_data for key in ['titulo', 'genero', 'duracao', 'lancamento', 'diretor']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. Título, gênero, duração, lançamento e diretor são obrigatórios.'}, ensure_ascii=False),
            400  # Código HTTP 400 para requisição inválida
        )
        response.headers['Content-Type'] = 'application/json'  # Garante que a resposta seja em JSON
        return response
    
    # Se os dados forem válidos, cria o novo carro
    novo_filme = Filme(
        titulo=filme_data['titulo'],
        genero=filme_data['genero'],
        duracao=filme_data['duracao'],
        lancamento=filme_data['lancamento'],
        diretor=filme_data['diretor']
    )
    
    db.session.add(novo_filme)  # Adiciona o novo carro ao banco de dados
    db.session.commit()  # Confirma a transação no banco

    # Resposta de sucesso com os dados do novo carro
    response = make_response(
        json.dumps({
            'mensagem': 'Filme cadastrado com sucesso.',
            'filme': novo_filme.json()  # Retorna os dados do carro cadastrado
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'  # Define que a resposta é em JSON
    return response
