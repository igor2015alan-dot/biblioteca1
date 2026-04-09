from domain.leitor import Leitor
from domain.livro import Livro
from repositories.mery import db

def criar-leitor(data):
    leitor = Leitor(id=data.id, nome=data.nome, email=data.email)
    db.leitores[leitor.id] = leitor
    return leitor
    
def listar_leitores():
    return list(dbleitores.values())

def criarlivro(data):
    livro = Livro(
        codigo=data.codigo,
        titulo=data.titulo,
        preco=data.preco,
        tipo=data.tipo,
        desconto_percentual=dara.desconto_percentual
    )
    db.livros[livro.codigo] = livro
    return livro

def listar_livros():
    return list(db.livros.values())

def buscar_livro(codigo: int):
    return db.livros.get(codigo)

def alterar_preco_livro(codigo: int, novo_preco: float):
    livro = db.livros.get(codigo)
    if not livro:
        return None
    if novo_preco < 0:
        raise ValueError("O preço não pode ser negativo.")
    livro.preco = novo_preco
    return livro
