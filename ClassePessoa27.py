"""
27. Crie uma classe Pessoa com método __init__ que mostra uma mensagem “Pessoa criada”. 
Crie dois objetos e veja o resultado.
"""
class Pessoa:
    def _init_(self):          # _init_(self) é o construtor da classe. Ele é chamado automaticamente
        print('Pessoa criada') # quando um novo objeto Pessoa é criado. 
                               # Dentro do construtor, a mensagem "Pessoa criada" é impressa no console.
 # Criando o primeiro objeto
pessoa1 = Pessoa()

# Criando o segundo objeto
pessoa2 = Pessoa()