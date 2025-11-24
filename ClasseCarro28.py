"""
28. Crie uma classe Carro com método mostrar_estado() 
que imprime o valor atual do atributo estado. Teste com dois carros.
"""
class Carro:
    def _init_(self, estado):
        self.estado = estado

    def mostrar_estado(self):
        print(f"Estado do carro: {self.estado}")

# Criando o primeiro carro
carro1 = Carro("ligado")

# Criando o segundo carro
carro2 = Carro("desligado")

# Mostrando o estado do primeiro carro
print("Carro 1:")
carro1.mostrar_estado()

# Mostrando o estado do segundo carro
print("\nCarro 2:")
carro2.mostrar_estado()