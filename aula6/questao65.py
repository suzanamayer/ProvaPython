# Entrada de dados
print()
numero = int(input("Informe um número inteiro (0 para parar): "))

qtd_pares = 0
qtd_impares = 0

# Processamento
while numero != 0:
    if numero % 2 == 0:
        qtd_pares = qtd_pares + 1
    else:
        qtd_impares = qtd_impares + 1
    numero = int(input("Informe um número inteiro (0 para parar): "))

# Saída de dados
print(f"Quantidade de pares: {qtd_pares}")
print(f"Quantidade de ímpares: {qtd_impares}")
print()