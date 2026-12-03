# 70. Construa um algoritmo que solicite 2 números inteiros. Na sequência, calcule o
# "dobro - 1" desses valores. Faça o cálculo em uma função.

def calcular_dobro_menos_um(numero):
    """
    Calcula o dobro de um número e subtrai 1 do resultado.
    """
    resultado = 2 * numero - 1
    return resultado


print("Programa para calcular o 'dobro - 1' de dois números")
print()

# Entrada de dados
print()

numero1 = int(input("Informe o primeiro número: "))

print()

numero2 = int(input("Informe o segundo número: "))

print()

# Processamento
resultado1 = calcular_dobro_menos_um(numero1)
resultado2 = calcular_dobro_menos_um(numero2)

# Saída de dados
print(f"Dobro - 1 de {numero1} = {resultado1}")
print(f"Dobro - 1 de {numero2} = {resultado2}")

print()