from models.filme_models import Filme  # Importa o modelo Filme
from db import db  # Importa a conexao com o banco de dados
import json
from flask import make_response, request

# Funcao para obter todos os filmes
def get_filmes():
    try:
        filmes = Filme.query.all()  # Busca todos os filmes no banco de dados
        response = make_response(
            json.dumps({
                'mensagem': 'Lista de filmes.',
                'dados': [filme.json() for filme in filmes]  # Converte os objetos de filme para JSON
            }, ensure_ascii=False, sort_keys=False)  # Mantem caracteres especiais corretamente formatados
        )
        response.headers['Content-Type'] = 'application/json'  # Define o tipo de conteudo como JSON
        return response
    except Exception:
        response = make_response(
            json.dumps({'mensagem': 'Erro interno ao buscar filmes.', 'dados': []}, ensure_ascii=False),
            500
        )
        response.headers['Content-Type'] = 'application/json'
        return response

# Funcao para obter um filme especifico por ID
def get_filme_by_id(filme_id):
    try:
        filme = Filme.query.get(filme_id)  # Busca o filme pelo ID

        if filme:  # Verifica se o filme foi encontrado
            response = make_response(
                json.dumps({
                    'mensagem': 'Filme encontrado.',
                    'dados': filme.json()  # Converte os dados do filme para formato JSON
                }, ensure_ascii=False, sort_keys=False)
            )
            response.headers['Content-Type'] = 'application/json'  # Garante que o tipo da resposta seja JSON
            return response
        else:
            # Se o filme nao for encontrado, retorna erro com codigo 404
            response = make_response(
                json.dumps({'mensagem': 'Filme nao encontrado.', 'dados': {}}, ensure_ascii=False),
                404  # Codigo HTTP 404 para "Nao encontrado"
            )
            response.headers['Content-Type'] = 'application/json'  # Define que a resposta e em JSON
            return response
    except Exception:
        response = make_response(
            json.dumps({'mensagem': 'Erro interno ao buscar filme.', 'dados': {}}, ensure_ascii=False),
            500
        )
        response.headers['Content-Type'] = 'application/json'
        return response

# Funcao para criar um novo filme
def create_filme(filme_data):
    # Verifica se o corpo da requisicao contem JSON valido
    if filme_data is None:
        response = make_response(
            json.dumps({'mensagem': 'Corpo da requisicao deve ser JSON valido.'}, ensure_ascii=False),
            400
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    # Valida se todos os campos obrigatorios foram fornecidos
    campos_obrigatorios = ['titulo', 'genero', 'duracao', 'lancamento', 'diretor']
    campos_faltando = [campo for campo in campos_obrigatorios if campo not in filme_data]
    if campos_faltando:
        response = make_response(
            json.dumps({
                'mensagem': f'Dados invalidos. Campos obrigatorios ausentes: {", ".join(campos_faltando)}.'
            }, ensure_ascii=False),
            400  # Codigo HTTP 400 para requisicao invalida
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    # Valida os tipos dos campos de texto
    campos_texto = ['titulo', 'genero', 'diretor']
    for campo in campos_texto:
        if not isinstance(filme_data[campo], str) or not filme_data[campo].strip():
            response = make_response(
                json.dumps({
                    'mensagem': f'O campo "{campo}" deve ser uma string nao vazia.'
                }, ensure_ascii=False),
                400
            )
            response.headers['Content-Type'] = 'application/json'
            return response

    # Valida os tipos dos campos numericos
    if not isinstance(filme_data['duracao'], int) or filme_data['duracao'] <= 0:
        response = make_response(
            json.dumps({'mensagem': 'O campo "duracao" deve ser um numero inteiro positivo.'}, ensure_ascii=False),
            400
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    if not isinstance(filme_data['lancamento'], int) or filme_data['lancamento'] <= 0:
        response = make_response(
            json.dumps({'mensagem': 'O campo "lancamento" deve ser um numero inteiro positivo.'}, ensure_ascii=False),
            400
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    try:
        # Se os dados forem validos, cria o novo filme
        novo_filme = Filme(
            titulo=filme_data['titulo'].strip(),
            genero=filme_data['genero'].strip(),
            duracao=filme_data['duracao'],
            lancamento=filme_data['lancamento'],
            diretor=filme_data['diretor'].strip()
        )

        db.session.add(novo_filme)  # Adiciona o novo filme ao banco de dados
        db.session.commit()  # Confirma a transacao no banco

        # Resposta de sucesso com os dados do novo filme
        response = make_response(
            json.dumps({
                'mensagem': 'Filme cadastrado com sucesso.',
                'filme': novo_filme.json()  # Retorna os dados do filme cadastrado
            }, ensure_ascii=False, sort_keys=False),
            201  # Codigo HTTP 201 para recurso criado com sucesso
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    except Exception:
        db.session.rollback()
        response = make_response(
            json.dumps({'mensagem': 'Erro interno ao cadastrar filme.'}, ensure_ascii=False),
            500
        )
        response.headers['Content-Type'] = 'application/json'
        return response
