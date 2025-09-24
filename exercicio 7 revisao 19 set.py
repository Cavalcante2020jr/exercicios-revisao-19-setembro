def interruptor_luz():
    luz_acesa = False  # Estado inicial: luz apagada

    while True:
        escolha = input("\nO que fazer? (1: apertar interruptor, 0: sair): ")

        if escolha == "1":
            # Inverte o estado da luz
            luz_acesa = not luz_acesa

            # Mostra o estado atual
            if luz_acesa:
                print("A luz está ACESA.")
            else:
                print("A luz está APAGADA.")

        elif escolha == "0":
            print("Encerrando o programa. Até mais!")
            break
        else:
            print("Opção inválida. Digite 1 ou 0.")

# Executa o programa
interruptor_luz()
