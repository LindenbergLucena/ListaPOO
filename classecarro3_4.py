"""
3 e 4. Crie uma classe Carro com o atributo estado definido como 'novo'. 
Crie um carro fusca e outro ferrari, mude o estado do ferrari para 'usado' e imprima 
os dois estados. 
"""
class Carro:
    def __init__(self, modelo, cor, estado='novo'):
        self.modelo = modelo
        self.estado = estado
        self.cor = cor

# Criando os carros e as cores
fusca = Carro('Fusca', 'azul')
ferrari = Carro('Ferrari', 'vermelha')

# Alterando o estado do Ferrari para 'usado'
ferrari.estado = 'usado'

# Imprimindo os estados dos carros e as cores
print(f"\nO {fusca.modelo} está no estado {fusca.estado} e na cor {fusca.cor}")
print(f"\nA {ferrari.modelo} está no estado {ferrari.estado} e na cor {ferrari.cor}")
