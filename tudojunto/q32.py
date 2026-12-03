# 32. Faça um algoritmo para calcular a medida da hipotenusa de um triângulo
# utilizando o Teorema de Pitágoras.
# hipotenusa = raiz quadrada de (cateto_adjacente² + cateto_oposto²)

import math

print("Programa para calcular a hipotenusa de um triângulo")
print()

# Entrada de dados
print()

cateto_adjacente = float(input("Informe o cateto adjacente: "))

print()

cateto_oposto = float(input("Informe o cateto oposto: "))

print()

# Processamento
hipotenusa = math.sqrt(cateto_adjacente ** 2 + cateto_oposto ** 2)

# Saída de dados
print(f"Hipotenusa = {hipotenusa:.2f}")

print()