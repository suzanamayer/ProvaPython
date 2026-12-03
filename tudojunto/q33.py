# 33. Um termistor é um dispositivo cuja resistência varia em função da temperatura.
# Para um determinado termístor NTC, o fabricante especifica que pode-se obter a
# temperatura em graus Celsius a partir da resistência apresentada através da equação
# a seguir:
# TC = 1 / (298,15^-1 + 3950^-1 * log(R / 10000)) - 273,15
# Faça um algoritmo que solicite o valor da resistência apresentada por um termístor
# e que converta a temperatura na medida equivalente em graus Celsius. Alguns
# exemplos de valores que podem ser utilizados nos testes para validar que o cálculo
# está sendo feito corretamente podem ser observados abaixo.
# 1000 ohms = 49,34°C | 10000 ohms = 25°C | 12100 ohms = 23,15°C
# 15395 ohms = 20,85°C | 100000 ohms = 4,07°C

import math

print("Programa para converter a resistência de um termistor em temperatura")
print()

# Entrada de dados
print()

resistencia = float(input("Informe a resistência em ohms: "))

print()

# Processamento
temperatura = 1 / (1 / 298.15 + (1 / 3950) * math.log10(resistencia / 10000)) - 273.15

# Saída de dados
print(f"Temperatura = {temperatura:.2f} °C")

print()