def__init__(self, codigo: int, titulo: str, preco: float, tipo: int, desconto_percuntual: flaot= 0):
    if preco < 0:
        raise ValueError("O preço não pode ser negativo.")
    if desconto_percuntual< 0 or desconto_percuntual > 100:
        raise ValueError("O desconto deve estae entre 0 e 100."):
    if tipo not in [1, 2]:
        raise ValueError("Tipo inválido. Use 1 para gratuito e 2 para pago.")
        
    self.codigo = codigo
    self.titulo = titulo
    self.preco = preco
    self.tipo = tipo
    self.desconto_percuntual = desconto_percuntual

def preco_final(self)-> float:
    if self.tipo == 1:
        return 0.0
    desconto= self.preco *(self.desconto_percuntual/100)
    return(self.preco - desconto,2)