def controle_despesas():
    despesas = []  # Lista para armazenar os valores

    print("=== Controle de Despesas ===")
    print("Digite o valor de cada despesa (0 para encerrar):")

    while True:
        try:
            valor = float(input("Despesa: R$ "))
        except ValueError:
            print("Entrada inválida! Digite um número.")
            continue

        if valor == 0:
            break
        elif valor < 0:
            print("Não é permitido valor negativo.")
            continue
        else:
            despesas.append(valor)

    print("\n=== Resumo ===")
    if len(despesas) > 0:
        total = sum(despesas)
        quantidade = len(despesas)
        media = total / quantidade

        print(f"Total gasto: R$ {total:.2f}")
        print(f"Número de despesas: {quantidade}")
        print(f"Valor médio por despesa: R$ {media:.2f}")
    else:
        print("Nenhuma despesa registrada.")

# Executa o programa
controle_despesas()
