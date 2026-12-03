# 69. Faça um algoritmo que solicite 4 números (que podem ter casas decimais) e que
# calcule o inverso destes números. O cálculo do inverso é feito conforme equação
# abaixo, e este deve ser feito utilizando uma função.
# inverso = 1 / numero

def calcular_inverso(numero):
    """
    Calcula o inverso de um número, ou seja, 1 dividido pelo número.
    """
    inverso = 1 / numero
    return inverso


print("Programa para calcular o inverso de 4 números")
print()

# Entrada de dados
print()

numero1 = float(input("Informe o primeiro número: "))

print()

numero2 = float(input("Informe o segundo número: "))

print()

numero3 = float(input("Informe o terceiro número: "))

print()

numero4 = float(input("Informe o quarto número: "))

print()

# Processamento
inverso1 = calcular_inverso(numero1)
inverso2 = calcular_inverso(numero2)
inverso3 = calcular_inverso(numero3)
inverso4 = calcular_inverso(numero4)

# Saída de dados
print(f"Inverso de {numero1} = {inverso1:.4f}")
print(f"Inverso de {numero2} = {inverso2:.4f}")
print(f"Inverso de {numero3} = {inverso3:.4f}")
print(f"Inverso de {numero4} = {inverso4:.4f}")

print()