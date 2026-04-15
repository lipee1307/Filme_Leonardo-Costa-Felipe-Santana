from models.filme_models import Filme  # Importa o modelo Filme
from db import db  # Importa a conexão com o banco de dados
import json
from flask import make_response, request

# Campos obrigatórios para criar um filme
CAMPOS_OBRIGATORIOS = ['titulo', 'genero', 'duracao', 'lancamento', 'diretor']

# Campos que devem ser strings não vazias
CAMPOS_STRING = ['titulo', 'genero', 'diretor']

# Campos que devem ser inteiros positivos
CAMPOS_INTEIRO = ['duracao', 'lancamento']


def _json_response(data, status_code=200):
    """Cria uma resposta JSON padronizada."""
    response = make_response(
        json.dumps(data, ensure_ascii=False, sort_keys=False),
        status_code
    )
    response.headers['Content-Type'] = 'application/json'
    return response


# Função para obter todos os filmes
def get_filmes():
    try:
        filmes = Filme.query.all()  # Busca todos os filmes no banco de dados
    except Exception:
        return _json_response(
            {'mensagem': 'Erro interno ao acessar o banco de dados.', 'dados': []},
            500
        )

    return _json_response({
        'mensagem': 'Lista de filmes.',
        'dados': [filme.json() for filme in filmes]
    }, 200)


# Função para obter um filme específico por ID
def get_filme_by_id(filme_id):
    if not isinstance(filme_id, int) or filme_id <= 0:
        return _json_response(
            {'mensagem': 'ID inválido. Deve ser um número inteiro positivo.', 'dados': {}},
            400
        )

    try:
        filme = Filme.query.get(filme_id)  # Busca o filme pelo ID
    except Exception:
        return _json_response(
            {'mensagem': 'Erro interno ao acessar o banco de dados.', 'dados': {}},
            500
        )

    if filme:
        return _json_response({
            'mensagem': 'Filme encontrado.',
            'dados': filme.json()
        }, 200)
    else:
        return _json_response(
            {'mensagem': 'Filme não encontrado.', 'dados': {}},
            404
        )


# Função para criar um novo filme
def create_filme(filme_data):
    # Valida se o corpo da requisição foi fornecido
    if filme_data is None:
        return _json_response(
            {'mensagem': 'O corpo da requisição deve ser um JSON válido.'},
            400
        )

    # Valida se todos os campos obrigatórios foram fornecidos
    campos_faltantes = [campo for campo in CAMPOS_OBRIGATORIOS if campo not in filme_data]
    if campos_faltantes:
        return _json_response(
            {'mensagem': f'Campos obrigatórios faltando: {", ".join(campos_faltantes)}.'},
            400
        )

    # Valida se os campos de texto não estão vazios
    for campo in CAMPOS_STRING:
        valor = filme_data[campo]
        if not isinstance(valor, str) or not valor.strip():
            return _json_response(
                {'mensagem': f'O campo "{campo}" deve ser uma string não vazia.'},
                400
            )

    # Valida se os campos numéricos são inteiros positivos
    for campo in CAMPOS_INTEIRO:
        valor = filme_data[campo]
        if not isinstance(valor, int) or valor <= 0:
            return _json_response(
                {'mensagem': f'O campo "{campo}" deve ser um número inteiro positivo.'},
                400
            )

    try:
        novo_filme = Filme(
            titulo=filme_data['titulo'].strip(),
            genero=filme_data['genero'].strip(),
            duracao=filme_data['duracao'],
            lancamento=filme_data['lancamento'],
            diretor=filme_data['diretor'].strip()
        )

        db.session.add(novo_filme)  # Adiciona o novo filme ao banco de dados
        db.session.commit()  # Confirma a transação no banco
    except Exception:
        db.session.rollback()  # Reverte a transação em caso de erro
        return _json_response(
            {'mensagem': 'Erro interno ao salvar o filme no banco de dados.'},
            500
        )

    return _json_response({
        'mensagem': 'Filme cadastrado com sucesso.',
        'filme': novo_filme.json()
    }, 201)
