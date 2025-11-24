"""
5. Crie uma classe Aluno com os atributos nome e nota. 
Peça para o usuário digitar os valores e mostre o resultado.
"""
class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def __str__(self):
        return f"Aluno: {self.nome}, Nota: {self.nota}"


# Solicita os dados do usuário
nome = input("Digite o nome do aluno: ")
nota = float(input("Digite a nota do aluno: "))

# Cria o objeto Aluno
aluno = Aluno(nome, nota)

# Exibe o resultado
print("\nInformações do Aluno:")
print(aluno)
