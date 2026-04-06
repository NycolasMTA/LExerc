while True:
    print("\n--- MENU DE OPÇÕES ---")
    print("1 - Exibir Mensagem")
    print("2 - Dividir 32 / 7")
    print("0 - Sair")

    Escolha = input("Digite sua escolha: ")

    if Escolha == "0":
        print("Encerrando programa...")
        break
    elif Escolha == "1":
        print("O mundo vira imrmão, o mundo sempre vira!")
    elif Escolha == "2":
        print("O resultado é 4,5")
    else:
        print("Opção inválida! Escolha entre 0, 1 ou 2.")