# 29. A área formada pela superfície de um cone pode ser calculada utilizando-se a
# equação fornecida a seguir, sendo r a medida do raio da base do cone e s a medida
# de sua geratriz. Sabendo disso, construa um algoritmo que auxilie um matemático a
# calcular a área da superfície de cones. A fórmula pode ser observada a seguir.
# area_superficie = π * r * s + π * r²

import math

print("Programa para calcular a área da superfície de um cone")
print()

# Entrada de dados
print()

raio = float(input("Informe o raio da base (r): "))

print()

geratriz = float(input("Informe a geratriz (s): "))

print()

# Processamento
area_superficie = math.pi * raio * geratriz + math.pi * raio ** 2

# Saída de dados
print(f"Área da superfície = {area_superficie:.2f}")

print()