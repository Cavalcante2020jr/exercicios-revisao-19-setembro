def contar_vogais_consoantes():
    frase = input("Digite uma frase: ").lower()  # deixa tudo minúsculo para facilitar
    
    vogais = "aeiou"
    qtd_vogais = 0
    qtd_consoantes = 0

    for char in frase:
        if char.isalpha():  # só considera letras
            if char in vogais:
                qtd_vogais += 1
            else:
                qtd_consoantes += 1

    print(f"\n🔤 Número de vogais: {qtd_vogais}")
    print(f"🔡 Número de consoantes: {qtd_consoantes}")


# Executa o programa
contar_vogais_consoantes()
