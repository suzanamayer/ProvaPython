# Entrada de dados
print()
qtd_positivos = 0
qtd_negativos = 0
qtd_zeros = 0
i = 1

# Processamento
while i <= 15:
    numero = int(input("Informe um número inteiro: "))
    if numero > 0:
        qtd_positivos = qtd_positivos + 1
    elif numero < 0:
        qtd_negativos = qtd_negativos + 1
    else:
        qtd_zeros = qtd_zeros + 1
    i = i + 1

# Saída de dados
print(f"Positivos: {qtd_positivos}")
print(f"Negativos: {qtd_negativos}")
print(f"Zeros: {qtd_zeros}")
print()