"""
10. Crie uma classe Lampada com o atributo estado (acesa ou apagada). 
Implemente um método ligar() que altera o estado. 
Mostre o resultado.
"""
class Lampada:
    def __init__(self):
        self.acesa = False # Considerando a lampada apagada

    def acender(self):
        self.acesa = True # Considerando a lampada acesa
# Criando o objeto
a_lampada = Lampada()

# Mostrando o resultado inicial (lampada apagada)
print(f'A lampada está acesa? {a_lampada.acesa}')

# Acendendo a lampada
a_lampada.acender()

# Mostrando o resultado após acender
print(f'A lampada está acesa? {a_lampada.acesa}')
