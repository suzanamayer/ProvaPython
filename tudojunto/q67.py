# 67. Sem utilizar listas, construa um algoritmo que leia uma quantidade
# indeterminada de números inteiros positivos e que identifique qual foi o maior
# número digitado. Siga solicitando valores até o usuário informar um número negativo
# (o que indica o término dos valores a informar).

print("Programa para identificar o maior número digitado")
print()

# Entrada de dados
print()

numero = int(input("Informe um número (negativo para encerrar): "))

print()

# Processamento
maior = -1
while numero >= 0:
    if numero > maior:
        maior = numero
    numero = int(input("Informe um número (negativo para encerrar): "))
    print()

# Saída de dados
if maior == -1:
    print("Nenhum número positivo foi informado")
else:
    print(f"Maior número digitado = {maior}")

print()