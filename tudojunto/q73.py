# 73. Programadores costumam gostar de tomar café. Empiricamente, ele já sabia que o
# café, após servido, vai esfriando com o passar do tempo. Após diversas análises e
# modelagens, ele conseguiu determinar uma equação que permite calcular a
# temperatura exata que o seu café estará, em sua xícara, após ele ser servido. A
# equação é a seguinte:
# temp_cafe = (temp_cafeteira - temp_ambiente) * e^(-0,08 * i) + temp_ambiente
# Construa um algoritmo que solicite ao usuário a temperatura ambiente
# (temp_ambiente), a temperatura do café ao sair da cafeteira (temp_cafeteira) e
# também o tempo que ele ficou parado na xícara desde que foi servido (instante i na
# fórmula). Depois, faça o cálculo e apresente o resultado. Obs: faça a parte
# responsável pelo cálculo dentro de uma função.

import math


def calcular_temperatura_do_cafe(temp_ambiente, temp_cafeteira, tempo):
    """
    Calcula a temperatura do café na xícara após um determinado tempo desde que
    ele foi servido.
    """
    temp_cafe = (temp_cafeteira - temp_ambiente) * math.exp(-0.08 * tempo) + temp_ambiente
    return temp_cafe


print("Programa para calcular a temperatura do café na xícara")
print()

# Entrada de dados
print()

temp_ambiente = float(input("Informe a temperatura ambiente em °C: "))

print()

temp_cafeteira = float(input("Informe a temperatura do café ao sair da cafeteira em °C: "))

print()

tempo = float(input("Informe o tempo que o café ficou parado na xícara: "))

print()

# Processamento
temp_cafe = calcular_temperatura_do_cafe(temp_ambiente, temp_cafeteira, tempo)

# Saída de dados
print(f"Temperatura do café = {temp_cafe:.2f} °C")

print()