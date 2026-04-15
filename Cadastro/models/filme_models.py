from db import db                       # DE db IMPORTAR db: importa a instância do SQLAlchemy que gerencia o banco de dados

class Filme(db.Model):                   # Define a classe Carro como um modelo do SQLAlchemy (herda de db.Model)
    __tablename__ = 'filmes'              # Nome da tabela no banco de dados será "carros"

    id = db.Column(db.Integer, primary_key=True)          # Coluna "id": número inteiro, chave primária (identificador único)
    titulo = db.Column(db.String(80), nullable=False, index=True)     # Coluna "titulo": texto com limite de 80 caracteres, não pode ser nula (indexada para buscas por título)
    genero = db.Column(db.String(80), nullable=False, index=True)      # Coluna "genero": texto com limite de 80 caracteres, não pode ser nula (indexada para filtros por gênero)
    duracao = db.Column(db.Integer, nullable=False)           # Coluna "duracao": número inteiro, não pode ser nulo
    lancamento = db.Column(db.Integer, nullable=False, index=True)  # Coluna "lancamento": número inteiro, não pode ser nulo (indexada para ordenação/filtros por ano)
    diretor = db.Column(db.String(80), nullable=False, index=True)  # Coluna "diretor": texto com limite de 80 caracteres, não pode ser nula (indexada para filtros por diretor)    

    def json(self):                                        # Define o método json() que retorna os dados do carro como dicionário
        return {
            'titulo': self.titulo,    # Retorna o modelo do carro
            'genero': self.genero, ''     # Retorna a marca do carro
            'duracao': self.duracao,           # Retorna o ano do carro
            'lancamento': self.lancamento,
            'diretor': self.diretor
        }
