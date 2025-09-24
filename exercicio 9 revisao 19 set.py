def classificacao_idades():
    # Contadores para cada categoria
    criancas = 0
    adolescentes = 0
    adultos = 0
    idosos = 0

    print("=== Classificação de Idades ===")

    for i in range(1, 11):  # 10 pessoas
        while True:
            try:
                idade = int(input(f"Digite a idade da pessoa {i}: "))
                if idade < 0:
                    print("Idade inválida! Digite um número positivo.")
                    continue
                break
            except ValueError:
                print("Entrada inválida! Digite um número inteiro.")

        # Classificação
        if 0 <= idade <= 12:
            criancas += 1
        elif 13 <= idade <= 17:
            adolescentes += 1
        elif 18 <= idade <= 59:
            adultos += 1
        else:  # 60 ou mais
            idosos += 1

    # Resultado final
    print("\n=== Resultado ===")
    print(f"Crianças (0-12): {criancas}")
    print(f"Adolescentes (13-17): {adolescentes}")
    print(f"Adultos (18-59): {adultos}")
    print(f"Idosos (60+): {idosos}")

# Executa o programa
classificacao_idades()
