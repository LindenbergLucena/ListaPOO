class Carro:
    def __init__(self, nome, cor):
        self.nome = nome
        self.cor = cor

# Criando um Fusca azul
fusca = Carro("Fusca", "azul")

# Criando uma Ferrari vermelha
ferrari = Carro("Ferrari", "vermelha")

# Imprimindo o nome e a cor de cada carro
print(f"O {fusca.nome} é {fusca.cor}")
print(f"A {ferrari.nome} é {ferrari.cor}")