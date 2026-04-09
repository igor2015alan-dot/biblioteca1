from pydantic import Basemodel, EmailStr

class LeitorCreate (Basemodel):
    id: int
    nome: str
    email:EmailStr

class Leitorout (Basemodel):
    id: int
    nome: str
    email: EmailStr