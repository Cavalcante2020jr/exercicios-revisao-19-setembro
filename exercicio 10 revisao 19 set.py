def verificador_turma():
    alguem_reprovou = False  # flag inicial

    print("=== Verificador de Turma ===")

    for i in range(1, 6):  # 5 alunos
        while True:
            try:
                nota = float(input(f"Digite a nota do aluno {i} (0 a 10): "))
                if 0 <= nota <= 10:
                    break
                else:
                    print("Nota inválida! Digite um valor entre 0 e 10.")
            except ValueError:
                print("Entrada inválida! Digite um número.")

        # Se a nota for menor que 5, ativa o flag
        if nota < 5.0:
            alguem_reprovou = True

    # Após verificar todos
    print("\n=== Resultado ===")
    if alguem_reprovou:
        print("A turma possui pelo menos um aluno reprovado.")
    else:
        print("Parabéns! Todos na turma foram aprovados.")

# Executa o programa
verificador_turma()
