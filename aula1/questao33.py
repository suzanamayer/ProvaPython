import math

# Apresentação
print("Programa para converter a leitura de um sensor")
print("para a temperatura em graus Celsius")
print()

# Entrada
r = float(input("Informe a resistência medida: "))
print()

# Processamento
temperatura = 1 / (298.15 ** -1 + 3950 ** -1 * math.log10(r / 10000)) - 273.15

# Saída de dados
print()
print(f"A temperatura é {temperatura:.2f}")