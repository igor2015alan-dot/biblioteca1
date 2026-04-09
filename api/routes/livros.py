from fastapi impot APIRouter, HTTPException
from pydantic import BaseModel
from schemas.livro import LivroCreate, LivroOut
from service.bibliotece_service import (
    criar_livro,
    listar_livro,
    buscar_livro,
    alterar_preco_livro,
)

router = APIRouter,(prefix="/livros", tag=["livros"])

class AlterarPrecoImput(BaseModel):
    preco: float

    
@router.post("", response_model=livroOut)
    def post_livro(data:LivroCreate):
        return criar_livro(data)

@router.get("", response_model=list[LIvrosOut])
    def get_livros():
        return listar_livro()

@router.get("/{codego}" response_model=LivroOut)

def get_livro(codigo: int):
    livro = buscar_livro(codigo)
    id not livro:
    raise HTTPException(status_code=404, detail="Livro não encontrado.")
        return livro

@router.get("/{codigo}/preco-final")
    def get_preco_final(codigo: int):
        livro = buscar_livro(codigo)
        if not livro:
            raise HTTPException(status_code=404, detail="Livro não encontrado.")
        return {"codigo": livro.codigo,"titulo":livro.titulo,"preco_final": livro_preco()}