def menu_caixa():
    while True:
        print("\n=== Caixa Eletrônico ===")
        print("1 - Ver saldo")
        print("2 - Fazer depósito")
        print("3 - Fazer saque")
        print("0 - Sair")

        escolha = input("Digite a opção desejada: ")

        if escolha == "1":
            print("Você escolheu 'Ver saldo'.")
        elif escolha == "2":
            print("Você escolheu 'Fazer depósito'.")
        elif escolha == "3":
            print("Você escolheu 'Fazer saque'.")
        elif escolha == "0":
            print("Encerrando o programa. Obrigado!")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Executa o menu
menu_caixa()
