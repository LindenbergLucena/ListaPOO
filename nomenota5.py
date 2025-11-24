"""
5. Crie uma classe Aluno com os atributos nome e nota. 
Peça para o usuário digitar os valores e mostre o resultado.
"""
class Aluno:
    def __init__(self, nome, nota1, nota2, media):
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2
        self.media = media

nome = input('Digite o nome do aluno: ')
nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2) / 2
if media >= 7.0:
    print(f'O aluno {nome}, com média {media}, foi aprovado por média')
elif media < 7.0 and media >= 5.0:
    print(f'O aluno {nome}, com média {media}, vai fazer prova final')
else:
    print(f'O aluno {nome}, com média {media}, foi reprovado')