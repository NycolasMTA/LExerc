senhaCerta = "1234"
tentativas = 3
acessoPermitido = False

while tentativas > 0:
    entrada = input(f"Digite a senha ({tentativas} tentativas restantes): ")
    if entrada == senhaCerta:
        print("Senha correta! Acesso permitido.")
        acessoPermitido = True
        break
    else:
        tentativas -= 1
        if tentativas > 0:
            print("Senha incorreta, tente novamente.")
if not acessoPermitido:
    print("Acesso bloqueado, você tentou todas as tentativas.")
