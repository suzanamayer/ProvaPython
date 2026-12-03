# 31. O "horizonte de rádio" é a distância máxima teórica que um sinal emitido por um
# transmissor de rádio VHF ou UHF pode atingir de forma confiável, considerando
# apenas a altura da antena e um terreno plano. Ondas na faixa de VHF e UHF são
# usadas, por exemplo, por emissoras de rádio FM, rádios de comunicação tipo
# walkie-talkie, emissoras de TV, celular, etc. Sabendo que o horizonte de rádio pode
# ser calculado pela equação a seguir, construa um algoritmo para auxiliar um
# engenheiro de comunicação a determinar qual a distância máxima que uma antena seria
# capaz de cobrir, em condições ideais, conhecendo-se a sua altura.
# Obs: altura_antena deve ser fornecida em metros e horizonte_de_radio será
# calculado em quilômetros.
# horizonte_de_radio = 4,12 * raiz quadrada de altura_antena

import math

print("Programa para calcular o horizonte de rádio de uma antena")
print()

# Entrada de dados
print()

altura_antena = float(input("Informe a altura da antena em metros: "))

print()

# Processamento
horizonte_de_radio = 4.12 * math.sqrt(altura_antena)

# Saída de dados
print(f"Horizonte de rádio = {horizonte_de_radio:.2f} km")

print()