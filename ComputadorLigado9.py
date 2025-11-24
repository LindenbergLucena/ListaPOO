"""
9. Crie uma classe Computador com o atributo ligado iniciado como False. 
Crie um método ligar() que muda o estado para True. Teste o método com um objeto.
"""

class Computador:
    def __init__(self):
        self.ligado = False  # Inicialmente, o computador está desligado

    def ligar(self):
        self.ligado = True  # Define o estado como ligado

# Criando um objeto Computador
meu_computador = Computador()

# Verificando o estado inicial (desligado)
print(f"O computador está ligado? {meu_computador.ligado}")

# Ligando o computador (criar uma função)
meu_computador.ligar()

# Verificando o estado após ligar
print(f"O computador está ligado? {meu_computador.ligado}")