def media_da_turma():
    try:
        qtd_alunos = int(input("Digite a quantidade de alunos: "))
        
        if qtd_alunos <= 0:
            print("⚠️ A quantidade de alunos deve ser maior que zero.")
            return

        soma_notas = 0

        for i in range(1, qtd_alunos + 1):
            while True:
                try:
                    nota = float(input(f"Digite a nota do aluno {i} (0 a 10): "))
                    
                    if 0 <= nota <= 10:
                        soma_notas += nota
                        break  # sai do while quando a nota for válida
                    else:
                        print("⚠️ Nota inválida! Digite um valor entre 0 e 10.")
                except ValueError:
                    print("⚠️ Entrada inválida! Digite apenas números.")
        
        media = soma_notas / qtd_alunos
        print(f"\n📊 A média da turma é: {media:.2f}")

    except ValueError:
        print("⚠️ Entrada inválida! Digite um número inteiro para a quantidade de alunos.")


# Executa o programa
media_da_turma()
