"""
6. Crie uma classe ContaBancaria com o atributo saldo. 
Crie duas contas com saldos diferentes e mostre ambos.
"""
class ContaBancaria:
    def __init__(self, saldo, mostrar_saldo):
        self.saldo = saldo
        self.mostrar_saldo = mostrar_saldo

# Criando as contas 2 contas
conta1 = ContaBancaria(3000)
conta2 = ContaBancaria(5000)

# Mostrando ambos os saldos
print(f'O saldo da conta 1 é: R$ {conta1.saldo:.2f}')
print(f'O saldo da conta 2 é: R$ {conta2.saldo:.2f}')