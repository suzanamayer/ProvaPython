# 65. Faça um algoritmo que solicite números inteiros continuamente para o usuário. O
# programa deve solicitar valores até o usuário informar o valor 0. Quando o usuário
# informar o valor 0, o programa deve apresentar a quantidade de números ímpares e a
# quantidade de números pares que o usuário informou.

print("Programa para contar números pares e ímpares até o usuário digitar 0")
print()

# Entrada de dados
print()

numero = int(input("Informe um número (0 para encerrar): "))

print()

# Processamento
pares = 0
impares = 0
while numero != 0:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1
    numero = int(input("Informe um número (0 para encerrar): "))
    print()

# Saída de dados
print(f"Quantidade de números pares = {pares}")
print(f"Quantidade de números ímpares = {impares}")

print()