import datetime

def abrir_conta():
    """Simula a abertura de uma conta bancária."""

    print("Bem-vindo(a) ao sistema de abertura de conta!")

    nome = input("Por favor, insira seu nome completo: ")
    email = input("Digite seu endereço de e-mail: ")
    cpf = input("Digite seu CPF (apenas números): ")
    while not cpf.isdigit() or len(cpf) != 11:
        print("CPF inválido. Por favor, insira um CPF válido com 11 dígitos.")
        cpf = input("Digite seu CPF novamente: ")

    while True:
        try:
            dia = int(input("Digite o dia de nascimento: "))
            mes = int(input("Digite o mês de nascimento: "))
            ano = int(input("Digite o ano de nascimento: "))
            data_nascimento = datetime.date(ano, mes, dia)
            break
        except ValueError:
            print("Data de nascimento inválida. Por favor, insira uma data válida.")

    print("\nConta criada com sucesso!")
    print("Informações da conta:")
    print(f"Nome: {nome}")
    print(f"E-mail: {email}")
    print(f"CPF: {cpf}")
    print(f"Data de Nascimento: {data_nascimento.strftime('%d/%m/%Y')}") # Formata a data para dd/mm/aaaa

# Executa a função para abrir a conta
abrir_conta()