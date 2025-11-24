"""
1. Crie uma classe chamada Pessoa com o atributo nome. 
Crie dois objetos (p1 e p2) e atribua nomes diferentes. 
Imprima o nome de cada pessoa."""
class Pessoa:
    def __init__(self, nome):
        self.nome = nome

# Criando os objetos p1 e p2 com nomes diferentes
p1 = Pessoa('Lindenberg')
p2 = Pessoa('Lorenna e Brendha')

# Imprimindo o nome de cada pessoa
print(f'\nNome da pessoa 1: {p1.nome}')
print(f'\nNome da pessoa 2: {p2.nome}')
