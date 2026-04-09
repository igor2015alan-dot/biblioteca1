from pydantic import Basemodel, EmailStr

class LivroCreate (Basemodel):
    codigo: int
    titulo: str
    preco:float
    tipo: int
    desconto_percentual: float = 0

class Livroout (Basemodel):
    codigo : int
    titulo : str
    preco:float
    tipo: int
    desconto_percentual: float
