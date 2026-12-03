# Entrada de dados
print()
numero = int(input("Informe um número inteiro (negativo para parar): "))
print()

maior = numero

# Processamento
while numero >= 0:
    if numero > maior:
        maior = numero
    numero = int(input("Informe um número inteiro (negativo para parar): "))

# Saída de dados
print(f"O maior número informado foi: {maior}")
print()