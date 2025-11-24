"""
8. Crie uma classe Produto com atributos nome e preco. 
Crie três produtos e exiba seus nomes e preços.
"""
class Produto():
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco # Método construtor

# Criando os 3 produtos (objetos)
produto1 = Produto('Fava grande', 35.0)
produto2 = Produto('1 litro de Matuta', 32.0)
produto3 = Produto('1 Kg de Limão', 5.0)

# Exibindo nomes e preços
print(f'\nO produto 1, {produto1.nome}, custa R$ {produto1.preco}')
print(f'\nO produto 2, {produto2.nome}, custa R$ {produto2.preco}')
print(f'\nO produto 3, {produto3.nome}, custa R$ {produto3.preco}')
