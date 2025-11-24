"""
11. Crie uma classe Funcionario com os atributos nome e salario. 
Imprima o nome e o salário de dois funcionários.
"""
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

# Crinado dois funcionários
funcionario1 = Funcionario('Lindenberg', 'R$ 14.000,00' )
funcionario2 = Funcionario('Lucena', 'R$ 12.000,00')

# Imprimindo o nome e o salário dos funcionários
print(f'\nO funcionário 1, {funcionario1.nome}, recebe um salário de R$ {funcionario1.salario}')  
print(f'\nO funcionário 2, {funcionario2.nome}, recebe um salário de R$ {funcionario2.salario}')    