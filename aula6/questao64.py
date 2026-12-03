# Entrada de dados
print()
numero = int(input("Informe um número inteiro (0 para parar): "))
soma = 0
# Processamento
while numero != 0:
    soma = soma + numero
    numero = int(input("Informe um número inteiro (0 para parar): "))
print()
# Saída de dados
print(f"A soma dos valores informados é: {soma}")
print()