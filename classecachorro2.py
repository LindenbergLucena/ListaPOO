"""
2. Crie uma classe Animal com o atributo tipo (ex: cachorro, gato). 
Crie dois objetos e mostre o tipo de cada um. 
"""
class Animal:
    def __init__(self, animal):
        self.animal = animal
        # self.gato = gato

# Criando dois objetos
c = Animal('Cachorro')
g = Animal('Gato')

# Imprimindo o tipo de cada um
print(f'\nO primeiro animal é um,: {c.animal}')
print(f'\nO segundo animal é um: {g.animal}')


