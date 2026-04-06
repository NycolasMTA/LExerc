senha = "QueroMorrer"

while True:
    Senha = input("Digite a senha: ")

    if Senha == senha:
        print("Acesso Permitido!")
        break
    else:
        print("Senha Incorreta. Tente novamente.")
