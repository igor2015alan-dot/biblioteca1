from fastapi import APIRouer
from schemas.leitor import Leitorcreater, leitorout
from services.biblioteca_servece import criar_leitor, listar_leitores

router = ApiRouter(prefix="/leitores", tag=["Leitores"])


@router.post("", response_model=LeitorOut)
def post_leitor(data: LeitorCreate):
    return criar_leitor(data)
    

@router.get("", response_model=list[LeitorOut])
    def get_leitores():
        return listar_leitores()
