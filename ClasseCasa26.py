"""
26. Crie uma classe Casa com atributos cor e tamanho. 
Crie duas casas com valores diferentes e exiba os dados.
"""
class Casa:
    def _init_(self, cor, tamanho): # Este é o construtor da classe. Ele é chamado quando um novo objeto 
        self.cor = cor              # Casa é criado. Ele recebe a cor e o tamanho como argumentos 
        self.tamanho = tamanho      # e os armazena nos atributos self.cor e self.tamanho.                      
                                    
    def exibir_informacoes(self): # Este método exibe a cor e o tamanho da casa.
        print(f'Cor: {self.cor}')
        print(f'Tamanho: {self.tamanho}')

# Criando as duas casas
casa1 = Casa('azul', 160) # Cria um objeto Casa chamado casa1 de cor "azul" e tamanho 160.
casa2 = Casa('verde', 120) # Cria um objeto Casa chamado casa2 de cor "verde" e tamanho 120.

# Imprimindo as informações das duas casas
print("\nInformações da Casa 1:")
casa1.exibir_informacoes() # Chama o método exibir_informacoes() do objeto casa1 e mostra as informações.

print("\nInformações da Casa 2:")
casa2.exibir_informacoes() # Chama o método exibir_informacoes() do objeto casa2 e mostra as informações.

