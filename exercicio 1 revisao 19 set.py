def votacao():
    # Códigos válidos e suas descrições
    opcoes = {
        10: "Candidato A",
        20: "Candidato B",
        30: "Candidato C",
        98: "Voto Nulo",
        99: "Voto em Branco"
    }

    while True:
        try:
            voto = int(input("Digite seu voto (10, 20, 30, 98, 99): "))
            if voto in opcoes:
                print(f"✅ Voto registrado: {opcoes[voto]}")
                break
            else:
                print("⚠️ Código inválido! Tente novamente.")
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números.")

# Executa a votação
votacao()
